"""F238 (Sprint 37 Task A, #174): Experiment 5b's segment S on months the
proxy and the champion never trained or tuned on.

The entry is P2-A18 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed (d53ae94) before this module and before any score below.

Learning question (P2-A10): does the proxy's average-precision edge over
the champion on ProductCD segment S hold on later months, with an interval
that covers the sample of fraud clusters? Yes keeps S as a lead; no closes
routing S to the proxy. F205 runs either way (team lead, 2026-12-09).

Order: one fold (features and item-4 controls fitted on months 0-3, as
F174's test refit) scores months 4, 5 and 6; each seed refits F174's
chosen champion and the proxy (config `full`); month 4 must reproduce
F174's stored scores before any later month is read; then the S edge,
its seed and cluster intervals, the matched control from C, R and H, the
budget, the drivers and the entity check (seed 42, month 5).

    <venv python> experiments/phase2/src/f238_s_heldout.py

Zero metered seconds. Writes `experiments/phase2/results/f238_s_heldout.json`.
"""
from __future__ import annotations

import json
import math
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = False                  # about 30 minutes; not resumable
OUT = ROOT / "experiments" / "phase2" / "results" / "f238_s_heldout.json"
PRED = ROOT / "experiments" / "phase2" / "predictions"
SEEDS = tuple(range(42, 52))
MONTHS = (4, 5, 6)
HELD_OUT = (5, 6)
PRIMARY = 5
SEGMENT = "S"
CONTROL_SEGMENTS = ("C", "R", "H")
BUDGET = 0.005
MIN_EDGE = 0.01
TOLERANCE = 1e-6
BOOT = 2000
BOOT_SEED = 238
DRAWS = 20
WORKERS = 5
DRIVER_SEED = 42
LEVEL = 0.99


# ------------------------------------------------------------- refusals
def require_reproduced(max_diff: dict) -> None:
    """Month 4 must reproduce F174's stored scores before any later month
    is read (P2-A18). `max_diff` maps "lane/seed" to the largest absolute
    per-row difference."""
    bad = {k: v for k, v in max_diff.items()
           if not (v is not None and v <= TOLERANCE)}
    if bad:
        raise RuntimeError(f"month 4 does not reproduce F174's stored scores "
                           f"(tolerance {TOLERANCE}): {bad}")


def require_no_leakage(train_months, eval_months, train_idx, eval_idx) -> None:
    """Every training row is from an earlier month than every eval row,
    no row is in both, and every month of MONTHS has rows."""
    if len(set(train_idx) & set(eval_idx)):
        raise RuntimeError("a row is in both the training and the eval rows")
    if np.max(train_months) >= np.min(eval_months):
        raise RuntimeError("a training month is not earlier than every eval month")
    missing = sorted(set(MONTHS) - set(np.unique(eval_months).tolist()))
    if missing:
        raise RuntimeError(f"no eval rows for month(s) {missing}")


def holds(mean_edge: float, cluster_low: float) -> bool:
    """P2-A18's reading: the edge holds when its mean is at least 0.01 AND
    the lower end of its 99% cluster interval is above 0."""
    return bool(mean_edge >= MIN_EDGE and cluster_low > 0)


# -------------------------------------------------------------- measures
def segment_auprc(y, s, idx) -> float:
    from sklearn.metrics import average_precision_score
    if int(y[idx].sum()) == 0 or int((y[idx] == 0).sum()) == 0:
        return float("nan")
    return float(average_precision_score(y[idx], s[idx]))


def edge(y, s_lane, s_champ, idx) -> float:
    return segment_auprc(y, s_lane, idx) - segment_auprc(y, s_champ, idx)


def t_interval(values, level: float = LEVEL) -> list[float]:
    from scipy import stats
    v = np.asarray(values, dtype=float)
    if len(v) < 2:
        return [float("nan"), float("nan")]
    h = stats.t.ppf(0.5 + level / 2, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v))
    return [float(v.mean() - h), float(v.mean() + h)]


def cluster_interval(y, lanes: list, champs: list, idx, clusters,
                     boot: int = BOOT, seed: int = BOOT_SEED,
                     level: float = LEVEL) -> list[float]:
    """99% percentile interval of the seed-mean edge over bootstrap
    resamples of the segment's clusters (P2-A18). `clusters` holds one
    label per row of `idx`."""
    rng = np.random.default_rng(seed)
    labels = np.asarray(clusters)
    uniq = np.unique(labels)
    rows_of = {u: idx[labels == u] for u in uniq}
    stats_ = []
    for _ in range(boot):
        pick = rng.choice(uniq, size=len(uniq), replace=True)
        rs = np.concatenate([rows_of[u] for u in pick])
        e = [edge(y, a, b, rs) for a, b in zip(lanes, champs)]
        e = [v for v in e if np.isfinite(v)]
        if e:
            stats_.append(float(np.mean(e)))
    a = (1 - level) / 2
    return [float(np.quantile(stats_, a)), float(np.quantile(stats_, 1 - a))]


def control_edge(y, s_lane, s_champ, seg_idx, pool_idx, rng,
                 draws: int = DRAWS) -> float | None:
    """Mean edge on `draws` random sets drawn from the control pool, each of
    the segment's size and fraud count (P2-A3's matched control, its pool
    C, R and H under P2-A18). None when the pool cannot supply them."""
    p = int(y[seg_idx].sum())
    n = int(len(seg_idx) - p)
    pos, neg = pool_idx[y[pool_idx] == 1], pool_idx[y[pool_idx] == 0]
    if p == 0 or len(pos) < p or len(neg) < n:
        return None
    vals = []
    for _ in range(draws):
        d = np.concatenate([rng.choice(pos, p, replace=False),
                            rng.choice(neg, n, replace=False)])
        vals.append(edge(y, s_lane, s_champ, d))
    return float(np.mean(vals))


def caught_in_budget(y, s, seg_idx, budget: float = BUDGET) -> int:
    """Segment frauds inside the global top `budget` of the month."""
    k = math.ceil(budget * len(y))
    top = np.argsort(-s, kind="stable")[:k]
    in_seg = np.zeros(len(y), bool)
    in_seg[seg_idx] = True
    return int((y[top] == 1)[in_seg[top]].sum())


def above_every_negative(y, s, idx) -> np.ndarray:
    """The segment's frauds scored above every negative of the segment."""
    neg_max = s[idx][y[idx] == 0].max()
    pos = idx[y[idx] == 1]
    return pos[s[pos] > neg_max]


def month_summary(y, seg_col, lanes: dict, champs: dict, clusters) -> dict:
    """Edges per seed, intervals, control and budget for one month."""
    seg_idx = np.flatnonzero(seg_col == SEGMENT)
    pool_idx = np.flatnonzero(np.isin(seg_col, CONTROL_SEGMENTS))
    per_seed = []
    for seed in SEEDS:
        rng = np.random.default_rng([seed, 238])
        e = edge(y, lanes[seed], champs[seed], seg_idx)
        c = control_edge(y, lanes[seed], champs[seed], seg_idx, pool_idx, rng)
        per_seed.append({
            "seed": seed, "edge": e, "control_edge": c,
            "edge_minus_control": None if c is None else e - c,
            "proxy_auprc": segment_auprc(y, lanes[seed], seg_idx),
            "champion_auprc": segment_auprc(y, champs[seed], seg_idx),
            "s_frauds_in_budget": {
                "proxy": caught_in_budget(y, lanes[seed], seg_idx),
                "champion": caught_in_budget(y, champs[seed], seg_idx)}})
    edges = [r["edge"] for r in per_seed]
    emc = [r["edge_minus_control"] for r in per_seed
           if r["edge_minus_control"] is not None]
    clus = cluster_interval(y, [lanes[s] for s in SEEDS],
                            [champs[s] for s in SEEDS], seg_idx, clusters)
    mean_edge = float(np.mean(edges))
    return {"rows": int(len(seg_idx)), "frauds": int(y[seg_idx].sum()),
            "clusters": int(len(np.unique(clusters))),
            "per_seed": per_seed, "mean_edge": mean_edge,
            "seeds_positive": int(sum(e > 0 for e in edges)),
            "seed_interval_99": t_interval(edges),
            "cluster_interval_99": clus,
            "edge_minus_control_mean": float(np.mean(emc)) if emc else None,
            "edge_minus_control_interval_99": t_interval(emc) if emc else None,
            "holds": holds(mean_edge, clus[0])}


# ------------------------------------------------------------------ data
SCORED = frozenset({f"month_{m}" for m in HELD_OUT} | {"pooled_5_6"})


def all_scored(months: dict) -> bool:
    """Every held-out month and the pooled pair were scored (the
    completeness check before `complete`; Sprint 37 review: the first
    version compared against months 4-6 and refused every rerun)."""
    return set(months) == SCORED


def build(tmp: Path) -> dict:
    """One fold: train months 0-3, eval months 4-6, through F174's
    `fold_data` (features and item-4 controls fitted on training rows)."""
    import pandas as pd
    import data as dmod
    import f174_ieee_algorithms as f174
    import ieee_features
    import ieee_loader
    import ieee_splits
    df, _ = ieee_loader.dedupe_ieee(dmod.load_ieee_cis_train())
    month = ieee_splits.month_of(df)
    train_idx = df.index[month.isin([0, 1, 2, 3])]
    eval_idx = df.index[month.isin(list(MONTHS))]
    fold = ieee_splits.TemporalFold(train_idx, eval_idx, (0, 1, 2, 3), 4)
    # `assert_no_temporal_leakage` takes one eval month; this fold has
    # three, so the same invariant is checked across all of them.
    require_no_leakage(month.loc[train_idx].to_numpy(),
                       month.loc[eval_idx].to_numpy(), train_idx, eval_idx)
    d = f174.fold_data(df, fold)
    rows = df.loc[eval_idx]
    if not np.array_equal(rows["isFraud"].to_numpy().astype(int), d["yev"]):
        raise RuntimeError("the eval rows are not in fold order")
    tr_rows = df.loc[train_idx]
    uid_tr = ieee_features.compute_uid(tr_rows, ieee_features.add_day(tr_rows))
    uid_ev = ieee_features.compute_uid(rows, ieee_features.add_day(rows))
    np.save(tmp / "Xtr.npy", d["Xtr"].to_numpy(np.float64))
    np.save(tmp / "Xev.npy", d["Xev"].to_numpy(np.float64))
    np.save(tmp / "ytr.npy", d["ytr"])
    np.save(tmp / "cols.npy", np.array(list(d["Xtr"].columns), dtype=str))
    return {"y": d["yev"], "month": month.loc[eval_idx].to_numpy(),
            "segment": rows["ProductCD"].astype(str).to_numpy(),
            "cluster": (rows["card1"].astype(str) + "|"
                        + rows["addr1"].astype(str)).to_numpy(),
            "uid_unseen": ~uid_ev.isin(set(uid_tr)).to_numpy(),
            "meta": d["meta"], "n_features": int(d["Xtr"].shape[1])}


def _frames(tmp: Path):
    import pandas as pd
    cols = [str(c) for c in np.load(tmp / "cols.npy", allow_pickle=False)]
    Xtr = pd.DataFrame(np.load(tmp / "Xtr.npy", mmap_mode="r"), columns=cols)
    Xev = pd.DataFrame(np.load(tmp / "Xev.npy", mmap_mode="r"), columns=cols)
    return Xtr, Xev, np.load(tmp / "ytr.npy")


def fit_seed(args) -> dict:
    """One seed: F174's chosen champion and the proxy, fitted on months
    0-3, scoring every eval row. Seed 42 also returns the drivers."""
    tmp, seed, params, driver = args
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(ROOT / "experiments" / "src"))
    import f166_ulb_algorithms as f166
    import f174_ieee_algorithms as f174
    tmp = Path(tmp)
    Xtr, Xev, ytr = _frames(tmp)
    t0 = time.perf_counter()
    m = f174.make("lightgbm", params, seed).fit(Xtr.to_numpy(np.float64), ytr)
    p_champ = f166.scores(m, Xev.to_numpy(np.float64))
    t1 = time.perf_counter()
    f = f174.proxy_fit("full", seed, Xtr, ytr)
    p_proxy = f["score"](Xev)
    out = {"seed": seed, "champion": p_champ, "proxy": p_proxy,
           "features": f["features"], "champion_s": round(t1 - t0, 1),
           "proxy_s": round(time.perf_counter() - t1, 1)}
    if driver is not None:
        out["drivers"] = drivers(driver, Xtr, Xev, m, f)
    return out


def drivers(spec: dict, Xtr, Xev, model, proxy) -> dict:
    """Seed 42, month 5, S: each proxy feature set to its training median,
    the drop in S's AUPRC per lane; the champion's largest contributions
    on S's frauds."""
    import f166_ulb_algorithms as f166
    y, idx = np.asarray(spec["y"]), np.asarray(spec["idx"])
    sub = Xev.iloc[idx].copy()
    yi = y[idx]
    local = np.arange(len(idx))
    base_p = segment_auprc(yi, proxy["score"](sub), local)
    base_c = segment_auprc(yi, f166.scores(model, sub.to_numpy(np.float64)), local)
    rows = []
    for col in proxy["features"]:
        x = sub.copy()
        x[col] = float(Xtr[col].median())
        rows.append({"feature": col,
                     "proxy_drop": base_p - segment_auprc(yi, proxy["score"](x), local),
                     "champion_drop": base_c - segment_auprc(
                         yi, f166.scores(model, x.to_numpy(np.float64)), local)})
    contrib = model.predict(sub.to_numpy(np.float64)[yi == 1], pred_contrib=True)
    mean_c = np.asarray(contrib)[:, :-1].mean(axis=0)
    top = np.argsort(-np.abs(mean_c))[:10]
    return {"proxy_auprc": base_p, "champion_auprc": base_c,
            "ablation": sorted(rows, key=lambda r: -r["proxy_drop"]),
            "champion_top_contributions": [
                {"feature": Xev.columns[i], "mean_contribution": float(mean_c[i])}
                for i in top]}


# ------------------------------------------------------------------- run
def stored_month4(lane: str, seed: int):
    z = np.load(PRED / f"f174_{lane}_{seed}.npz", allow_pickle=False)
    return z["y_test"].astype(int), z["p_test"].astype(float)


def run(replace: str | None = None) -> dict:
    import outcome_record as orec
    import provenance
    run_id, _ = provenance.start(OUT, resumable=False, replace=replace)
    f174_doc = json.loads((ROOT / "experiments" / "phase2" / "results"
                           / "f174_ieee_algorithms.json").read_text(encoding="utf-8"))
    params = {r["seed"]: r["lanes"]["lightgbm"]["chosen_params"]
              for r in f174_doc["rows"]}
    t_start = time.perf_counter()
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        d = build(tmp)
        y, month, seg = d["y"], d["month"], d["segment"]
        m5 = np.flatnonzero(month == PRIMARY)
        s5 = m5[seg[m5] == SEGMENT]
        spec = {"y": y.tolist(), "idx": s5.tolist()}
        jobs = [(str(tmp), s, params[s], spec if s == DRIVER_SEED else None)
                for s in SEEDS]
        print(f"data built in {time.perf_counter() - t_start:.0f} s", flush=True)
        with ProcessPoolExecutor(max_workers=WORKERS) as ex:
            fits = {r["seed"]: r for r in ex.map(fit_seed, jobs)}
    m4 = month == 4
    diffs = {}
    for seed in SEEDS:
        for lane, key in (("lightgbm", "champion"), ("proxy", "proxy")):
            ys, ps = stored_month4(lane, seed)
            mine = fits[seed][key][m4]
            ok = len(ps) == len(mine) and np.array_equal(ys, y[m4])
            diffs[f"{lane}/{seed}"] = (float(np.max(np.abs(ps - mine)))
                                       if ok else None)
    require_reproduced(diffs)
    months = {}
    for mo in HELD_OUT + (HELD_OUT,):
        sel = np.isin(month, mo if isinstance(mo, tuple) else [mo])
        yi = y[sel]
        lanes = {s: fits[s]["proxy"][sel] for s in SEEDS}
        champs = {s: fits[s]["champion"][sel] for s in SEEDS}
        seg_m = seg[sel]
        clusters = d["cluster"][sel][seg_m == SEGMENT]
        name = "pooled_5_6" if isinstance(mo, tuple) else f"month_{mo}"
        months[name] = month_summary(yi, seg_m, lanes, champs, clusters)
        if not isinstance(mo, tuple):
            months[name]["outcome"] = {
                lane: [orec.record(f"f238_{lane}_m{mo}", s, yi,
                                   (lanes if lane == "proxy" else champs)[s])
                       for s in SEEDS] for lane in ("proxy", "champion")}
    fr = fits[DRIVER_SEED]
    entity = {}
    for lane in ("proxy", "champion"):
        top = above_every_negative(y, fr[lane], s5)
        entity[lane] = {"frauds_above_every_negative": int(len(top)),
                        "share_unseen_uid": (float(d["uid_unseen"][top].mean())
                                             if len(top) else None)}
    s5_frauds = s5[y[s5] == 1]
    entity["all_s_frauds_share_unseen_uid"] = float(d["uid_unseen"][s5_frauds].mean())
    if not all_scored(months):
        raise RuntimeError(f"scored {sorted(months)}, expected {sorted(SCORED)}")
    primary = months[f"month_{PRIMARY}"]
    doc = {"card": "F238", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ieee_cis",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A18",
           "label": "exploratory",
           "label_reason": "P2-A16: Experiment 5b's falsifier fired (P2-A10)",
           "protocol": {"fit": "months 0-3, F174's chosen champion and the proxy (full)",
                        "score": "months 4 (reproduction), 5, 6",
                        "rule": "holds: mean edge >= 0.01 and the 99% cluster "
                                "interval's lower end > 0"},
           "fold": d["meta"], "seeds": list(SEEDS),
           "reproduction_month_4": {"tolerance": TOLERANCE, "max_abs_diff": diffs},
           "months": months, "drivers_seed_42_month_5": fr["drivers"],
           "entity_check_seed_42_month_5": entity,
           "proxy_features": {str(s): fits[s]["features"] for s in SEEDS},
           "fit_seconds": {str(s): {"champion": fits[s]["champion_s"],
                               "proxy": fits[s]["proxy_s"]} for s in SEEDS},
           "run_minutes": round((time.perf_counter() - t_start) / 60, 1),
           "reading": {"primary_month": PRIMARY, "holds": primary["holds"]},
           "complete": True}
    return provenance.write_result(OUT, doc, __file__, list(SEEDS), run_id,
                                   replace=replace)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None,
                    help="why a recorded result is replaced")
    args = ap.parse_args(argv)
    doc = run(args.replace)
    r = doc["months"]
    for k, v in r.items():
        print(f"{k}: mean edge {v['mean_edge']:+.4f}, cluster 99% "
              f"{v['cluster_interval_99']}, holds {v['holds']}")
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
