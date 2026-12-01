"""F25 part 1 (Sprint 35 Task C, #149): Experiment 3's emulator arm.

The entry is amendment P2-A11 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed before this
module existed (d034d39). The run is **exploratory** (P2-A10): it makes no
claim of benefit. Its learning questions, in P2-A11's order:

1. Is the emulator's search a fair stand-in? First, on small random
   problems, the best of 8 samples is compared with exact enumeration of
   the grid. Any miss stops the run before an instance is built
   (`require_search_check`).
2. What does the integer formulation find on F176's six IEEE-CIS
   instances, against greedy and F176's best classical answer?
3. (F218, later: the same measures for Dirac-3S.)
4. Does a better objective flag more fraud? Each selection, with its
   weights, scores the next IEEE-CIS fold's evaluation month (rows that
   built and chose nothing), with the outcome block at 0.5%, 0.1% and 5%.

The integer problem (P2-A11): `x_i` in {0..U}, `w = x / T`, `T = 8m`,
energy `x'Jx/T^2 + C'x/T + P (1'x/T - 1)^2` with `P = 10`, rounded at
200:1 by the emulator. The reading is the support (the m largest `x_i`
when more are nonzero), with weights solved again on the real problem.
Run at U = 15 (16 levels, D10) and at the largest U whose level budget
`n (U + 1)` fits Dirac-3's documented 949.

    <venv python> experiments/phase2/src/f25_emulator.py

Zero metered seconds. Writes `experiments/phase2/results/f25_emulator.json`
through `provenance.write_result`, once, at the end (`resumable=False`).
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
import dirac3_emulator as em  # noqa: E402
import exp3_controls as ec  # noqa: E402  (F94; not edited)

OUT = ROOT / "experiments" / "phase2" / "results" / "f25_emulator.json"
F176_OUT = ROOT / "experiments" / "phase2" / "results" / "f176_below_greedy.json"
LONG_RUN = False                 # about 10 minutes, one straight run
TOL = 1e-6                       # F176's "below"
GREEDY_MATCH = 1e-9
T_PER_LEARNER = 8                # T = 8m
PENALTY = 10.0                   # P
U_D10 = 15                       # 16 levels per variable (D10, A4)
LEVEL_CEILING = 949              # integer_path.DEVICE_LEVEL_CEILING
NUM_SAMPLES = 8
CHECK_CASES = [(n, u, s) for n, u in ((5, 3), (4, 15)) for s in range(10)]
CAP_S = 15 * 60                  # the plan's cap for all six instances
SEEDS = (42, 43, 44)
CONFIG_K = {"free": 13, "mid": 17}   # F160's
MI_ROWS = 50_000                     # F160's
INSTANCES = {"free": (60, 10), "mid": (136, 25)}


# ------------------------------------------------------------ pure pieces

def integer_problem(J, C, m: int, T: float | None = None,
                    P: float = PENALTY):
    """(Ji, Ci, const) with x'Ji x + Ci'x + const equal to P2-A11's energy."""
    T = float(T_PER_LEARNER * m if T is None else T)
    n = len(C)
    ones = np.ones((n, n))
    Ji = J / T ** 2 + P * ones / T ** 2
    Ci = C / T - 2.0 * P * np.ones(n) / T
    return Ji, Ci, P


def rounding_kept(J, C, m: int) -> dict:
    """How much of the data part of the integer problem survives the
    emulator's 200:1 rounding (PR #145 review). The penalty adds the same
    amount to every off-diagonal J and every C, so what tells learners
    apart is each coefficient's spread; this reports that spread in
    rounding steps, the distinct values left, and the correlation between
    the rounded and the unrounded coefficients (0 when one value is left)."""
    Ji, Ci, _ = integer_problem(J, C, m)
    Jq, Cq, step = em.round_shared(Ji, Ci)
    off = ~np.eye(len(Ci), dtype=bool)

    def kept(a, q):
        return float(np.corrcoef(a, q)[0, 1]) if len(np.unique(q)) > 1 else 0.0
    return {"step": float(step),
            "J_off_spread_in_steps": float(np.ptp(Ji[off]) / step),
            "C_spread_in_steps": float(np.ptp(Ci) / step),
            "J_off_distinct": int(len(np.unique(Jq[off]))),
            "C_distinct": int(len(np.unique(Cq))),
            "J_off_corr_kept": kept(Ji[off], Jq[off]),
            "C_corr_kept": kept(Ci, Cq)}


def fitting_upper(n: int, ceiling: int = LEVEL_CEILING,
                  cap: int = U_D10) -> int:
    """The largest U at most `cap` with n (U + 1) <= ceiling."""
    U = min(cap, ceiling // n - 1)
    if U < 1:
        raise ValueError(f"{n} variables cannot fit {ceiling} levels at "
                         "two levels each")
    return U


def support_from(x, m: int) -> dict:
    """The reading: learners with x > 0; if more than m, the m largest x
    (ties by lower index)."""
    x = np.asarray(x)
    nz = [int(i) for i in np.flatnonzero(x > 0)]
    keep = sorted(nz, key=lambda i: (-x[i], i))[:m]
    return {"support": sorted(keep), "nonzero_before_cut": len(nz)}


def shared(a, b) -> int:
    return len(set(a) & set(b))


def score(w, H_next) -> np.ndarray:
    """F94's test score for a weighted selection."""
    return np.clip((w @ H_next + 1.0) / 2.0, 0.0, 1.0)


# ------------------------------------------------------------ refusals

def require_complete(f176_doc: dict) -> None:
    if f176_doc.get("complete") is not True:
        raise RuntimeError("f176_below_greedy.json is not complete")


def require_same_greedy(rec: dict, rebuilt: float) -> None:
    recorded = rec["methods"]["greedy"]["objective"]
    if not abs(rebuilt - recorded) <= GREEDY_MATCH:
        raise RuntimeError(
            f"{rec['seed']}/{rec['instance']}: rebuilt greedy {rebuilt} "
            f"differs from F176's {recorded}; not F176's instance")


def require_unseen_rows(next_idx, used_idx) -> None:
    """The test rows built and chose nothing."""
    overlap = set(next_idx) & set(used_idx)
    if overlap:
        raise RuntimeError(f"{len(overlap)} test rows were used to build or "
                           "choose the selection")


def require_search_check(check: dict) -> None:
    """P2-A11: a miss on the small cases stops the run before any instance."""
    missed = [k for k, v in check["cases"].items() if not v["reaches_exact"]]
    if missed:
        raise RuntimeError(f"the emulator's best of {NUM_SAMPLES} missed the "
                           f"exact integer optimum on {missed}; change the "
                           "search and rerun the check first (P2-A11)")


def missing_rows(rows) -> list[str]:
    """Each seed and instance P2-A11 names that has no row, and each
    emulator arm of a row with no scored selection (every sample empty),
    which would otherwise drop out of the summary (PR #145 review)."""
    have = {(r["seed"], r["instance"]) for r in rows}
    out = [f"{s}/{c}" for s in SEEDS for c in INSTANCES
            if (s, c) not in have]
    for r in rows:
        out += [f"{r['seed']}/{r['instance']}/{k}" for k in r.get("emulator", {})
                if k not in r.get("methods", {})]
    return out


def require_same_columns(got, want) -> None:
    """The next fold's numeric columns are the training fold's; a column
    lost to a dtype change would otherwise be filled with a median."""
    lost, extra = set(want) - set(got), set(got) - set(want)
    if lost or extra:
        raise RuntimeError(f"the next fold's columns differ: missing "
                           f"{sorted(lost)}, extra {sorted(extra)}")


def require_within_cap(elapsed_s: float, cap_s: float = CAP_S) -> None:
    if elapsed_s > cap_s:
        raise RuntimeError(f"{round(elapsed_s)} s, over the {cap_s} s cap; "
                           "stop and report (plan, Task C)")


# ------------------------------------------------------------ the check

def search_check(cases=CHECK_CASES) -> dict:
    out = {}
    for n, u, s in cases:
        rng = np.random.default_rng(s)
        A = rng.normal(size=(n, n))
        J, C = (A + A.T) / 2.0, rng.normal(size=n) * 2.0
        upper = np.full(n, u)
        Jq, Cq, _ = em.round_shared(J, C)
        ex = em.exact_integer(Jq, Cq, upper)
        got = em.solve_integer(J, C, upper, NUM_SAMPLES, seed=s)
        best = min(got["energies_rounded"])
        out[f"n{n}_u{u}_s{s}"] = {"exact": ex["energy"], "best_of_8": best,
                                  "reaches_exact": bool(abs(best - ex["energy"])
                                                        <= 1e-9)}
    return {"cases": out, "n_cases": len(out),
            "n_reach": sum(v["reaches_exact"] for v in out.values())}


# ------------------------------------------------------------ the instances

def load_folds():
    """Fold 0 as F160 builds it, and the next fold's evaluation month
    transformed by fold 0's fitted pipeline and medians."""
    import data
    import ieee_harness as ih
    import ieee_loader
    import ieee_splits
    df, _ = ieee_loader.dedupe_ieee(data.load_ieee_cis_train())
    folds = ih.folds_for(df)
    b = ih.build_fold(df, folds[0])
    Xtr, Xev = b["X_train"], b["X_eval"]
    med = Xtr.median()
    Xtr, Xev = Xtr.fillna(med).fillna(0.0), Xev.fillna(med).fillna(0.0)
    ytr = b["parts"]["y_train"].to_numpy().astype(int)
    yev = b["parts"]["y_eval"].to_numpy().astype(int)
    p1 = ieee_splits.split_xy(df, folds[1])
    require_unseen_rows(folds[1].eval_idx,
                        list(folds[0].train_idx) + list(folds[0].eval_idx))
    nx = ih.numeric(b["pipe"].transform(p1["X_eval"]))
    require_same_columns(nx.columns, b["X_train"].columns)
    Xnx = nx.reindex(columns=b["X_train"].columns).fillna(med).fillna(0.0)
    ynx = p1["y_eval"].to_numpy().astype(int)
    return {"Xtr": Xtr, "ytr": ytr, "Xev": Xev, "yev": yev,
            "Xnx": Xnx, "ynx": ynx, "eval_month": int(folds[0].eval_month),
            "next_month": int(folds[1].eval_month)}


def build_instances(f):
    """F160's `ieee_instances`, keeping each pool's H on the next fold."""
    import data
    import pandas as pd
    import qubo_proxy as qp
    y_ev = np.where(f["yev"] == 1, 1, -1)
    y_tr = np.where(f["ytr"] == 1, 1, -1)
    out = {}
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        keep = []
        for c in (0, 1):
            idx = np.nonzero(f["ytr"] == c)[0]
            k = max(1, int(round(MI_ROWS * len(idx) / len(f["ytr"]))))
            keep.append(rng.choice(idx, k, replace=False))
        sub = np.sort(np.concatenate(keep))
        for cfg, (n, m) in INSTANCES.items():
            cols = data.top_k_features(f["Xtr"].iloc[sub],
                                       pd.Series(f["ytr"][sub]),
                                       CONFIG_K[cfg], seed=seed)
            clf = qp.build_pool(f["Xtr"][cols].to_numpy(np.float32), y_tr, 2,
                                "dct", "sequential",
                                weak_params=qp.seeded_weak_params(seed))
            H = ec._first(qp.h_matrix(clf, f["Xev"][cols].to_numpy(np.float32)), n)
            Hn = qp.h_matrix(clf, f["Xnx"][cols].to_numpy(np.float32))[:n]
            out[(seed, cfg)] = (H, y_ev, m, Hn)
    return out


def emulator_arm(J, C, m: int, U: int, seed: int) -> dict:
    Ji, Ci, _ = integer_problem(J, C, m)
    n = len(C)
    got = em.solve_integer(Ji, Ci, np.full(n, U), NUM_SAMPLES, seed=seed)
    samples = []
    for x in got["solutions"]:
        r = support_from(x, m)
        if r["support"]:
            w = ec.solve_on_support(J, C, r["support"])
            r["objective"] = ec.objective(J, C, w)
        else:
            r["objective"] = None
        samples.append(r)
    scored = [s for s in samples if s["objective"] is not None]
    best = min(scored, key=lambda s: s["objective"]) if scored else None
    objs = sorted(s["objective"] for s in scored)
    return {"U": U, "level_budget": got["emulated"]["level_budget"],
            "step": got["emulated"]["step"], "samples": samples,
            "best": best,
            "spread": {"min": objs[0], "median": float(np.median(objs)),
                       "max": objs[-1]} if objs else None,
            "n_reach_best": sum(abs(o - objs[0]) <= TOL for o in objs)
            if objs else 0,
            "n_empty": len(samples) - len(scored)}


def instance_row(rec, H, y, m, Hn, ynx, lam) -> dict:
    import outcome_record as orec
    s, c = rec["seed"], rec["instance"]
    J, C = ec.problem(H, y, lam)
    g = ec.greedy(J, C, m)
    require_same_greedy(rec, g["objective"])
    meth = rec["methods"]
    best_name = min(meth, key=lambda k: meth[k]["objective"])
    best_cl = meth[best_name]
    sel = {"greedy": g["support"], "best_classical": best_cl["support"]}
    arms = {}
    for U in sorted({U_D10, fitting_upper(H.shape[0])}, reverse=True):
        a = emulator_arm(J, C, m, U, s)
        arms[f"emulator_U{U}"] = a
        if a["best"]:
            sel[f"emulator_U{U}"] = a["best"]["support"]
    methods = {}
    for k, sup in sel.items():
        w = ec.solve_on_support(J, C, sup)
        obj = ec.objective(J, C, w)
        methods[k] = {
            "support": sorted(int(i) for i in sup), "objective": obj,
            "gap_to_best_classical": obj - best_cl["objective"],
            "gap_to_greedy": obj - g["objective"],
            "shared_with_greedy": shared(sup, g["support"]),
            "shared_with_best_classical": shared(sup, best_cl["support"]),
            "outcome": orec.record(f"f25_{k}_{s}_{c}", s, ynx, score(w, Hn))}
    return {"seed": s, "instance": c, "m": m, "n_learners": int(H.shape[0]),
            "lam_mult": lam, "best_classical_method": best_name,
            "best_classical_is_a_bound": True,
            "label": "exploratory", "methods": methods, "emulator": arms}


def summary(rows) -> dict:
    out = {}
    for r in rows:
        for k, v in r["methods"].items():
            d = out.setdefault(k, {"below_greedy": [], "above_greedy": [],
                                   "equal_greedy": []})
            key = ("below_greedy" if v["gap_to_greedy"] < -TOL else
                   "above_greedy" if v["gap_to_greedy"] > TOL else
                   "equal_greedy")
            d[key].append(f"{r['seed']}/{r['instance']}")
    return out


def result_doc(check, rows, eval_month, test_month, seconds) -> dict:
    """The result, marked complete only when every instance has a row."""
    missing = missing_rows(rows)
    if missing:
        raise RuntimeError(f"no row for {missing}; the result is not complete")
    return {"card": "F25", "sprint": 35, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A11",
            "instances_from": "experiments/phase2/results/f176_below_greedy.json",
            "eval_month": eval_month, "test_month": test_month,
            "integer_problem": {"T": "8m", "P": PENALTY, "R": em.INTEGER_R,
                                "num_samples": NUM_SAMPLES},
            "tol": TOL, "check": check, "rows": rows,
            "summary": summary(rows), "seconds": seconds, "complete": True}


def result_doc_rounding(rows, seconds) -> dict:
    """`f25_rounding`'s result, complete only when every instance has a
    row."""
    lacking = missing_rows(rows)
    if lacking:
        raise RuntimeError(f"no row for {lacking}; the result is not complete")
    return {"card": "F25", "sprint": 35, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A12",
            "about": "the data part of P2-A11's integer problem after the "
                     "emulator's 200:1 rounding (PR #145 review, #157)",
            "integer_problem": {"T": "8m", "P": PENALTY, "R": em.INTEGER_R},
            "rows": rows, "seconds": seconds, "complete": True}


def run() -> None:
    import provenance
    f176_doc = json.loads(F176_OUT.read_text(encoding="utf-8"))
    require_complete(f176_doc)
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    check = search_check()
    print("check", json.dumps({k: check[k] for k in ("n_cases", "n_reach")}),
          flush=True)
    require_search_check(check)
    lam = f176_doc["rows"][0]["lam_mult"]
    f = load_folds()
    inst = build_instances(f)
    print(f"instances built in {round(time.perf_counter() - t0)} s", flush=True)
    rows = []
    for rec in f176_doc["rows"]:
        H, y, m, Hn = inst[(rec["seed"], rec["instance"])]
        rows.append(instance_row(rec, H, y, m, Hn, f["ynx"], lam))
        print(f"{rec['seed']}/{rec['instance']}: " + json.dumps(
            {k: round(v["gap_to_greedy"], 8) for k, v in rows[-1]["methods"].items()}),
            f"{round(time.perf_counter() - t0)} s", flush=True)
        require_within_cap(time.perf_counter() - t0)
    doc = result_doc(check, rows, f["eval_month"], f["next_month"],
                     round(time.perf_counter() - t0, 1))
    provenance.write_result(OUT, doc, __file__, list(SEEDS), rid)
    print("complete", flush=True)


if __name__ == "__main__":
    run()
