"""F207 (Sprint 37 Task J): the refusals and the emulator-versus-exact
comparison of `f207_qsvm_emulated.py`, on built rows; each refusal with
a red proof."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f207_qsvm_emulated.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f207_qsvm_emulated as f207  # noqa: E402


def _rows(drop=None):
    rows = [{"seed": s, "arm": a, "test_auprc": 0.2 + 0.01 * (a == "exact"),
             "weights": [0.5, 0.5] if a == "exact" else [0.5, 0.5 + 1e-3 * (s % 2)]}
            for s in f207.SEEDS for a in f207.ARMS]
    return [r for r in rows if (r["seed"], r["arm"]) != drop]


def test_a_complete_set_passes():
    f207.require_complete(_rows())


def test_a_missing_arm_is_refused():
    with pytest.raises(RuntimeError, match="not complete"):
        f207.require_complete(_rows(drop=(45, "exact")))


def test_a_run_over_the_cap_is_refused():
    with pytest.raises(RuntimeError, match="over the"):
        f207.require_within_cap(f207.CAP_S + 1)
    f207.require_within_cap(f207.CAP_S - 1)


def test_the_emulator_equals_exact_only_within_the_tolerance():
    assert f207.same_as_exact([0.5, 0.5], [0.5, 0.5 + 5e-7])
    assert not f207.same_as_exact([0.5, 0.5], [0.5, 0.501])


def test_the_summary_counts_seeds_and_compares_with_b5():
    s = f207.summary(_rows())
    assert s["emulator_equals_exact_seeds"] == 5
    assert s["mean_auprc_emulate_minus_exact"] == pytest.approx(-0.01)
    assert s["exact"]["above_b5_device_mean"] is False
    assert s["b5_device_mean"] == 0.212


def test_b5s_recorded_features_are_read():
    cols = f207.b5_recorded_features(51)
    assert len(cols) == 13 and "V14" in cols


def test_a_seed_b5_did_not_record_is_refused(tmp_path):
    import json
    p = tmp_path / "b5.json"
    p.write_text(json.dumps({"rows": [{"protocol": "temporal", "seed": None,
                                       "features_used": ["V1"] * 13}]}))
    with pytest.raises(RuntimeError, match="no single 13-feature row"):
        f207.b5_recorded_features(42, p)


def test_the_b5_feature_refusal_can_fail():
    _proof("    if len(rows) != 1 or len(rows[0][\"features_used\"]) != K:",
           "    if False:", "test_a_seed_b5_did_not_record_is_refused",
           "a seed with no B5 row accepted")


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_completeness_refusal_can_fail():
    _proof("    if missing:\n", "    if False:\n",
           "test_a_missing_arm_is_refused", "a missing arm accepted")


def test_the_cap_refusal_can_fail():
    _proof("    if elapsed_s > cap_s:", "    if False:",
           "test_a_run_over_the_cap_is_refused", "a run over the cap accepted")


def test_the_tolerance_can_fail():
    _proof("    return bool(np.max(np.abs(np.asarray(w_emu) - np.asarray(w_exact))) <= tol)",
           "    return True",
           "test_the_emulator_equals_exact_only_within_the_tolerance",
           "every emulator answer read as exact")


def test_a_run_with_a_repeated_row_is_refused(monkeypatch):
    """Every seed has both arms, but one arm twice: the row count check in
    `run` refuses it. The data, the fits and provenance are stand-ins."""
    import data
    import provenance
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    monkeypatch.setattr(data, "load_ulb", lambda: None)
    rows = _rows()

    def seed_rows(df, seed, b5_features):
        mine = [r for r in rows if r["seed"] == seed]
        return mine + mine[:1] if seed == f207.SEEDS[0] else mine
    monkeypatch.setattr(f207, "seed_rows", seed_rows)
    with pytest.raises(RuntimeError, match=f"21 rows, expected {2 * len(f207.SEEDS)}"):
        f207.run()
