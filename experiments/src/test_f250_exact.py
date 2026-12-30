"""F250 (Sprint 38 Task E): the selection and gap refusals, the form."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f250_exact.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f250_exact as m  # noqa: E402


def _problem(n=12, seed=0):
    rng = np.random.default_rng(seed)
    H = rng.choice([-1.0, 1.0], size=(n, 40))
    y = rng.choice([-1.0, 1.0], size=40)
    J = H @ H.T / 40 + 2.0 * np.eye(n)
    C = -2.0 * H @ y / 40
    return J, C


def test_a_selection_of_the_wrong_size_is_refused():
    with pytest.raises(ValueError, match="expected exactly 3"):
        m.require_selection([0, 1], 10, 3)


def test_a_repeated_index_is_refused():
    with pytest.raises(ValueError, match="2 distinct of 3"):
        m.require_selection([0, 1, 1], 10, 3)


def test_an_index_out_of_range_is_refused():
    with pytest.raises(ValueError, match="out of range"):
        m.require_selection([0, 1, 10], 10, 3)


def test_a_dual_bound_above_the_best_energy_is_refused():
    with pytest.raises(ValueError, match="above the best energy"):
        m.certified_gap(-1.0, -0.5)
    assert m.certified_gap(-1.0, -1.25) == 0.25


def test_scip_closes_the_gap_on_a_small_problem_and_matches_enumeration():
    import itertools
    J, C = _problem()
    k = 3
    best = min(m.energy(J, C, S, k)
               for S in itertools.combinations(range(12), k))
    r = m.scip(J, C, k, 60)
    assert abs(r["energy"] - best) < 1e-9
    assert m.certified_gap(r["energy"], r["dual_bound"]) < 1e-6


def test_repair_returns_exactly_m():
    J, C = _problem()
    for x in (np.ones(12), np.zeros(12), np.eye(12)[0]):
        assert len(m.repair(J, C, x, 4)) == 4


def test_the_penalty_form_prefers_m_ones():
    J, C = _problem()
    Jp, Cp, _ = m.penalized(J, C, 3)

    def e(x):
        return float(x @ Jp @ x + Cp @ x)
    on = np.zeros(12)
    on[:3] = 1
    assert e(on) < e(np.ones(12)) and e(on) < e(np.zeros(12))


NL = chr(10)


def test_a_tied_group_at_the_cutoff_is_shared():
    y, p = np.array([1, 0, 1, 0, 0]), np.array([.9, .5, .5, .5, .1])
    assert m.expected_recall(y, p, 1) == 0.5
    assert np.isclose(m.expected_recall(y, p, 2), (1 + 1 / 3) / 2)
    assert m.expected_recall(y, p, 4) == 1.0


def test_ties_refuses_an_incomplete_result_and_changed_scores(tmp_path, monkeypatch):
    import json
    f = tmp_path / "f250_x.json"
    monkeypatch.setattr(m, "OUT", f)
    f.write_text(json.dumps({"complete": False}), encoding="utf-8")
    with pytest.raises(SystemExit, match="complete result"):
        m.add_ties()
    (tmp_path / "s.npz").write_bytes(b"x")
    monkeypatch.setattr(m, "ROOT", tmp_path)
    block = {"test_scores": {"path": "s.npz", "sha256": "0" * 64}}
    f.write_text(json.dumps({"complete": True, "part_b": [
        {"solvers": {"annealing": {"outcome": block}}}]}), encoding="utf-8")
    with pytest.raises(RuntimeError, match="differs from its block"):
        m.add_ties()


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    size = "    if len(S) != m or len(set(S)) != m:" + NL
    for old, new, node, label in (
            (size, "    if False:" + NL,
             "test_a_selection_of_the_wrong_size_is_refused",
             "a short selection"),
            (size, "    if len(S) != m:" + NL,
             "test_a_repeated_index_is_refused", "a repeated index"),
            ("    if S and (S[0] < 0 or S[-1] >= n):" + NL,
             "    if False:" + NL,
             "test_an_index_out_of_range_is_refused", "an index out of range"),
            ("    if gap < -1e-7:" + NL, "    if False:" + NL,
             "test_a_dual_bound_above_the_best_energy_is_refused",
             "a dual bound above the energy"),
            ('            if hashlib.sha256(raw).hexdigest() != t["sha256"]:' + NL,
             "            if False:" + NL,
             "test_ties_refuses_an_incomplete_result_and_changed_scores",
             "ties read changed scores")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def test_a_seed_without_exactly_one_stored_problem_is_refused(
        tmp_path, monkeypatch):
    monkeypatch.setattr(m, "SAMPLES", tmp_path)
    with pytest.raises(RuntimeError, match="found 0"):
        m.ulb_problem(42)
    for k in "ab":
        np.savez(tmp_path / f"f204_ulb_42_{k}.npz", np.eye(2), np.ones(2))
    with pytest.raises(RuntimeError, match="found 2"):
        m.ulb_problem(42)


def _refit(monkeypatch, J, C):
    import f157_device_lanes as dl
    monkeypatch.setattr(dl, "fit_unit", lambda ds, seed: {
        "problem": {"J": J, "C": C},
        "tests": {"test": (np.array([0, 1]), None)}})


# "shape": a 1 x 1 matrix broadcasts against the stored one, so only the
# shape term can refuse it.
@pytest.mark.parametrize("J, C, stored", [
    pytest.param(np.ones((1, 1)), np.ones(2), np.ones((2, 2)), id="shape"),
    pytest.param(np.eye(2) + 1e-9, np.ones(2), np.eye(2), id="J"),
    pytest.param(np.eye(2), np.ones(2) + 1e-9, np.eye(2), id="C")])
def test_a_refit_that_is_not_the_stored_problem_is_refused(
        monkeypatch, J, C, stored):
    _refit(monkeypatch, J, C)
    with pytest.raises(RuntimeError, match="not F204's stored problem"):
        m.ulb_test_matrix(42, stored, np.ones(2))


def test_a_refit_with_no_test_row_matrix_is_refused(monkeypatch):
    _refit(monkeypatch, np.eye(2), np.ones(2))
    with pytest.raises(RuntimeError, match="no test-row learner matrix"):
        m.ulb_test_matrix(42, np.eye(2), np.ones(2))


def test_an_unknown_mode_is_refused():
    with pytest.raises(SystemExit, match="mode required"):
        m.main(["other"])


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    if len(files) != 1:',
             '    if False:',
             'test_a_seed_without_exactly_one_stored_problem_is_refused'),
            ('if P["J"].shape != J.shape or not (',
             'if not (',
             'test_a_refit_that_is_not_the_stored_problem_is_refused[shape]'),
            ('np.allclose(P["J"], J, rtol=0, atol=1e-12)',
             'True',
             'test_a_refit_that_is_not_the_stored_problem_is_refused[J]'),
            ('np.allclose(P["C"], C, rtol=0, atol=1e-12)',
             'True',
             'test_a_refit_that_is_not_the_stored_problem_is_refused[C]'),
            ('    if not Hte:',
             '    if False:',
             'test_a_refit_with_no_test_row_matrix_is_refused'),
            ('        raise SystemExit("mode required: part_a | part_b | ties")',
             '        return 0',
             'test_an_unknown_mode_is_refused')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


def test_a_negative_index_is_refused():
    with pytest.raises(ValueError, match="out of range"):
        m.require_selection([-1, 0, 1], 10, 3)


def test_an_extra_repeated_index_is_refused():
    with pytest.raises(ValueError, match="3 distinct of 4"):
        m.require_selection([0, 1, 2, 2], 10, 3)


def test_the_test_row_matrix_is_the_one_kept(monkeypatch):
    import f157_device_lanes as dl
    import qubo_proxy as qp
    train, test = np.ones((2, 5)), np.array([[1.0, -1.0], [-1.0, 1.0]])
    monkeypatch.setattr(qp, "h_matrix", lambda clf, X: X)

    def fit_unit(ds, seed):
        for X in (train, test, train):
            qp.h_matrix(None, X)
        return {"problem": {"J": np.eye(2), "C": np.ones(2)},
                "tests": {"test": (np.array([0, 1]), None)}}
    monkeypatch.setattr(dl, "fit_unit", fit_unit)
    H, y = m.ulb_test_matrix(42, np.eye(2), np.ones(2))
    assert np.array_equal(H, test) and list(y) == [0, 1]


def test_part_b_checks_each_solvers_selection(monkeypatch):
    import outcome_record as orec
    short = {"energy": -1.0, "dual_bound": -1.0, "support": [0, 1]}
    monkeypatch.setattr(m, "ulb_problem", lambda s: (
        np.eye(50), np.ones(50), m.ROOT / "x.npz"))
    monkeypatch.setattr(m, "ulb_test_matrix", lambda *a: (
        np.ones((50, 4)), np.array([0, 1, 0, 1])))
    for f in ("annealing_until", "swap_until", "emulator_until", "scip"):
        monkeypatch.setattr(m, f, lambda *a, **k: dict(short))
    monkeypatch.setattr(orec, "record", lambda *a, **k: {
        "at_budget_on_test": {"recall": 0.0}})
    with pytest.raises(ValueError, match=f"expected exactly {m.M_ULB}"):
        m.part_b((42,))


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('S[0] < 0 or ',
             '',
             'test_a_negative_index_is_refused'),
            ('len(S) != m or len(set(S)) != m',
             'len(set(S)) != m',
             'test_an_extra_repeated_index_is_refused'),
            ('if H.shape == (len(C), len(y_te))]',
             'if True]',
             'test_the_test_row_matrix_is_the_one_kept'),
            ('            S = require_selection(r["support"], len(C), m)',
             '            S = r["support"]',
             'test_part_b_checks_each_solvers_selection'),
            ('    if doc.get("complete") is not True:',
             '    if False:',
             'test_ties_refuses_an_incomplete_result_and_changed_scores'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
