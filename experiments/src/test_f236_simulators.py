"""F236 part 1 (Sprint 36 Task I, #168): PennyLane, Qiskit Aer and the
NumPy statevector agree on F106's circuit. No dataset; zero metered."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

pytest.importorskip("pennylane")
pytest.importorskip("qiskit_aer")

import f106_dequant as g  # noqa: E402
import f236_simulators as f  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "f236_simulators.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _params(seed=1):
    p = g.Params(0.1, seed)
    rng = np.random.default_rng(seed)
    p.lam = rng.uniform(-1.5, 1.5, g.N_LAYERS)
    p.rot = rng.uniform(-2, 2, p.rot.shape)
    p.w = rng.uniform(-1, 1, g.N_QUBITS)
    return p, rng.uniform(0, 3, g.N_QUBITS)


@pytest.mark.parametrize("sim", f.SIMULATORS)
def test_each_simulator_agrees_with_numpy(sim):
    for seed in (1, 2, 3):
        p, phi = _params(seed)
        ref = f.state_numpy(p, phi)
        psi = f.state(sim, p, phi)
        assert f.fidelity(psi, ref) >= f.FIDELITY_MIN
        assert abs(f.score(p, psi) - f.score(p, ref)) <= f.SCORE_TOL


def test_the_score_from_a_state_is_f106s():
    p, phi = _params()
    assert f.score(p, f.state_numpy(p, phi)) == pytest.approx(
        float(g.predict(p, phi[None, :])[0]), abs=1e-14)


def test_an_unknown_simulator_is_refused():
    p, phi = _params()
    with pytest.raises(ValueError, match="unknown simulator"):
        f.state("cirq", p, phi)


def test_a_disagreement_is_refused():
    f.require_agree("x", [1.0, 1 - 1e-11], [0.0])
    with pytest.raises(RuntimeError, match="the simulators disagree"):
        f.require_agree("x", [1.0, 1 - 1e-9], [0.0])
    with pytest.raises(RuntimeError, match="a score differs"):
        f.require_agree("x", [1.0], [1e-8])


def test_scores_that_differ_from_the_stored_ones_are_refused():
    a = np.array([0.1, 0.2])
    assert f.require_stored(42, a, a.copy()) == 0.0
    with pytest.raises(RuntimeError, match="differ from the stored"):
        f.require_stored(42, a, a + 1e-9)
    with pytest.raises(RuntimeError, match="stored"):
        f.require_stored(42, a, np.zeros(3))


def _row(seed):
    sim = {"min_fidelity": 1.0, "max_score_diff": 0.0,
           "seconds_per_row": 0.01}
    return {"seed": seed, **{s: dict(sim) for s in f.SIMULATORS}}


def test_an_incomplete_run_is_not_marked_complete():
    rows = [_row(s) for s in g.SEEDS]
    assert f.result_doc(rows, 1.0)["complete"] is True
    missing_sim = [_row(s) for s in g.SEEDS]
    del missing_sim[0]["qiskit_aer"]
    for bad in (rows[:-1], rows + [_row(g.SEEDS[0])], missing_sim):
        with pytest.raises(RuntimeError, match="REFUSING: the run is not"):
            f.result_doc(bad, 1.0)


def test_features_that_differ_from_f106s_are_refused(monkeypatch):
    monkeypatch.setattr(g, "prepare", lambda df, s: {"feats": ["V1", "V2"]})
    with pytest.raises(RuntimeError, match="the features differ"):
        f.seed_row(None, {"seed": 42, "features": ["V1", "V3"]})


def test_each_rule_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("        out += [(\"zz\", q, (q + 1) % Q, 2.0 * float(params.lam[layer]))\n",
             "        out += [(\"zz\", q, (q + 1) % Q, 1.0 * float(params.lam[layer]))\n",
             "test_each_simulator_agrees_with_numpy", "the ZZ angle halved"),
            ("            qc.ry(gate[2], Q - 1 - gate[1])\n",
             "            qc.ry(gate[2], gate[1])\n",
             "test_each_simulator_agrees_with_numpy",
             "Qiskit's qubit order not mapped"),
            ("    if min(fids) < FIDELITY_MIN:\n", "    if False:\n",
             "test_a_disagreement_is_refused", "a low fidelity passed"),
            ("    if max(diffs) > SCORE_TOL:\n", "    if False:\n",
             "test_a_disagreement_is_refused", "a score difference passed"),
            ("    if d > STORED_TOL:\n", "    if False:\n",
             "test_scores_that_differ_from_the_stored_ones_are_refused",
             "stored scores not reproduced"),
            ("    if p.shape != stored.shape:\n", "    if False:\n",
             "test_scores_that_differ_from_the_stored_ones_are_refused",
             "a shape mismatch passed"),
            ("    if seeds != sorted(g.SEEDS) or any(s not in r for r in rows\n",
             "    if False and any(s not in r for r in rows\n",
             "test_an_incomplete_run_is_not_marked_complete",
             "an incomplete run marked complete"),
            ("    if list(d[\"feats\"]) != rec[\"features\"]:\n",
             "    if False:\n",
             "test_features_that_differ_from_f106s_are_refused",
             "other features passed")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda: run_pytest(f"{THIS}::{node}", ROOT), label)
