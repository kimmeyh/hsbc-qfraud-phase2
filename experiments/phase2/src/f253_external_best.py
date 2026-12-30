"""F253 (Sprint 38 Task B, #196): our best lanes under published
protocols, against the published best.

The entry is P2-A33 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).

Three published protocols, each a stratified random split of the whole
file per seed (seeds 42-51 vary the split, the model random state and
the proxy's ranking subsample). Every configuration is fitted on the
training part and chosen on the validation part by AUPRC; the chosen one
is fitted again on training plus validation and scored once on the test
part (F174's `lane`, F166's grids).

- `ieee_hw`: IEEE-CIS 60/20/20 (Han and Wu, arXiv 2606.10393): LightGBM
  AUPRC 0.6480. Exact duplicates removed first, as in every run of ours.
- `ieee_uddin`: IEEE-CIS 80/20 with 10% of the 80% as validation, so
  72/8/20 (Uddin et al., Risks 14(12):274, 2026): LightGBM AUPRC 0.874.
  Duplicates removed first.
- `ulb_uddin`: ULB, the same 72/8/20 split, duplicates KEPT, as the
  paper's counts imply: XGBoost AUPRC 0.874. The number of test rows with
  an exact copy in the training rows is recorded per seed.

IEEE-CIS features are F174's (the Phase 1 pipeline with the entity-key
aggregates, fitted per fold on its training rows, then the item-4
controls), not the papers'; ULB uses its 30 raw columns. The lanes are
our best classical lane on each dataset (LightGBM on IEEE-CIS, F174;
CatBoost on ULB, F166), the published best's own algorithm where it
differs (XGBoost on ULB), and the CVQBoost proxy.

    <venv python> experiments/phase2/src/f253_external_best.py reference
    <venv python> experiments/phase2/src/f253_external_best.py run PROTOCOL
    <venv python> experiments/phase2/src/f253_external_best.py analyze PROTOCOL
    <venv python> experiments/phase2/src/f253_external_best.py finalize PROTOCOL

A run stops before a seed that would take it past the cap (its saved
seeds' minutes plus their mean). `finalize` closes a run that was
stopped from outside at the cap: it refuses unless the next seed would
have crossed the cap, so it cannot end a run early.

Zero metered seconds. Writes `experiments/phase2/results/f253_<protocol>.json`
through `provenance.write_result` after every seed; resumable by seed.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

RESULTS = ROOT / "experiments" / "phase2" / "results"
REF = RESULTS / "f253_reference.json"
LONG_RUN = True
SEEDS = tuple(range(42, 52))
PREVALENCE_TOL = 0.001        # each part's fraud rate within 0.1 point
LEVEL = 0.95
CAP_S = 7.5 * 3600            # P2-A33: P2-A32's cap, per protocol run

PROTOCOLS = {
    "ieee_hw": {
        "dataset": "ieee_cis", "fractions": (0.6, 0.2, 0.2), "dedupe": True,
        "lanes": ("lightgbm", "proxy"),
        "source": "Han and Wu, arXiv 2606.10393 (2026), stratified 60/20/20",
        "published": {"lightgbm": 0.6480, "xgboost": 0.6402,
                      "fusion": 0.6699}},
    "ieee_uddin": {
        "dataset": "ieee_cis", "fractions": (0.72, 0.08, 0.2), "dedupe": True,
        "lanes": ("lightgbm", "proxy"),
        "source": "Uddin et al., Risks 14(12):274 (2026), "
                  "doi:10.3390/risks14120274, stratified 80/20, 10% of the "
                  "80% as validation",
        "published": {"lightgbm": 0.874, "xgboost": 0.866}},
    "ulb_uddin": {
        "dataset": "ulb", "fractions": (0.72, 0.08, 0.2), "dedupe": False,
        "lanes": ("catboost", "xgboost", "proxy"),
        "source": "Uddin et al., Risks 14(12):274 (2026), "
                  "doi:10.3390/risks14120274, stratified 80/20, duplicates "
                  "kept",
        "published": {"xgboost": 0.874, "lightgbm": 0.855,
                      "tabpfn4_vendor_cv": 0.8884}},
}


def out_path(protocol: str) -> Path:
    return RESULTS / f"f253_{protocol}.json"


def pred_dir(protocol: str) -> Path:
    """Each protocol's per-row scores in their own folder, so the names
    F174's `lane` gives them (`f174_<algo>_<seed>`) never meet F174's."""
    return ROOT / "experiments" / "phase2" / "predictions" / f"f253_{protocol}"


# ---------------------------------------------------------------- split
def split(y: np.ndarray, seed: int, fractions=(0.6, 0.2, 0.2)) -> dict:
    """Positions of the stratified train/validation/test parts."""
    from sklearn.model_selection import train_test_split
    f_tr, f_va, f_te = fractions
    idx = np.arange(len(y))
    trva, te = train_test_split(idx, test_size=f_te, stratify=y,
                                random_state=seed)
    tr, va = train_test_split(trva, test_size=f_va / (f_tr + f_va),
                              stratify=y[trva], random_state=seed)
    parts = {"train": np.sort(tr), "val": np.sort(va), "test": np.sort(te)}
    require_disjoint(parts, len(y))
    require_stratified(parts, y)
    return parts


def require_disjoint(parts: dict, n: int) -> None:
    """Refuse parts that share a row or leave one out: a test row seen in
    training is the leakage the protocol exists to rule out."""
    seen = np.concatenate(list(parts.values()))
    if len(np.unique(seen)) != len(seen):
        raise ValueError("a row is in more than one part of the split")
    if len(seen) != n:
        raise ValueError(f"the parts hold {len(seen)} rows of {n}")


def require_stratified(parts: dict, y: np.ndarray) -> None:
    """Refuse parts whose fraud rate departs from the file's by more than
    PREVALENCE_TOL: the published splits are stratified."""
    base = float(np.mean(y))
    for name, idx in parts.items():
        rate = float(np.mean(y[idx]))
        if abs(rate - base) > PREVALENCE_TOL:
            raise ValueError(f"part {name} has fraud rate {rate:.4f} against "
                             f"{base:.4f}; the split is not stratified")


def duplicates_across(X, tr_pos, te_pos) -> int:
    """Test rows with an exact copy (all feature columns) in training."""
    import pandas as pd
    tr = pd.util.hash_pandas_object(X.iloc[tr_pos], index=False)
    te = pd.util.hash_pandas_object(X.iloc[te_pos], index=False)
    return int(te.isin(set(tr.to_numpy())).sum())


# ---------------------------------------------------------------- folds
def ieee_fold(df, tr_pos, ev_pos, name: str) -> dict:
    """F174's fold build on positions."""
    import ieee_controls
    import ieee_features
    import ieee_harness as ih
    y = df["isFraud"].to_numpy().astype(int)
    X = df.drop(columns=["isFraud"])
    pipe = ieee_features.IEEEFeaturePipeline()
    Xtr_raw, Xev_raw = X.iloc[tr_pos], X.iloc[ev_pos]
    Xtr = ih.numeric(pipe.fit_transform(Xtr_raw))
    Xev = ih.numeric(pipe.transform(Xev_raw)).reindex(columns=Xtr.columns)
    ytr, yev = y[tr_pos], y[ev_pos]
    day_tr = ieee_features.add_day(Xtr_raw).to_numpy()
    ctrl = ieee_controls.apply_item4_controls(Xtr, ytr, day_tr, seed=42)
    keep = list(ctrl["features"])
    if not keep:
        raise RuntimeError(f"{name}: the item-4 controls removed every feature")
    return {"Xtr": Xtr[keep], "Xev": Xev[keep], "ytr": ytr, "yev": yev,
            "meta": {"fold": name, "n_train": int(len(ytr)),
                     "n_eval": int(len(yev)),
                     "prevalence_eval": float(yev.mean()),
                     "n_features": len(keep)}}


def ulb_fold(df, tr_pos, ev_pos, name: str) -> dict:
    y = df["Class"].to_numpy().astype(int)
    X = df.drop(columns=["Class"])
    return {"Xtr": X.iloc[tr_pos], "Xev": X.iloc[ev_pos],
            "ytr": y[tr_pos], "yev": y[ev_pos],
            "meta": {"fold": name, "n_train": int(len(tr_pos)),
                     "n_eval": int(len(ev_pos)),
                     "prevalence_eval": float(y[ev_pos].mean()),
                     "n_features": int(X.shape[1])}}


def load(protocol: str):
    import data as dmod
    p = PROTOCOLS[protocol]
    if p["dataset"] == "ieee_cis":
        import ieee_loader
        df, n = ieee_loader.dedupe_ieee(dmod.load_ieee_cis_train())
        return df.reset_index(drop=True), int(n), "isFraud"
    df = dmod.load_ulb()
    n = int(df.duplicated().sum())
    if p["dedupe"]:
        df = df.drop_duplicates()
        return df.reset_index(drop=True), n, "Class"
    return df.reset_index(drop=True), 0, "Class"


def seed_data(df, label: str, seed: int, protocol: str) -> dict:
    p = PROTOCOLS[protocol]
    y = df[label].to_numpy().astype(int)
    parts = split(y, seed, p["fractions"])
    trva = np.sort(np.concatenate([parts["train"], parts["val"]]))
    fold = ieee_fold if p["dataset"] == "ieee_cis" else ulb_fold
    d = {"val": fold(df, parts["train"], parts["val"], "validation"),
         "test": fold(df, trva, parts["test"], "test"),
         "sizes": {k: int(len(v)) for k, v in parts.items()}}
    d["test_rows_copied_in_train"] = duplicates_across(
        df.drop(columns=[label]), trva, parts["test"])
    return d


# ---------------------------------------------------------------- lanes
def seed_run(seed: int, d: dict, lanes, protocol: str) -> dict:
    import f174_ieee_algorithms as f174
    out = {"seed": seed, "sizes": d["sizes"],
           "test_rows_copied_in_train": d["test_rows_copied_in_train"],
           "folds": {"validation": d["val"]["meta"], "test": d["test"]["meta"]},
           "lanes": {}}
    for algo in lanes:
        t0 = time.perf_counter()
        row, _ = f174.lane(algo, seed, d, pred_dir=pred_dir(protocol))
        row["lane_s"] = round(time.perf_counter() - t0, 1)
        out["lanes"][algo] = row
        print(f"  s{seed} {algo:9s} test auprc {row['test']['auprc']:.4f} "
              f"{row['lane_s']} s", flush=True)
    return out


# ---------------------------------------------------------------- reading
def interval(diffs, level: float = LEVEL) -> dict:
    """Mean and t-interval of paired differences."""
    from scipy import stats
    a = np.asarray(diffs, dtype=float)
    m = float(a.mean())
    if len(a) < 2:
        return {"n": len(a), "mean": m, "lo": None, "hi": None}
    h = float(stats.t.ppf(0.5 + level / 2, len(a) - 1) * a.std(ddof=1)
              / np.sqrt(len(a)))
    return {"n": int(len(a)), "mean": m, "lo": m - h, "hi": m + h}


def beats(ours: list[float], published: float) -> dict:
    """The rule: our lane beats a published figure when the lower bound of
    the 95% t-interval of (ours - published) over the seeds is above 0;
    it is below when the upper bound is under 0; otherwise not separated."""
    iv = interval([x - published for x in ours])
    if iv["lo"] is None:
        verdict = "too few seeds"
    elif iv["lo"] > 0:
        verdict = "beats"
    elif iv["hi"] < 0:
        verdict = "below"
    else:
        verdict = "not separated"
    return {**iv, "published": published, "verdict": verdict}


def analyze(rows: list[dict], protocol: str) -> dict:
    p = PROTOCOLS[protocol]
    out = {}
    for algo in p["lanes"]:
        vals = [r["lanes"][algo]["test"]["auprc"] for r in rows
                if algo in r["lanes"]]
        if not vals:
            continue
        out[algo] = {"auprc_mean": float(np.mean(vals)),
                     "auprc_min": float(np.min(vals)),
                     "auprc_max": float(np.max(vals)),
                     "against": {k: beats(vals, v)
                                 for k, v in p["published"].items()}}
    best = [a for a in p["lanes"] if a != "proxy"][0]
    if "proxy" in out and best in out:
        out[f"proxy_minus_{best}"] = interval(
            [r["lanes"]["proxy"]["test"]["auprc"]
             - r["lanes"][best]["test"]["auprc"] for r in rows])
    return out


# ---------------------------------------------------------------- runs
def _doc(protocol, rows, meta, complete=False):
    p = PROTOCOLS[protocol]
    return {"card": "F253", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": p["dataset"],
            "protocol_name": protocol,
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A33",
            "exploratory": True,
            "protocol": {"split": f"stratified random {p['fractions']} per seed",
                         "tune": "fit the training part, choose on the "
                                 "validation part by AUPRC",
                         "test": "refit training plus validation, score the "
                                 "test part once",
                         "duplicates": ("exact duplicates removed first"
                                        if p["dedupe"] else
                                        "kept, as the published protocol"),
                         "source": p["source"]},
            "published": p["published"], **meta,
            "seeds": [r["seed"] for r in rows], "rows": rows,
            "complete": complete}


def reference() -> None:
    """The rule's reference (plan, 'Show each rule can fire'): LightGBM
    against itself under `ieee_hw`, two model random states on the same
    splits (seeds 42 and 43). The rule must not fire."""
    import f174_ieee_algorithms as f174
    import provenance
    rid, _ = provenance.start(REF, resumable=False)
    df, n_dupes, label = load("ieee_hw")
    rows = []
    for seed in (42, 43):
        d = seed_data(df, label, seed, "ieee_hw")
        a, _ = f174.lane("lightgbm", seed, d, pred_dir=pred_dir("reference"))
        b, _ = f174.lane("lightgbm", seed + 100, d,
                         pred_dir=pred_dir("reference"))
        rows.append({"split_seed": seed, "a_auprc": a["test"]["auprc"],
                     "b_auprc": b["test"]["auprc"],
                     "a_outcome": a["outcome"], "b_outcome": b["outcome"],
                     "a_params": a["chosen_params"],
                     "b_params": b["chosen_params"]})
        print(rows[-1], flush=True)
    iv = interval([r["a_auprc"] - r["b_auprc"] for r in rows])
    fires = iv["lo"] is not None and (iv["lo"] > 0 or iv["hi"] < 0)
    doc = {"card": "F253", "sprint": 38, "evidence_tag": "SIM",
           "metered_seconds": 0, "exploratory": True,
           "purpose": "the beats rule on our lane against itself",
           "rows": rows, "interval": iv, "rule_fires": bool(fires),
           "exact_duplicates_removed": n_dupes}
    provenance.write_result(REF, doc, __file__, [42, 43], rid)
    print(json.dumps({"interval": iv, "rule_fires": fires}), flush=True)


def run(protocol: str) -> None:
    import provenance
    p = PROTOCOLS[protocol]
    out = out_path(protocol)
    rid, resume = provenance.start(out)
    prior = json.loads(out.read_text(encoding="utf-8")) if resume else {}
    rows = prior.get("rows", [])
    df, n_dupes, label = load(protocol)
    meta = {"rows": int(len(df)), "exact_duplicates_removed": n_dupes}
    for seed in SEEDS:
        if seed in {r["seed"] for r in rows}:
            continue
        if at_cap(rows):
            meta["stopped_at_cap"] = cap_record(rows)
            break
        t0 = time.perf_counter()
        r = seed_run(seed, seed_data(df, label, seed, protocol), p["lanes"],
                     protocol)
        r["minutes"] = round((time.perf_counter() - t0) / 60, 2)
        rows.append(r)
        provenance.write_result(out, _doc(protocol, rows, meta), __file__,
                                [x["seed"] for x in rows], rid)
        print(f"seed {seed} done, {r['minutes']} min", flush=True)
    missing = set(SEEDS) - {r["seed"] for r in rows}
    if missing and "stopped_at_cap" not in meta:
        raise RuntimeError(f"seeds {sorted(missing)} have no row and the cap "
                           "was not reached; the run is not complete")
    doc = _doc(protocol, rows, meta, complete=True)
    doc["analysis"] = analyze(rows, protocol)
    provenance.write_result(out, doc, __file__, [x["seed"] for x in rows], rid)
    print("complete", flush=True)


def at_cap(rows: list[dict]) -> bool:
    """True when one more seed, at the saved seeds' mean, would pass the
    cap."""
    if not rows:
        return False
    m = [r["minutes"] for r in rows]
    return (sum(m) + float(np.mean(m))) * 60 > CAP_S


def cap_record(rows: list[dict]) -> dict:
    m = [r["minutes"] for r in rows]
    return {"cap_minutes": CAP_S / 60, "minutes_used": round(sum(m), 2),
            "mean_seed_minutes": round(float(np.mean(m)), 2),
            "seeds_done": len(m)}


def finalize(protocol: str) -> None:
    """Close a run stopped from outside at the cap: mark it complete with
    its analysis on the saved seeds. Refused for a complete result, and
    for a run whose next seed would still have fitted under the cap."""
    import provenance
    out = out_path(protocol)
    doc = json.loads(out.read_text(encoding="utf-8"))
    if doc.get("complete") is True:
        raise SystemExit(f"{out.name} is already complete")
    rows = doc["rows"]
    if not at_cap(rows):
        raise SystemExit(f"{out.name}: the next seed fits under the cap "
                         f"({cap_record(rows)}); resume the run instead")
    rid, resume = provenance.start(out)
    if not resume:
        raise SystemExit(f"{out.name}: not this run's sidecar; nothing done")
    meta = {"exact_duplicates_removed": doc.get("exact_duplicates_removed"),
            "stopped_at_cap": cap_record(rows)}
    new = _doc(protocol, rows, meta, complete=True)
    new["analysis"] = analyze(rows, protocol)
    provenance.write_result(out, new, __file__, [r["seed"] for r in rows], rid)
    print(json.dumps(new["stopped_at_cap"]), flush=True)


def main(argv=None) -> int:
    args = list(argv or sys.argv[1:]) or [""]
    mode = args[0]
    if mode in ("run", "analyze", "finalize"):
        if len(args) < 2 or args[1] not in PROTOCOLS:
            raise SystemExit(f"protocol required: {' | '.join(PROTOCOLS)}")
        if mode == "run":
            run(args[1])
        elif mode == "finalize":
            finalize(args[1])
        else:
            doc = json.loads(out_path(args[1]).read_text(encoding="utf-8"))
            print(json.dumps(analyze(doc["rows"], args[1]), indent=1))
    elif mode == "reference":
        reference()
    else:
        raise SystemExit("mode required: reference | run | analyze | finalize")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
