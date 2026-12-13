"""F205, F204 and F206 (Sprint 37 Tasks B, L and M): the refusals, the
capture of the proxy lane's own problem and the reading of the device's
samples in `f157_device_lanes.py`; each refusal with a red proof. Nothing
here sends: a metered call from a test process is refused."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f157_device_lanes.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f157_device_lanes as lanes  # noqa: E402


def test_an_unknown_card_is_refused():
    with pytest.raises(RuntimeError, match="is not one of"):
        lanes.require_card("F999")


def test_a_different_problem_is_refused():
    J, C = np.eye(2), np.ones(2)
    import device_store
    lanes.require_same_problem(J, C, device_store.problem_sha256((J, C)))
    lanes.require_same_problem(J, C, None)
    with pytest.raises(RuntimeError, match="is not the dry run"):
        lanes.require_same_problem(J, C, "0" * 64)


def test_a_failed_screen_is_refused():
    lanes.require_screen({"pass": True})
    with pytest.raises(RuntimeError, match="resolution screen fails"):
        lanes.require_screen({"pass": False})


def test_a_problem_that_does_not_reproduce_the_lane_is_refused():
    lanes.require_reproduces(0.5, 0.5)
    with pytest.raises(RuntimeError, match="not the lane's problem"):
        lanes.require_reproduces(0.5, 0.5001)


def test_the_capture_records_the_lane_problem_and_returns_exact():
    import qubo_proxy as qp
    rng = np.random.default_rng(0)
    H = rng.choice([-1.0, 1.0], size=(4, 50))
    y = rng.choice([-1, 1], size=50)
    lam = qp.LAMBDA_MULT * len(y)
    store: list = []
    with lanes.capturing(store):
        w = qp.solve_simplex_qp(H, y, lam)
    J, C = qp.hamiltonian(H, y, lam)
    assert len(store) == 1
    assert np.allclose(store[0]["J"], J / 50) and np.allclose(store[0]["C"], C / 50)
    assert np.allclose(w, store[0]["w_exact"])
    assert qp.solve_simplex_qp.__name__ == "solve_simplex_qp"   # restored


def test_the_capture_returns_the_solver_weights():
    import qubo_proxy as qp
    rng = np.random.default_rng(1)
    H = rng.choice([-1.0, 1.0], size=(3, 20))
    y = rng.choice([-1, 1], size=20)
    with lanes.capturing([], solver=lambda rec: np.array([1.0, 0.0, 0.0])):
        w = qp.solve_simplex_qp(H, y, 40.0)
    assert np.allclose(w, [1.0, 0.0, 0.0])


def test_the_best_sample_is_projected_and_lowest():
    J = np.array([[2.0, 0.0], [0.0, 1.0]])
    C = np.array([0.0, 0.0])
    resp = {"results": {"solutions": [[0.5, 0.5], [0.2, 0.8], [-0.1, 1.1]]}}
    b = lanes.best_sample(J, C, resp)
    assert np.isclose(b["w"].sum(), 1.0) and (b["w"] >= 0).all()
    assert b["objectives"][b["best"]] == min(b["objectives"])


def test_a_response_with_no_samples_is_refused():
    with pytest.raises(RuntimeError, match="no samples"):
        lanes.best_sample(np.eye(2), np.ones(2), {"results": {"solutions": []}})


def test_the_block_quote_counts_every_seed():
    b = lanes.block_quote({"ulb": 833})
    assert b["calls"] == len(lanes.SEEDS)
    assert b["quote_low_s"] <= b["quote_high_s"]


def test_a_send_from_a_test_process_is_refused():
    with pytest.raises(RuntimeError, match="REFUSING"):
        lanes.send("F204", "ulb_42", np.eye(2), np.ones(2), "x", 2, None,
                   lambda row: None)


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_problem_refusal_can_fail():
    _proof("    if sha != sha_dry:", "    if False:",
           "test_a_different_problem_is_refused", "a different problem sent")


def test_the_screen_refusal_can_fail():
    _proof('    if not screen.get("pass"):', "    if False:",
           "test_a_failed_screen_is_refused", "a failed screen sent")


def test_the_reproduce_refusal_can_fail():
    _proof("    if not abs(exact - stored) <= tol:", "    if False:",
           "test_a_problem_that_does_not_reproduce_the_lane_is_refused",
           "a problem that is not the lane's accepted")


def test_only_f204_reports_the_screen_and_the_others_enforce_it():
    """P2-A29: F204 sends a unit that fails the screen and stores the
    screen; F205 and F206 still refuse it; an unnamed rule is refused."""
    bad = {"pass": False}
    assert lanes.screen_gate(lanes.CARDS["F204"], bad) is bad
    for card in ("F205", "F206"):
        with pytest.raises(RuntimeError, match="screen fails"):
            lanes.screen_gate(lanes.CARDS[card], bad)
    with pytest.raises(RuntimeError, match="neither"):
        lanes.screen_gate({}, bad)


def test_the_screen_rule_can_fail():
    _proof('    if mode == "enforce":', "    if False:",
           "test_only_f204_reports_the_screen_and_the_others_enforce_it",
           "an enforcing card sent a unit that fails the screen")
