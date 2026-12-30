"""F253 (Sprint 38 Task B): the split's refusals and the beats rule."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f253_external_best.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f253_external_best as m  # noqa: E402


def _y(n=10_000, rate=0.035, seed=0):
    rng = np.random.default_rng(seed)
    return (rng.random(n) < rate).astype(int)


def test_the_split_is_60_20_20_disjoint_and_stratified():
    y = _y()
    p = m.split(y, 42)
    sizes = {k: len(v) for k, v in p.items()}
    assert sizes["train"] == 6000 and sizes["val"] == 2000
    assert sizes["test"] == 2000
    base = y.mean()
    for idx in p.values():
        assert abs(y[idx].mean() - base) <= m.PREVALENCE_TOL


def test_the_72_8_20_split():
    p = m.split(_y(), 42, (0.72, 0.08, 0.2))
    assert [len(p[k]) for k in ("train", "val", "test")] == [7200, 800, 2000]


def test_every_protocol_names_its_source_and_a_published_figure():
    for name, p in m.PROTOCOLS.items():
        assert abs(sum(p["fractions"]) - 1.0) < 1e-9, name
        assert p["source"] and p["published"], name
        assert "proxy" in p["lanes"], name


def test_the_seed_varies_the_split():
    y = _y()
    assert not np.array_equal(m.split(y, 42)["test"], m.split(y, 43)["test"])


def test_overlapping_parts_are_refused():
    parts = {"train": np.array([0, 1, 2]), "val": np.array([2, 3]),
             "test": np.array([4])}
    with pytest.raises(ValueError, match="more than one part"):
        m.require_disjoint(parts, 5)


def test_a_missing_row_is_refused():
    parts = {"train": np.array([0, 1]), "val": np.array([2]),
             "test": np.array([3])}
    with pytest.raises(ValueError, match="hold 4 rows of 5"):
        m.require_disjoint(parts, 5)


def test_an_unstratified_split_is_refused():
    y = np.array([1] * 50 + [0] * 950)
    parts = {"train": np.arange(0, 600), "val": np.arange(600, 800),
             "test": np.arange(800, 1000)}
    with pytest.raises(ValueError, match="not stratified"):
        m.require_stratified(parts, y)


def test_the_beats_rule_reads_the_interval():
    assert m.beats([0.70, 0.71, 0.69, 0.70], 0.65)["verdict"] == "beats"
    assert m.beats([0.60, 0.61, 0.59, 0.60], 0.65)["verdict"] == "below"
    assert m.beats([0.60, 0.70, 0.62, 0.68], 0.65)["verdict"] == "not separated"
    assert m.beats([0.70], 0.65)["verdict"] == "too few seeds"


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("    if len(np.unique(seen)) != len(seen):\n", "    if False:\n",
             "test_overlapping_parts_are_refused", "overlapping parts"),
            ("    if len(seen) != n:\n", "    if False:\n",
             "test_a_missing_row_is_refused", "a missing row"),
            ("        if abs(rate - base) > PREVALENCE_TOL:\n",
             "        if False:\n", "test_an_unstratified_split_is_refused",
             "an unstratified split"),
            ("    elif iv[\"lo\"] > 0:\n", "    elif False:\n",
             "test_the_beats_rule_reads_the_interval", "beats never read")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)
