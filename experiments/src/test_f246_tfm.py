"""F246 (Sprint 38 Task C): the context refusal, the context sample, the
seed rule and the reading."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f246_tfm.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f246_tfm as m  # noqa: E402

NL = chr(10)


def test_a_context_from_the_scored_month_is_refused():
    with pytest.raises(ValueError, match="at or after the scored month 4"):
        m.require_context_before(np.array([0, 1, 2, 3, 4]), 4)
    m.require_context_before(np.array([0, 1, 2, 3]), 4)


def test_the_context_takes_frauds_up_to_half():
    y = np.array([1] * 300 + [0] * 5000)
    c = m.context(y, 2000, 42)
    assert len(c) == 2000 and len(set(c)) == 2000
    assert y[c].sum() == 300                    # every fraud, under half
    c = m.context(y, 400, 42)
    assert y[c].sum() == 200                    # half the context


def test_the_seed_varies_the_context():
    y = np.array([1] * 300 + [0] * 5000)
    assert not np.array_equal(m.context(y, 2000, 42), m.context(y, 2000, 43))


def test_the_seed_count_follows_the_cap():
    assert m.choose_seeds(60) == list(m.SEEDS)
    assert len(m.choose_seeds(m.CAP_S / 5)) == 5
    assert len(m.choose_seeds(m.CAP_S)) == m.MIN_SEEDS


def test_a_sample_is_weighted_back_to_the_month():
    y = np.array([1] * 100 + [0] * 9900)
    rows = m.test_sample(y, 1000, 42)
    w = m.sample_weights(y, rows)
    assert abs(w[y[rows] == 1].sum() - 100) < 1e-9
    assert abs(w[y[rows] == 0].sum() - 9900) < 1e-9
    assert m.test_sample(y, None, 42) is None and m.sample_weights(y, None) is None


def test_tabpfn_runs_on_three_seeds_and_one_setting():
    p = m.PLAN["tabpfn_v2"]
    assert p["max_seeds"] == 3 and len(p["contexts"]) * len(p["ks"]) == 1


def test_reaching_a_reference_uses_the_margin():
    row = {"lanes": {"tabicl": {"test_auprc": 0.4815, "outcome": {
        "at_budget_on_test": {"recall": 0.2}}}}}
    a = m.analyze([row])["tabicl"]
    assert a["reaches"] == {"lightgbm": False, "proxy": True}


def test_the_reference_says_when_the_margin_cannot_separate():
    def rows(second):
        return [{"seed": s, "lanes": {"tabicl": {
            "test_auprc": a, "outcome": {"at_budget_on_test": {"recall": 0.2}}}}}
            for s, a in ((42, 0.480), (43, second))]
    assert m.analyze(rows(0.491))["tabicl"]["margin_separates"] is False
    assert m.analyze(rows(0.482))["tabicl"]["margin_separates"] is True
    assert m.analyze(rows(0.482)[:1])["tabicl"]["margin_separates"] is None


def test_the_analysis_carries_the_weight_record():
    import tfm_guard
    lane = {"test_auprc": 0.5, "model_name": "TabICLClassifier",
            "weight_version": "w.ckpt", "weight_sha256": "a" * 64,
            "outcome": {"at_budget_on_test": {"recall": 0.2}}}
    doc = {"rows": [{"lanes": {"tabicl": lane}}],
           "analysis": m.analyze([{"lanes": {"tabicl": lane}}])}
    assert tfm_guard.check_result(doc) == []


def test_a_run_missing_a_planned_seed_is_not_complete(tmp_path, monkeypatch):
    import json
    timing = tmp_path / "t.json"
    timing.write_text(json.dumps({"seeds_under_cap": [42, 43], "seed_s": 1.0,
                                  "row": {"seed": 42, "lanes": {}}}),
                      encoding="utf-8")
    monkeypatch.setattr(m, "TIMING", timing)
    monkeypatch.setattr(m, "OUT", tmp_path / "f246_x.json")
    monkeypatch.setattr(m, "folds", lambda: {})
    monkeypatch.setattr(m, "seed_run", lambda seed, d: {"seed": 99,
                                                        "lanes": {}})
    with pytest.raises(RuntimeError, match="have no row"):
        m.run()
    assert json.loads((tmp_path / "f246_x.json").read_text(
        encoding="utf-8"))["complete"] is False


def test_reanalyze_refuses_an_incomplete_result(tmp_path, monkeypatch):
    import json
    out = tmp_path / "f246_x.json"
    out.write_text(json.dumps({"complete": False, "rows": []}),
                   encoding="utf-8")
    monkeypatch.setattr(m, "OUT", out)
    with pytest.raises(SystemExit, match="needs a complete result"):
        m.reanalyze()


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail(
        [Mutation(SRC, "    if len(month_of_rows) and int(np.max(month_of_rows))"
                       " >= test_month:" + NL, "    if False:" + NL,
                  expect_occurrences=1)],
        lambda: run_pytest(
            f"{THIS}::test_a_context_from_the_scored_month_is_refused", ROOT),
        "a context from the scored month")
    assert_can_fail(
        [Mutation(SRC, "    k = min(len(pos), size // 2)" + NL,
                  "    k = min(len(pos), size)" + NL, expect_occurrences=1)],
        lambda: run_pytest(
            f"{THIS}::test_the_context_takes_frauds_up_to_half", ROOT),
        "a context of frauds only")


def test_an_unknown_model_is_refused():
    with pytest.raises(ValueError, match="unknown model other"):
        m.make("other", 42)


def test_an_unknown_mode_is_refused():
    with pytest.raises(SystemExit, match="mode required"):
        m.main(["other"])


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    raise ValueError(f"unknown model {name}")',
             '    pass',
             'test_an_unknown_model_is_refused'),
            ('        raise SystemExit("mode required: time | run | analyze | reanalyze")',
             '        pass',
             'test_an_unknown_mode_is_refused')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


@pytest.mark.parametrize("field", m.WEIGHT_FIELDS)
def test_a_fit_whose_weights_cannot_be_named_is_refused(field):
    rec = dict.fromkeys(m.WEIGHT_FIELDS, "x")
    assert m.require_weights(rec) == rec
    with pytest.raises(RuntimeError, match=field):
        m.require_weights({**rec, field: None})


def test_the_weights_refusal_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    node = "test_a_fit_whose_weights_cannot_be_named_is_refused"
    for f in m.WEIGHT_FIELDS:
        assert_can_fail(
            [Mutation(SRC, "if not rec.get(f)]",
                      f"if not rec.get(f) and f != {f!r}]",
                      expect_occurrences=1)],
            lambda f=f: run_pytest(f"{THIS}::{node}[{f}]", ROOT),
            f"weights with no {f} accepted")


def test_a_fit_checks_its_folds_months():
    F = {"meta": {"train_months": [0, 1, 4], "eval_month": 4}}
    with pytest.raises(ValueError, match="at or after the scored month 4"):
        m.fit_score("tabicl", 42, F, ["a"], 10)


def test_tabpfn_is_not_run_past_its_third_seed(monkeypatch):
    import f166_ulb_algorithms as f166
    monkeypatch.setattr(m, "ranked", lambda V, seed: ["a"])
    monkeypatch.setattr(f166, "stratified_rows", lambda *a: np.arange(2))

    def fit(*a):
        raise AssertionError("a fourth seed was fitted")
    monkeypatch.setattr(m, "fit_score", fit)
    fold = {"yev": np.array([0, 1])}
    r = m.seed_run(m.SEEDS[3], {"val": fold, "test": fold}, ("tabpfn_v2",))
    assert r["lanes"] == {}


def test_a_run_stopped_at_its_cap_closes_and_says_so(tmp_path, monkeypatch):
    import json
    timing = tmp_path / "t.json"
    timing.write_text(json.dumps({"seeds_under_cap": [42, 43, 44], "seed_s": 1.0,
                                  "row": {"seed": 42, "lanes": {}}}),
                      encoding="utf-8")
    monkeypatch.setattr(m, "TIMING", timing)
    monkeypatch.setattr(m, "OUT", tmp_path / "f246_x.json")
    monkeypatch.setattr(m, "CAP_S", -1)
    monkeypatch.setattr(m, "folds", lambda: {})
    monkeypatch.setattr(m, "analyze", lambda rows: {})
    monkeypatch.setattr(m, "seed_run", lambda seed, d: {"seed": seed,
                                                        "lanes": {}})
    m.run()
    doc = json.loads(m.OUT.read_text(encoding="utf-8"))
    assert [r["seed"] for r in doc["rows"]] == [42, 43]
    assert doc["complete"] is True and '"stopped_at_cap": true' in json.dumps(doc)


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    require_context_before(np.asarray(F["meta"]["train_months"]),',
             '    (lambda *a: None)(np.asarray(F["meta"]["train_months"]),',
             'test_a_fit_checks_its_folds_months'),
            ('        if plan["max_seeds"] is not None and',
             '        if False and',
             'test_tabpfn_is_not_run_past_its_third_seed'),
            ('    if missing and not meta.get("stopped_at_cap"):',
             '    if missing:',
             'test_a_run_stopped_at_its_cap_closes_and_says_so'),
            ('    if missing and not meta.get("stopped_at_cap"):',
             '    if False:',
             'test_a_run_missing_a_planned_seed_is_not_complete'),
            ('    if doc.get("complete") is not True:',
             '    if False:',
             'test_reanalyze_refuses_an_incomplete_result'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
