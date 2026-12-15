"""F240 (Sprint 37 Task C, #176): a non-convex selection form for
Dirac-3S, checked before any device time.

The entry is P2-A19 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed (0a852f9) before this module and before any figure below.

Learning question (P2-A10): is there a form of Experiment 3's selection,
on F218's six instances, that is non-convex and on which the best
classical methods leave a gap a device could close? Yes proposes a device
run as its own card under Criterion H; no closes device time on this
selection.

Part 1 recomputes, with provenance, the F218 figures `docs/phase2/
F218_DEVICE.md` labels Unverified. Part 2 checks the equal-weight
cardinality form (binary x, exactly m ones) for convexity and for a
classical gap.

    <venv python> experiments/phase2/src/f240_nonconvex.py

Zero metered seconds. Writes `experiments/phase2/results/f240_nonconvex.json`.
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

LONG_RUN = False                  # minutes; one straight run
OUT = ROOT / "experiments" / "phase2" / "results" / "f240_nonconvex.json"
SAMPLES = ROOT / "experiments" / "phase2" / "results" / "device_samples"
F218_OUT = ROOT / "experiments" / "phase2" / "results" / "f218_device.json"
STARTS = 100
RNG_SEED = 240
SA_SEEDS = (0, 1, 2)
SA_STEPS = 20_000
BEAT_BY = 1e-6
CAP_S = 20 * 60
IMPROVE = 1e-15


# ------------------------------------------------------------- refusals
def require_checked(design: dict) -> None:
    """A device design for this selection must carry P2-A19's check: a
    `convexity` record with the local-minimum count and the classical
    gap. Refused otherwise, before any device time (P2-A19)."""
    conv = design.get("convexity") if isinstance(design, dict) else None
    if not isinstance(conv, dict):
        raise RuntimeError("the design carries no convexity check (P2-A19)")
    if not isinstance(conv.get("local_minima"), int):
        raise RuntimeError("the convexity check has no local-minimum count")
    if "classical_gap" not in conv:
        raise RuntimeError("the convexity check has no classical gap")


def require_within_cap(elapsed_s: float, cap_s: float = CAP_S) -> None:
    if elapsed_s > cap_s:
        raise RuntimeError(f"run time {elapsed_s:.0f} s is over the {cap_s} s cap")


def non_convex(local_minima: int) -> bool:
    """P2-A19: non-convex when swap descent finds at least two distinct
    local minima."""
    return local_minima >= 2


def worth_proposing(is_non_convex: bool, best: float, greedy: float,
                    relaxed_rounded: float) -> bool:
    """P2-A19's rule: non-convex AND the best E found is below both
    greedy's and the rounded relaxation's by more than 1e-6."""
    return bool(is_non_convex and best < greedy - BEAT_BY
                and best < relaxed_rounded - BEAT_BY)


# ----------------------------------------------------- cardinality form
def energy(J, C, S, m: int) -> float:
    """E(x) = (x/m)' J (x/m) + C'(x/m) for x the indicator of S."""
    S = np.asarray(sorted(S))
    return float(J[np.ix_(S, S)].sum() / m ** 2 + C[S].sum() / m)


def swap_delta(J, C, m: int, rowsum, a: int, b: int) -> float:
    """E change when a (in S) leaves and b (out of S) enters; `rowsum[i]`
    is the sum of J[i, j] over j in S."""
    dq = -2 * rowsum[a] + J[a, a] + 2 * (rowsum[b] - J[a, b]) + J[b, b]
    return float(dq / m ** 2 + (C[b] - C[a]) / m)


def swap_descent(J, C, m: int, start) -> list[int]:
    """Best-improvement 1-swap descent to a local minimum."""
    n = len(C)
    S = set(int(i) for i in start)
    while True:
        inS = np.zeros(n, bool)
        inS[list(S)] = True
        rowsum = J[:, inS].sum(axis=1)
        best = (0.0, None, None)
        for a in S:
            for b in np.flatnonzero(~inS):
                d = swap_delta(J, C, m, rowsum, a, int(b))
                if d < best[0] - IMPROVE:
                    best = (d, a, int(b))
        if best[1] is None:
            return sorted(S)
        S.remove(best[1])
        S.add(best[2])


def local_minima(J, C, m: int, starts: int = STARTS, seed: int = RNG_SEED) -> dict:
    rng = np.random.default_rng(seed)
    found = {}
    for _ in range(starts):
        s = swap_descent(J, C, m, rng.choice(len(C), m, replace=False))
        found[tuple(s)] = energy(J, C, s, m)
    best = min(found, key=found.get)
    return {"local_minima": len(found), "best_support": list(best),
            "best_energy": found[best],
            "energies": sorted(found.values())}


def greedy_e(J, C, m: int) -> list[int]:
    S: list[int] = []
    for _ in range(m):
        cand = [j for j in range(len(C)) if j not in S]
        S.append(min(cand, key=lambda j: energy(J, C, S + [j], m)))
    return sorted(S)


def annealing(J, C, m: int, seed: int, steps: int = SA_STEPS) -> list[int]:
    rng = np.random.default_rng([RNG_SEED, seed])
    n = len(C)
    S = list(rng.choice(n, m, replace=False))
    inS = np.zeros(n, bool)
    inS[S] = True
    rowsum = J[:, inS].sum(axis=1)
    e = energy(J, C, S, m)
    probe = [abs(swap_delta(J, C, m, rowsum, S[0], int(b)))
             for b in np.flatnonzero(~inS)[:20]]
    t0 = float(np.std(probe)) or 1e-6
    best, best_e = sorted(S), e
    for k in range(steps):
        T = t0 * (1e-4 ** (k / steps))
        ia = int(rng.integers(m))
        a = S[ia]
        b = int(rng.choice(np.flatnonzero(~inS)))
        d = swap_delta(J, C, m, rowsum, a, b)
        if d < 0 or rng.random() < np.exp(-d / T):
            S[ia] = b
            inS[a], inS[b] = False, True
            rowsum += J[:, b] - J[:, a]
            e += d
            if e < best_e - IMPROVE:
                best, best_e = sorted(S), e
    return best


def project_capped_simplex(v, cap: float) -> np.ndarray:
    """Nearest w with 0 <= w <= cap and sum w = 1 (bisection on the shift)."""
    lo, hi = float(v.min() - cap - 1), float(v.max() + 1)
    for _ in range(100):
        tau = (lo + hi) / 2
        if np.clip(v - tau, 0, cap).sum() > 1:
            lo = tau
        else:
            hi = tau
    return np.clip(v - (lo + hi) / 2, 0, cap)


def relaxation(J, C, m: int, iters: int = 20_000) -> dict:
    """The continuous relaxation over x in [0, 1] with sum m, as w = x/m:
    convex when J is positive semidefinite; its value bounds E below."""
    n = len(C)
    L = 2.0 * float(np.linalg.eigvalsh(J)[-1]) + 1e-12
    x = np.full(n, 1.0 / n)
    z, t = x.copy(), 1.0
    for _ in range(iters):
        x_new = project_capped_simplex(z - (2.0 * J @ z + C) / L, 1.0 / m)
        t_new = (1 + np.sqrt(1 + 4 * t * t)) / 2
        z = x_new + ((t - 1) / t_new) * (x_new - x)
        x, t = x_new, t_new
    return {"w": x, "value": float(x @ J @ x + C @ x),
            "top_m": sorted(np.argsort(-x, kind="stable")[:m].tolist())}


# ------------------------------------------------------------- part 1
def finest_step(samples) -> float | None:
    """The smallest positive gap between distinct weight values in the
    samples: the finest resolution the device's output shows."""
    vals = np.unique(np.round(np.concatenate([np.asarray(s, float)
                                              for s in samples]), 15))
    gaps = np.diff(vals)
    gaps = gaps[gaps > 0]
    return float(gaps.min()) if len(gaps) else None


def part1(J, C, m, samples, device_support) -> dict:
    import dirac3_emulator as em
    import exp3_controls as ec
    import f223_forms as f223
    n = len(C)
    w_u = ec.solve_on_support(J, C, range(n))
    Jq, Cq, step = em.round_shared(J, C)
    w_q = ec.solve_on_support(Jq, Cq, range(n))
    S = [np.asarray(s, float) for s in samples]
    top = f223.reading(J, C, m, w_u)["support"]
    return {"smallest_eigenvalue_J": float(np.linalg.eigvalsh(J)[0]),
            "rounding_step": step,
            "max_distance_to_unrounded_optimum": [float(np.abs(s - w_u).max()) for s in S],
            "max_distance_to_rounded_optimum": [float(np.abs(s - w_q).max()) for s in S],
            "unrounded_optimum_reading": sorted(int(i) for i in top),
            "device_reading": sorted(int(i) for i in device_support),
            "reading_matches_device": sorted(top) == sorted(device_support),
            "finest_step_in_samples": finest_step(samples)}


# ------------------------------------------------------------- part 2
def part2(J, C, m, Hn, ynx, seed, inst) -> dict:
    import exp3_controls as ec
    import f25_emulator as fe
    import outcome_record as orec
    t0 = time.perf_counter()
    lm = local_minima(J, C, m)
    relax = relaxation(J, C, m)
    sel = {"greedy": greedy_e(J, C, m)}
    sel["swap_from_greedy"] = swap_descent(J, C, m, sel["greedy"])
    for s in SA_SEEDS:
        sel[f"annealing_{s}"] = annealing(J, C, m, s)
    sel["relaxation_rounded"] = relax["top_m"]
    sel["best_local_minimum"] = lm["best_support"]
    E = {k: energy(J, C, v, m) for k, v in sel.items()}
    best_k = min(E, key=E.get)
    nc = non_convex(lm["local_minima"])
    methods = {}
    for k, S in sel.items():
        w = ec.solve_on_support(J, C, S)
        methods[k] = {"support": [int(i) for i in S], "energy": E[k],
                      "reading_objective": ec.objective(J, C, w),
                      "outcome": orec.record(f"f240_{k}_{seed}_{inst}", seed,
                                             ynx, fe.score(w, Hn))}
    return {"convexity": {"smallest_eigenvalue_J": float(np.linalg.eigvalsh(J)[0]),
                          "local_minima": lm["local_minima"],
                          "starts": STARTS,
                          "local_minimum_energies": lm["energies"],
                          "non_convex": nc,
                          "classical_gap": {
                              "best_minus_relaxation_bound": E[best_k] - relax["value"],
                              "greedy_minus_best": E["greedy"] - E[best_k],
                              "relaxed_rounded_minus_best":
                                  E["relaxation_rounded"] - E[best_k]}},
            "relaxation_bound": relax["value"], "best_method": best_k,
            "methods": methods,
            "worth_proposing": worth_proposing(nc, E[best_k], E["greedy"],
                                               E["relaxation_rounded"]),
            "seconds": round(time.perf_counter() - t0, 1)}


# ------------------------------------------------------------------ run
def device_samples(seed: int, inst: str) -> list:
    import eqc_submit
    files = sorted(SAMPLES.glob(f"f218_{seed}_{inst}_*.json"))
    if len(files) != 1:
        raise RuntimeError(f"expected one stored response for {seed}/{inst}, "
                           f"found {len(files)}")
    # device_store saves the device's response under "response".
    stored = json.loads(files[0].read_text(encoding="utf-8"))
    samples = eqc_submit.samples_of(stored["response"])
    if not samples:
        raise RuntimeError(f"the stored response for {seed}/{inst} holds no samples")
    return samples


def run(replace: str | None = None) -> dict:
    import f25_emulator as fe
    import exp3_controls as ec
    import provenance
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    f176_doc = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))
    lam = f176_doc["rows"][0]["lam_mult"]
    f218 = {(r["seed"], r["instance"]): r
            for r in json.loads(F218_OUT.read_text(encoding="utf-8"))["rows"]}
    folds = fe.load_folds()
    inst = fe.build_instances(folds)
    rows = []
    for (s, c), (H, y, m, Hn) in sorted(inst.items()):
        J, C = ec.problem(H, y, lam)
        p1 = part1(J, C, m, device_samples(s, c),
                   f218[(s, c)]["device"]["best"]["support"])
        p2 = part2(J, C, m, Hn, folds["ynx"], s, c)
        rows.append({"seed": s, "instance": c, "n": int(len(C)), "m": m,
                     "part1_f218_figures": p1, "part2_cardinality_form": p2})
        print(f"{s}/{c}: minima {p2['convexity']['local_minima']}, best "
              f"{p2['best_method']}, propose {p2['worth_proposing']}, "
              f"{round(time.perf_counter() - t0)} s", flush=True)
        require_within_cap(time.perf_counter() - t0)
    if len(rows) != len(inst):
        raise RuntimeError(f"{len(rows)} of {len(inst)} instances ran")
    doc = {"card": "F240", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A19",
           "form": "binary x, exactly m ones, E = (x/m)'J(x/m) + C'(x/m)",
           "rows": rows,
           "summary": {
               "non_convex_instances": sum(r["part2_cardinality_form"]["convexity"]["non_convex"] for r in rows),
               "worth_proposing_instances": sum(r["part2_cardinality_form"]["worth_proposing"] for r in rows),
               "device_reading_matches_convex_optimum": sum(
                   r["part1_f218_figures"]["reading_matches_device"] for r in rows)},
           "eval_month": folds["eval_month"], "test_month": folds["next_month"],
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__, list(fe.SEEDS), rid,
                                   replace=replace)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    doc = run(ap.parse_args(argv).replace)
    print(json.dumps(doc["summary"]))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
