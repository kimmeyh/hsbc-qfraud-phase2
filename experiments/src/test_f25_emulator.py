"""F25 part 1's run module (Sprint 35 Task C, #149; amendment P2-A11).

The pure pieces (the integer energy, the level fit, the support reading)
and every refusal, each refusal with a red proof that removes it (Sprint
34 i1). No dataset is loaded; zero metered.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import f25_emulator as f25  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "f25_emulator.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def test_the_integer_problem_is_p2_a11s_energy():
    rng = np.random.default_rng(0)
    A = rng.normal(size=(5, 5))
    J, C = A @ A.T, rng.normal(size=5)
    m = 2
    Ji, Ci, const = f25.integer_problem(J, C, m)
    T = 16.0
    for _ in range(20):
        x = rng.integers(0, 16, size=5).astype(float)
        want = x @ J @ x / T**2 + C @ x / T + 10.0 * (x.sum() / T - 1.0) ** 2
        assert x @ Ji @ x + Ci @ x + const == pytest.approx(want)


def test_the_level_fit_matches_p2_a11():
    assert f25.fitting_upper(60) == 14 and 60 * 15 <= 949
    assert f25.fitting_upper(136) == 5 and 136 * 6 <= 949
    assert f25.fitting_upper(10) == 15         # capped at 16 levels


def test_a_pool_too_large_for_two_levels_is_refused():
    with pytest.raises(ValueError, match="cannot fit"):
        f25.fitting_upper(500)


def test_the_support_keeps_the_m_largest_with_ties_by_index():
    r = f25.support_from([0, 3, 1, 3, 0, 2], 2)
    assert r == {"support": [1, 3], "nonzero_before_cut": 4}
    assert f25.support_from([0, 0, 1], 5) == {"support": [2],
                                              "nonzero_before_cut": 1}


def test_the_score_is_f94s():
    H = np.array([[1.0, -1.0], [1.0, 1.0]])
    assert f25.score(np.array([0.5, 0.5]), H).tolist() == [1.0, 0.5]


# ------------------------------------------------------------ the refusals

def test_an_incomplete_f176_record_is_refused():
    with pytest.raises(RuntimeError, match="not complete"):
        f25.require_complete({"complete": False})


def test_a_rebuilt_instance_that_differs_is_refused():
    rec = {"seed": 42, "instance": "free",
           "methods": {"greedy": {"objective": -0.7}}}
    f25.require_same_greedy(rec, -0.7)
    with pytest.raises(RuntimeError, match="not F176's instance"):
        f25.require_same_greedy(rec, -0.7 + 1e-6)


def test_test_rows_that_built_the_selection_are_refused():
    f25.require_unseen_rows([5, 6], [1, 2, 3])
    with pytest.raises(RuntimeError, match="used to build or choose"):
        f25.require_unseen_rows([3, 6], [1, 2, 3])


def test_a_missed_search_check_stops_the_run():
    ok = {"cases": {"a": {"reaches_exact": True}}}
    f25.require_search_check(ok)
    with pytest.raises(RuntimeError, match="missed the exact integer optimum"):
        f25.require_search_check({"cases": {"a": {"reaches_exact": True},
                                            "b": {"reaches_exact": False}}})


def test_a_run_over_its_cap_is_stopped():
    f25.require_within_cap(899.0)
    with pytest.raises(RuntimeError, match="over the"):
        f25.require_within_cap(901.0)


def test_a_run_missing_an_instance_is_not_complete():
    rows = [{"seed": s, "instance": c} for s in f25.SEEDS
            for c in f25.INSTANCES]
    assert f25.missing_rows(rows) == []
    assert f25.missing_rows(rows[1:]) == ["42/free"]
    assert len(f25.missing_rows([])) == 6


def test_a_result_missing_an_instance_is_refused():
    rows = [{"seed": s, "instance": c, "methods": {}} for s in f25.SEEDS
            for c in f25.INSTANCES]
    assert f25.result_doc({}, rows, 4, 5, 1.0)["complete"] is True
    with pytest.raises(RuntimeError, match="not complete"):
        f25.result_doc({}, rows[1:], 4, 5, 1.0)


def _proof(old: str, new: str, node: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_each_refusal_can_fail():
    for old, new, node, label in (
            ("    if U < 1:\n", "    if False:\n",
             "test_a_pool_too_large_for_two_levels_is_refused",
             "a pool too large for two levels"),
            ('    if f176_doc.get("complete") is not True:\n',
             "    if False:\n",
             "test_an_incomplete_f176_record_is_refused",
             "an incomplete F176 record"),
            ("    if not abs(rebuilt - recorded) <= GREEDY_MATCH:\n",
             "    if False:\n",
             "test_a_rebuilt_instance_that_differs_is_refused",
             "a rebuilt instance that differs"),
            ("    if overlap:\n", "    if False:\n",
             "test_test_rows_that_built_the_selection_are_refused",
             "test rows that built the selection"),
            ("    if missed:\n", "    if False:\n",
             "test_a_missed_search_check_stops_the_run",
             "a missed search check"),
            ("    if elapsed_s > cap_s:\n", "    if False:\n",
             "test_a_run_over_its_cap_is_stopped", "a run over its cap")):
        _proof(old, new, node, label)


def test_the_completeness_check_can_fail():
    _proof("            if (s, c) not in have]\n", "            if False]\n",
           "test_a_run_missing_an_instance_is_not_complete",
           "a run missing an instance marked complete")


def test_the_result_refusal_can_fail():
    _proof("    if missing:\n", "    if False:\n",
           "test_a_result_missing_an_instance_is_refused",
           "a result missing an instance written complete")


def test_the_support_cut_can_fail():
    _proof("    keep = sorted(nz, key=lambda i: (-x[i], i))[:m]\n",
           "    keep = nz[:m]\n",
           "test_the_support_keeps_the_m_largest_with_ties_by_index",
           "a cut that keeps the first m instead of the largest")
