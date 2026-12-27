"""F240 (Sprint 37 Task C): the cardinality form's energy, swap moves,
local-minimum count and relaxation bound of `f240_nonconvex.py`, checked
against brute force on small built instances; its refusals and its
recommendation rule, each term with a red proof."""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f240_nonconvex.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f240_nonconvex as f240  # noqa: E402


def _inst(n=9, seed=0):
    rng = np.random.default_rng(seed)
    H = rng.choice([-1.0, 1.0], size=(n, 40))
    J = H @ H.T / 40 + 0.1 * np.eye(n)
    C = rng.normal(size=n)
    return J, C


def _brute(J, C, m):
    return min(itertools.combinations(range(len(C)), m),
               key=lambda S: f240.energy(J, C, S, m))


def test_energy_is_the_equal_weight_quadratic():
    J, C = _inst()
    x = np.zeros(9)
    x[[1, 4, 7]] = 1 / 3
    assert f240.energy(J, C, [1, 4, 7], 3) == pytest.approx(x @ J @ x + C @ x)


def test_a_swap_delta_equals_the_energy_change():
    J, C = _inst()
    S = [0, 2, 5]
    inS = np.zeros(9, bool)
    inS[S] = True
    rowsum = J[:, inS].sum(axis=1)
    d = f240.swap_delta(J, C, 3, rowsum, 2, 6)
    assert d == pytest.approx(f240.energy(J, C, [0, 5, 6], 3)
                              - f240.energy(J, C, S, 3))


def test_swap_descent_ends_at_a_local_minimum():
    J, C = _inst()
    S = f240.swap_descent(J, C, 3, [0, 1, 2])
    e = f240.energy(J, C, S, 3)
    for a in S:
        for b in set(range(9)) - set(S):
            T = sorted(set(S) - {a} | {b})
            assert f240.energy(J, C, T, 3) >= e - 1e-12


def test_the_best_local_minimum_is_the_brute_force_optimum_here():
    J, C = _inst()
    lm = f240.local_minima(J, C, 3, starts=50)
    assert tuple(lm["best_support"]) == _brute(J, C, 3)


def test_two_separated_wells_give_two_local_minima():
    # Two blocks that each favor themselves: {0,1} and {2,3}.
    J = np.array([[1, -1, 3, 3], [-1, 1, 3, 3],
                  [3, 3, 1, -1], [3, 3, -1, 1]], float)
    C = np.zeros(4)
    assert f240.local_minima(J, C, 2, starts=30)["local_minima"] == 2


def test_the_relaxation_bounds_every_selection_below():
    J, C = _inst()
    r = f240.relaxation(J, C, 3, iters=5000)
    assert r["value"] <= f240.energy(J, C, _brute(J, C, 3), 3) + 1e-9
    assert np.all(r["w"] <= 1 / 3 + 1e-9) and r["w"].sum() == pytest.approx(1.0)


def test_the_capped_projection_is_feasible():
    w = f240.project_capped_simplex(np.array([5.0, 0.1, -2.0, 0.3]), 0.5)
    assert w.sum() == pytest.approx(1.0)
    assert w.max() <= 0.5 + 1e-12 and w.min() >= 0


def test_annealing_returns_m_distinct_learners():
    J, C = _inst()
    S = f240.annealing(J, C, 3, seed=0, steps=500)
    assert len(set(S)) == 3


def test_the_finest_step_reads_the_smallest_gap():
    assert f240.finest_step([[0.1, 0.2, 0.7], [0.1, 0.25, 0.65]]) == pytest.approx(0.05)


def test_the_stored_f218_samples_are_read():
    s = f240.device_samples(42, "free")
    assert len(s) == 8 and len(s[0]) == 60


# -------------------------------------------------- refusals and rules

def test_a_checked_design_passes():
    f240.require_checked({"convexity": {"local_minima": 3,
                                        "classical_gap": {}}})


def test_a_design_without_the_check_is_refused():
    with pytest.raises(RuntimeError, match="no convexity check"):
        f240.require_checked({"form": "integer"})


def test_a_check_without_a_minimum_count_is_refused():
    with pytest.raises(RuntimeError, match="no local-minimum count"):
        f240.require_checked({"convexity": {"classical_gap": {}}})


def test_a_check_without_the_gap_is_refused():
    with pytest.raises(RuntimeError, match="no classical gap"):
        f240.require_checked({"convexity": {"local_minima": 2}})


def test_a_run_over_the_cap_is_refused():
    with pytest.raises(RuntimeError, match="over the"):
        f240.require_within_cap(1201.0)
    f240.require_within_cap(1199.0)


def test_one_local_minimum_is_not_non_convex():
    assert not f240.non_convex(1)
    assert f240.non_convex(2)


def test_proposed_when_every_term_holds():
    assert f240.worth_proposing(True, -1.0, -0.9, -0.9)


def test_a_convex_form_is_not_proposed():
    assert not f240.worth_proposing(False, -1.0, -0.9, -0.9)


def test_not_proposed_when_greedy_is_as_good():
    assert not f240.worth_proposing(True, -1.0, -1.0 + 1e-7, -0.9)


def test_not_proposed_when_the_rounded_relaxation_is_as_good():
    assert not f240.worth_proposing(True, -1.0, -0.9, -1.0 + 1e-7)


# ------------------------------------------------------------ red proofs

def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_missing_check_refusal_can_fail():
    _proof('        raise RuntimeError("the design carries no convexity check (P2-A19)")',
           "        pass", "test_a_design_without_the_check_is_refused",
           "a design without the check accepted")


def test_the_minimum_count_refusal_can_fail():
    _proof('        raise RuntimeError("the convexity check has no local-minimum count")',
           "        pass", "test_a_check_without_a_minimum_count_is_refused",
           "a check without a count accepted")


def test_the_gap_refusal_can_fail():
    _proof('        raise RuntimeError("the convexity check has no classical gap")',
           "        pass", "test_a_check_without_the_gap_is_refused",
           "a check without the gap accepted")


def test_the_cap_refusal_can_fail():
    _proof("    if elapsed_s > cap_s:", "    if False:",
           "test_a_run_over_the_cap_is_refused", "a run over the cap accepted")


def test_the_non_convex_threshold_can_fail():
    _proof("    return local_minima >= 2", "    return local_minima >= 1",
           "test_one_local_minimum_is_not_non_convex", "one minimum read as non-convex")


def test_the_convexity_term_can_fail():
    _proof("    return bool(is_non_convex and best < greedy - BEAT_BY",
           "    return bool(best < greedy - BEAT_BY",
           "test_a_convex_form_is_not_proposed", "convexity term dropped")


def test_the_greedy_term_can_fail():
    _proof("    return bool(is_non_convex and best < greedy - BEAT_BY",
           "    return bool(is_non_convex",
           "test_not_proposed_when_greedy_is_as_good", "greedy term dropped")


def test_the_relaxation_term_can_fail():
    _proof("                and best < relaxed_rounded - BEAT_BY)",
           "                )",
           "test_not_proposed_when_the_rounded_relaxation_is_as_good",
           "relaxation term dropped")


# ------------------------------------------------ the run paths' refusals
def test_a_missing_stored_response_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(f240, "SAMPLES", tmp_path)
    with pytest.raises(RuntimeError, match="expected one stored response for 42/free, found 0"):
        f240.device_samples(42, "free")


def test_a_stored_response_with_no_samples_is_refused(tmp_path, monkeypatch):
    (tmp_path / "f218_42_free_x.json").write_text(
        '{"response": {"results": {"solutions": []}}}', encoding="utf-8")
    monkeypatch.setattr(f240, "SAMPLES", tmp_path)
    with pytest.raises(RuntimeError, match="the stored response for 42/free holds no samples"):
        f240.device_samples(42, "free")


class _LyingDict(dict):
    """Iterates its items but reports one more, so a count check that
    compares the loop's output with `len()` of the same dict fails."""

    def __len__(self):
        return super().__len__() + 1


def test_a_run_missing_instances_is_refused(tmp_path, monkeypatch):
    """`run` refuses when fewer rows ran than instances were built. The
    instances, the F176 and F218 files and provenance are stand-ins."""
    import f25_emulator as fe
    import provenance
    f176 = tmp_path / "f176.json"
    f176.write_text('{"rows": [{"lam_mult": 1.0}]}', encoding="utf-8")
    f218 = tmp_path / "f218.json"
    f218.write_text('{"rows": []}', encoding="utf-8")
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    monkeypatch.setattr(fe, "F176_OUT", f176)
    monkeypatch.setattr(f240, "F218_OUT", f218)
    monkeypatch.setattr(fe, "load_folds", lambda: {})
    monkeypatch.setattr(fe, "build_instances", lambda folds: _LyingDict())
    with pytest.raises(RuntimeError, match="0 of 1 instances ran"):
        f240.run()
