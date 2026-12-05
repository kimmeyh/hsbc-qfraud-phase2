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


def test_rounding_kept_reports_data_lost_to_the_penalty():
    rng = np.random.default_rng(0)
    A = rng.uniform(-0.01, 0.01, (10, 10))
    J = (A + A.T) / 2
    C = rng.uniform(-0.01, 0.01, 10)
    lost = f25.rounding_kept(J, C, 3)          # the penalty sets the step
    assert lost["J_off_distinct"] == 1 and lost["J_off_corr_kept"] == 0.0
    assert lost["J_off_spread_in_steps"] < 1
    kept = f25.rounding_kept(J * 1e4, C * 1e2, 3)   # data spans many steps
    assert kept["J_off_distinct"] > 20 and kept["J_off_corr_kept"] > 0.99
    assert kept["C_corr_kept"] > 0.99


def test_the_level_fit_matches_p2_a11():
    assert f25.fitting_upper(60) == 14 and 60 * 15 <= 949
    assert f25.fitting_upper(136) == 5 and 136 * 6 <= 949
    assert f25.fitting_upper(10) == 15         # capped at 16 levels
    assert f25.fitting_upper(474) == 1         # 948 levels: the last fit


def test_a_pool_too_large_for_two_levels_is_refused():
    with pytest.raises(ValueError, match="cannot fit"):
        f25.fitting_upper(475)                 # 950 levels


def test_the_support_keeps_the_m_largest_with_ties_by_index():
    r = f25.support_from([0, 3, 1, 3, 0, 2], 2)
    assert r == {"support": [1, 3], "nonzero_before_cut": 4}
    assert f25.support_from([0, 0, 1], 5) == {"support": [2],
                                              "nonzero_before_cut": 1}
    assert f25.support_from([2, 2, 2], 2)["support"] == [0, 1]


def test_the_summary_sorts_each_gap_by_tol():
    rows = [{"seed": 42, "instance": "free", "methods": {
        "a": {"gap_to_greedy": -1e-3}, "b": {"gap_to_greedy": 1e-3},
        "c": {"gap_to_greedy": 1e-8}}}]
    s = f25.summary(rows)
    assert s["a"]["below_greedy"] == ["42/free"]
    assert s["b"]["above_greedy"] == ["42/free"]
    assert s["c"]["equal_greedy"] == ["42/free"]


def test_next_fold_columns_that_differ_are_refused():
    f25.require_same_columns(["b", "a"], ["a", "b"])
    with pytest.raises(RuntimeError, match="columns differ"):
        f25.require_same_columns(["a"], ["a", "b"])
    with pytest.raises(RuntimeError, match="columns differ"):
        f25.require_same_columns(["a", "b", "c"], ["a", "b"])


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
        f25.require_same_greedy(rec, -0.7 + 1e-8)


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
    rows[0] = {**rows[0], "emulator": {"emulator_U15": {}},
               "methods": {"greedy": {}}}
    assert f25.missing_rows(rows) == ["42/free/emulator_U15"]


def test_a_result_missing_an_instance_is_refused():
    rows = [{"seed": s, "instance": c, "methods": {}} for s in f25.SEEDS
            for c in f25.INSTANCES]
    assert f25.result_doc({}, rows, 4, 5, 1.0)["complete"] is True
    with pytest.raises(RuntimeError, match="not complete"):
        f25.result_doc({}, rows[1:], 4, 5, 1.0)


def test_a_rounding_result_missing_an_instance_is_refused():
    rows = [{"seed": s, "instance": c} for s in f25.SEEDS
            for c in f25.INSTANCES]
    assert f25.result_doc_rounding(rows, 1.0)["complete"] is True
    with pytest.raises(RuntimeError, match="not complete"):
        f25.result_doc_rounding(rows[1:], 1.0)


def test_f25_rounding_writes_one_complete_row_per_instance():
    import json
    import f25_rounding
    assert f25_rounding.LONG_RUN is False
    assert f25_rounding.OUT.name == "f25_rounding.json"
    if not f25_rounding.OUT.exists():
        pytest.skip("result not recorded in this checkout")
    doc = json.loads(f25_rounding.OUT.read_text(encoding="utf-8"))
    assert doc["complete"] is True and doc["metered_seconds"] == 0
    assert f25.missing_rows(doc["rows"]) == []
    assert doc["provenance"]["generator"].endswith("f25_rounding.py")


def test_the_rounding_result_refusal_can_fail():
    _proof("    if lacking:\n", "    if False:\n",
           "test_a_rounding_result_missing_an_instance_is_refused",
           "a rounding result missing an instance written complete")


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
             "test_a_run_over_its_cap_is_stopped", "a run over its cap"),
            ("    if lost or extra:\n", "    if False:\n",
             "test_next_fold_columns_that_differ_are_refused",
             "next-fold columns that differ"),
            ("                if k not in r.get(\"methods\", {})]\n",
             "                if False]\n",
             "test_a_run_missing_an_instance_is_not_complete",
             "an emulator arm with no selection"),
            ('            key = ("below_greedy" if v["gap_to_greedy"] < -TOL else\n',
             '            key = ("below_greedy" if v["gap_to_greedy"] < TOL else\n',
             "test_the_summary_sorts_each_gap_by_tol",
             "an equal result read as below greedy"),
            ("    keep = sorted(nz, key=lambda i: (-x[i], i))[:m]\n",
             "    keep = sorted(nz, key=lambda i: (-x[i], -i))[:m]\n",
             "test_the_support_keeps_the_m_largest_with_ties_by_index",
             "ties broken by the higher index")):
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


# ------------------------------------- F233 (Sprint 36 Task C, #162): depth
# The PR #145 review's test-depth items: `run()`'s wiring with stubbed
# loaders (each refusal it calls, in order), and direct tests of
# `emulator_arm` and `instance_row`. F223 reruns this code.

def test_an_arm_whose_samples_are_all_empty_has_no_best(monkeypatch):
    monkeypatch.setattr(f25.em, "solve_integer", lambda *a, **k: {
        "solutions": [np.zeros(4)] * f25.NUM_SAMPLES,
        "emulated": {"level_budget": 64, "step": 0.1}})
    a = f25.emulator_arm(np.eye(4), np.ones(4), 2, 15, 42)
    assert a["best"] is None and a["spread"] is None
    assert a["n_empty"] == f25.NUM_SAMPLES and a["n_reach_best"] == 0


def test_an_arm_reads_its_best_spread_and_ties(monkeypatch):
    sols = [np.array([1, 1, 0, 0]), np.array([0, 0, 1, 1]),
            np.array([1, 1, 0, 0]), np.zeros(4)]
    monkeypatch.setattr(f25.em, "solve_integer", lambda *a, **k: {
        "solutions": sols, "emulated": {"level_budget": 64, "step": 0.1}})
    objs = {(0, 1): -2.0, (2, 3): -1.0}
    monkeypatch.setattr(f25.ec, "solve_on_support", lambda J, C, s: tuple(s))
    monkeypatch.setattr(f25.ec, "objective", lambda J, C, w: objs[w])
    a = f25.emulator_arm(np.eye(4), np.ones(4), 2, 15, 42)
    assert a["best"]["support"] == [0, 1] and a["best"]["objective"] == -2.0
    assert a["spread"] == {"min": -2.0, "median": -2.0, "max": -1.0}
    assert a["n_reach_best"] == 2 and a["n_empty"] == 1


def _row_stubs(monkeypatch, best_sup=(4, 5)):
    import outcome_record
    objs = {(0, 1): -1.0, (2, 3): -1.5, tuple(best_sup): -1.2}
    monkeypatch.setattr(f25.ec, "problem", lambda H, y, lam: ("J", "C"))
    monkeypatch.setattr(f25.ec, "greedy", lambda J, C, m: {
        "objective": -1.0, "support": [0, 1]})
    monkeypatch.setattr(f25.ec, "solve_on_support",
                        lambda J, C, s: tuple(sorted(s)))
    monkeypatch.setattr(f25.ec, "objective", lambda J, C, w: objs[w])
    arms = []
    monkeypatch.setattr(f25, "emulator_arm", lambda J, C, m, U, s: (
        arms.append(U) or {"best": {"support": list(best_sup)}}))
    monkeypatch.setattr(f25, "score", lambda w, Hn: None)
    monkeypatch.setattr(outcome_record, "record", lambda *a, **k: {})
    return arms


REC = {"seed": 42, "instance": "free", "methods": {
    "greedy": {"objective": -1.0, "support": [0, 1]},
    "lp": {"objective": -1.5, "support": [2, 3]}}}


def test_an_instance_row_gives_each_gap_its_sign(monkeypatch):
    _row_stubs(monkeypatch)
    r = f25.instance_row(REC, np.zeros((60, 3)), None, 2, None, None, 1.0)
    e = r["methods"]["emulator_U15"]
    assert e["gap_to_greedy"] == pytest.approx(-0.2)          # below greedy
    assert e["gap_to_best_classical"] == pytest.approx(0.3)   # above the bound
    assert r["methods"]["best_classical"]["gap_to_greedy"] == pytest.approx(-0.5)
    assert r["best_classical_method"] == "lp"
    assert e["shared_with_greedy"] == 0


def test_an_instance_row_runs_each_distinct_u_once(monkeypatch):
    arms = _row_stubs(monkeypatch)
    f25.instance_row(REC, np.zeros((60, 3)), None, 2, None, None, 1.0)
    assert arms == [15, 14]
    arms.clear()
    r = f25.instance_row(REC, np.zeros((10, 3)), None, 2, None, None, 1.0)
    assert arms == [15]                     # fitting_upper(10) is 15 too
    assert sorted(r["emulator"]) == ["emulator_U15"]


class _Clock:
    def __init__(self, step):
        self.t, self.step = 0.0, step

    def perf_counter(self):
        self.t += self.step
        return self.t


def _run_stubs(monkeypatch, tmp_path, complete=True, reach=True, step=0.001,
               unscored=False):
    import json
    import provenance
    calls = []
    f176 = tmp_path / "f176.json"
    f176.write_text(json.dumps({"complete": complete, "rows": [
        {"seed": s, "instance": c, "lam_mult": 1.0}
        for s in f25.SEEDS for c in f25.INSTANCES]}), encoding="utf-8")
    monkeypatch.setattr(f25, "F176_OUT", f176)
    monkeypatch.setattr(provenance, "start",
                        lambda p, resumable: calls.append("start") or ("rid", None))
    monkeypatch.setattr(provenance, "write_result",
                        lambda *a: calls.append("write"))
    monkeypatch.setattr(f25, "search_check", lambda: calls.append("check") or {
        "cases": {"a": {"reaches_exact": reach}}, "n_cases": 1,
        "n_reach": int(reach)})
    monkeypatch.setattr(f25, "load_folds", lambda: calls.append("folds") or {
        "ynx": None, "eval_month": 4, "next_month": 5})
    monkeypatch.setattr(f25, "build_instances", lambda f: calls.append(
        "instances") or {(s, c): (None, None, 2, None)
                         for s in f25.SEEDS for c in f25.INSTANCES})

    def row(rec, *a):
        calls.append("row")
        r = {"seed": rec["seed"], "instance": rec["instance"],
             "methods": {"greedy": {"gap_to_greedy": 0.0}}}
        if unscored and len([c for c in calls if c == "row"]) == 1:
            r["emulator"] = {"emulator_U15": {}}
        return r
    monkeypatch.setattr(f25, "instance_row", row)
    monkeypatch.setattr(f25, "time", _Clock(step))
    return calls


def test_run_calls_its_steps_in_order(monkeypatch, tmp_path):
    calls = _run_stubs(monkeypatch, tmp_path)
    f25.run()
    assert calls == ["start", "check", "folds", "instances"] + ["row"] * 6 + [
        "write"]


def test_run_refuses_an_incomplete_f176_before_starting(monkeypatch, tmp_path):
    calls = _run_stubs(monkeypatch, tmp_path, complete=False)
    with pytest.raises(RuntimeError, match="not complete"):
        f25.run()
    assert calls == []


def test_run_stops_on_a_missed_check_before_any_data(monkeypatch, tmp_path):
    calls = _run_stubs(monkeypatch, tmp_path, reach=False)
    with pytest.raises(RuntimeError, match="missed the exact"):
        f25.run()
    assert calls == ["start", "check"]


def test_run_stops_at_its_cap_after_the_row_that_passed_it(monkeypatch,
                                                           tmp_path):
    calls = _run_stubs(monkeypatch, tmp_path, step=f25.CAP_S / 3)
    with pytest.raises(RuntimeError, match="over the"):
        f25.run()
    assert "write" not in calls and calls.count("row") < 6


def test_run_writes_nothing_when_an_arm_has_no_selection(monkeypatch,
                                                         tmp_path):
    calls = _run_stubs(monkeypatch, tmp_path, unscored=True)
    with pytest.raises(RuntimeError, match="not complete"):
        f25.run()
    assert "write" not in calls and calls.count("row") == 6


def test_each_run_refusal_can_fail():
    for old, new, node, label in (
            ("    require_complete(f176_doc)\n", "",
             "test_run_refuses_an_incomplete_f176_before_starting",
             "run() without the F176 completeness refusal"),
            ("    require_search_check(check)\n", "",
             "test_run_stops_on_a_missed_check_before_any_data",
             "run() without the search-check refusal"),
            ("        require_within_cap(time.perf_counter() - t0)\n", "",
             "test_run_stops_at_its_cap_after_the_row_that_passed_it",
             "run() without the cap"),
            ('        if a["best"]:\n', "        if False:\n",
             "test_an_instance_row_gives_each_gap_its_sign",
             "an arm's selection dropped from the row"),
            ("    for U in sorted({U_D10, fitting_upper(H.shape[0])}, reverse=True):\n",
             "    for U in sorted([U_D10, fitting_upper(H.shape[0])], reverse=True):\n",
             "test_an_instance_row_runs_each_distinct_u_once",
             "a U run twice when the fit is 15"),
            ('            "gap_to_greedy": obj - g["objective"],\n',
             '            "gap_to_greedy": g["objective"] - obj,\n',
             "test_an_instance_row_gives_each_gap_its_sign",
             "the gap to greedy with its sign reversed"),
            ("            \"n_empty\": len(samples) - len(scored)}\n",
             "            \"n_empty\": 0}\n",
             "test_an_arm_whose_samples_are_all_empty_has_no_best",
             "empty samples not counted")):
        _proof(old, new, node, label)
