"""How much of F25's data the emulator's 200:1 rounding kept (Sprint 35,
PR #145 review, #157).

The review of PR #145 found that P2-A11's integer problem may lose its
data to rounding: the penalty's linear term `-2P/T` is the largest
coefficient, so it sets the rounding step, and the data part of each
coefficient spans less than that step. This module rebuilds F176's six
IEEE-CIS instances exactly as `f25_emulator.run` did (same folds, seeds,
lambda and integer problem) and records, per instance, what
`f25_emulator.rounding_kept` reports. It scores no rows and computes no
selection; it reads the problems only. The finding goes to P2-A12 as a
dated correction and to F223 (the formulation fix before F218).

    <venv python> experiments/phase2/src/f25_rounding.py

Zero metered seconds. Writes `experiments/phase2/results/f25_rounding.json`
through `provenance.write_result`, once, at the end (`resumable=False`).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f25_emulator as fe  # noqa: E402

OUT = ROOT / "experiments" / "phase2" / "results" / "f25_rounding.json"
LONG_RUN = False                 # a few minutes, one straight run


def run() -> None:
    import provenance
    f176_doc = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))
    fe.require_complete(f176_doc)
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    lam = f176_doc["rows"][0]["lam_mult"]
    inst = fe.build_instances(fe.load_folds())
    rows = []
    for rec in f176_doc["rows"]:
        H, y, m, _ = inst[(rec["seed"], rec["instance"])]
        J, C = fe.ec.problem(H, y, lam)
        fe.require_same_greedy(rec, fe.ec.greedy(J, C, m)["objective"])
        rows.append({"seed": rec["seed"], "instance": rec["instance"], "m": m,
                     "n_learners": int(H.shape[0]),
                     **fe.rounding_kept(J, C, m)})
        print(json.dumps(rows[-1]), flush=True)
    doc = fe.result_doc_rounding(rows, round(time.perf_counter() - t0, 1))
    provenance.write_result(OUT, doc, __file__, list(fe.SEEDS), rid)
    print("complete", flush=True)


if __name__ == "__main__":
    run()
