"""The emulator's integer mode (F25 part 1, Sprint 35 Task C, #149).

Amendment P2-A11: a model of the integer solver's grid and 200:1
resolution, 8 samples, each a local search; tested against exact
enumeration of the grid. Every refusal is a named `require_*` function
(or a check inside one) with its own test, and each test has a red proof
that removes the refusal (Sprint 34 i1). Synthetic problems only: zero
metered, no dataset.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import dirac3_emulator as em      # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "dirac3_emulator.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _problem(n: int, seed: int):
    """A small non-convex integer problem: a random symmetric J, so local
    minima exist and a search can miss the optimum."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n, n))
    J = (A + A.T) / 2.0
    C = rng.normal(size=n) * 2.0
    return J, C


CASES = [(n, u, s) for n, u in ((5, 3), (4, 15)) for s in range(10)]


@pytest.mark.parametrize("n,u,seed", CASES)
def test_best_of_eight_reaches_the_exact_integer_optimum(n, u, seed):
    """The search check of P2-A11's first learning question, on the
    problem the search sees (rounded at R = 200)."""
    J, C = _problem(n, seed)
    upper = np.full(n, u)
    Jq, Cq, _ = em.round_shared(J, C)
    ex = em.exact_integer(Jq, Cq, upper)
    out = em.solve_integer(J, C, upper, num_samples=8, seed=seed)
    assert min(out["energies_rounded"]) == pytest.approx(ex["energy"], abs=1e-9)


def test_each_sample_is_a_local_minimum():
    J, C = _problem(6, 1)
    upper = np.full(6, 7)
    Jq, Cq, _ = em.round_shared(J, C)
    out = em.solve_integer(J, C, upper, num_samples=8, seed=1)
    for x in out["solutions"]:
        x = np.array(x)
        e = em.integer_energy(Jq, Cq, x)
        for i in range(6):
            for d in (-1, 1):
                y = x.copy()
                y[i] += d
                if 0 <= y[i] <= 7:
                    assert em.integer_energy(Jq, Cq, y) >= e - 1e-12


def test_energies_are_reported_on_the_true_problem():
    J, C = _problem(5, 2)
    out = em.solve_integer(J, C, np.full(5, 3), seed=2)
    for x, e in zip(out["solutions"], out["energies"]):
        assert e == pytest.approx(em.integer_energy(J, C, x))
    assert len(out["solutions"]) == 8
    assert out["emulated"]["level_budget"] == 20


def test_rounding_is_f188s_rule():
    """One shared step for J and C, as `f188_rounding.rounded`: the
    integer mode sees the problem F188 scored."""
    import f188_rounding as f188
    J, C = _problem(7, 4)
    a = em.round_shared(J, C, 200.0)
    b = f188.rounded(J, C, 200.0)
    for x, y in zip(a, b):
        assert np.array_equal(np.asarray(x), np.asarray(y))


def test_the_integer_check_is_not_met_by_a_continuous_answer():
    """Reference where the check must fire (plan 3.2.2.1): the box-
    constrained continuous minimizer is off the grid and below the integer
    optimum, so matching the integer optimum is a real test."""
    from scipy.optimize import minimize
    J, C = _problem(4, 0)
    J = J + 4.0 * np.eye(4)                 # convex, so the minimizer is unique
    upper = np.full(4, 15)
    ex = em.exact_integer(J, C, upper)
    r = minimize(lambda x: x @ J @ x + C @ x, np.full(4, 1.0),
                 bounds=[(0, 15)] * 4)
    assert not np.allclose(r.x, np.round(r.x), atol=1e-3)
    assert r.fun < ex["energy"] - 1e-6


# ------------------------------------------------------------ the refusals

def test_a_j_of_the_wrong_shape_is_refused():
    with pytest.raises(ValueError, match="J is"):
        em.require_integer_problem(np.eye(3), np.ones(4), np.full(4, 3))


def test_an_upper_of_the_wrong_shape_is_refused():
    with pytest.raises(ValueError, match="upper is"):
        em.require_integer_problem(np.eye(4), np.ones(4), np.full(3, 3))


def test_an_upper_bound_below_one_is_refused():
    with pytest.raises(ValueError, match="integer of at least 1"):
        em.require_integer_problem(np.eye(3), np.ones(3), np.array([3, 0, 3]))


def test_a_fractional_upper_bound_is_refused():
    with pytest.raises(ValueError, match="integer of at least 1"):
        em.require_integer_problem(np.eye(3), np.ones(3), np.array([3, 2.5, 3]))


def test_an_asymmetric_j_is_refused():
    J = np.eye(3)
    J[0, 1] = 1.0
    with pytest.raises(ValueError, match="not symmetric"):
        em.require_integer_problem(J, np.ones(3), np.full(3, 3))


def test_a_non_finite_coefficient_is_refused():
    with pytest.raises(ValueError, match="non-finite"):
        em.require_integer_problem(np.eye(3), np.array([1.0, np.nan, 1.0]),
                                   np.full(3, 3))
    J = np.eye(3)
    J[0, 0] = np.nan
    with pytest.raises(ValueError, match="non-finite"):
        em.require_integer_problem(J, np.ones(3), np.full(3, 3))


def test_zero_samples_are_refused():
    with pytest.raises(ValueError, match="num_samples"):
        em.solve_integer(np.eye(3), np.ones(3), np.full(3, 3), num_samples=0)


def test_an_all_zero_problem_is_refused():
    with pytest.raises(ValueError, match="every coefficient is zero"):
        em.round_shared(np.zeros((3, 3)), np.zeros(3))


def test_a_grid_too_large_to_enumerate_is_refused():
    with pytest.raises(ValueError, match="enumeration is refused"):
        em.require_enumerable(np.full(8, 15))        # 16**8 points


def _proof(old: str, new: str, node: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_each_refusal_can_fail():
    for old, new, node, label in (
            ("    if J.shape != (n, n):\n", "    if False:\n",
             "test_a_j_of_the_wrong_shape_is_refused", "J of the wrong shape"),
            ("    if U.shape != (n,):\n", "    if False:\n",
             "test_an_upper_of_the_wrong_shape_is_refused",
             "upper of the wrong shape"),
            ("int(U.min()) < 1:\n", "False:\n",
             "test_an_upper_bound_below_one_is_refused", "an upper bound of 0"),
            ("    if not np.all(U == np.round(U)) or ",
             "    if False and ",
             "test_a_fractional_upper_bound_is_refused",
             "a fractional upper bound"),
            ("    if not np.allclose(J, J.T):\n", "    if False:\n",
             "test_an_asymmetric_j_is_refused", "an asymmetric J"),
            ("    if not (np.isfinite(J).all() and np.isfinite(C).all()):\n",
             "    if False:\n",
             "test_a_non_finite_coefficient_is_refused", "a NaN coefficient"),
            ("    if int(num_samples) < 1:\n", "    if False:\n",
             "test_zero_samples_are_refused", "zero samples"),
            ("    if not step > 0:\n", "    if False:\n",
             "test_an_all_zero_problem_is_refused", "an all-zero problem"),
            ("    if size > MAX_GRID:\n", "    if False:\n",
             "test_a_grid_too_large_to_enumerate_is_refused",
             "a grid too large to enumerate")):
        _proof(old, new, node, label)


def test_the_search_check_can_fail():
    """A search that stops at its random start does not reach the exact
    optimum: the check of learning question 1 can fail."""
    _proof("        if not delta < -1e-15:\n", "        if True:\n",
           "test_best_of_eight_reaches_the_exact_integer_optimum",
           "a search that never moves")
