"""F246 (Sprint 38 Task C, #197): local tabular foundation models beside
LightGBM and the CVQBoost proxy on IEEE-CIS month 4.

The entry is P2-A35 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).

Two TFMs run locally, with no tuning of the models themselves:
TabICLv2 (`tabicl`, checkpoint `tabicl-classifier-v2-20260212.ckpt`,
BSD-3-Clause) and TabPFN v2 (`tabpfn`, `ModelVersion.V2`, the
`tabpfn-v2-classifier-finetuned-zk73skhh.ckpt` weights, Prior Labs
License 1.1: Apache 2.0 with an attribution clause). Built with
PriorLabs-TabPFN. No API client is imported (F249 guards this).

F174's folds: features fitted on months 0-2 and scored on month 3 for
choices, refitted on months 0-3 and scored on month 4 once. The context
is a sample of the training months: every fraud up to half the context,
the rest non-frauds at random (the seed varies the sample). The features
are cut to the top k by mutual information on month 0-2 rows. The
context size and k are chosen on month 3 (a stratified subsample of its
rows), per model, by AUPRC; the choice is then scored on every month-4
row, with the outcome block.

    <venv python> experiments/phase2/src/f246_tfm.py time      (one seed, timed)
    <venv python> experiments/phase2/src/f246_tfm.py run
    <venv python> experiments/phase2/src/f246_tfm.py analyze

Zero metered seconds. Writes `experiments/phase2/results/f246_tfm.json`.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = True
OUT = ROOT / "experiments" / "phase2" / "results" / "f246_tfm.json"
TIMING = ROOT / "experiments" / "phase2" / "results" / "f246_timing.json"
PRED = ROOT / "experiments" / "phase2" / "predictions" / "f246_tfm"
MODELS = ("tabicl", "tabpfn_v2")
CONTEXTS = (2_000, 5_000)
KS = (50, 100)
# P2-A35's supplement (2026-12-30, before any run): TabPFN v2 predicted
# 2,000 rows in 548 s on CPU at a 3,000-row context, so every month-4 row
# would take about 6.5 hours per seed. It runs at its defaults with one
# fixed context and k, on a stratified 10,000-row month-4 sample (AUPRC
# weighted back to the whole month), seeds 42-44 only.
PLAN = {"tabicl": {"contexts": CONTEXTS, "ks": KS, "test_rows": None,
                   "max_seeds": None},
        "tabpfn_v2": {"contexts": (2_000,), "ks": (50,), "test_rows": 10_000,
                      "max_seeds": 3}}
VAL_ROWS = 10_000              # stratified month-3 rows for the choice
MI_ROWS = 50_000
CHUNK = 2_000                  # rows per predict call: bounds memory (2026-12-30)
SEEDS = tuple(range(42, 52))
MIN_SEEDS = 3
CAP_S = 7.5 * 3600             # P2-A32: max(4 h, 3 x 150 min)
REFERENCE = {"lightgbm": 0.5785, "proxy": 0.4862}   # F174, month 4 means
MARGIN = 0.005                 # the preregistration's equivalence margin


# ------------------------------------------------------------- refusals
def require_context_before(month_of_rows: np.ndarray, test_month: int) -> None:
    """A context row from the scored month or later is leakage; refused."""
    if len(month_of_rows) and int(np.max(month_of_rows)) >= test_month:
        raise ValueError(f"a context row is from month "
                         f"{int(np.max(month_of_rows))}, at or after the "
                         f"scored month {test_month}")


def context(y: np.ndarray, size: int, seed: int) -> np.ndarray:
    """Positions: every fraud up to half the context, then non-frauds."""
    rng = np.random.default_rng(seed)
    pos, neg = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    k = min(len(pos), size // 2)
    take = np.concatenate([rng.choice(pos, k, replace=False),
                           rng.choice(neg, size - k, replace=False)])
    return np.sort(take)


def weights_record(model) -> dict:
    """The model name, its weight file and the file's SHA-256 (F249)."""
    path = None
    if hasattr(model, "model_path") and model.model_path not in (None, "auto"):
        path = Path(str(model.model_path))
    name = type(model).__name__
    version = getattr(model, "checkpoint_version", None) or (
        path.name if path else None)
    if path is None and version:
        try:
            from huggingface_hub import hf_hub_download
            path = Path(hf_hub_download("jingang/TabICL", version,
                                        local_files_only=True))
        except Exception:                       # noqa: BLE001
            path = None
    sha = None
    if path is not None and path.is_file():
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for b in iter(lambda: fh.read(1 << 20), b""):
                h.update(b)
        sha = h.hexdigest()
    return {"model_name": name, "weight_version": version,
            "weight_sha256": sha}


def require_weights(rec: dict) -> dict:
    """Stop at the first fit whose weights cannot be named, not hours later
    when the suite reads the result (PR 194 review)."""
    missing = [f for f in WEIGHT_FIELDS if not rec.get(f)]
    if missing:
        raise RuntimeError(f"{rec.get('model_name')}: no {', '.join(missing)}")
    return rec


def make(name: str, seed: int):
    if name == "tabicl":
        from tabicl import TabICLClassifier
        return TabICLClassifier(device="cpu", random_state=seed)
    if name == "tabpfn_v2":
        from tabpfn import TabPFNClassifier
        from tabpfn.constants import ModelVersion
        return TabPFNClassifier.create_default_for_version(
            ModelVersion.V2, device="cpu", random_state=seed,
            ignore_pretraining_limits=True)
    raise ValueError(f"unknown model {name}")


# ------------------------------------------------------------- data
def folds() -> dict:
    import f174_ieee_algorithms as f174
    return f174.data()


def ranked(V: dict, seed: int) -> list[str]:
    import data as dmod
    import f166_ulb_algorithms as f166
    import pandas as pd
    X = V["Xtr"].fillna(V["Xtr"].median()).fillna(0.0)
    sub = f166.stratified_rows(V["ytr"], MI_ROWS, seed)
    return list(dmod.top_k_features(X.iloc[sub], pd.Series(V["ytr"][sub]),
                                    max(KS), seed=seed))


def fit_score(name: str, seed: int, F: dict, cols: list[str], size: int,
              rows=None) -> tuple:
    """Fit on a context of the fold's training rows, score its eval rows
    (all, or the given positions)."""
    require_context_before(np.asarray(F["meta"]["train_months"]),
                           int(F["meta"]["eval_month"]))
    med = F["Xtr"][cols].median()
    ctx = context(F["ytr"], size, seed)
    Xc = F["Xtr"][cols].iloc[ctx].fillna(med).fillna(0.0).to_numpy(np.float32)
    Xe = F["Xev"][cols]
    if rows is not None:
        Xe = Xe.iloc[rows]
    Xe = Xe.fillna(med).fillna(0.0).to_numpy(np.float32)
    m = make(name, seed)
    t0 = time.perf_counter()
    m.fit(Xc, F["ytr"][ctx])
    p = np.concatenate([m.predict_proba(Xe[a:a + CHUNK])[:, 1]
                        for a in range(0, len(Xe), CHUNK)])
    return (p, round(time.perf_counter() - t0, 1),
            require_weights(weights_record(m)))


def seed_run(seed: int, d: dict, models=MODELS) -> dict:
    import f166_ulb_algorithms as f166
    import outcome_record as orec
    from sklearn.metrics import average_precision_score
    V, T = d["val"], d["test"]
    cols_all = ranked(V, seed)
    cols_test = ranked(T, seed)          # the test fold has its own features
    vrows = f166.stratified_rows(V["yev"], VAL_ROWS, seed)
    out = {"seed": seed, "features_ranked": cols_all,
           "features_ranked_test": cols_test, "lanes": {}}
    for name in models:
        if name not in PLAN:
            continue
        plan = PLAN[name]
        if plan["max_seeds"] is not None and \
                SEEDS.index(seed) >= plan["max_seeds"]:
            continue
        tried = []
        for size in plan["contexts"]:
            for k in plan["ks"]:
                if len(plan["contexts"]) * len(plan["ks"]) == 1:
                    tried.append({"context": size, "k": k, "seconds": 0.0,
                                  "val_auprc": None})
                    continue
                p, s, _ = fit_score(name, seed, V, cols_all[:k], size, vrows)
                tried.append({"context": size, "k": k, "seconds": s,
                              "val_auprc": float(average_precision_score(
                                  V["yev"][vrows], p))})
        i = f166.choose(tried) if tried[0]["val_auprc"] is not None else 0
        c = tried[i]
        rows = test_sample(T["yev"], plan["test_rows"], seed)
        p_te, s, w = fit_score(name, seed, T, cols_test[:c["k"]], c["context"],
                               rows)
        y_te = T["yev"] if rows is None else T["yev"][rows]
        wt = sample_weights(T["yev"], rows)
        out["lanes"][name] = {
            "tried": tried, "chosen": c, "test_seconds": s, **w,
            "test_rows": "all" if rows is None else int(len(rows)),
            "test_auprc": float(average_precision_score(y_te, p_te,
                                                        sample_weight=wt)),
            "outcome": orec.record(f"f246_{name}", seed, y_te, p_te,
                                   pred_dir=PRED)}
        print(f"  s{seed} {name} test auprc "
              f"{out['lanes'][name]['test_auprc']:.4f} ({c}) {s} s", flush=True)
    return out


def test_sample(y: np.ndarray, size, seed: int):
    """None (every row) or a stratified sample of `size` month-4 rows."""
    if size is None or size >= len(y):
        return None
    import f166_ulb_algorithms as f166
    return np.sort(f166.stratified_rows(y, size, seed))


def sample_weights(y: np.ndarray, rows):
    """Inverse sampling weights per class, so a stratified sample's AUPRC
    estimates the whole month's (None when every row is scored)."""
    if rows is None:
        return None
    w = np.empty(len(rows))
    ys = y[rows]
    for c in (0, 1):
        n_all, n_s = int((y == c).sum()), int((ys == c).sum())
        w[ys == c] = n_all / n_s if n_s else 0.0
    return w


def choose_seeds(seed_s: float) -> list[int]:
    """Ten seeds, or as many as the cap allows, at least MIN_SEEDS."""
    n = len(SEEDS) if seed_s <= 0 else int(CAP_S // seed_s)
    return list(SEEDS[:max(MIN_SEEDS, min(len(SEEDS), n))])


WEIGHT_FIELDS = ("model_name", "weight_version", "weight_sha256")
REANALYZE = ("the analysis section carries P2-A35's reference check, the "
             "difference between two context seeds against the margin; "
             "rows unchanged")


def analyze(rows: list[dict]) -> dict:
    out = {}
    for name in MODELS:
        v = [r["lanes"][name]["test_auprc"] for r in rows if name in r["lanes"]]
        rc = [r["lanes"][name]["outcome"]["at_budget_on_test"]["recall"]
              for r in rows if name in r["lanes"]]
        if not v:
            continue
        mean = float(np.mean(v))
        by = {r["seed"]: r["lanes"][name]["test_auprc"] for r in rows
              if "seed" in r and name in r["lanes"]}
        # P2-A35's reference: the same model on two context seeds.
        spread = (abs(by[42] - by[43]) if {42, 43} <= set(by) else None)
        first = next(r["lanes"][name] for r in rows if name in r["lanes"])
        out[name] = {**{f: first.get(f) for f in WEIGHT_FIELDS},
                     "seed_42_43_difference": spread,
                     "margin_separates": (None if spread is None
                                          else bool(spread <= MARGIN)),
                     "n": len(v), "auprc_mean": mean,
                     "auprc_min": float(min(v)), "auprc_max": float(max(v)),
                     "recall_at_0_5pct_mean": float(np.mean(rc)),
                     "reaches": {k: bool(mean >= ref - MARGIN)
                                 for k, ref in REFERENCE.items()}}
    return out


def _doc(rows, meta, complete=False):
    return {"card": "F246", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ieee_cis", "exploratory": True,
            "attribution": "Built with PriorLabs-TabPFN",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A35",
            "grid": {"contexts": CONTEXTS, "ks": KS, "val_rows": VAL_ROWS},
            "reference": REFERENCE, **meta,
            "seeds": [r["seed"] for r in rows], "rows": rows,
            "complete": complete}


def timed() -> None:
    """Seed 42 alone, timed, to set the seed count under the cap."""
    import provenance
    rid, _ = provenance.start(TIMING, resumable=False)
    t0 = time.perf_counter()
    d = folds()
    build_s = time.perf_counter() - t0
    t1 = time.perf_counter()
    r = seed_run(42, d)
    # The seed count is set by TabICL's time per seed plus TabPFN's
    # spread over the ten (it runs on three seeds only).
    lane_s = {k: sum(t["seconds"] for t in v["tried"]) + v["test_seconds"]
              for k, v in r["lanes"].items()}
    seed_s = lane_s.get("tabicl", 0.0) + 0.3 * lane_s.get("tabpfn_v2", 0.0)
    r["lane_seconds"] = lane_s
    _ = t1
    doc = {"card": "F246", "sprint": 38, "evidence_tag": "SIM",
           "metered_seconds": 0, "exploratory": True,
           "attribution": "Built with PriorLabs-TabPFN",
           "build_s": round(build_s, 1), "seed_s": round(seed_s, 1),
           "seeds_under_cap": choose_seeds(seed_s), "row": r}
    provenance.write_result(TIMING, doc, __file__, [42], rid)
    print(json.dumps({k: doc[k] for k in ("build_s", "seed_s",
                                          "seeds_under_cap")}), flush=True)


def run() -> None:
    import provenance
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    seeds = timing["seeds_under_cap"]
    rid, resume = provenance.start(OUT)
    prior = json.loads(OUT.read_text(encoding="utf-8")) if resume else {}
    rows = prior.get("rows", []) or [timing["row"]]
    d = folds()
    meta = {"seed_plan": {"timed_seed_s": timing["seed_s"], "cap_s": CAP_S,
                          "seeds": seeds}}
    t0 = time.perf_counter()
    for seed in seeds:
        if seed in {r["seed"] for r in rows}:
            continue
        rows.append(seed_run(seed, d))
        provenance.write_result(OUT, _doc(rows, meta), __file__,
                                [r["seed"] for r in rows], rid)
        if time.perf_counter() - t0 > CAP_S:
            meta["stopped_at_cap"] = True
            break
    missing = set(seeds) - {r["seed"] for r in rows}
    if missing and not meta.get("stopped_at_cap"):
        raise RuntimeError(f"seeds {sorted(missing)} have no row and the cap "
                           "was not reached; the run is not complete")
    doc = _doc(rows, meta, complete=True)
    doc["analysis"] = analyze(rows)
    provenance.write_result(OUT, doc, __file__, [r["seed"] for r in rows], rid)
    print("complete", flush=True)


def reanalyze() -> None:
    """Rewrite a complete result's analysis from its own rows, under
    `replace=` (the rows, scores and blocks are not recomputed)."""
    import provenance
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    if doc.get("complete") is not True:
        raise SystemExit("reanalyze needs a complete result")
    rid, _ = provenance.start(OUT, replace=REANALYZE)
    doc.pop("provenance", None)
    doc["analysis"] = analyze(doc["rows"])
    provenance.write_result(OUT, doc, __file__, [r["seed"] for r in doc["rows"]],
                            rid, replace=REANALYZE)


def main(argv=None) -> int:
    mode = (argv or sys.argv[1:] or [""])[0]
    if mode == "time":
        timed()
    elif mode == "run":
        run()
    elif mode == "reanalyze":
        reanalyze()
    elif mode == "analyze":
        doc = json.loads(OUT.read_text(encoding="utf-8"))
        print(json.dumps(analyze(doc["rows"]), indent=1))
    else:
        raise SystemExit("mode required: time | run | analyze | reanalyze")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
