"""F224 (Sprint 37 Task H, #181): Riemannian, measurement-free QML on
encoded IEEE-CIS rows, simulated exactly.

The entry is P2-A22 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed (4cdd489) before this module and before any run.

Learning question (P2-A10): does training over the whole unitary group,
with no circuit shape chosen, learn more than F106's circuit and its
twins on the same 8 features and rows (F157)? Part 2: how fast does the
compiled depth grow with the number of steps?

Model: 8 feature qubits, `RY(pi x_j)` (encoding A; B adds a ring of
`RZZ(pi x_j x_{j+1})`), and a label qubit in |+>: 9 qubits, 512
dimensions. A unitary U, from U = I, scores a row by the probability that
the label qubit reads 1. Loss L(U) = sum_i c_i <psi_i|U' O_i U|psi_i>,
O_i the projector on the wrong label, c_i = 1 / (2 n_class).

Step: U <- exp(-s G) U with G = sum_i c_i [O_i, A_i], A_i = U rho_i U'
(the entry's order). Then dL/ds at s = 0 is -||G||_F^2, so the loss
falls for a small enough s. The finite-difference test
(`test_the_gradient_matches_a_finite_difference`) fixes the sign.

Qubit order: qubit 0 is the most significant bit, the label qubit the
least (index = 2 * feature_bits + label).

    <venv python> experiments/phase2/src/f224_riemannian.py

Simulated, zero metered. Writes `experiments/phase2/results/f224_riemannian.json`.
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
OUT = ROOT / "experiments" / "phase2" / "results" / "f224_riemannian.json"
SEEDS = (42, 43, 44, 45, 46)
N_FEAT = 8
STEPS = 60
STEP_GRID = (1.0, 0.3, 0.1, 0.03)
PROBE_STEPS = 5
ENCODINGS = ("A", "B")
CHUNK = 8192
CAP_S = 2 * 3600
BATCHES = (4, 8)
KS = (1, 2)
SHOTS = 8192


# ------------------------------------------------------------- refusals
def require_within_cap(elapsed_s: float, cap_s: float = CAP_S) -> None:
    if elapsed_s > cap_s:
        raise RuntimeError(f"run time {elapsed_s:.0f} s is over the {cap_s} s cap")


def require_descent(losses) -> None:
    """The loss falls at every step (the paper's Theorem 2 claim, checked)."""
    bad = [i for i in range(1, len(losses)) if not losses[i] < losses[i - 1]]
    if bad:
        raise RuntimeError(f"the loss did not fall at step(s) {bad[:5]}")


# ------------------------------------------------------------- encoding
def scale(train: np.ndarray, X: np.ndarray) -> np.ndarray:
    lo, hi = train.min(axis=0), train.max(axis=0)
    span = np.where(hi > lo, hi - lo, 1.0)
    return np.clip((X - lo) / span, 0.0, 1.0)


def encode(x: np.ndarray, encoding: str = "A") -> np.ndarray:
    """Rows x (N, n) in [0, 1] to states (2**(n+1), N)."""
    x = np.atleast_2d(x)
    N, n = x.shape
    amp = np.ones((N, 1))
    for j in range(n):
        q = np.stack([np.cos(np.pi * x[:, j] / 2), np.sin(np.pi * x[:, j] / 2)], 1)
        amp = (amp[:, :, None] * q[:, None, :]).reshape(N, -1)
    amp = amp.astype(np.complex128)
    if encoding == "B":
        bits = (np.arange(2 ** n)[:, None] >> (n - 1 - np.arange(n))) & 1
        z = 1 - 2 * bits                                   # (2**n, n)
        theta = np.pi * x[:, :, None] * np.roll(x, -1, axis=1)[:, :, None]
        zz = (z * np.roll(z, -1, axis=1)).T                # (n, 2**n)
        phase = np.exp(-0.5j * (theta[:, :, 0] @ zz))      # (N, 2**n)
        amp = amp * phase
    elif encoding != "A":
        raise ValueError(encoding)
    plus = np.array([1.0, 1.0]) / np.sqrt(2)
    return (amp[:, :, None] * plus[None, None, :]).reshape(N, -1).T


def label_bit(dim: int) -> np.ndarray:
    return np.arange(dim) % 2


def weights(y: np.ndarray) -> np.ndarray:
    n1, n0 = max(1, int(y.sum())), max(1, int((1 - y).sum()))
    return np.where(y == 1, 1 / (2 * n1), 1 / (2 * n0))


def wrong(Phi: np.ndarray, y: np.ndarray) -> np.ndarray:
    """O_i applied to each column: keep the amplitudes of the wrong label."""
    lb = label_bit(Phi.shape[0])[:, None]
    return Phi * (lb != y[None, :])


# --------------------------------------------------------------- model
def loss(U, Psi, y, c) -> float:
    Phi = U @ Psi
    return float(np.sum(c * np.sum(np.abs(wrong(Phi, y)) ** 2, axis=0)))


def gradient(U, Psi, y, c) -> np.ndarray:
    """G = sum_i c_i [O_i, A_i], A_i = U rho_i U' (the entry's order)."""
    Phi = U @ Psi
    OPhi = wrong(Phi, y)
    return (OPhi * c) @ Phi.conj().T - (Phi * c) @ OPhi.conj().T


def step(U, G, s: float):
    from scipy.linalg import expm
    return expm(-s * G) @ U


def train(Psi, y, s: float, steps: int):
    c = weights(y)
    U = np.eye(Psi.shape[0], dtype=np.complex128)
    losses = [loss(U, Psi, y, c)]
    for _ in range(steps):
        U = step(U, gradient(U, Psi, y, c), s)
        losses.append(loss(U, Psi, y, c))
    return U, losses


def choose_step(Psi, y) -> float:
    """The largest s in STEP_GRID whose loss falls on each probe step."""
    for s in STEP_GRID:
        _, ls = train(Psi, y, s, PROBE_STEPS)
        if all(ls[i] < ls[i - 1] for i in range(1, len(ls))):
            return s
    raise RuntimeError("no step size in the grid lowers the loss")


def scores(U, Xs, encoding: str) -> np.ndarray:
    out = []
    lb = label_bit(U.shape[0])[:, None] == 1
    for a in range(0, len(Xs), CHUNK):
        Phi = U @ encode(Xs[a:a + CHUNK], encoding)
        out.append(np.sum(np.abs(Phi * lb) ** 2, axis=0))
    return np.concatenate(out)


# ------------------------------------------------- part 2: the circuits
def _q(j: int, n: int) -> int:
    """Our qubit j (0 most significant) as Qiskit's index."""
    return n - 1 - j


def encoder(x, n_feat: int = N_FEAT):
    from qiskit import QuantumCircuit
    n = n_feat + 1
    qc = QuantumCircuit(n)
    for j in range(n_feat):
        qc.ry(np.pi * float(x[j]), _q(j, n))
    qc.h(_q(n_feat, n))
    return qc


def rho_oracle(x, t: float, inner=None, n_feat: int = N_FEAT):
    """exp(-i t U rho U') with rho the encoded state of x and U the circuit
    `inner` (None for I): U V (I + (e^-it - 1)|0><0|) V' U'."""
    from qiskit import QuantumCircuit
    n = n_feat + 1
    V = encoder(x, n_feat)
    qc = QuantumCircuit(n)
    if inner is not None:
        qc.compose(inner.inverse(), inplace=True)
    qc.compose(V.inverse(), inplace=True)
    qc.x(range(n))
    qc.mcp(-t, list(range(1, n)), 0)
    qc.x(range(n))
    qc.compose(V, inplace=True)
    if inner is not None:
        qc.compose(inner, inplace=True)
    return qc


def label_oracle(y: int, t: float, n_feat: int = N_FEAT):
    """exp(-i t O) with O the projector on the wrong label (1 - y)."""
    from qiskit import QuantumCircuit
    n = n_feat + 1
    qc = QuantumCircuit(n)
    lq = _q(n_feat, n)
    if y == 1:                       # wrong label is 0
        qc.x(lq)
        qc.p(-t, lq)
        qc.x(lq)
    else:
        qc.p(-t, lq)
    return qc


def step_circuit(X, y, s: float, inner=None, n_feat: int = N_FEAT):
    """One step exp(-s G), G = sum c_i [O_i, A_i], by the group commutator
    e^{iaO} e^{iaA} e^{-iaO} e^{-iaA} = exp(a^2 [A, O]) + O(a^3) per row
    (e^X e^Y e^-X e^-Y = e^[X,Y] + ..., X = iaO, Y = iaA), which is
    exp(-s c_i [O, A]) with a = sqrt(s c_i); rows multiplied in order
    (a first-order product)."""
    from qiskit import QuantumCircuit
    c = weights(np.asarray(y))
    qc = QuantumCircuit(n_feat + 1)
    for xi, yi, ci in zip(X, y, c):
        a = float(np.sqrt(s * ci))
        # rightmost factor first: e^{-iaA}, e^{-iaO}, e^{iaA}, e^{iaO};
        # each oracle(t) is exp(-i t .), so e^{+ia.} is oracle(-a)
        qc.compose(rho_oracle(xi, a, inner, n_feat), inplace=True)
        qc.compose(label_oracle(int(yi), a, n_feat), inplace=True)
        qc.compose(rho_oracle(xi, -a, inner, n_feat), inplace=True)
        qc.compose(label_oracle(int(yi), -a, n_feat), inplace=True)
    return qc


def circuit_unitary(X, y, s: float, k: int, n_feat: int = N_FEAT):
    """U_k as a circuit: U_j = W_j U_{j-1}, W_j's oracles nesting U_{j-1}."""
    U = None
    for _ in range(k):
        W = step_circuit(X, y, s, U, n_feat)
        if U is not None:
            W = U.compose(W)
        U = W
    return U


def exact_unitary(X, y, s: float, k: int, n_feat: int = N_FEAT) -> np.ndarray:
    Psi = encode(np.asarray(X), "A")
    y = np.asarray(y)
    c = weights(y)
    U = np.eye(2 ** (n_feat + 1), dtype=np.complex128)
    for _ in range(k):
        U = step(U, gradient(U, Psi, y, c), s)
    return U


def circuit_state(qc, x0, n_feat: int = N_FEAT) -> np.ndarray:
    """The circuit applied to x0's encoded state. Our qubit j is Qiskit's
    n-1-j, and both indexes put it at bit n-1-j, so no reordering."""
    from qiskit.quantum_info import Statevector
    return Statevector(encoder(x0, n_feat).compose(qc)).data


def part2(Xb, yb, s: float) -> list[dict]:
    from qiskit import transpile
    out = []
    for b in BATCHES:
        X, y = Xb[:b], yb[:b]
        for k in KS:
            t0 = time.perf_counter()
            qc = circuit_unitary(X, y, s, k)
            t = transpile(qc, basis_gates=["cx", "rz", "sx", "x"], optimization_level=1)
            ops = t.count_ops()
            ex = exact_unitary(X, y, s, k) @ encode(X[:1], "A")[:, 0]
            got = circuit_state(qc, X[0])
            row = {"batch": b, "k": k, "gates": int(sum(ops.values())),
                   "cx": int(ops.get("cx", 0)), "depth": int(t.depth()),
                   "fidelity_to_exact": float(abs(np.vdot(ex, got)) ** 2),
                   "seconds": round(time.perf_counter() - t0, 2)}
            if b == BATCHES[0] and k == 1:
                row["shots"] = shot_pass(qc, X[0], ex)
            out.append(row)
            print("part2", row, flush=True)
    return out


def shot_pass(qc, x0, exact_state) -> dict:
    from qiskit import ClassicalRegister, transpile
    from qiskit_aer import AerSimulator
    n = N_FEAT + 1
    full = encoder(x0).compose(qc)
    full.add_register(ClassicalRegister(1))
    full.measure(_q(N_FEAT, n), 0)
    sim = AerSimulator(seed_simulator=42)
    counts = sim.run(transpile(full, sim), shots=SHOTS).result().get_counts()
    p_hat = counts.get("1", 0) / SHOTS
    p = float(np.sum(np.abs(exact_state[label_bit(2 ** n) == 1]) ** 2))
    return {"shots": SHOTS, "p_label1_exact": p, "p_label1_shots": p_hat,
            "abs_diff": abs(p_hat - p), "standard_error": float(np.sqrt(p * (1 - p) / SHOTS))}


# ----------------------------------------------------------------- run
def seed_rows(seed: int, step_s: float | None) -> tuple:
    import f157_qnn_ieee as f157
    import outcome_record as orec
    from sklearn.metrics import average_precision_score, balanced_accuracy_score, roc_auc_score
    d = f157.prepare(seed)
    b = f157.fold()
    med = b["Xtr"].median()
    A = b["Xtr"].fillna(med).fillna(0.0)[d["feats"]].to_numpy(np.float64)[d["rows"]]
    Te = b["Xev"].fillna(med).fillna(0.0)[d["feats"]].to_numpy(np.float64)
    Xtr, Xte = scale(A, A), scale(A, Te)
    ytr, yte = d["ytr"].astype(int), d["yte"].astype(int)
    rows = []
    for enc in ENCODINGS:
        Psi = encode(Xtr, enc)
        if step_s is None:
            step_s = choose_step(Psi, ytr)
        t0 = time.perf_counter()
        U, losses = train(Psi, ytr, step_s, STEPS)
        p = scores(U, Xte, enc)
        rows.append({"seed": seed, "encoding": enc, "step": step_s,
                     "train_loss": [round(v, 6) for v in losses],
                     "loss_fell_every_step": all(losses[i] < losses[i - 1]
                                                for i in range(1, len(losses))),
                     "test_auroc": float(roc_auc_score(yte, p)),
                     "test_auprc": float(average_precision_score(yte, p)),
                     "balanced_accuracy_at_half": float(balanced_accuracy_score(yte, p > 0.5)),
                     "outcome": orec.record(f"f224_{enc}", seed, yte, p),
                     "seconds": round(time.perf_counter() - t0, 1)})
        print(seed, enc, step_s, round(rows[-1]["test_auprc"], 4),
              round(rows[-1]["test_auroc"], 4), rows[-1]["seconds"], flush=True)
    return rows, step_s, (Xtr, ytr)


def f157_lanes(seed: int) -> dict:
    import json
    import f157_qnn_ieee as f157
    d = json.loads(f157.OUT.read_text(encoding="utf-8"))
    r = next(x for x in d["rows"] if x["seed"] == seed)
    return {k: v["auprc"] for k, v in r["lanes"].items()}


def run(replace: str | None = None) -> dict:
    import provenance
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    rows, s, keep = [], None, None
    for seed in SEEDS:
        r, s, data = seed_rows(seed, s)
        rows += r
        keep = keep or data
        require_within_cap(time.perf_counter() - t0)
    beside = {seed: f157_lanes(seed) for seed in SEEDS}
    summary = {}
    for enc in ENCODINGS:
        a = [r["test_auprc"] for r in rows if r["encoding"] == enc]
        summary[enc] = {"mean_test_auprc": float(np.mean(a)),
                        "mean_test_auroc": float(np.mean([r["test_auroc"] for r in rows
                                                          if r["encoding"] == enc])),
                        "every_loss_fell": all(r["loss_fell_every_step"] for r in rows
                                               if r["encoding"] == enc)}
    lanes = sorted(next(iter(beside.values())))
    summary["f157_mean_test_auprc_same_seeds"] = {
        k: float(np.mean([beside[s_][k] for s_ in SEEDS])) for k in lanes}
    Xtr, ytr = keep
    pos, neg = np.flatnonzero(ytr == 1)[:4], np.flatnonzero(ytr == 0)[:4]
    pick = np.array([pos[0], neg[0], pos[1], neg[1], pos[2], neg[2], pos[3], neg[3]])
    p2 = part2(Xtr[pick], ytr[pick], s)
    require_within_cap(time.perf_counter() - t0)
    if len(rows) != len(SEEDS) * len(ENCODINGS) or len(p2) != len(BATCHES) * len(KS):
        raise RuntimeError(f"{len(rows)} part-1 rows and {len(p2)} part-2 rows; "
                           "the plan did not run in full")
    doc = {"card": "F224", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ieee_cis", "label": "exploratory",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A22",
           "sign": "G = sum c_i [O_i, U rho_i U'], the entry's order",
           "steps": STEPS, "step_size": s, "rows": rows,
           "f157_lanes_per_seed": {str(k): v for k, v in beside.items()},
           "summary": summary, "part2": p2,
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__, list(SEEDS), rid, replace=replace)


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
