"""F229 (Sprint 36 Task B, #161): the dynamic range of each stored device
problem. Each refusal has its own test and a red proof."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f229_dynamic_range.py"
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

import f229_dynamic_range as f229  # noqa: E402


def test_the_range_is_the_librarys_figure():
    from eqc_models.ml.classifierbase import ClassifierBase
    rng = np.random.default_rng(0)
    J, C = rng.normal(size=(6, 6)), rng.normal(size=6)
    J[0, 1] = 0.0                                   # a zero is skipped
    obj = type("P", (), {"_J": J, "_C": C})()
    assert f229.dynamic_range_db(J, C) == pytest.approx(
        float(ClassifierBase.get_dynamic_range(obj)))
    assert f229.dynamic_range_db([[1.0]], [100.0]) == pytest.approx(20.0)


def test_an_all_zero_problem_is_refused():
    with pytest.raises(ValueError, match="every coefficient is zero"):
        f229.dynamic_range_db(np.zeros((2, 2)), np.zeros(2))


def test_a_row_with_two_ranges_is_refused():
    with pytest.raises(RuntimeError, match="2 different ranges"):
        f229.require_one_range("j1", {4.0, 5.0})


def test_a_stored_file_without_a_job_id_is_refused():
    with pytest.raises(RuntimeError, match="no job id"):
        f229.require_job_id("x.json", {"card": "F1"})


def _records(tmp_path, *docs):
    names = []
    for i, d in enumerate(docs):
        p = tmp_path / f"r{i}.json"
        p.write_text(json.dumps(d), encoding="utf-8")
        names.append(p.name)
    return names


def test_a_job_recorded_with_two_ranges_is_refused(tmp_path):
    names = _records(tmp_path,
                     {"rows": [{"job_id": "j1", "screen": {"dynamic_range_db": 4.0}}]},
                     {"rows": [{"job_id": "j1", "dynamic_range_db": 9.0}]})
    with pytest.raises(RuntimeError, match="recorded with two ranges"):
        f229.recorded(names, tmp_path)


def test_a_range_is_found_at_any_depth(tmp_path):
    names = _records(tmp_path,
                     {"rows": [{"job_id": "j1", "screen": {"dynamic_range_db": 4.0}},
                               {"job_id": "j2", "dynamic_range_db": 30.0},
                               {"job_id": "j3"}]})
    rec = f229.recorded(names, tmp_path)
    assert {k: v["dynamic_range_db"] for k, v in rec.items()} == {
        "j1": 4.0, "j2": 30.0}


def test_an_unmatched_job_is_listed_not_filled():
    rs = f229.rows([{"file": "a.json", "job_id": "j9", "card": "X",
                     "unit": "u", "device_type": "d", "seed": 1}], {})
    assert rs[0]["dynamic_range_db"] is None and "no range recorded" in rs[0]["reason"]
    assert f229.summary(rs)["unranged"] == ["a.json"]


def test_over_design_is_strictly_above_23_db():
    rec = {"a": {"dynamic_range_db": 23.0, "source": "s"},
           "b": {"dynamic_range_db": 23.5, "source": "s"}}
    rs = f229.rows([{"file": f"{j}.json", "job_id": j, "card": "X", "unit": j,
                     "device_type": "d", "seed": None} for j in "ab"], rec)
    assert [r["over_design"] for r in rs] == [False, True]
    assert f229.summary(rs)["n_over_design"] == 1


def test_the_seed_comes_from_the_file_its_problem_or_its_unit():
    assert f229.problem_seed({"seed": 44}) == 44
    assert f229.problem_seed({"problem": {"seed": 42}}) == 42
    assert f229.problem_seed({"unit": "b4_oilgas_43"}) == 43
    assert f229.problem_seed({"unit": "pool_1350"}) is None


def test_a_problem_without_a_record_is_ranged_from_its_stored_arrays(tmp_path):
    J, C = np.array([[1.0, -0.5], [-0.5, 2.0]]), np.array([0.25, -4.0])
    np.savez_compressed(tmp_path / "p.npz", J, C)
    got = f229.rows([{"job_id": "j", "arrays_file": "p.npz"}], {},
                    store=tmp_path)[0]
    assert got["dynamic_range_db"] == pytest.approx(f229.dynamic_range_db(J, C))
    assert "p.npz" in got["source"]
    assert f229.from_arrays(None, tmp_path) is None
    np.savez_compressed(tmp_path / "h.npz", J)
    with pytest.raises(RuntimeError, match="REFUSING: h.npz holds 1"):
        f229.from_arrays("h.npz", tmp_path)


def test_the_result_ranges_every_stored_problem():
    doc = json.loads(f229.OUT.read_text(encoding="utf-8"))
    files = sorted(p.name for p in f229.STORE.glob("*.json"))
    assert sorted(r["file"] for r in doc["rows"]) == files
    assert doc["summary"]["unranged"] == []
    assert "provenance" in doc


def _proof(old, new, node, label):
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_a_rerun_replaces_only_with_a_stated_reason(monkeypatch):
    import provenance
    seen = []

    def start(path, **kw):
        seen.append(kw.get("replace"))
        raise SystemExit("stopped before any work")
    monkeypatch.setattr(provenance, "start", start)
    for argv, want in (([], None), (["--replace", "a stated reason"],
                                    "a stated reason")):
        with pytest.raises(SystemExit, match="stopped"):
            f229.run(argv)
        assert seen[-1] == want


def test_each_refusal_can_fail():
    for old, new, node, label in (
            ("    return ap.parse_args(argv).replace\n",
             "    return \"a reason fixed in the module\"\n",
             "test_a_rerun_replaces_only_with_a_stated_reason",
             "a fixed replace reason"),
            ("    if nz.size == 0:\n", "    if False:\n",
             "test_an_all_zero_problem_is_refused", "an all-zero problem"),
            ("    if len(vals) != 1:\n", "    if False:\n",
             "test_a_row_with_two_ranges_is_refused", "a row with two ranges"),
            ('    if not d.get("job_id"):\n', "    if False:\n",
             "test_a_stored_file_without_a_job_id_is_refused",
             "a stored file without a job id"),
            ('            if job in out and out[job]["dynamic_range_db"] != v:\n',
             "            if False:\n",
             "test_a_job_recorded_with_two_ranges_is_refused",
             "a job recorded with two ranges"),
            ('over_design=hit["dynamic_range_db"] > design_db)',
             'over_design=hit["dynamic_range_db"] >= design_db)',
             "test_over_design_is_strictly_above_23_db",
             "23 dB itself read as over"),
            ("    if len(z.files) != 2:\n", "    if False:\n",
             "test_a_problem_without_a_record_is_ranged_from_its_stored_arrays",
             "stored arrays that are not (J, C)"),
            ('        hit = (rec.get(s["job_id"]) or from_arrays(s.get("arrays_file"), store)\n',
             '        hit = (rec.get(s["job_id"])\n',
             "test_a_problem_without_a_record_is_ranged_from_its_stored_arrays",
             "the stored arrays not read"),
            ('               or problems.get(s.get("problem_sha256")))\n',
             '               or None)\n',
             "test_a_problem_is_ranged_from_its_dry_run_by_hash",
             "the dry run's range not matched by hash"),
            ('            if sha in out and out[sha]["dynamic_range_db"] != float(v):\n',
             "            if False:\n",
             "test_a_problem_hash_with_two_ranges_is_refused",
             "a problem hash recorded with two ranges")):
        _proof(old, new, node, label)


def _dry(tmp_path, name, rows):
    (tmp_path / name).write_text(json.dumps({"rows": rows}), encoding="utf-8")
    return name


def test_a_problem_is_ranged_from_its_dry_run_by_hash(tmp_path):
    """Sprint 37: F161 and F143 store no arrays; their dry runs record the
    range beside the problem hash every metered send was checked against."""
    rel = _dry(tmp_path, "d.json", [{"hamiltonian_sha256": "abc",
                                     "dynamic_range_db": 8.1}])
    probs = f229.by_problem((rel,), tmp_path)
    got = f229.rows([{"job_id": "j", "problem_sha256": "abc"}], {},
                    store=tmp_path, problems=probs)[0]
    assert got["dynamic_range_db"] == 8.1 and got["source"] == rel
    miss = f229.rows([{"job_id": "k", "problem_sha256": "zzz"}], {},
                     store=tmp_path, problems=probs)[0]
    assert miss["dynamic_range_db"] is None


def test_a_problem_hash_with_two_ranges_is_refused(tmp_path):
    a = _dry(tmp_path, "a.json", [{"hamiltonian_sha256": "abc", "dynamic_range_db": 8.1}])
    b = _dry(tmp_path, "b.json", [{"hamiltonian_sha256": "abc", "dynamic_range_db": 9.0}])
    with pytest.raises(RuntimeError, match="two ranges"):
        f229.by_problem((a, b), tmp_path)
