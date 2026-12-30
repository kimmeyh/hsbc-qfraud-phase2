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


def test_gp_runs_on_reading_a_only():
    assert m.weak_types("a", 50) == m.WEAK
    assert "gp" not in m.weak_types("b", 42)


def test_the_tie_rule():
    assert m.verdict([0.002, -0.003, 0.001, 0.0, 0.002])["verdict"] == "tie"
    assert m.verdict([-0.10, -0.12, -0.09, -0.11])["verdict"] == "qboost below"
    assert m.verdict([0.05, -0.06, 0.04, -0.05])["verdict"] == "not separated"


def test_the_device_analysis_pairs_by_seed_with_the_stored_lanes():
    import json
    rows = [r for r in json.loads(m.OUT.read_text(encoding="utf-8"))["rows"]
            if r["reading"] == "a"]
    dev = [{"seed": r["seed"], "max_weight_gap_to_exact": 0.0,
            "objective_best": 1.0, "objective_exact": 1.0,
            "device": {"note": {"auroc": r["lanes"]["qboost_lg"]
                                ["note_protocol"]["roc_auc"]},
                       "test": {"auroc": r["lanes"]["qboost_lg"]
                                ["real_rate"]["roc_auc"]}}}
           for r in reversed(rows)]        # order must not matter
    a = m.device_analysis(dev)
    same = a["device_minus_qboost_lg_roc_auc"]["note_protocol"]
    assert same["mean"] == 0.0 and same["verdict"] == "tie"
    got = a["device_minus_xgboost_roc_auc"]["real_rate"]
    assert np.isclose(got["mean"], m.analyze(rows)["a"]["lg"]["real_rate"]["mean"])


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


def test_a_run_over_the_cap_stops(tmp_path, monkeypatch):
    import provenance
    monkeypatch.setattr(m, "OUT", tmp_path / "f256_x.json")
    monkeypatch.setattr(m, "CAP_S", -1)
    monkeypatch.setattr(m, "load", lambda: None)
    monkeypatch.setattr(m, "run_seed", lambda df, seed: [{"seed": seed}])
    monkeypatch.setattr(m, "analyze", lambda rows: {})
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run()


def test_an_unknown_mode_is_refused():
    with pytest.raises(SystemExit, match="mode required"):
        m.main(["other"])


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        if time.perf_counter() - t0 > CAP_S:',
             '        if False:',
             'test_a_run_over_the_cap_stops'),
            ('        raise SystemExit("mode required: run | analyze")',
             '        pass',
             'test_an_unknown_mode_is_refused')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


def test_the_cap_stops_only_after_the_work_is_saved(tmp_path, monkeypatch):
    """The error says "rerun resumes", so the row must be on disk first."""
    import provenance
    monkeypatch.setattr(m, "OUT", tmp_path / "f256_x.json")
    monkeypatch.setattr(m, "load", lambda: None)
    monkeypatch.setattr(m, "run_seed", lambda df, seed: [{"seed": seed}])
    saved = []
    monkeypatch.setattr(provenance, "write_result",
                        lambda path, doc, *a, **k: saved.append(doc) or doc)
    monkeypatch.setattr(m, "CAP_S", -1)
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run()
    assert len(saved) == 1 and saved[0]["rows"]


def _train_only(monkeypatch):
    """Each row's one feature is its own index, so what a fit saw can be
    read back."""
    import outcome_record as orec
    seen = []
    monkeypatch.setattr(m, "load", lambda: None)
    monkeypatch.setattr(m, "folds", lambda df, seed: {
        "X": np.arange(len(Y), dtype="float32")[:, None], "y": Y,
        "train": POOL, "test": np.arange(1, 10000, 2)})

    def pools(X, y, seed, types):
        seen.append(set(X[:, 0].astype(int).tolist()))
        return {t: t for t in types}
    monkeypatch.setattr(m, "pools", pools)
    monkeypatch.setattr(m, "qboost_scores", lambda use, X, y, ev: {
        **{k: np.linspace(0, 1, len(v)) for k, v in ev.items()},
        "n_learners": 1})
    monkeypatch.setattr(orec, "record", lambda *a, **k: {})
    return seen


def test_run_seed_trains_on_training_rows_only(monkeypatch):
    seen = _train_only(monkeypatch)
    m.run_seed(None, 42)
    assert len(seen) == len(m.READINGS)
    assert all(s and s <= set(POOL.tolist()) for s in seen)


def test_the_device_problem_is_built_from_training_rows_only(monkeypatch):
    seen = _train_only(monkeypatch)
    m.device_unit(42)
    assert len(seen) == 1 and seen[0] and seen[0] <= set(POOL.tolist())


def test_a_clear_qboost_win_is_not_a_tie():
    assert m.verdict([0.10, 0.12, 0.09, 0.11])["verdict"] == "qboost above"


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        provenance.write_result(OUT, _doc(rows), __file__,',
             '        (lambda *a: None)(OUT, _doc(rows), __file__,',
             'test_the_cap_stops_only_after_the_work_is_saved'),
            ('subsample(y, F["train"], reading, seed)',
             'subsample(y, np.arange(len(y)), reading, seed)',
             'test_run_seed_trains_on_training_rows_only'),
            ('subsample(y, F["train"], "a", seed)',
             'subsample(y, np.arange(len(y)), "a", seed)',
             'test_the_device_problem_is_built_from_training_rows_only'),
            ('    if -TIE <= lo and hi <= TIE:',
             '    if -TIE <= lo:',
             'test_a_clear_qboost_win_is_not_a_tie'),
            ('    elif lo > 0:',
             '    elif False:',
             'test_a_clear_qboost_win_is_not_a_tie'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
