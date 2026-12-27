"""F221 (Sprint 37 Task G): the fit and held-out separation, the keep
rule and the distance measure of `f221_emulator_fit.py`; each rule with
a red proof."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f221_emulator_fit.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f221_emulator_fit as f221  # noqa: E402


def test_the_module_sets_are_disjoint():
    f221.require_disjoint(f221.FIT_SEEDS, f221.HELD_OUT_SEEDS)


def test_an_overlap_is_refused():
    with pytest.raises(RuntimeError, match="in both"):
        f221.require_disjoint((42, 43), (43,))


def test_a_change_is_kept_only_when_held_out_falls():
    assert f221.require_held_out_gain(0.001, 0.002)
    assert not f221.require_held_out_gain(0.002, 0.002)
    assert not f221.require_held_out_gain(0.003, 0.002)


def test_the_distance_is_the_mean_largest_weight_gap():
    d = f221.distance([np.array([0.5, 0.5]), np.array([0.7, 0.3])], [0.5, 0.5])
    assert d == pytest.approx(0.1)


def test_unrounded_emulation_reaches_the_optimum():
    J = np.array([[2.0, 0.5], [0.5, 1.0]])
    C = np.array([-1.0, 0.2])
    s = f221.emulate(J, C, None, 2000, 0)
    assert max(np.abs(x - s[0]).max() for x in s) < 1e-6


def test_a_copy_of_the_fitted_answers_is_chosen_but_not_kept():
    """The plan's reference (Sprint 37, show the rule can fire): a
    'setting' that returns the device's answers on the fitted instances
    wins the fit and must not be kept on held-out instances."""
    rng = np.random.default_rng(0)
    device = {k: rng.dirichlet(np.ones(6)) for k in ("f1", "f2", "h1", "h2")}
    fitted = ("f1", "f2")
    current = {k: [device[k] + 0.002 * rng.standard_normal(6)] for k in device}
    copy = {k: [device[k] if k in fitted else device["f1"]] for k in device}

    def mean(setting, keys):
        return np.mean([f221.distance(setting[k], device[k]) for k in keys])
    fit = {"current": mean(current, fitted), "copy": mean(copy, fitted)}
    assert min(fit, key=fit.get) == "copy"
    held = ("h1", "h2")
    assert not f221.require_held_out_gain(mean(copy, held), mean(current, held))


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_overlap_refusal_can_fail():
    _proof("    if set(fit) & set(held):", "    if False:",
           "test_an_overlap_is_refused", "an overlapping held-out set accepted")


def test_the_keep_rule_can_fail():
    _proof("    return bool(chosen < current)", "    return bool(chosen <= current)",
           "test_a_change_is_kept_only_when_held_out_falls",
           "a change kept with no held-out gain")


def test_a_run_with_no_held_out_instance_is_refused(tmp_path, monkeypatch):
    """Only fit-seed instances are built, so the held-out set is empty and
    `run` refuses before any reading. The instances, the device samples,
    the emulator and provenance are stand-ins; nothing is written."""
    import f223_forms as f223
    import f240_nonconvex as f240
    import f25_emulator as fe
    import provenance
    f176 = tmp_path / "f176.json"
    f176.write_text('{"rows": [{"lam_mult": 1.0}]}', encoding="utf-8")
    f218 = tmp_path / "f218.json"
    f218.write_text('{"rows": []}', encoding="utf-8")
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    monkeypatch.setattr(fe, "F176_OUT", f176)
    monkeypatch.setattr(f221, "F218_OUT", f218)
    monkeypatch.setattr(fe, "load_folds", lambda: None)
    monkeypatch.setattr(fe, "build_instances", lambda folds: {
        (f221.FIT_SEEDS[0], "free"): (None, None, 1, None)})
    monkeypatch.setattr(fe.ec, "problem", lambda H, y, lam: (np.eye(2), np.ones(2)))
    w = np.array([0.5, 0.5])
    monkeypatch.setattr(f240, "device_samples", lambda seed, c: [w])
    monkeypatch.setattr(f223, "reading", lambda J, C, m, s: {"objective": 0.0})
    monkeypatch.setattr(f221, "emulate", lambda J, C, R, steps, seed: [w])
    with pytest.raises(RuntimeError, match="the fit or the held-out set has no instance"):
        f221.run()
