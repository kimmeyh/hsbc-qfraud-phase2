"""F238 (Sprint 37 Task A): the reproduction refusal, the reading rule's
two terms and the measures of `f238_s_heldout.py`, on built data.

Each refusal and each term of the rule has a red proof."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f238_s_heldout.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f238_s_heldout as f238  # noqa: E402


def test_a_reproduced_month_4_passes():
    f238.require_reproduced({"lightgbm/42": 0.0, "proxy/42": 5e-7})


def test_a_month_4_off_by_more_than_the_tolerance_is_refused():
    with pytest.raises(RuntimeError, match="does not reproduce"):
        f238.require_reproduced({"lightgbm/42": 0.0, "proxy/42": 2e-6})


def test_a_month_4_that_could_not_be_compared_is_refused():
    with pytest.raises(RuntimeError, match="does not reproduce"):
        f238.require_reproduced({"proxy/43": None})


def test_the_edge_holds_when_both_terms_are_met():
    assert f238.holds(0.02, 0.001)


def test_a_small_mean_edge_does_not_hold():
    assert not f238.holds(0.009, 0.001)


def test_a_cluster_interval_reaching_zero_does_not_hold():
    assert not f238.holds(0.2, 0.0)
    assert not f238.holds(0.2, -0.01)


def _data():
    rng = np.random.default_rng(0)
    y = np.array([1, 0, 0, 1, 0, 0, 1, 0, 0, 0] * 6)
    champ = rng.random(len(y))
    lane = 0.1 * champ + y            # the lane ranks every fraud first
    return y, lane, champ


def test_the_edge_is_lane_minus_champion_average_precision():
    y, lane, champ = _data()
    idx = np.arange(len(y))
    assert f238.segment_auprc(y, lane, idx) == pytest.approx(1.0)
    assert f238.edge(y, lane, champ, idx) == pytest.approx(
        1.0 - f238.segment_auprc(y, champ, idx))


def test_a_segment_without_both_classes_has_no_average_precision():
    y = np.array([0, 0, 1])
    assert np.isnan(f238.segment_auprc(y, np.array([.1, .2, .3]), np.array([0, 1])))


def test_the_cluster_interval_is_repeatable_and_contains_the_edge():
    y, lane, champ = _data()
    idx = np.arange(len(y))
    clusters = np.repeat(np.arange(12), 5)
    a = f238.cluster_interval(y, [lane], [champ], idx, clusters, boot=200)
    b = f238.cluster_interval(y, [lane], [champ], idx, clusters, boot=200)
    assert a == b
    e = f238.edge(y, lane, champ, idx)
    assert a[0] <= e <= a[1]


def test_the_control_needs_a_pool_with_enough_frauds():
    y, lane, champ = _data()
    rng = np.random.default_rng(1)
    seg = np.arange(10)
    assert f238.control_edge(y, lane, champ, seg, np.arange(10, 13), rng) is None
    c = f238.control_edge(y, lane, champ, seg, np.arange(10, 60), rng, draws=3)
    assert c is not None and np.isfinite(c)


def test_budget_counts_only_the_segments_frauds():
    y = np.array([1, 1, 0, 0] + [0] * 396)
    s = np.zeros(400)
    s[:2] = [0.9, 0.8]
    assert f238.caught_in_budget(y, s, np.array([0, 2, 3])) == 1


def test_frauds_above_every_negative():
    y = np.array([1, 1, 0, 0])
    s = np.array([0.9, 0.4, 0.5, 0.1])
    assert list(f238.above_every_negative(y, s, np.arange(4))) == [0]


def test_the_month_loop_reads_each_held_out_month_and_both_pooled():
    assert f238.HELD_OUT + (f238.HELD_OUT,) == (5, 6, (5, 6))


def test_a_clean_multi_month_fold_passes():
    f238.require_no_leakage(np.array([0, 3]), np.array([4, 5, 6]),
                            [1, 2], [3, 4, 5])


def test_a_row_in_both_sets_is_refused():
    with pytest.raises(RuntimeError, match="in both"):
        f238.require_no_leakage(np.array([0, 3]), np.array([4, 5, 6]),
                                [1, 2], [2, 4, 5])


def test_a_training_month_not_earlier_is_refused():
    with pytest.raises(RuntimeError, match="not earlier"):
        f238.require_no_leakage(np.array([0, 4]), np.array([4, 5, 6]),
                                [1, 2], [3, 4, 5])


def test_a_missing_eval_month_is_refused():
    with pytest.raises(RuntimeError, match="no eval rows"):
        f238.require_no_leakage(np.array([0, 3]), np.array([4, 5]),
                                [1, 2], [3, 4])


# ------------------------------------------------------------ red proofs

def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_tolerance_refusal_can_fail():
    _proof("           if not (v is not None and v <= TOLERANCE)}",
           "           if v is None}",
           "test_a_month_4_off_by_more_than_the_tolerance_is_refused",
           "month 4 off by more than the tolerance accepted")


def test_the_missing_comparison_refusal_can_fail():
    _proof("           if not (v is not None and v <= TOLERANCE)}",
           "           if v is not None and v > TOLERANCE}",
           "test_a_month_4_that_could_not_be_compared_is_refused",
           "an uncompared month 4 accepted")


def test_the_mean_edge_term_can_fail():
    _proof("    return bool(mean_edge >= MIN_EDGE and cluster_low > 0)",
           "    return bool(cluster_low > 0)",
           "test_a_small_mean_edge_does_not_hold", "mean-edge term dropped")


def test_the_shared_row_refusal_can_fail():
    _proof("    if len(set(train_idx) & set(eval_idx)):",
           "    if False:", "test_a_row_in_both_sets_is_refused",
           "a row in both sets accepted")


def test_the_month_order_refusal_can_fail():
    _proof("    if np.max(train_months) >= np.min(eval_months):",
           "    if False:", "test_a_training_month_not_earlier_is_refused",
           "a training month not earlier accepted")


def test_the_missing_month_refusal_can_fail():
    _proof('        raise RuntimeError(f"no eval rows for month(s) {missing}")',
           "        pass",
           "test_a_missing_eval_month_is_refused",
           "a missing eval month accepted")


def test_the_cluster_term_can_fail():
    _proof("    return bool(mean_edge >= MIN_EDGE and cluster_low > 0)",
           "    return bool(mean_edge >= MIN_EDGE)",
           "test_a_cluster_interval_reaching_zero_does_not_hold",
           "cluster term dropped")


def test_a_run_missing_a_scored_month_is_refused():
    """The completeness check reads the months `run` actually writes."""
    assert f238.all_scored({"month_5": 0, "month_6": 0, "pooled_5_6": 0})
    assert not f238.all_scored({"month_5": 0, "pooled_5_6": 0})


def test_the_scored_months_check_can_fail():
    _proof('    return set(months) == SCORED', '    return True',
           "test_a_run_missing_a_scored_month_is_refused",
           "a run missing a scored month accepted")
