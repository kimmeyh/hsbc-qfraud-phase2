"""F231 (Sprint 37 Task I): the window refusal, the cap and the averaged
problem of `f231_windows.py`, on built data; each refusal with a red
proof."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f231_windows.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f231_windows as f231  # noqa: E402


def test_the_module_windows_end_before_the_scored_month():
    f231.require_windows_before(f231.WINDOWS, f231.SCORED[0])
    assert f231.CONTROL in f231.WINDOWS


def test_a_window_into_the_scored_month_is_refused():
    with pytest.raises(RuntimeError, match="reach into the scored days"):
        f231.require_windows_before([(120, 151)], 150)


def test_a_run_over_the_cap_is_refused():
    with pytest.raises(RuntimeError, match="over the"):
        f231.require_within_cap(f231.CAP_S + 1)


def _data():
    rng = np.random.default_rng(0)
    H = rng.choice([-1.0, 1.0], size=(5, 300))
    y = rng.choice([-1, 1], size=300)
    day = np.repeat([95, 110, 125, 140], 75)
    return H, y, day


def test_one_window_is_the_plain_problem():
    import exp3_controls as ec
    H, y, day = _data()
    J, C = f231.averaged_problem(H, y, day, [(120, 150)])
    sel = day >= 120
    J0, C0 = ec.problem(H[:, sel], y[sel], f231.LAM)
    assert np.allclose(J, J0) and np.allclose(C, C0)


def test_the_average_is_equal_weight():
    H, y, day = _data()
    J, C = f231.averaged_problem(H, y, day, [(90, 120), (120, 150)])
    Ja, Ca = f231.averaged_problem(H, y, day, [(90, 120)])
    Jb, Cb = f231.averaged_problem(H, y, day, [(120, 150)])
    assert np.allclose(J, (Ja + Jb) / 2) and np.allclose(C, (Ca + Cb) / 2)


def test_an_empty_window_is_refused():
    H, y, day = _data()
    with pytest.raises(RuntimeError, match="holds no rows"):
        f231.averaged_problem(H, y, day, [(10, 20)])


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_window_refusal_can_fail():
    _proof("    late = [w for w in windows if w[1] > scored_start]",
           "    late = []", "test_a_window_into_the_scored_month_is_refused",
           "a window into the scored month accepted")


def test_the_cap_refusal_can_fail():
    _proof("    if elapsed_s > cap_s:", "    if False:",
           "test_a_run_over_the_cap_is_refused", "a run over the cap accepted")
