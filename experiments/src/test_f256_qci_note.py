"""F256 (Sprint 38 Task I): the subsample refusal, the two readings and
the tie rule."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f256_qci_note.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f256_qci_note as m  # noqa: E402

NL = chr(10)
Y = np.array([1] * 300 + [0] * 9700)
POOL = np.arange(0, 10000, 2)            # 150 frauds, 4850 non-frauds


def test_a_subsample_missing_a_fraud_is_refused():
    sub = m.subsample(Y, POOL, "a", 42)
    with pytest.raises(ValueError, match="149 of the pool's 150 frauds"):
        m.require_every_fraud(sub[1:], Y, POOL)


def test_reading_a_is_balanced_and_b_reaches_its_size():
    a = m.subsample(Y, POOL, "a", 42)
    assert Y[a].sum() == 150 and len(a) == 300
    b = m.subsample(Y, POOL, "b", 42)
    assert Y[b].sum() == 150 and len(b) == m.SUB_B
    assert set(a) <= set(POOL) and set(b) <= set(POOL)


def test_gp_runs_on_reading_b_for_three_seeds_only():
    assert m.weak_types("a", 50) == m.WEAK
    assert m.weak_types("b", 42) == m.WEAK
    assert "gp" not in m.weak_types("b", 45)


def test_the_tie_rule():
    assert m.verdict([0.002, -0.003, 0.001, 0.0, 0.002])["verdict"] == "tie"
    assert m.verdict([-0.10, -0.12, -0.09, -0.11])["verdict"] == "qboost below"
    assert m.verdict([0.05, -0.06, 0.04, -0.05])["verdict"] == "not separated"


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("    if missing:" + NL, "    if False:" + NL,
             "test_a_subsample_missing_a_fraud_is_refused",
             "a subsample missing a fraud"),
            ("    if -TIE <= lo and hi <= TIE:" + NL,
             "    if -TIE <= mean <= TIE:" + NL,
             "test_the_tie_rule", "a tie read from the mean alone")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)
