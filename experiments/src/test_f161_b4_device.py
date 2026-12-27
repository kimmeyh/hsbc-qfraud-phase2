"""F161 and F143 (Sprint 37 Tasks N and O): the refusals and the units of
`f161_b4_device.py`; each refusal with a red proof. Nothing here sends: a
metered call from a test process is refused."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f161_b4_device.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f161_b4_device as b4  # noqa: E402


def test_the_units_are_b4s_ten_cells_and_f143s_five():
    assert len(b4.CARDS["F161"]["units"]) == 10
    assert {u["cell"] for u in b4.CARDS["F161"]["units"]} == {
        "telecom_churn", "oilgas_gasturbine"}
    f143 = b4.CARDS["F143"]["units"]
    assert len(f143) == 5 and all(u["all_features"] for u in f143)
    names = [u["unit"] for c in b4.CARDS.values() for u in c["units"]]
    assert len(names) == len(set(names))


def test_an_unknown_card_is_refused():
    with pytest.raises(RuntimeError, match="is not one of"):
        b4.require_card("F999")


def test_a_failed_screen_is_refused():
    b4.require_screen(True, "u")
    with pytest.raises(RuntimeError, match="fails the resolution screen"):
        b4.require_screen(False, "u")


def test_a_build_that_does_not_repeat_is_refused():
    b4.require_repeats("a" * 64, "a" * 64, "u")
    with pytest.raises(RuntimeError, match="two different problems"):
        b4.require_repeats("a" * 64, "b" * 64, "u")


def test_a_different_problem_from_the_dry_run_is_refused():
    with pytest.raises(RuntimeError, match="different problem"):
        b4.require_same_problem("a" * 64, "b" * 64, "u")


def test_lifting_the_drop_restores_it():
    import spectra_segment as ss
    before = dict(ss._DROP_FEATURE)
    with b4.all_features(True):
        assert "telecom_churn" not in ss._DROP_FEATURE
    assert ss._DROP_FEATURE == before
    with b4.all_features(False):
        assert ss._DROP_FEATURE == before


def test_a_send_from_a_test_process_is_refused():
    with pytest.raises(RuntimeError, match="REFUSING"):
        b4.send("F161", b4.CARDS["F161"]["units"][0], {"screen_pass": True},
                None, lambda row: None)


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_screen_refusal_can_fail():
    _proof("    if not screen_pass:", "    if False:",
           "test_a_failed_screen_is_refused", "a failed screen sent")


def test_the_repeat_refusal_can_fail():
    _proof("    if sha_a != sha_b:", "    if False:",
           "test_a_build_that_does_not_repeat_is_refused",
           "a non-repeating build accepted")


def test_the_same_problem_refusal_can_fail():
    _proof("    if sha != sha_dry:", "    if False:",
           "test_a_different_problem_from_the_dry_run_is_refused",
           "a different problem sent")


# ------------------------------------------------ the run paths' refusals
# The dry run and the metered run reach their refusals with the build,
# provenance and the client replaced by stand-ins: nothing is read from
# the raw data, nothing is sent and nothing is written in the repository.
class _LyingList(list):
    """Iterates its items but reports one more, so a count check that
    compares the loop's output with `len()` of the same list fails."""

    def __len__(self):
        return super().__len__() + 1


def _no_writes(monkeypatch, written=None):
    import provenance
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))

    def write_result(path, doc, *a, **k):
        if written is not None:
            written.append(doc)
        return doc
    monkeypatch.setattr(provenance, "write_result", write_result)


def test_a_dry_run_that_built_too_few_units_is_refused(monkeypatch):
    _no_writes(monkeypatch)
    units = _LyingList([{"unit": "telecom_churn_42", "seed": 42}])
    monkeypatch.setitem(b4.CARDS, "F161", {"units": units, "cap_s": 1.0, "entry": "x"})
    monkeypatch.setattr(b4, "dry_path", lambda card: Path("unused"))
    monkeypatch.setattr(b4, "offline", lambda u: {
        "unit": u["unit"], "n_variables": 2, "screen_pass": True,
        "quote": {"known": True}, "hamiltonian_sha256": "a"})
    with pytest.raises(RuntimeError, match="1 of 2 units built"):
        b4.dry_run("F161")


def _metered_stubs(tmp_path, monkeypatch, rows: list, written=None):
    import json
    import f218_device as f218
    monkeypatch.setitem(b4.CARDS, "F161", {"units": [{"unit": "telecom_churn_42"}],
                                           "cap_s": 1.0, "entry": "x"})
    dry = tmp_path / "dry.json"
    dry.write_text(json.dumps({"rows": []}), encoding="utf-8")
    out = tmp_path / "out.json"
    out.write_text(json.dumps({"rows": rows}), encoding="utf-8")
    monkeypatch.setattr(b4, "dry_path", lambda card: dry)
    monkeypatch.setattr(b4, "out_path", lambda card: out)
    monkeypatch.setattr(f218, "require_balance", lambda balance, cap: None)
    _no_writes(monkeypatch, written)


def test_a_unit_paid_for_and_never_read_stops_the_run(tmp_path, monkeypatch):
    _metered_stubs(tmp_path, monkeypatch, [{"unit": "telecom_churn_42",
                                            "status": "submitted_reading"}])
    with pytest.raises(SystemExit, match="REFUSING: \\['telecom_churn_42'\\] were paid"):
        b4.run_metered("F161", make_client=lambda: None, balance=lambda c: 1e6)


def test_a_run_with_an_unread_unit_is_not_marked_complete(tmp_path, monkeypatch, capsys):
    written: list = []
    _metered_stubs(tmp_path, monkeypatch,
                   [{"unit": "telecom_churn_42", "status": "failed"}], written)
    assert b4.run_metered("F161", make_client=lambda: None, balance=lambda c: 1e6) == 0
    assert "REFUSING to mark complete: not every unit was read" in capsys.readouterr().out
    assert written[-1]["complete"] is False
