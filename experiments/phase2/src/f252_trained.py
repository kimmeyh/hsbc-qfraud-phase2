"""F252 (Sprint 38 Task F, #200): F224's shape-free model trained until
its loss stops falling.

The entry is P2-A36 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).

F224 part 1 only, encoding A only, seeds 42-46, F157's rows and features
(F224's code, unchanged). The step is the largest in STEP_GRID that is
inside the paper's sufficient bound (Theorem 7, assumption A1:
s <= theta / (2 xi), xi = (1/N) sum_i |c_i| ||O_i||, here xi = 1) and
that lowers the loss on each of the first 5 steps (F224's rule).
Training stops when the loss falls by less than PLATEAU over WINDOW
steps, or at MAX_STEPS. The loss must fall at every step.

    <venv python> experiments/phase2/src/f252_trained.py

Simulated, zero metered. Writes `experiments/phase2/results/f252_trained.json`.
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

LONG_RUN = False                  # about an hour, one straight run
OUT = ROOT / "experiments" / "phase2" / "results" / "f252_trained.json"
SEEDS = (42, 43, 44, 45, 46)
STEP_GRID = (10.0, 3.0, 1.0, 0.3)
PLATEAU = 1e-4
WINDOW = 20
MAX_STEPS = 600
CHECKPOINTS = (60, 200)           # test scores also kept at these steps
CAP_S = 4 * 3600                  # P2-A32: max(4 h, 3 x 60 min)
F106_CIRCUIT = 0.175              # F157's circuit, mean test AUPRC


def xi(c: np.ndarray, op_norm: float = 1.0) -> float:
    """The paper's xi for our loss. Ours is sum_i c_i l_i; the paper's is
    (1/N) sum_i c'_i l_i, so c'_i = N c_i and xi = sum_i |c_i| ||O_i||.
    Every O_i is a projector, operator norm 1."""
    return float(np.sum(np.abs(c)) * op_norm)


def allowed_steps(grid, bound: float) -> tuple:
    """The grid steps strictly below the bound (A1 needs theta < 1)."""
    keep = tuple(s for s in grid if s < bound)
    if not keep:
        raise ValueError(f"no step in {grid} is below the bound {bound}")
    return keep


def plateaued(losses, window: int = WINDOW, tol: float = PLATEAU) -> bool:
    """The loss fell by less than tol over the last `window` steps."""
    return len(losses) > window and losses[-window - 1] - losses[-1] < tol


def train_until(Psi, y, s: float, on_checkpoint=None):
    import f224_riemannian as f224
    c = f224.weights(y)
    U = np.eye(Psi.shape[0], dtype=np.complex128)
    losses = [f224.loss(U, Psi, y, c)]
    while len(losses) <= MAX_STEPS and not plateaued(losses):
        U = f224.step(U, f224.gradient(U, Psi, y, c), s)
        losses.append(f224.loss(U, Psi, y, c))
        f224.require_descent(losses[-2:])
        if on_checkpoint and len(losses) - 1 in CHECKPOINTS:
            on_checkpoint(len(losses) - 1, U)
    return U, losses


def choose_step(Psi, y, grid) -> float:
    import f224_riemannian as f224
    for s in grid:
        _, ls = f224.train(Psi, y, s, f224.PROBE_STEPS)
        if all(ls[i] < ls[i - 1] for i in range(1, len(ls))):
            return s
    raise RuntimeError("no allowed step size lowers the loss")


def seed_row(seed: int, grid) -> dict:
    import f157_qnn_ieee as f157
    import f224_riemannian as f224
    import outcome_record as orec
    from sklearn.metrics import average_precision_score, roc_auc_score
    d = f157.prepare(seed)
    b = f157.fold()
    med = b["Xtr"].median()
    A = b["Xtr"].fillna(med).fillna(0.0)[d["feats"]].to_numpy(np.float64)[d["rows"]]
    Te = b["Xev"].fillna(med).fillna(0.0)[d["feats"]].to_numpy(np.float64)
    Xtr, Xte = f224.scale(A, A), f224.scale(A, Te)
    ytr, yte = d["ytr"].astype(int), d["yte"].astype(int)
    Psi = f224.encode(Xtr, "A")
    s = choose_step(Psi, ytr, grid)
    at = {}

    def checkpoint(k, U):
        p = f224.scores(U, Xte, "A")
        at[str(k)] = {"test_auprc": float(average_precision_score(yte, p)),
                      "test_auroc": float(roc_auc_score(yte, p))}
    t0 = time.perf_counter()
    U, losses = train_until(Psi, ytr, s, checkpoint)
    p = f224.scores(U, Xte, "A")
    row = {"seed": seed, "encoding": "A", "step": s, "steps": len(losses) - 1,
           "stopped": "plateau" if plateaued(losses) else "max_steps",
           "train_loss_first_last": [round(losses[0], 6), round(losses[-1], 6)],
           "train_loss_every_10": [round(v, 6) for v in losses[::10]],
           "loss_fell_every_step": all(
               b < a for a, b in zip(losses, losses[1:])), "at_checkpoints": at,
           "test_auroc": float(roc_auc_score(yte, p)),
           "test_auprc": float(average_precision_score(yte, p)),
           "outcome": orec.record("f252_A", seed, yte, p),
           "seconds": round(time.perf_counter() - t0, 1)}
    print(seed, s, row["steps"], row["stopped"], round(row["test_auprc"], 4),
          row["seconds"], flush=True)
    return row


def run() -> dict:
    import f224_riemannian as f224
    import provenance
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    c_example = f224.weights(np.array([1] * 295 + [0] * 6000))
    bound = 1.0 / (2.0 * xi(c_example))           # theta -> 1
    grid = allowed_steps(STEP_GRID, bound)
    rows = []
    for seed in SEEDS:
        rows.append(seed_row(seed, grid))
        f224.require_within_cap(time.perf_counter() - t0, CAP_S)
    if [r["seed"] for r in rows] != list(SEEDS):
        raise RuntimeError("not every seed has a row; the run is not complete")
    a = [r["test_auprc"] for r in rows]
    summary = {"mean_test_auprc": float(np.mean(a)),
               "min_test_auprc": float(min(a)), "max_test_auprc": float(max(a)),
               "mean_test_auroc": float(np.mean([r["test_auroc"] for r in rows])),
               "f106_circuit": F106_CIRCUIT,
               "exceeds_circuit_every_seed": all(v > F106_CIRCUIT for v in a),
               "mean_at_checkpoints": {
                   str(k): float(np.mean([r["at_checkpoints"][str(k)]["test_auprc"]
                                          for r in rows
                                          if str(k) in r["at_checkpoints"]]))
                   for k in CHECKPOINTS
                   if any(str(k) in r["at_checkpoints"] for r in rows)}}
    doc = {"card": "F252", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A36",
           "paper": "arXiv 2611.27815 v1, Theorem 7 assumption A1",
           "xi": xi(c_example), "step_bound": bound, "grid": list(STEP_GRID),
           "grid_allowed": list(grid), "plateau": PLATEAU, "window": WINDOW,
           "max_steps": MAX_STEPS, "rows": rows, "summary": summary,
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__, list(SEEDS), rid)


def main(argv=None) -> int:
    import json
    doc = run()
    print(json.dumps(doc["summary"]))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
