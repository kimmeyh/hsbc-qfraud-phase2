"""F221 (Sprint 37 Task G, #180): the emulator improved from F218's device
comparison, fitted on some instances and checked on others.

Learning question (P2-A10): can the emulator's continuous mode be made
closer to what Dirac-3S returned on F218's six instances, on instances
it was not fitted on? Yes: the emulator's Dirac-3S setting changes, and
later emulated runs use it. No: the current model stays, and the gap is
recorded as a known limit.

What F240 found (`docs/phase2/F240_NONCONVEX.md`): Dirac-3S was sent the
UNROUNDED continuous problem, and every one of its samples lies within
0.00037 per weight of the unrounded optimum, all 8 at one point. The
emulator models the device as rounding every coefficient to
max|J, C| / 200 (`round_shared`, A31's about 23 dB) and running 200
FISTA steps from 8 random starts, which spreads its samples and lands
them near the rounded optimum, about 0.0024 away.

Changes tried, fixed before any is scored:
- rounding R in {200 (current), 1000, 5000, none};
- FISTA steps in {200 (current), 2000}.
The measure on an instance is the mean, over the emulator's 8 samples,
of the largest per-weight distance to the device's best sample. Fitted
on seeds 42 and 43 (4 instances); checked on seed 44 (2 instances). The
setting with the smallest fitted mean is chosen; it is kept only if its
held-out mean is below the current setting's (`require_held_out_gain`).
The reading's objective gap to the device is reported beside it.

    <venv python> experiments/phase2/src/f221_emulator_fit.py

Zero metered seconds. Writes `experiments/phase2/results/f221_emulator_fit.json`.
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

LONG_RUN = False                  # minutes
OUT = ROOT / "experiments" / "phase2" / "results" / "f221_emulator_fit.json"
F218_OUT = ROOT / "experiments" / "phase2" / "results" / "f218_device.json"
ROUNDINGS = (200, 1000, 5000, None)
STEPS = (200, 2000)
CURRENT = (200, 200)
FIT_SEEDS = (42, 43)
HELD_OUT_SEEDS = (44,)
SAMPLES = 8


def require_disjoint(fit, held) -> None:
    """A setting is never checked on an instance it was fitted on."""
    if set(fit) & set(held):
        raise RuntimeError(f"seeds {sorted(set(fit) & set(held))} are in both "
                           "the fit and the held-out sets")


def require_held_out_gain(chosen: float, current: float) -> bool:
    """Kept only when the held-out distance falls (F221's acceptance)."""
    return bool(chosen < current)


def emulate(J, C, R, steps: int, seed: int) -> list[np.ndarray]:
    import dirac3_emulator as em
    Jq, Cq = (J, C) if R is None else em.round_shared(J, C, R)[:2]
    rng = np.random.default_rng(seed)
    n = len(C)
    return [em._fista(Jq, Cq, rng.dirichlet(np.ones(n)), steps, 0.0)[0]
            for _ in range(SAMPLES)]


def distance(samples, device_best) -> float:
    d = np.asarray(device_best)
    return float(np.mean([np.abs(np.asarray(s) - d).max() for s in samples]))


def label(setting) -> str:
    R, steps = setting
    return f"R{R if R is not None else 'none'}_steps{steps}"


def run(replace: str | None = None) -> dict:
    import f25_emulator as fe
    import f223_forms as f223
    import f240_nonconvex as f240
    import provenance
    require_disjoint(FIT_SEEDS, HELD_OUT_SEEDS)
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    lam = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))["rows"][0]["lam_mult"]
    dev_rows = {(r["seed"], r["instance"]): r
                for r in json.loads(F218_OUT.read_text(encoding="utf-8"))["rows"]}
    inst = fe.build_instances(fe.load_folds())
    settings = [(R, s) for R in ROUNDINGS for s in STEPS]
    rows = []
    for (seed, c), (H, y, m, Hn) in sorted(inst.items()):
        J, C = fe.ec.problem(H, y, lam)
        dev = [np.asarray(s) for s in f240.device_samples(seed, c)]
        dev_obj = [f223.reading(J, C, m, s)["objective"] for s in dev]
        best = dev[int(np.argmin(dev_obj))]
        per = {}
        for st in settings:
            smp = emulate(J, C, st[0], st[1], seed)
            objs = [f223.reading(J, C, m, s)["objective"] for s in smp]
            per[label(st)] = {"distance": distance(smp, best),
                              "objective_gap": float(min(objs) - min(dev_obj)),
                              "spread": float(max(objs) - min(objs))}
        rows.append({"seed": seed, "instance": c,
                     "set": "fit" if seed in FIT_SEEDS else "held_out",
                     "device_spread": float(max(dev_obj) - min(dev_obj)),
                     "settings": per})
        print(seed, c, {k: round(v["distance"], 5) for k, v in per.items()}, flush=True)

    def mean(key, which):
        return float(np.mean([r["settings"][key]["distance"] for r in rows
                              if r["set"] == which]))
    fit = {label(st): mean(label(st), "fit") for st in settings}
    chosen = min(fit, key=fit.get)
    cur = label(CURRENT)
    if {r["set"] for r in rows} != {"fit", "held_out"}:
        raise RuntimeError("the fit or the held-out set has no instance")
    held = {"chosen": mean(chosen, "held_out"), "current": mean(cur, "held_out")}
    doc = {"card": "F221", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "label": "exploratory",
           "device_evidence": "F218 (Dirac-3S, six instances, stored samples)",
           "fit_seeds": list(FIT_SEEDS), "held_out_seeds": list(HELD_OUT_SEEDS),
           "rows": rows, "fit_mean_distance": fit, "chosen": chosen,
           "current": cur, "held_out_mean_distance": held,
           "kept": require_held_out_gain(held["chosen"], held["current"]),
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__,
                                   list(FIT_SEEDS + HELD_OUT_SEEDS), rid, replace=replace)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    doc = run(ap.parse_args(argv).replace)
    print("chosen", doc["chosen"], "held out", doc["held_out_mean_distance"],
          "kept", doc["kept"])
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
