"""F252 (Sprint 38 Task F): the step bound, the grid filter and the
stopping rule."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f252_trained.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f252_trained as m  # noqa: E402
import f224_riemannian as f224  # noqa: E402

NL = chr(10)


def test_xi_is_one_for_balanced_class_weights():
    assert abs(m.xi(f224.weights(np.array([1] * 295 + [0] * 6000))) - 1) < 1e-12


def test_steps_at_or_above_the_bound_are_dropped():
    assert m.allowed_steps((10.0, 3.0, 1.0, 0.3), 0.5) == (0.3,)
    assert m.allowed_steps((0.5, 0.3), 0.5) == (0.3,)
    with pytest.raises(ValueError, match="no step"):
        m.allowed_steps((10.0, 3.0), 0.5)


def test_the_plateau_rule():
    assert not m.plateaued([1.0 - 1e-3 * i for i in range(30)])
    assert m.plateaued([1.0 - 1e-6 * i for i in range(30)])
    assert not m.plateaued([1.0] * 20)          # too few steps to judge


def test_a_step_inside_the_bound_descends_on_a_small_case():
    rng = np.random.default_rng(0)
    X = rng.random((24, 2))
    y = (X[:, 0] > 0.5).astype(int)
    Psi = f224.encode(X, "A")
    m_steps = m.MAX_STEPS
    try:
        m.MAX_STEPS = 50
        _, losses = m.train_until(Psi, y, 0.3)
    finally:
        m.MAX_STEPS = m_steps
    assert all(losses[i] < losses[i - 1] for i in range(1, len(losses)))


def test_a_run_missing_a_planned_seed_is_not_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "OUT", tmp_path / "f252_x.json")
    monkeypatch.setattr(m, "seed_row", lambda seed, grid: {"seed": 99})
    with pytest.raises(RuntimeError, match="not every seed has a row"):
        m.run()
    assert not (tmp_path / "f252_x.json").exists()


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("    keep = tuple(s for s in grid if s < bound)" + NL,
             "    keep = tuple(grid)" + NL,
             "test_steps_at_or_above_the_bound_are_dropped",
             "a grid step above the bound kept"),
            ("    return len(losses) > window and losses[-window - 1]"
             " - losses[-1] < tol" + NL,
             "    return len(losses) > window" + NL,
             "test_the_plateau_rule", "a stop while the loss still falls"),
            ("    return float(np.sum(np.abs(c)) * op_norm)" + NL,
             "    return float(np.mean(np.abs(c)) * op_norm)" + NL,
             "test_xi_is_one_for_balanced_class_weights",
             "xi taken as a mean")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def test_a_grid_with_no_descending_step_is_refused(monkeypatch):
    monkeypatch.setattr(f224, "train", lambda *a: (None, [0.5, 0.6]))
    with pytest.raises(RuntimeError, match="no allowed step size"):
        m.choose_step(None, None, (0.3, 0.1))


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    raise RuntimeError("no allowed step size lowers the loss")',
             '    return grid[0]',
             'test_a_grid_with_no_descending_step_is_refused'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


def test_training_stops_when_the_loss_does_not_fall(monkeypatch):
    losses = iter([1.0, 0.9, 0.95])
    monkeypatch.setattr(f224, "weights", lambda y: None)
    monkeypatch.setattr(f224, "gradient", lambda *a: None)
    monkeypatch.setattr(f224, "step", lambda U, g, s: U)
    monkeypatch.setattr(f224, "loss", lambda *a: next(losses))
    with pytest.raises(RuntimeError, match="did not fall"):
        m.train_until(np.ones((2, 2)), None, 0.3)


def test_a_step_that_rises_once_is_passed_over(monkeypatch):
    got = {0.3: [1.0, 0.5, 0.6], 0.1: [1.0, 0.9, 0.8]}
    monkeypatch.setattr(f224, "train", lambda P, y, s, n: (None, got[s]))
    assert m.choose_step(None, None, (0.3, 0.1)) == 0.1


def test_a_run_over_the_cap_stops(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "OUT", tmp_path / "f252_x.json")
    monkeypatch.setattr(m, "CAP_S", -1)
    monkeypatch.setattr(m, "seed_row", lambda seed, grid: {"seed": seed})
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run()


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        f224.require_descent(losses[-2:])\n',
             '',
             'test_training_stops_when_the_loss_does_not_fall'),
            ('        if all(ls[i] < ls[i - 1]',
             '        if any(ls[i] < ls[i - 1]',
             'test_a_step_that_rises_once_is_passed_over'),
            ('        f224.require_within_cap(time.perf_counter() - t0, CAP_S)\n',
             '',
             'test_a_run_over_the_cap_stops'),
            ('    if not keep:',
             '    if False:',
             'test_steps_at_or_above_the_bound_are_dropped'),
            ('    if [r["seed"] for r in rows] != list(SEEDS):',
             '    if False:',
             'test_a_run_missing_a_planned_seed_is_not_complete'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
