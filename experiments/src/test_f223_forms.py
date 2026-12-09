"""F223 (Sprint 36 Task D, #163; amendment P2-A13): the form chosen by the
data it keeps, the shared rounding measure, and the continuous arm.

The pure pieces and every refusal, each refusal and rule with a red proof.
No dataset is loaded; zero metered.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import device_resolution as dres  # noqa: E402
import f223_forms as f223  # noqa: E402
import f25_emulator as fe  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "f223_forms.py"
DRES = ROOT / "experiments" / "src" / "device_resolution.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _problem(n=6, seed=0, diag=2.0):
    rng = np.random.default_rng(seed)
    H = rng.normal(size=(n, 40))
    J = H @ H.T / 40 + diag * np.eye(n)
    C = rng.normal(size=n) * 0.5
    return J, C


# ------------------------------------------------- the shared measure

def test_the_shared_measure_matches_f25s_on_the_integer_problem():
    J, C = _problem()
    Ji, Ci, _ = fe.integer_problem(J, C, 2)
    k = dres.rounding_kept(Ji, Ci)
    assert {x: k[x] for x in k if x != "min_corr_kept"} == fe.rounding_kept(J, C, 2)
    assert k["min_corr_kept"] == min(k["J_off_corr_kept"], k["C_corr_kept"])


def test_the_measure_rounds_with_one_shared_step():
    J = np.array([[200.0, 1.0], [1.0, 200.0]])
    C = np.array([0.6, 0.8])
    k = dres.rounding_kept(J, C)
    assert k["step"] == pytest.approx(1.0)
    assert k["C_distinct"] == 1 and k["C_corr_kept"] == 0.0   # both round to 1


def test_an_all_zero_problem_is_refused_by_the_measure():
    with pytest.raises(ValueError, match="every coefficient is zero"):
        dres.rounding_kept(np.zeros((2, 2)), np.zeros(2))


def test_a_loss_is_warned_and_a_kept_problem_is_not(capsys):
    lost = {"min_corr_kept": 0.98, "J_off_distinct": 3, "C_distinct": 2}
    assert dres.warn_if_lost(lost, "x") is True
    assert "WARNING: x" in capsys.readouterr().err
    kept = {**lost, "min_corr_kept": 0.99}
    assert dres.warn_if_lost(kept, "x") is False
    assert capsys.readouterr().err == ""


def test_every_dry_run_records_what_the_rounding_kept():
    import eqc_submit
    from eqc_models.ml.classifierqboost import QBoostClassifier
    rng = np.random.default_rng(7)
    X = rng.normal(size=(200, 4)).astype(np.float32)
    y = np.where(X[:, 0] > 0, 1, -1)
    clf = QBoostClassifier(relaxation_schedule=2, num_samples=2,
                           lambda_coef=0.01, weak_cls_type="dct",
                           weak_cls_strategy="sequential")
    sent: list = []
    with eqc_submit.offline_solver(sent, device_type="dirac-3s"):
        clf.fit(X, y)
    assert sent[0]["rounding_kept"] == dres.rounding_kept(clf._J, clf._C)


def test_every_emulated_problem_records_what_the_rounding_kept():
    import dirac3_emulator as em
    J, C = _problem()
    got = em.solve_integer(J, C, np.full(6, 3), 2)
    assert got["emulated"]["rounding_kept"] == dres.rounding_kept(J, C)
    assert got["emulated"]["dynamic_range_db"] > 0
    model = type("M", (), {"_J": J, "_C": C})()
    out = em.Dirac3Emulator("emulate", iters=5).solve(model, num_samples=2)
    assert out["emulated"]["rounding_kept"] == dres.rounding_kept(J, C)


# ------------------------------------------------------------ the forms

def test_each_form_sends_its_arrays():
    J, C = _problem()
    Js, Cs = f223.sent_arrays("continuous_sum", J, C, 2, "free")
    assert np.array_equal(Js, J) and np.array_equal(Cs, C)
    Ji, Ci, _ = fe.integer_problem(J, C, 2)
    Js, Cs = f223.sent_arrays("integer_T8m", J, C, 2, "free")
    assert np.array_equal(Js, Ji) and np.array_equal(Cs, Ci)
    Jt, Ct, _ = fe.integer_problem(J, C, 2, T=2 * 14 / 2)
    Js, Cs = f223.sent_arrays("integer_TmU2", J, C, 2, "free")
    assert np.array_equal(Js, Jt) and np.array_equal(Cs, Ct)
    with pytest.raises(ValueError, match="unknown form"):
        f223.sent_arrays("binary_stqp", J, C, 2, "free")


def test_a_sum_target_m_learners_cannot_reach_is_refused():
    f223.require_reachable(25, 5, 62.5)
    with pytest.raises(ValueError, match="cannot be reached"):
        f223.require_reachable(25, 5, 200)          # P2-A12's error


def test_a_forms_score_is_its_worst_kept_correlation():
    rows = [{"J_off_corr_kept": 0.9, "C_corr_kept": 0.95},
            {"J_off_corr_kept": 0.97, "C_corr_kept": 0.85}]
    assert f223.form_score(rows) == 0.85


def test_the_highest_score_wins_and_a_tie_goes_to_the_proven_form():
    assert f223.choose({"continuous_sum": 0.5, "integer_T8m": 0.9}) == \
        "integer_T8m"
    assert f223.choose({"continuous_sum": 0.8995, "integer_T8m": 0.9}) == \
        "continuous_sum"
    assert f223.choose({"integer_TmU2": 0.9, "integer_T8m": 0.9}) == \
        "integer_T8m"


def test_an_integer_choice_stops_the_continuous_run():
    f223.require_continuous("continuous_sum")
    with pytest.raises(RuntimeError, match="Build the integer arm"):
        f223.require_continuous("integer_T8m")


# ------------------------------------------------------- the continuous arm

def test_the_reading_keeps_the_m_largest_with_ties_by_index():
    assert f223.top_m([0.1, 0.3, 0.3, 0.0, 0.2], 2) == [1, 2]
    assert f223.top_m([0.25, 0.25, 0.25, 0.25], 3) == [0, 1, 2]


def test_a_convex_rounded_problem_gets_its_exact_optimum():
    J, C = _problem(n=8)
    arm = f223.continuous_arm(J, C, 3, seed=1)
    assert arm["rounded_convex"] is True and len(arm["samples"]) == 8
    ex = arm["exact_rounded"]["energy_rounded"]
    assert ex <= min(s["energy_rounded"] for s in arm["samples"]) + 1e-9
    assert abs(arm["exact_rounded"]["w"].sum() - 1.0) < 1e-9


def test_a_non_convex_rounded_problem_has_no_exact_reference():
    J, C = _problem(n=6, diag=0.0)
    J = J - 5.0 * np.eye(6)                       # indefinite
    arm = f223.continuous_arm(J, C, 2, seed=1)
    assert arm["rounded_convex"] is False and arm["exact_rounded"] is None


def test_a_result_missing_an_instance_is_refused():
    rows = [{"seed": s, "instance": c, "methods": {}}
            for s in fe.SEEDS for c in fe.INSTANCES]
    assert f223.result_doc({}, "continuous_sum", rows, 4, 5, 1.0)["complete"]
    with pytest.raises(RuntimeError, match="not complete"):
        f223.result_doc({}, "continuous_sum", rows[1:], 4, 5, 1.0)


# ------------------------------------------------------------ red proofs

def _proof(path, old, new, node, label):
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(path, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_each_rule_can_fail():
    for path, old, new, node, label in (
            (SRC, "    if m * U < T:\n", "    if False:\n",
             "test_a_sum_target_m_learners_cannot_reach_is_refused",
             "an unreachable sum target"),
            (SRC, "    tied = [f for f, s in scores.items() if best - s <= TIE]\n",
             "    tied = [f for f, s in scores.items() if best - s <= 0]\n",
             "test_the_highest_score_wins_and_a_tie_goes_to_the_proven_form",
             "no tie window"),
            (SRC, '    return float(min(min(k["J_off_corr_kept"], k["C_corr_kept"])\n',
             '    return float(min(max(k["J_off_corr_kept"], k["C_corr_kept"])\n',
             "test_a_forms_score_is_its_worst_kept_correlation",
             "the better of the two correlations scored"),
            (SRC, '    if chosen != "continuous_sum":\n', "    if False:\n",
             "test_an_integer_choice_stops_the_continuous_run",
             "an integer choice run on the continuous arm"),
            (SRC, "    if convex:\n", "    if True:\n",
             "test_a_non_convex_rounded_problem_has_no_exact_reference",
             "a local optimum called exact"),
            (SRC, "    if missing:\n", "    if False:\n",
             "test_a_result_missing_an_instance_is_refused",
             "a result missing an instance written complete"),
            (DRES, "    if not step > 0:\n        raise ValueError(\"every coefficient is zero; nothing to round\")\n    Jq, Cq",
             "    if False:\n        raise ValueError(\"every coefficient is zero; nothing to round\")\n    Jq, Cq",
             "test_an_all_zero_problem_is_refused_by_the_measure",
             "an all-zero problem measured"),
            (DRES, '    lost = kept["min_corr_kept"] < KEPT_WARN\n',
             '    lost = kept["min_corr_kept"] <= KEPT_WARN\n',
             "test_a_loss_is_warned_and_a_kept_problem_is_not",
             "0.99 itself warned")):
        _proof(path, old, new, node, label)
