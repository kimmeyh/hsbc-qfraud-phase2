"""F224 (Sprint 37 Task H): the Riemannian update of `f224_riemannian.py`
against a finite difference, descent on a small case, the circuit's step
against the exact update, and the refusals; each with a red proof."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f224_riemannian.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f224_riemannian as f224  # noqa: E402

N = 2                      # features; 3 qubits with the label qubit


def _small(seed: int = 0, rows: int = 12):
    rng = np.random.default_rng(seed)
    X = rng.random((rows, N))
    y = (X[:, 0] + 0.3 * rng.standard_normal(rows) > 0.5).astype(int)
    y[0], y[1] = 0, 1
    return X, y


def test_encoding_is_normalized_and_matches_kron():
    X, _ = _small()
    Psi = f224.encode(X, "A")
    assert np.allclose(np.linalg.norm(Psi, axis=0), 1.0)
    x = X[0]
    q = [np.array([np.cos(np.pi * v / 2), np.sin(np.pi * v / 2)]) for v in x]
    want = np.kron(np.kron(q[0], q[1]), np.array([1, 1]) / np.sqrt(2))
    assert np.allclose(Psi[:, 0], want)
    assert np.allclose(np.linalg.norm(f224.encode(X, "B"), axis=0), 1.0)


def test_the_gradient_matches_a_finite_difference():
    """dL/ds of L(exp(-s G) U) at s = 0 is -||G||^2 (descent)."""
    from scipy.linalg import expm
    X, y = _small()
    Psi = f224.encode(X, "A")
    c = f224.weights(y)
    rng = np.random.default_rng(1)
    M = rng.standard_normal((8, 8)) + 1j * rng.standard_normal((8, 8))
    U = expm(0.3 * (M - M.conj().T))
    G = f224.gradient(U, Psi, y, c)
    assert np.allclose(G, -G.conj().T)                 # anti-Hermitian
    h = 1e-6
    fd = (f224.loss(expm(-h * G) @ U, Psi, y, c)
          - f224.loss(expm(h * G) @ U, Psi, y, c)) / (2 * h)
    assert fd == pytest.approx(-np.linalg.norm(G) ** 2, rel=1e-4)


def test_the_loss_falls_at_every_step_of_a_small_case():
    X, y = _small()
    _, losses = f224.train(f224.encode(X, "A"), y, 0.3, 20)
    f224.require_descent(losses)
    assert losses[-1] < losses[0]


def test_a_rising_loss_is_refused():
    with pytest.raises(RuntimeError, match="did not fall"):
        f224.require_descent([1.0, 0.9, 0.95])


def test_a_run_over_the_cap_is_refused():
    with pytest.raises(RuntimeError, match="over the"):
        f224.require_within_cap(f224.CAP_S + 1)


def test_the_circuit_step_approaches_the_exact_update():
    """One step as a circuit against the exact exp(-s G); the product
    formula's error falls as the step shrinks."""
    X, y = _small(rows=4)
    fid = []
    for s in (0.2, 0.02):
        qc = f224.circuit_unitary(X, y, s, 1, n_feat=N)
        ex = f224.exact_unitary(X, y, s, 1, n_feat=N) @ f224.encode(X[:1], "A")[:, 0]
        got = f224.circuit_state(qc, X[0], n_feat=N)
        fid.append(abs(np.vdot(ex, got)) ** 2)
    assert fid[1] > 1 - 1e-4
    assert 1 - fid[1] < 1 - fid[0]


def test_the_scores_are_label_one_probabilities():
    X, y = _small()
    U, _ = f224.train(f224.encode(X, "A"), y, 0.3, 5)
    p = f224.scores(U, X, "A")
    assert np.all((p >= 0) & (p <= 1))
    p0 = f224.scores(np.eye(8, dtype=complex), X, "A")
    assert np.allclose(p0, 0.5)                    # |+> on the label qubit


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_sign_check_can_fail():
    _proof("    return (OPhi * c) @ Phi.conj().T - (Phi * c) @ OPhi.conj().T",
           "    return (Phi * c) @ OPhi.conj().T - (OPhi * c) @ Phi.conj().T",
           "test_the_gradient_matches_a_finite_difference",
           "the ascending sign accepted")


def test_the_descent_refusal_can_fail():
    _proof("    bad = [i for i in range(1, len(losses)) if not losses[i] < losses[i - 1]]",
           "    bad = []", "test_a_rising_loss_is_refused",
           "a rising loss accepted")


def test_the_cap_refusal_can_fail():
    _proof("    if elapsed_s > cap_s:", "    if False:",
           "test_a_run_over_the_cap_is_refused", "a run over the cap accepted")


# ------------------------------------------------ the run paths' refusals
def test_an_unknown_encoding_is_refused():
    with pytest.raises(ValueError, match="C"):
        f224.encode(np.zeros((1, 2)), "C")


def test_a_grid_with_no_falling_step_is_refused(monkeypatch):
    monkeypatch.setattr(f224, "train", lambda Psi, y, s, steps: (None, [1.0, 2.0]))
    with pytest.raises(RuntimeError, match="no step size in the grid lowers the loss"):
        f224.choose_step(None, None)


def test_a_run_missing_part_2_rows_is_refused(monkeypatch):
    """Part 1 runs in full and part 2 returns nothing: `run` refuses. The
    seeds' rows, F157's lanes, part 2 and provenance are stand-ins."""
    import provenance
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    monkeypatch.setattr(f224, "SEEDS", (42,))
    Xtr, ytr = np.zeros((8, f224.N_FEAT)), np.array([1, 0] * 4)

    def seed_rows(seed, s):
        return ([{"seed": seed, "encoding": e, "test_auprc": 0.1, "test_auroc": 0.5,
                  "loss_fell_every_step": True} for e in f224.ENCODINGS],
                1.0, (Xtr, ytr))
    monkeypatch.setattr(f224, "seed_rows", seed_rows)
    monkeypatch.setattr(f224, "f157_lanes", lambda seed: {"proxy": 0.1})
    monkeypatch.setattr(f224, "part2", lambda X, y, s: [])
    with pytest.raises(RuntimeError, match="2 part-1 rows and 0 part-2 rows"):
        f224.run()
