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


def test_the_cap_stops_before_a_seed_that_would_cross_it():
    assert not m.at_cap([])
    assert not m.at_cap([{"minutes": 70.0}] * 5)      # 350 + 70 <= 450
    assert m.at_cap([{"minutes": 70.0}] * 6)          # 420 + 70 > 450


def test_finalize_refuses_a_file_without_its_sidecar(tmp_path, monkeypatch):
    import json
    f = tmp_path / "f253_x.json"
    f.write_text(json.dumps({"complete": False,
                             "rows": [{"minutes": 70.0}] * 6}), encoding="utf-8")
    monkeypatch.setattr(m, "out_path", lambda protocol: f)
    with pytest.raises(FileExistsError, match="cannot resume"):
        m.finalize("ieee_hw")
    assert json.loads(f.read_text(encoding="utf-8"))["complete"] is False


def test_a_run_missing_a_planned_seed_is_not_complete(tmp_path, monkeypatch):
    out = tmp_path / "f253_x.json"
    monkeypatch.setattr(m, "out_path", lambda protocol: out)
    monkeypatch.setattr(m, "load", lambda protocol: ([], 0, "y"))
    monkeypatch.setattr(m, "seed_data", lambda *a: {})
    monkeypatch.setattr(m, "seed_run", lambda seed, *a: {"seed": 99,
                                                         "lanes": {}})
    monkeypatch.setattr(m, "SEEDS", (42,))
    with pytest.raises(RuntimeError, match="have no row"):
        m.run("ieee_hw")


def test_finalize_refuses_a_run_under_the_cap(tmp_path, monkeypatch):
    import json
    f = tmp_path / "f253_x.json"
    f.write_text(json.dumps({"complete": False,
                             "rows": [{"minutes": 70.0}] * 2}), encoding="utf-8")
    monkeypatch.setattr(m, "out_path", lambda protocol: f)
    with pytest.raises(SystemExit, match="fits under the cap"):
        m.finalize("ieee_hw")
    f.write_text(json.dumps({"complete": True, "rows": []}), encoding="utf-8")
    with pytest.raises(SystemExit, match="already complete"):
        m.finalize("ieee_hw")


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
             "test_the_beats_rule_reads_the_interval", "beats never read"),
            ("    if not at_cap(rows):\n", "    if False:\n",
             "test_finalize_refuses_a_run_under_the_cap",
             "finalize ended a run under the cap")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def test_a_fold_left_with_no_features_is_refused(monkeypatch):
    import ieee_controls
    import ieee_features
    import ieee_harness
    import pandas as pd

    class Pipe:
        def fit_transform(self, X):
            return X
        transform = fit_transform
    monkeypatch.setattr(ieee_features, "IEEEFeaturePipeline", Pipe)
    monkeypatch.setattr(ieee_features, "add_day", lambda X: X["a"])
    monkeypatch.setattr(ieee_harness, "numeric", lambda X: X)
    monkeypatch.setattr(ieee_controls, "apply_item4_controls",
                        lambda *a, **k: {"features": []})
    df = pd.DataFrame({"a": [1.0, 2.0, 3.0, 4.0], "isFraud": [0, 1, 0, 1]})
    with pytest.raises(RuntimeError, match="removed every feature"):
        m.ieee_fold(df, [0, 1], [2, 3], "test")


@pytest.mark.parametrize("argv", [
    pytest.param(["run"], id="missing"),
    pytest.param(["run", "other"], id="unknown")])
def test_a_missing_or_unknown_protocol_is_refused(argv):
    with pytest.raises(SystemExit, match="protocol required"):
        m.main(argv)


def test_an_unknown_mode_is_refused():
    with pytest.raises(SystemExit, match="mode required"):
        m.main(["other"])


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    if not keep:',
             '    if False:',
             'test_a_fold_left_with_no_features_is_refused'),
            ('if len(args) < 2 or args[1] not in PROTOCOLS:',
             'if args[1] not in PROTOCOLS:',
             'test_a_missing_or_unknown_protocol_is_refused[missing]'),
            ('if len(args) < 2 or args[1] not in PROTOCOLS:',
             'if len(args) < 2:',
             'test_a_missing_or_unknown_protocol_is_refused[unknown]'),
            ('        raise SystemExit("mode required: reference | run | analyze | finalize")',
             '        pass',
             'test_an_unknown_mode_is_refused')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


def _frame(same: bool):
    import pandas as pd
    n = 1000
    return pd.DataFrame({"a": np.zeros(n) if same else np.arange(n),
                         "Class": [1] * 50 + [0] * (n - 50)})


def test_the_test_rows_stay_out_of_every_training_fold(monkeypatch):
    seen = {}
    monkeypatch.setattr(m, "ulb_fold", lambda df, tr, ev, name: seen.update(
        {name: (set(tr.tolist()), set(ev.tolist()))}))
    d = m.seed_data(_frame(False), "Class", 42, "ulb_uddin")
    (tr, va), (trva, te) = seen["validation"], seen["test"]
    assert trva == tr | va and len(trva) + len(te) == 1000
    assert not te & trva and not va & tr
    assert d["test_rows_copied_in_train"] == 0


def test_test_rows_copied_in_training_are_counted(monkeypatch):
    monkeypatch.setattr(m, "ulb_fold", lambda *a: {})
    d = m.seed_data(_frame(True), "Class", 42, "ulb_uddin")
    assert d["test_rows_copied_in_train"] == d["sizes"]["test"] > 0


def test_the_feature_pipeline_is_fitted_on_training_rows_only(monkeypatch):
    import ieee_controls
    import ieee_features
    import ieee_harness
    import pandas as pd
    calls = []

    class Pipe:
        def fit_transform(self, X):
            calls.append(("fit", list(X["a"])))
            return X

        def transform(self, X):
            calls.append(("transform", list(X["a"])))
            return X
    monkeypatch.setattr(ieee_features, "IEEEFeaturePipeline", Pipe)
    monkeypatch.setattr(ieee_features, "add_day", lambda X: X["a"])
    monkeypatch.setattr(ieee_harness, "numeric", lambda X: X)
    monkeypatch.setattr(ieee_controls, "apply_item4_controls",
                        lambda *a, **k: {"features": ["a"]})
    df = pd.DataFrame({"a": [1.0, 2.0, 3.0, 4.0], "isFraud": [0, 1, 0, 1]})
    m.ieee_fold(df, [0, 1], [2, 3], "test")
    assert calls == [("fit", [1.0, 2.0]), ("transform", [3.0, 4.0])]


def test_the_proxy_gap_is_proxy_minus_the_best_lane():
    def lane(v):
        return {"test": {"auprc": v}}
    rows = [{"lanes": {"proxy": lane(0.4), "lightgbm": lane(0.6)}}] * 3
    r = m.analyze(rows, "ieee_hw")["proxy_minus_lightgbm"]
    assert np.isclose(r["mean"], -0.2)


def _capped(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "out_path", lambda protocol: tmp_path / "f253_x.json")
    monkeypatch.setattr(m, "load", lambda protocol: ([], 0, "y"))
    monkeypatch.setattr(m, "seed_data", lambda *a: {})
    monkeypatch.setattr(m, "seed_run", lambda seed, *a: {"seed": seed,
                                                         "lanes": {}})
    monkeypatch.setattr(m, "SEEDS", (42, 43))


def test_a_run_stopped_at_its_cap_closes_and_says_so(tmp_path, monkeypatch):
    import json
    _capped(tmp_path, monkeypatch)
    monkeypatch.setattr(m, "at_cap", bool)          # full after one seed
    m.run("ieee_hw")
    doc = json.loads((tmp_path / "f253_x.json").read_text(encoding="utf-8"))
    assert doc["seeds"] == [42] and doc["complete"] is True
    assert doc["stopped_at_cap"]["seeds_done"] == 1 and doc["n_rows"] == 0


def test_finalize_closes_a_run_stopped_at_its_cap(tmp_path, monkeypatch):
    import json
    import provenance
    _capped(tmp_path, monkeypatch)
    out = tmp_path / "f253_x.json"
    rows = [{"seed": 42, "minutes": 700.0, "lanes": {}}]
    rid, _ = provenance.start(out)
    provenance.write_result(out, m._doc("ieee_hw", rows, {}), m.__file__,
                            [42], rid)
    m.finalize("ieee_hw")
    doc = json.loads(out.read_text(encoding="utf-8"))
    assert doc["complete"] is True and doc["rows"] == rows
    assert doc["stopped_at_cap"]["seeds_done"] == 1


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('np.concatenate([parts["train"], parts["val"]])',
             'np.concatenate([parts["train"], parts["test"]])',
             'test_the_test_rows_stay_out_of_every_training_fold'),
            ('    return int(te.isin(set(tr.to_numpy())).sum())',
             '    return 0',
             'test_test_rows_copied_in_training_are_counted'),
            ('pipe.transform(Xev_raw)',
             'pipe.fit_transform(Xev_raw)',
             'test_the_feature_pipeline_is_fitted_on_training_rows_only'),
            ('             - r["lanes"][best]["test"]["auprc"] for r in rows])',
             '             + r["lanes"][best]["test"]["auprc"] for r in rows])',
             'test_the_proxy_gap_is_proxy_minus_the_best_lane'),
            ('        if at_cap(rows):',
             '        if False:',
             'test_a_run_stopped_at_its_cap_closes_and_says_so'),
            ('    if missing and "stopped_at_cap" not in meta:',
             '    if missing:',
             'test_a_run_stopped_at_its_cap_closes_and_says_so'),
            ('    if missing and "stopped_at_cap" not in meta:',
             '    if False:',
             'test_a_run_missing_a_planned_seed_is_not_complete'),
            ('    if doc.get("complete") is True:',
             '    if False:',
             'test_finalize_refuses_a_run_under_the_cap'),
            ('    new = _doc(protocol, rows, meta, complete=True)',
             '    new = _doc(protocol, rows, meta)',
             'test_finalize_closes_a_run_stopped_at_its_cap'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
