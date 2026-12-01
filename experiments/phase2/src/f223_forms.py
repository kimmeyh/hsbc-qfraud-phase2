"""F223 (Sprint 36 Task D, #163): Experiment 3's device form, chosen by
the data it keeps, and the emulator on exactly that form.

The entry is amendment P2-A13 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed before this
module existed. The run is **exploratory** (P2-A10). Its learning
questions, in P2-A13's order:

1. Which form Dirac-3S accepts keeps the most of the data after the
   200:1 rounding? Each form's arrays are rounded with one shared step
   (`dirac3_emulator.round_shared`) and scored by the smallest of the
   off-diagonal J and C correlations kept, over the six instances
   (`device_resolution.rounding_kept`). The highest score is chosen; ties
   (within `TIE`) go to the form proven on Dirac-3S, then to fewer
   variables. No floor blocks the run (Sprint 35 D5 option 4).
2. On the chosen form, the emulator's best of 8 against the exact
   optimum of the same rounded problem (when the rounded J is positive
   semidefinite, so the problem is convex), greedy, and F176's best
   classical answer.
3. Fraud caught on the next month, with the outcome block (P2-A11 q4).

    <venv python> experiments/phase2/src/f223_forms.py

Zero metered seconds. Writes `experiments/phase2/results/f223_forms.json`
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
import device_resolution as dres  # noqa: E402  (shared; the measure)
import dirac3_emulator as em  # noqa: E402
import f25_emulator as fe  # noqa: E402
import f229_dynamic_range as f229  # noqa: E402

OUT = ROOT / "experiments" / "phase2" / "results" / "f223_forms.json"
LONG_RUN = False                 # a few minutes, one straight run
TIE = 0.001                      # P2-A13: scores within this are tied
PROVEN = "continuous_sum"        # the form already sent to Dirac-3S
U_FIT = {"free": 14, "mid": 5}   # the level counts that fit 949 (P2-A11)
EMU_ITERS = 200                  # the emulator's `emulate` budget
EXACT_ITERS = em.MAX_ITER_EXACT
PSD_TOL = 1e-12
CAP_S = 20 * 60


# ------------------------------------------------------------ the forms

def sent_arrays(form: str, J, C, m: int, instance: str):
    """The (J, C) the device would receive under each form."""
    if form == "continuous_sum":
        return np.asarray(J, float), np.asarray(C, float)
    if form == "integer_T8m":
        Ji, Ci, _ = fe.integer_problem(J, C, m)
        return Ji, Ci
    if form == "integer_TmU2":
        U = U_FIT[instance]
        T = m * U / 2.0
        require_reachable(m, U, T)
        Ji, Ci, _ = fe.integer_problem(J, C, m, T=T)
        return Ji, Ci
    raise ValueError(f"unknown form {form!r}")


FORMS = ("continuous_sum", "integer_T8m", "integer_TmU2")


def require_reachable(m: int, U: int, T: float) -> None:
    """m learners at the top level must reach the sum target T (P2-A12's
    design error: m U < T, so the cut, not the energy, chose)."""
    if m * U < T:
        raise ValueError(f"m U = {m * U} is below T = {T}; the sum target "
                         "cannot be reached by m learners")


def form_score(kept_rows) -> float:
    """P2-A13's score: the smallest kept correlation, J off-diagonal or C,
    over every instance."""
    return float(min(min(k["J_off_corr_kept"], k["C_corr_kept"])
                     for k in kept_rows))


def choose(scores: dict) -> str:
    """The highest score; ties within TIE go to the proven form, then by
    name (every form here sends n variables, so P2-A13's second tie rule,
    fewer variables, never separates them)."""
    best = max(scores.values())
    tied = [f for f, s in scores.items() if best - s <= TIE]
    return sorted(tied, key=lambda f: (f != PROVEN, f))[0]


# ------------------------------------------------- the continuous arm

def is_psd(J) -> bool:
    return bool(np.linalg.eigvalsh(np.asarray(J, float))[0] >= -PSD_TOL)


def continuous_arm(J, C, m: int, seed: int) -> dict:
    """8 samples on the rounded continuous problem, each from a random
    point on the simplex with the emulator's fixed budget; the exact
    optimum of the same rounded problem when it is convex."""
    Jq, Cq, step = em.round_shared(J, C)
    n = len(C)
    rng = np.random.default_rng(seed)
    samples = []
    for _ in range(fe.NUM_SAMPLES):
        w, e_q = em._fista(Jq, Cq, rng.dirichlet(np.ones(n)), EMU_ITERS, 0.0)
        samples.append({"w": w, "energy_rounded": e_q,
                        "energy_true": float(w @ J @ w + C @ w)})
    convex = is_psd(Jq)
    exact = None
    if convex:
        w, e_q = em._fista(Jq, Cq, np.full(n, 1.0 / n), EXACT_ITERS,
                           em.TOL_EXACT)
        exact = {"w": w, "energy_rounded": e_q,
                 "energy_true": float(w @ J @ w + C @ w)}
    return {"step": step, "rounded_convex": convex, "samples": samples,
            "exact_rounded": exact, "Jq": Jq, "Cq": Cq}


def top_m(w, m: int) -> list[int]:
    """The reading: the m largest weights, ties by lower index."""
    w = np.asarray(w)
    return sorted(sorted(range(len(w)), key=lambda i: (-w[i], i))[:m])


def reading(J, C, m, w) -> dict:
    """A sample's reading: its m largest weights, solved again on the
    real problem (P2-A11's reading, kept by P2-A13)."""
    sup = top_m(w, m)
    wr = fe.ec.solve_on_support(J, C, sup)
    return {"support": sup, "objective": fe.ec.objective(J, C, wr), "w": wr,
            "nonzero_before_cut": int((np.asarray(w) > 1e-12).sum())}


def instance_row(rec, H, y, m, Hn, ynx, lam) -> dict:
    """The chosen continuous form on one instance, beside greedy, F176's
    best classical answer and the exact optimum of the rounded problem."""
    import outcome_record as orec
    s, c = rec["seed"], rec["instance"]
    J, C = fe.ec.problem(H, y, lam)
    g = fe.ec.greedy(J, C, m)
    fe.require_same_greedy(rec, g["objective"])
    meth = rec["methods"]
    best_name = min(meth, key=lambda k: meth[k]["objective"])
    best_cl = meth[best_name]
    arm = continuous_arm(J, C, m, s)
    Jq, Cq = arm["Jq"], arm["Cq"]
    reads = [reading(J, C, m, smp["w"]) for smp in arm["samples"]]
    best_i = min(range(len(reads)), key=lambda i: reads[i]["objective"])
    sel = {"greedy": (g["support"], fe.ec.solve_on_support(J, C, g["support"])),
           "best_classical": (best_cl["support"],
                              fe.ec.solve_on_support(J, C, best_cl["support"])),
           "emulator_best_of_8": (reads[best_i]["support"], reads[best_i]["w"])}
    if arm["exact_rounded"] is not None:
        r = reading(J, C, m, arm["exact_rounded"]["w"])
        sel["exact_rounded"] = (r["support"], r["w"])
    methods = {}
    for k, (sup, w) in sel.items():
        obj = fe.ec.objective(J, C, w)
        methods[k] = {
            "support": sorted(int(i) for i in sup), "objective": obj,
            "energy_on_rounded": float(w @ Jq @ w + Cq @ w),
            "gap_to_best_classical": obj - best_cl["objective"],
            "gap_to_greedy": obj - g["objective"],
            "shared_with_greedy": fe.shared(sup, g["support"]),
            "shared_with_best_classical": fe.shared(sup, best_cl["support"]),
            "outcome": orec.record(f"f223_{k}_{s}_{c}", s, ynx,
                                   fe.score(w, Hn))}
    objs = sorted(r["objective"] for r in reads)
    e_q = [smp["energy_rounded"] for smp in arm["samples"]]
    ex = arm["exact_rounded"]
    return {"seed": s, "instance": c, "m": m, "n_learners": int(H.shape[0]),
            "lam_mult": lam, "form": "continuous_sum",
            "best_classical_method": best_name,
            "best_classical_is_a_bound": True, "label": "exploratory",
            "rounding_kept": dres.rounding_kept(J, C),
            "dynamic_range_db": f229.dynamic_range_db(J, C),
            "rounded_convex": arm["rounded_convex"],
            "emulator": {
                "step": arm["step"], "iters": EMU_ITERS,
                "samples": [{"support": r["support"],
                             "objective": r["objective"],
                             "nonzero_before_cut": r["nonzero_before_cut"],
                             "energy_rounded": smp["energy_rounded"],
                             "energy_true": smp["energy_true"]}
                            for r, smp in zip(reads, arm["samples"])],
                "reading_spread": {"min": objs[0],
                                   "median": float(np.median(objs)),
                                   "max": objs[-1]},
                "n_reach_best": sum(abs(o - objs[0]) <= fe.TOL for o in objs),
                "energy_rounded_min": min(e_q),
                "gap_to_exact_rounded": (min(e_q) - ex["energy_rounded"]
                                         if ex else None)},
            "exact_rounded_energy": ex["energy_rounded"] if ex else None,
            "methods": methods}


def result_doc(forms, chosen, rows, eval_month, test_month, seconds) -> dict:
    missing = [f"{s}/{c}" for s in fe.SEEDS for c in fe.INSTANCES
               if (s, c) not in {(r["seed"], r["instance"]) for r in rows}]
    if missing:
        raise RuntimeError(f"no row for {missing}; the result is not complete")
    return {"card": "F223", "sprint": 36, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A13",
            "instances_from": "experiments/phase2/results/f176_below_greedy.json",
            "rounding": "one shared step, max(|J|, |C|) / 200, for the "
                        "measure and the emulator arm alike "
                        "(dirac3_emulator.round_shared); the emulator's "
                        "continuous mode quantizes J and C separately and "
                        "is not used here",
            "forms": forms, "chosen_form": chosen,
            "eval_month": eval_month, "test_month": test_month,
            "rows": rows, "summary": fe.summary(rows), "seconds": seconds,
            "complete": True}


def measure_forms(f176_doc, inst, lam) -> tuple[dict, str]:
    forms = {}
    for form in FORMS:
        per = []
        for rec in f176_doc["rows"]:
            H, y, m, _ = inst[(rec["seed"], rec["instance"])]
            J, C = fe.ec.problem(H, y, lam)
            Js, Cs = sent_arrays(form, J, C, m, rec["instance"])
            per.append({"seed": rec["seed"], "instance": rec["instance"],
                        "n_variables": int(len(Cs)),
                        "dynamic_range_db": f229.dynamic_range_db(Js, Cs),
                        **dres.rounding_kept(Js, Cs)})
        forms[form] = {"instances": per, "score": form_score(per)}
    chosen = choose({f: v["score"] for f, v in forms.items()})
    return forms, chosen


def run() -> None:
    import provenance
    f176_doc = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))
    fe.require_complete(f176_doc)
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    lam = f176_doc["rows"][0]["lam_mult"]
    f = fe.load_folds()
    inst = fe.build_instances(f)
    forms, chosen = measure_forms(f176_doc, inst, lam)
    print("scores", json.dumps({k: v["score"] for k, v in forms.items()}),
          "chosen", chosen, flush=True)
    require_continuous(chosen)
    rows = []
    for rec in f176_doc["rows"]:
        H, y, m, Hn = inst[(rec["seed"], rec["instance"])]
        rows.append(instance_row(rec, H, y, m, Hn, f["ynx"], lam))
        print(f"{rec['seed']}/{rec['instance']}: " + json.dumps(
            {k: round(v["gap_to_greedy"], 8) for k, v in rows[-1]["methods"].items()}),
            f"{round(time.perf_counter() - t0)} s", flush=True)
        fe.require_within_cap(time.perf_counter() - t0, CAP_S)
    doc = result_doc(forms, chosen, rows, f["eval_month"], f["next_month"],
                     round(time.perf_counter() - t0, 1))
    provenance.write_result(OUT, doc, __file__, list(fe.SEEDS), rid)
    print("complete", flush=True)


def require_continuous(chosen: str) -> None:
    """The arm here is the continuous one; an integer choice stops the run
    so its arm is built first (P2-A13: F218 follows the choice)."""
    if chosen != "continuous_sum":
        raise RuntimeError(f"the chosen form is {chosen}; this module's arm "
                           "is the continuous one. Build the integer arm "
                           "for it before the run.")


if __name__ == "__main__":
    run()
