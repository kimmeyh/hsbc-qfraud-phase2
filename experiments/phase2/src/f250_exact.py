"""F250 (Sprint 38 Task E, #199): an exact solve of F240's selection form,
and the 833-learner ULB selection at matched wall time.

The entry is P2-A34 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).

The form is F240's equal-weight cardinality form: binary x with exactly
m ones, E(x) = (x/m)'J(x/m) + C'(x/m).

- Part A: SCIP (`pyscipopt`) solves F240's six instances (Experiment 3's
  IEEE-CIS problems, n 60 and 136) to a certified gap, against F240's best
  energy found.
- Part B: the same form on F204's ten stored ULB problems (833 learners,
  `device_samples/f204_ulb_<seed>_*.npz`), m = 25, solved by four
  solvers at a matched wall time of 60 s each: SCIP (its dual bound gives
  the certified gap), simulated annealing restarts, swap descent from
  random starts, and the emulator's integer mode (`dirac3_emulator.
  solve_integer`, the cardinality as a penalty, then repaired to m).
  Every solver's selection is scored on ULB's held-out test rows with
  the outcome block, as an equal-weight vote of its m learners.

    <venv python> experiments/phase2/src/f250_exact.py part_a
    <venv python> experiments/phase2/src/f250_exact.py part_b

Zero metered seconds. Writes `experiments/phase2/results/f250_exact.json`.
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

LONG_RUN = True
RESULTS = ROOT / "experiments" / "phase2" / "results"
OUT = RESULTS / "f250_exact.json"
SAMPLES = RESULTS / "device_samples"
F240_OUT = RESULTS / "f240_nonconvex.json"
F204_OUT = RESULTS / "f204_device.json"
PART_A_LIMIT_S = 600.0         # per instance
WALL_S = 60.0                  # Part B, per solver per seed
M_ULB = 25                     # Part B cardinality, fixed in the entry
SEEDS = tuple(range(42, 52))
GAP_TOL = 1e-6                 # "closed" when the certified gap is below this


# ------------------------------------------------------------- the form
def energy(J, C, S, m: int) -> float:
    S = np.asarray(sorted(S))
    return float(J[np.ix_(S, S)].sum() / m ** 2 + C[S].sum() / m)


def require_selection(S, n: int, m: int) -> list[int]:
    """A selection is exactly m distinct indices in range; anything else
    is refused, so no solver's energy is read on an infeasible point."""
    S = sorted(int(i) for i in S)
    if len(S) != m or len(set(S)) != m:
        raise ValueError(f"a selection of {len(set(S))} distinct of {len(S)} "
                         f"indices, expected exactly {m}")
    if S and (S[0] < 0 or S[-1] >= n):
        raise ValueError("a selected index is out of range")
    return S


def certified_gap(best_energy: float, dual_bound: float) -> float:
    """How far the best energy found may be above the optimum. A dual
    bound above the best energy means one of them is wrong."""
    gap = best_energy - dual_bound
    if gap < -1e-7:
        raise ValueError(f"the dual bound {dual_bound} is above the best "
                         f"energy {best_energy}; the bound or the energy "
                         "is wrong")
    return max(gap, 0.0)


# ------------------------------------------------------------- solvers
def scip(J, C, m: int, limit_s: float, start=None) -> dict:
    """SCIP on the cardinality form: binary x, sum x = m, the quadratic
    objective as an epigraph variable. Returns the best selection, its
    energy, SCIP's dual bound and status."""
    from pyscipopt import Model, quicksum
    t0 = time.perf_counter()
    n = len(C)
    Jm = (J + J.T) / 2.0 / m ** 2
    # P2-A34 supplement: a convex form. For binaries with sum x = m,
    # x'Jm x = x'(Jm - mu I)x + mu m, mu the smallest eigenvalue of Jm.
    # Jm - mu I is PSD, factored as V V'; z >= |V'x|^2 is a convex
    # quadratic SCIP bounds tightly. (The first form moved the diagonal
    # into the linear term and left an indefinite off-diagonal part,
    # which SCIP relaxed to about 0: the reference fired.)
    w, U = np.linalg.eigh(Jm)
    mu = float(w[0])
    keep = (w - mu) > 1e-12 * max(1.0, float(np.abs(w).max()))
    V = U[:, keep] * np.sqrt(w[keep] - mu)
    lin = C / m
    mod = Model()
    mod.hideOutput()
    x = [mod.addVar(vtype="B", name=f"x{i}") for i in range(n)]
    t = [mod.addVar(lb=None, name=f"t{k}") for k in range(V.shape[1])]
    z = mod.addVar(lb=0.0, name="z")
    mod.addCons(quicksum(x) == m)
    for k in range(V.shape[1]):
        col = V[:, k]
        mod.addCons(t[k] == quicksum(float(col[i]) * x[i]
                                     for i in range(n) if col[i] != 0.0))
    mod.addCons(z >= quicksum(tk * tk for tk in t))
    mod.setObjective(z + mu * m + quicksum(float(lin[i]) * x[i]
                                           for i in range(n)), "minimize")
    if start is not None:
        sol = mod.createSol()
        S = set(int(i) for i in start)
        xs = np.zeros(n)
        xs[list(S)] = 1.0
        tv = V.T @ xs
        for i in range(n):
            mod.setSolVal(sol, x[i], xs[i])
        for k in range(V.shape[1]):
            mod.setSolVal(sol, t[k], float(tv[k]))
        mod.setSolVal(sol, z, float(tv @ tv))
        mod.addSol(sol, free=True)
    build_s = time.perf_counter() - t0
    mod.setParam("limits/time", float(limit_s))
    mod.optimize()
    S = [i for i in range(n) if mod.getVal(x[i]) > 0.5]
    return {"support": S, "energy": energy(J, C, S, m),
            "dual_bound": float(mod.getDualbound()),
            "status": str(mod.getStatus()), "build_s": round(build_s, 1),
            "solve_s": round(float(mod.getSolvingTime()), 1)}


def annealing_until(J, C, m: int, wall_s: float, seed: int) -> dict:
    """F240's annealing, restarted with new seeds until the wall time."""
    import f240_nonconvex as f240
    t0, k, best, best_e = time.perf_counter(), 0, None, np.inf
    steps = max(f240.SA_STEPS, 40 * len(C))
    while time.perf_counter() - t0 < wall_s:
        S = f240.annealing(J, C, m, seed * 1000 + k, steps)
        e = energy(J, C, S, m)
        if e < best_e:
            best, best_e = S, e
        k += 1
    return {"support": best, "energy": best_e, "restarts": k}


def swap_until(J, C, m: int, wall_s: float, seed: int) -> dict:
    """F240's swap descent from random starts until the wall time."""
    import f240_nonconvex as f240
    rng = np.random.default_rng([250, seed])
    t0, k, best, best_e = time.perf_counter(), 0, None, np.inf
    while time.perf_counter() - t0 < wall_s:
        S = f240.swap_descent(J, C, m, list(rng.choice(len(C), m,
                                                        replace=False)))
        e = energy(J, C, S, m)
        if e < best_e:
            best, best_e = S, e
        k += 1
    return {"support": best, "energy": best_e, "starts": k}


def repair(J, C, x, m: int) -> list[int]:
    """Make a 0/1 vector exactly m ones: drop the member whose removal
    lowers E most, or add the outsider that raises it least, one at a
    time."""
    S = set(int(i) for i in np.flatnonzero(np.asarray(x) > 0.5))
    n = len(C)
    while len(S) > m:
        S.remove(min(S, key=lambda i: energy(J, C, S - {i}, m)))
    while len(S) < m:
        S.add(min((i for i in range(n) if i not in S),
                  key=lambda i: energy(J, C, S | {i}, m)))
    return sorted(S)


def penalized(J, C, m: int) -> tuple:
    """The cardinality as a penalty P (sum x - m)^2 with P the largest
    coefficient of the scaled form, for the integer mode (no constraint)."""
    Jm, Cm = J / m ** 2, C / m
    P = float(max(np.abs(Jm).max(), np.abs(Cm).max()))
    n = len(C)
    return Jm + P * np.ones((n, n)), Cm - 2.0 * P * m * np.ones(n), P


def emulator_until(J, C, m: int, wall_s: float, seed: int) -> dict:
    import dirac3_emulator as emu
    Jp, Cp, P = penalized(J, C, m)
    t0, k, best, best_e = time.perf_counter(), 0, None, np.inf
    ones = []
    while time.perf_counter() - t0 < wall_s:
        r = emu.solve_integer(Jp, Cp, np.ones(len(C)), num_samples=1,
                              seed=seed * 1000 + k)
        x = np.asarray(r["solutions"][0])
        ones.append(int(x.sum()))
        S = repair(J, C, x, m)
        e = energy(J, C, S, m)
        if e < best_e:
            best, best_e = S, e
        k += 1
    return {"support": best, "energy": best_e, "samples": k, "penalty": P,
            "ones_before_repair": ones[:20]}


# ------------------------------------------------------------- Part A
def part_a() -> list[dict]:
    import exp3_controls as ec
    import f25_emulator as fe
    f240 = {(r["seed"], r["instance"]): r for r in
            json.loads(F240_OUT.read_text(encoding="utf-8"))["rows"]}
    f176 = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))
    lam = f176["rows"][0]["lam_mult"]
    folds = fe.load_folds()
    rows = []
    for (s, c), (H, y, m, Hn) in sorted(fe.build_instances(folds).items()):
        J, C = ec.problem(H, y, lam)
        p2 = f240[(s, c)]["part2_cardinality_form"]
        best = p2["methods"][p2["best_method"]]
        r = scip(J, C, m, PART_A_LIMIT_S, start=best["support"])
        best_e = min(r["energy"], best["energy"])
        gap = certified_gap(best_e, r["dual_bound"])
        rows.append({"seed": s, "instance": c, "n": int(len(C)), "m": m,
                     "f240_best_energy": best["energy"],
                     "f240_local_minima": p2["convexity"]["local_minima"],
                     "scip": r, "certified_gap": gap,
                     "closed": gap < GAP_TOL,
                     "scip_below_f240_by": best["energy"] - r["energy"]})
        print(f"A {s}/{c}: gap {gap:.2e} status {r['status']} "
              f"{r['solve_s']} s", flush=True)
    return rows


# ------------------------------------------------------------- Part B
def ulb_problem(seed: int) -> tuple:
    files = sorted(SAMPLES.glob(f"f204_ulb_{seed}_*.npz"))
    if len(files) != 1:
        raise RuntimeError(f"expected one stored problem for seed {seed}, "
                           f"found {len(files)}")
    z = np.load(files[0])
    return z["arr_0"], z["arr_1"], files[0]


def ulb_test_matrix(seed: int, J, C) -> tuple:
    """Refit F204's proxy pool for the seed (F166's build, F157's
    config), check it rebuilds the stored problem, and keep the learners'
    outputs on the test rows, so any selection can be scored."""
    import f157_device_lanes as dl
    import qubo_proxy as qp
    seen = []
    orig = qp.h_matrix

    def keep(clf, X):
        H = orig(clf, X)
        seen.append(H)
        return H
    qp.h_matrix = keep
    try:
        u = dl.fit_unit("ulb", seed)
    finally:
        qp.h_matrix = orig
    P = u["problem"]
    if P["J"].shape != J.shape or not (np.allclose(P["J"], J, rtol=0, atol=1e-12)
                                       and np.allclose(P["C"], C, rtol=0, atol=1e-12)):
        raise RuntimeError(f"seed {seed}: the refit is not F204's stored problem")
    y_te, _ = u["tests"]["test"]
    Hte = [H for H in seen if H.shape == (len(C), len(y_te))]
    if not Hte:
        raise RuntimeError(f"seed {seed}: no test-row learner matrix captured")
    return Hte[-1], np.asarray(y_te).astype(int)


def score_selection(S, Hte) -> np.ndarray:
    w = np.zeros(Hte.shape[0])
    w[list(S)] = 1.0 / len(S)
    return np.clip((w @ Hte + 1.0) / 2.0, 0.0, 1.0)


def part_b(seeds=SEEDS) -> list[dict]:
    import outcome_record as orec
    from sklearn.metrics import average_precision_score
    rows = []
    for seed in seeds:
        J, C, path = ulb_problem(seed)
        Hte, y = ulb_test_matrix(seed, J, C)
        m = M_ULB
        sol = {"annealing": annealing_until(J, C, m, WALL_S, seed),
               "swap_descent": swap_until(J, C, m, WALL_S, seed),
               "emulator_integer": emulator_until(J, C, m, WALL_S, seed)}
        start = min(sol.values(), key=lambda r: r["energy"])["support"]
        sol["scip"] = scip(J, C, m, WALL_S, start=None)
        sol["scip_warm"] = scip(J, C, m, WALL_S, start=start)
        best_e = min(r["energy"] for r in sol.values())
        dual = max(sol["scip"]["dual_bound"], sol["scip_warm"]["dual_bound"])
        out = {}
        for k, r in sol.items():
            S = require_selection(r["support"], len(C), m)
            p = score_selection(S, Hte)
            out[k] = {**{a: b for a, b in r.items() if a != "support"},
                      "support": S,
                      "test_auprc": float(average_precision_score(y, p)),
                      "outcome": orec.record(f"f250_{k}_ulb", seed, y, p)}
        rows.append({"seed": seed, "problem": path.relative_to(ROOT).as_posix(),
                     "n": int(len(C)), "m": m, "wall_s": WALL_S,
                     "solvers": out, "best_energy": best_e,
                     "dual_bound": dual,
                     "certified_gap": certified_gap(best_e, dual)})
        print(f"B {seed}: gap {rows[-1]['certified_gap']:.3e} "
              + " ".join(f"{k} {v['energy']:.6f}/{v['outcome']['at_budget_on_test']['recall']:.3f}"
                         for k, v in out.items()), flush=True)
    return rows


def summary(rows_b: list[dict]) -> dict:
    out = {}
    for k in ("swap_descent", "emulator_integer", "scip", "scip_warm"):
        d = [r["solvers"][k]["outcome"]["at_budget_on_test"]["recall"]
             - r["solvers"]["annealing"]["outcome"]["at_budget_on_test"]["recall"]
             for r in rows_b]
        out[f"{k}_minus_annealing_recall_at_0.5pct"] = {
            "mean": float(np.mean(d)), "per_seed": d}
    out["certified_gap"] = [r["certified_gap"] for r in rows_b]
    return out


TIES = ("adds the tie-aware recall: an equal-weight vote of 25 learners ties "
        "many rows, so the recall at the 0.5% cutoff flagged up to 4.5 times "
        "the budget; every stored row is unchanged")


def expected_recall(y, p, n_budget: int) -> float:
    """Recall when exactly n_budget rows are flagged and the group tied at
    the cutoff is broken at random (its expectation)."""
    y, p = np.asarray(y).astype(int), np.asarray(p, dtype=float)
    cut = np.sort(p)[::-1][n_budget - 1]
    above, tied = p > cut, p == cut
    share = (n_budget - int(above.sum())) / int(tied.sum())
    return float((y[above].sum() + share * y[tied].sum()) / y.sum())


def add_ties() -> None:
    """Tie-aware recall per solver and seed from the stored scores (post
    hoc, after Part B; P2-A34's supplement), written under `replace=`."""
    import hashlib
    import provenance
    from scipy import stats
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    if doc.get("complete") is not True:
        raise SystemExit("ties needs a complete result")
    rid, _ = provenance.start(OUT, replace=TIES)
    doc.pop("provenance", None)
    got: dict = {}
    for r in doc["part_b"]:
        for k, v in r["solvers"].items():
            t = v["outcome"]["test_scores"]
            raw = (ROOT / t["path"]).read_bytes()
            if hashlib.sha256(raw).hexdigest() != t["sha256"]:
                raise RuntimeError(f"{t['path']} differs from its block")
            z = np.load(ROOT / t["path"])
            for name, key in (("0.1pct", "at_low_budget_on_test"),
                              ("0.5pct", "at_budget_on_test"),
                              ("5pct", "at_high_budget_on_test")):
                got.setdefault(name, {}).setdefault(k, []).append(
                    expected_recall(z["y_test"], z["p_test"],
                                    v["outcome"][key]["n_budget"]))
    out = {}
    for name, by in got.items():
        base = np.asarray(by["annealing"])
        out[name] = {}
        for k, v in by.items():
            d = np.asarray(v) - base
            h = float(stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1)
                      / np.sqrt(len(d)))
            out[name][k] = {"mean": float(np.mean(v)), "per_seed": v,
                            "minus_annealing": float(d.mean()),
                            "t95": [float(d.mean()) - h, float(d.mean()) + h]}
    doc["part_b_tie_aware_recall"] = out
    doc["part_b_mean_auprc"] = {
        k: float(np.mean([r["solvers"][k]["test_auprc"] for r in doc["part_b"]]))
        for k in got["0.5pct"]}
    provenance.write_result(OUT, doc, __file__, list(SEEDS), rid, replace=TIES)


def main(argv=None) -> int:
    import provenance
    mode = (argv or sys.argv[1:] or [""])[0]
    if mode == "ties":
        add_ties()
        return 0
    if mode not in ("part_a", "part_b"):
        raise SystemExit("mode required: part_a | part_b | ties")
    doc = (json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists()
           else {"card": "F250", "sprint": 38, "phase": 2,
                 "evidence_tag": "SIM", "metered_seconds": 0,
                 "exploratory": True,
                 "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md "
                          "P2-A34",
                 "form": "binary x, exactly m ones, "
                         "E = (x/m)'J(x/m) + C'(x/m)"})
    rid, _ = provenance.start(OUT, resumable=True)
    t0 = time.perf_counter()
    if mode == "part_a":
        doc["part_a"] = part_a()
        seeds = [r["seed"] for r in doc["part_a"]]
    else:
        doc["part_b"] = part_b()
        doc["part_b_summary"] = summary(doc["part_b"])
        seeds = list(SEEDS)
    doc[f"{mode}_seconds"] = round(time.perf_counter() - t0, 1)
    doc["complete"] = "part_a" in doc and "part_b" in doc
    provenance.write_result(OUT, doc, __file__, sorted(set(seeds)), rid)
    if doc["complete"]:
        print("complete", flush=True)
    else:
        print(f"{mode} done; the other part has not run", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
