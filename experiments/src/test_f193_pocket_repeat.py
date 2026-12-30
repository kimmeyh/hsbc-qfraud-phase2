"""F193 (Sprint 38 Task G): the label and fold refusals, the win count
and the paired reading."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f193_pocket_repeat.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f193_pocket_repeat as m  # noqa: E402

NL = chr(10)


def test_a_label_among_the_features_is_refused():
    with pytest.raises(ValueError, match="target_real"):
        m.check_features(["a", "target_real"])
    m.check_features(["a", "b"])


def test_overlapping_folds_are_refused():
    with pytest.raises(ValueError, match="1 rows in more than one fold"):
        m.require_disjoint([1, 2], [3], [2, 4])
    m.require_disjoint([1, 2], [], [3])


def _row(name, label, seed, a, b, split="60_20_20", lane_b="xgboost"):
    def pk(v):
        return None if v is None else {"auprc": v, "auc_roc": v}
    return {"cell": name, "label": label, "seed": seed, "split": split,
            "lanes": {"proxy": {"pocket_test": pk(a)},
                      lane_b: {"pocket_test": pk(b)}}}


def test_wins_skip_a_one_class_pocket_and_count_ties():
    rows = [_row("a", "target", 1, 0.8, 0.7), _row("b", "target", 1, 0.5, 0.5),
            _row("c", "target", 1, 0.4, 0.6), _row("d", "target", 1, None, 0.6)]
    assert m.wins(rows) == {"roc": 2, "pr": 2, "valid": 3}


def test_the_paired_reading():
    up = [_row("energy_steel", "target", s, 0.8 + 0.001 * s, 0.7)
          for s in range(10)]
    mixed = [_row("oilgas_gasturbine", "target", s,
                  0.7 + (0.01 if s % 2 else -0.01), 0.7) for s in range(10)]
    r = m.paired(up + mixed, "proxy", "xgboost", "auprc", 2)
    assert r["energy_steel/target"]["verdict"] == "a above"
    assert r["oilgas_gasturbine/target"]["verdict"] == "no reliable difference"


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("    if leaked:" + NL, "    if False:" + NL,
             "test_a_label_among_the_features_is_refused",
             "a label among the features"),
            ("        if seen & s:" + NL, "        if False:" + NL,
             "test_overlapping_folds_are_refused", "overlapping folds"),
            ("        verdict = (\"no reliable difference\" if p >= level else"
             + NL, "        verdict = (\"no reliable difference\" if False else"
             + NL, "test_the_paired_reading", "a verdict ignoring p")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def test_an_unknown_split_is_refused():
    import pandas as pd
    df = pd.DataFrame({"a": [1, 2], "target": [0, 1], "target_real": [0, 1]})
    with pytest.raises(ValueError, match="50_50"):
        m.split(df, "target", 42, "50_50")


def test_a_run_over_the_cap_stops(tmp_path, monkeypatch):
    import provenance
    monkeypatch.setattr(m, "OUT", tmp_path / "f193_x.json")
    monkeypatch.setattr(m, "CAP_S", -1)
    monkeypatch.setattr(m, "run_cell", lambda name, label, seed, kind: {
        "cell": name, "label": label, "seed": seed, "split": kind})
    monkeypatch.setattr(m, "analyze", lambda doc: {"step1": {}})
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run()


def test_an_unknown_mode_is_refused():
    with pytest.raises(SystemExit, match="mode required"):
        m.main(["other"])


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        raise ValueError(kind)',
             '        pass',
             'test_an_unknown_split_is_refused'),
            ('        if time.perf_counter() - t0 > CAP_S:',
             '        if False:',
             'test_a_run_over_the_cap_stops'),
            ('        raise SystemExit("mode required: run | analyze")',
             '        pass',
             'test_an_unknown_mode_is_refused')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")
