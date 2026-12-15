"""F231 (Sprint 37 Task I, #182): learner selection over overlapping time
windows, against the latest window alone.

The entry is P2-A21 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed (2cf3083) before this module and before any run.

Learning question (P2-A10): does a selection whose J and C are averaged
over overlapping windows of past months hold up better on the next month
than one built from the latest window alone? Yes: the device formulation
builds its instance from averaged windows. No: single-window selection
stays.

One pool per seed and size, F176's recipe fitted on months 0-2. Control:
J, C on month 4 (days 120-149). Averaged: days 90-119, 105-134 and
120-149. Methods: greedy, swap search from greedy (`f176_below_greedy.
swap_search`; P2-A21 named `exp3_controls`, which has none), and the
emulator's best-of-8 reading (`f223_forms.continuous_arm`). Every
selection is scored on month 5 (days 150-179).

    <venv python> experiments/phase2/src/f231_windows.py

Zero metered seconds. Writes `experiments/phase2/results/f231_windows.json`.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = False                  # about 30 minutes
OUT = ROOT / "experiments" / "phase2" / "results" / "f231_windows.json"
POOL_MONTHS = (0, 1, 2)
WINDOWS = ((90, 120), (105, 135), (120, 150))     # days, end exclusive
CONTROL = (120, 150)
SCORED = (150, 180)
LAM = 2.0
CAP_S = 45 * 60


def require_windows_before(windows, scored_start: int) -> None:
    """Every window ends before the scored month starts (P2-A21)."""
    late = [w for w in windows if w[1] > scored_start]
    if late:
        raise RuntimeError(f"windows {late} reach into the scored days "
                           f"from {scored_start}")


def require_within_cap(elapsed_s: float, cap_s: float = CAP_S) -> None:
    if elapsed_s > cap_s:
        raise RuntimeError(f"run time {elapsed_s:.0f} s is over the {cap_s} s cap")


def averaged_problem(H, y_pm1, day, windows, lam: float = LAM):
    """J and C on each window's rows, averaged with equal weight."""
    import exp3_controls as ec
    Js, Cs = [], []
    for a, b in windows:
        sel = (day >= a) & (day < b)
        if not sel.any():
            raise RuntimeError(f"window {a}-{b} holds no rows")
        J, C = ec.problem(H[:, sel], y_pm1[sel], lam)
        Js.append(J)
        Cs.append(C)
    return np.mean(Js, axis=0), np.mean(Cs, axis=0)


def build():
    """Features fitted on months 0-2; days 90-179 transformed by them."""
    import data
    import ieee_features
    import ieee_harness as ih
    import ieee_loader
    import ieee_splits
    df, _ = ieee_loader.dedupe_ieee(data.load_ieee_cis_train())
    month = ieee_splits.month_of(df)
    day = ieee_features.add_day(df)
    tr = df.index[month.isin(POOL_MONTHS)]
    ev = df.index[(day >= WINDOWS[0][0]) & (day < SCORED[1])]
    if set(tr) & set(ev) or month.loc[tr].max() >= 3:
        raise RuntimeError("the pool's months overlap the windows")
    b = ih.build_fold(df, ieee_splits.TemporalFold(tr, ev, POOL_MONTHS, 3))
    med = b["X_train"].median()
    return {"Xtr": b["X_train"].fillna(med).fillna(0.0),
            "Xev": b["X_eval"].fillna(med).fillna(0.0),
            "ytr": b["parts"]["y_train"].to_numpy().astype(int),
            "yev": b["parts"]["y_eval"].to_numpy().astype(int),
            "day": day.loc[ev].to_numpy()}


def pools(f):
    """F176's recipe (`f25_emulator.build_instances`) on months 0-2:
    (seed, size) -> (H on days 90-179, m)."""
    import data
    import exp3_controls as ec
    import f25_emulator as fe
    import pandas as pd
    import qubo_proxy as qp
    y_tr = np.where(f["ytr"] == 1, 1, -1)
    out = {}
    for seed in fe.SEEDS:
        rng = np.random.default_rng(seed)
        keep = []
        for c in (0, 1):
            idx = np.nonzero(f["ytr"] == c)[0]
            k = max(1, int(round(fe.MI_ROWS * len(idx) / len(f["ytr"]))))
            keep.append(rng.choice(idx, k, replace=False))
        sub = np.sort(np.concatenate(keep))
        for cfg, (n, m) in fe.INSTANCES.items():
            cols = data.top_k_features(f["Xtr"].iloc[sub], pd.Series(f["ytr"][sub]),
                                       fe.CONFIG_K[cfg], seed=seed)
            clf = qp.build_pool(f["Xtr"][cols].to_numpy(np.float32), y_tr, 2,
                                "dct", "sequential",
                                weak_params=qp.seeded_weak_params(seed))
            H = ec._first(qp.h_matrix(clf, f["Xev"][cols].to_numpy(np.float32)), n)
            out[(seed, cfg)] = (H, m)
    return out


def select(J, C, m: int, seed: int) -> dict:
    import exp3_controls as ec
    import f176_below_greedy as f176
    import f223_forms as f223
    g = ec.greedy(J, C, m)["support"]
    s = f176.swap_search(J, C, m, g)["support"]
    arm = f223.continuous_arm(J, C, m, seed)
    reads = [f223.reading(J, C, m, x["w"]) for x in arm["samples"]]
    e = min(reads, key=lambda r: r["objective"])["support"]
    return {"greedy": list(g), "swap_search": list(s), "emulator_best_of_8": list(e)}


def run(replace: str | None = None) -> dict:
    import exp3_controls as ec
    import f25_emulator as fe
    import outcome_record as orec
    import provenance
    from sklearn.metrics import average_precision_score
    require_windows_before(WINDOWS, SCORED[0])
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    f = build()
    y_pm1 = np.where(f["yev"] == 1, 1, -1)
    day = f["day"]
    test = (day >= SCORED[0]) & (day < SCORED[1])
    rows = []
    for (seed, cfg), (H, m) in sorted(pools(f).items()):
        arms = {"single": averaged_problem(H, y_pm1, day, [CONTROL]),
                "averaged": averaged_problem(H, y_pm1, day, WINDOWS)}
        row = {"seed": seed, "instance": cfg, "n": int(H.shape[0]), "m": m, "arms": {}}
        for arm, (J, C) in arms.items():
            out = {}
            for meth, sup in select(J, C, m, seed).items():
                w = ec.solve_on_support(J, C, sup)
                p = fe.score(w, H[:, test])
                out[meth] = {"support": sorted(int(i) for i in sup),
                             "test_auprc": float(average_precision_score(f["yev"][test], p)),
                             "outcome": orec.record(f"f231_{arm}_{meth}_{seed}_{cfg}",
                                                    seed, f["yev"][test], p)}
            row["arms"][arm] = out
        rows.append(row)
        print(seed, cfg, {a: {k: round(v["test_auprc"], 4) for k, v in o.items()}
                          for a, o in row["arms"].items()}, flush=True)
        require_within_cap(time.perf_counter() - t0)
    if len(rows) != len(fe.SEEDS) * len(fe.INSTANCES):
        raise RuntimeError(f"{len(rows)} instances, expected "
                           f"{len(fe.SEEDS) * len(fe.INSTANCES)}")
    methods = list(rows[0]["arms"]["single"])
    summary = {}
    for meth in methods:
        d_ap = [r["arms"]["averaged"][meth]["test_auprc"] - r["arms"]["single"][meth]["test_auprc"]
                for r in rows]
        d_rc = [r["arms"]["averaged"][meth]["outcome"]["at_budget_on_test"]["recall"]
                - r["arms"]["single"][meth]["outcome"]["at_budget_on_test"]["recall"]
                for r in rows]
        summary[meth] = {"mean_auprc_averaged_minus_single": float(np.mean(d_ap)),
                         "mean_recall_0_5_averaged_minus_single": float(np.mean(d_rc)),
                         "instances_averaged_higher_auprc": int(sum(x > 0 for x in d_ap)),
                         "lead": bool(sum(x > 0 for x in d_ap) >= 5 or sum(x < 0 for x in d_ap) >= 5)}
    doc = {"card": "F231", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A21",
           "pool_months": list(POOL_MONTHS), "windows_days": [list(w) for w in WINDOWS],
           "control_days": list(CONTROL), "scored_days": list(SCORED),
           "rows": rows, "summary": summary,
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__, list(fe.SEEDS), rid, replace=replace)


def main(argv=None) -> int:
    import argparse
    import json
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    doc = run(ap.parse_args(argv).replace)
    print(json.dumps(doc["summary"]))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
