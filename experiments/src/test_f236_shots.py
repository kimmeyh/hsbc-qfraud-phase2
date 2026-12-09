"""F236 part 2 (Sprint 36 Task I, #168), entry P2-A15: shot noise on
F106's stored circuits. No dataset; zero metered."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

pytest.importorskip("qiskit_aer")

import f106_dequant as g  # noqa: E402
import f236_shots as f  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "f236_shots.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _params(seed=1, n=4):
    p = g.Params(0.1, seed)
    rng = np.random.default_rng(seed)
    p.lam = rng.uniform(-1.5, 1.5, g.N_LAYERS)
    p.rot = rng.uniform(-2, 2, p.rot.shape)
    p.w = rng.uniform(-1, 1, g.N_QUBITS)
    return p, rng.uniform(0, 3, (n, g.N_QUBITS))


def test_exact_counts_give_f106s_expectations():
    p, Phi = _params()
    pr = f.probabilities(p, Phi)
    assert np.allclose(pr.sum(axis=1), 1.0)
    assert np.allclose(f.z_from_counts(pr),
                       g.expectations(g.state(p, Phi)), atol=1e-14)
    assert np.allclose(f.scores_from_z(p, f.z_from_counts(pr)),
                       g.predict(p, Phi), atol=1e-14)


def test_the_sampler_converges_and_repeats():
    p, Phi = _params()
    pr = f.probabilities(p, Phi)
    ze = f.z_from_counts(pr)
    a = f.sample_z(pr, 200_000, np.random.default_rng(3))
    assert np.max(np.abs(a - ze)) < 0.02
    b = f.sample_z(pr, 200_000, np.random.default_rng(3))
    assert np.array_equal(a, b)
    few = f.sample_z(pr, 16, np.random.default_rng(3))
    assert np.all(np.abs(few * 16 - np.round(few * 16)) < 1e-9)


def test_aer_samples_the_same_distribution():
    p, Phi = _params(n=2)
    ze = f.z_from_counts(f.probabilities(p, Phi))
    for k in range(2):
        assert np.max(np.abs(f.aer_z(p, Phi[k], 8192, 42) - ze[k])) \
            <= f.CHECK_TOL


def test_a_wrong_sampler_is_refused():
    z = np.zeros(3)
    assert f.require_sampler("x", z + 0.01, z) == pytest.approx(0.01)
    with pytest.raises(RuntimeError, match="REFUSING: x's <Z>"):
        f.require_sampler("x", z + 0.1, z)


def test_a_run_over_the_cap_is_refused():
    f.require_within_cap(f.CAP_S - 1)
    with pytest.raises(RuntimeError, match="REFUSING: .* over P2-A15"):
        f.require_within_cap(f.CAP_S + 1)


def test_rank_and_sign_flips():
    twins = {"lr": 0.6, "hgb": 0.8}
    assert f.rank(0.7, twins) == 2 and f.rank(0.9, twins) == 1
    assert f.rank(0.5, twins) == 3
    assert f.sign_flips(0.7, 0.55, twins) == ["lr"]
    assert f.sign_flips(0.7, 0.65, twins) == []


def _row(seed, d_auprc=0.0):
    def arm(a, r):
        return {"auprc": a, "rank": r, "recall_at_budget": 0.8,
                "sign_flips": [] if r == 2 else ["lr"]}
    return {"seed": seed, "arms": {
        "exact": arm(0.7, 2), "1024": arm(0.7 + d_auprc, 3),
        "8192": arm(0.7, 2)}}


def test_the_summary_counts_rank_changes_and_flips():
    s = f.summary([_row(42, -0.1), _row(43, -0.1)])
    assert s["1024"]["mean_delta_auprc"] == pytest.approx(-0.1)
    assert s["1024"]["seeds_rank_changed"] == 2
    assert s["1024"]["twin_sign_flips"] == 2
    assert s["8192"]["seeds_rank_changed"] == 0


def test_an_incomplete_run_is_not_marked_complete():
    rows = [_row(s) for s in g.SEEDS]
    assert f.result_doc(rows, 1.0)["complete"] is True
    no_arm = [_row(s) for s in g.SEEDS]
    del no_arm[0]["arms"]["8192"]
    for bad in (rows[:-1], no_arm):
        with pytest.raises(RuntimeError, match="REFUSING: the run is not"):
            f.result_doc(bad, 1.0)


def test_features_that_differ_from_f106s_are_refused(monkeypatch):
    monkeypatch.setattr(g, "prepare", lambda df, s: {"feats": ["V1"]})
    with pytest.raises(RuntimeError, match="the features differ"):
        f.seed_row(None, {"seed": 42, "features": ["V2"]}, 0.0)


def test_each_rule_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("            qc.ry(gate[2], Q - 1 - gate[1])\n",
             "            qc.ry(gate[2], gate[1])\n",
             "test_aer_samples_the_same_distribution",
             "Aer's qubit order not mapped"),
            ("    return z_from_counts(rng.multinomial(shots, probs))\n",
             "    return z_from_counts(rng.multinomial(shots, probs[:, ::-1]))\n",
             "test_the_sampler_converges_and_repeats",
             "the sampler draws the wrong distribution"),
            ("    if d > CHECK_TOL:\n", "    if False:\n",
             "test_a_wrong_sampler_is_refused", "a wrong sampler passed"),
            ("    if elapsed > CAP_S:\n", "    if False:\n",
             "test_a_run_over_the_cap_is_refused", "a run over the cap passed"),
            ("    return 1 + sum(v > circuit_auprc for v in twins.values())\n",
             "    return 1 + sum(v < circuit_auprc for v in twins.values())\n",
             "test_rank_and_sign_flips", "the rank reversed"),
            ("    if seeds != sorted(g.SEEDS) or any(set(r[\"arms\"]) != arms for r in rows):\n",
             "    if False:\n",
             "test_an_incomplete_run_is_not_marked_complete",
             "an incomplete run marked complete"),
            ("    if list(d[\"feats\"]) != rec[\"features\"]:\n",
             "    if False:\n",
             "test_features_that_differ_from_f106s_are_refused",
             "other features passed")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda: run_pytest(f"{THIS}::{node}", ROOT), label)
