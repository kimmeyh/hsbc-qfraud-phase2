"""F208 (Sprint 37 Task K): the refusals of `f208_qsvm_device.py` and its
offline problem build; each refusal with a red proof. Nothing here sends:
a metered call from a test process is refused."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f208_qsvm_device.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f208_qsvm_device as f208  # noqa: E402


def test_a_problem_that_does_not_reproduce_f207_is_refused():
    f208.require_reproduces(0.3, 0.3)
    with pytest.raises(RuntimeError, match="not the same problem"):
        f208.require_reproduces(0.3, 0.31)


def test_a_wrong_size_is_refused():
    f208.require_n(27, 27)
    with pytest.raises(RuntimeError, match="expected"):
        f208.require_n(26, 27)


def test_the_offline_build_hashes_the_problem():
    rng = np.random.default_rng(0)
    X = rng.standard_normal((40, 6))
    y = np.where(rng.random(40) > 0.7, 1, -1)
    y[:2] = (1, -1)
    a, b = f208.offline_problem({"Xtr": X, "y": y}), f208.offline_problem({"Xtr": X, "y": y})
    assert a["sha256"] == b["sha256"] and len(a["arrays"][1]) == 7
    assert a["body"]["device_type"] == f208.DEVICE


def test_a_send_from_a_test_process_is_refused():
    with pytest.raises(RuntimeError, match="REFUSING"):
        f208.send(42, {}, {"sha256": "x", "arrays": (np.eye(1), np.ones(1))},
                  None, lambda row: None)


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_reproduce_refusal_can_fail():
    _proof("    if not abs(exact - stored) <= tol:", "    if False:",
           "test_a_problem_that_does_not_reproduce_f207_is_refused",
           "a different problem accepted")


def test_the_size_refusal_can_fail():
    _proof("    if n != expected:", "    if False:",
           "test_a_wrong_size_is_refused", "a wrong-size problem accepted")


# ------------------------------------------------ the run paths' refusals
# The dry run and the metered run reach their refusals with the data, the
# build, provenance and the client replaced by stand-ins: nothing is read
# from the raw data, nothing is sent and nothing is written in the
# repository.
class _LyingTuple(tuple):
    """Iterates its items but reports one more, so a count check that
    compares the loop's output with `len()` of the same tuple fails."""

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


def _stub_build(monkeypatch, sha: str):
    import data
    monkeypatch.setattr(data, "load_ulb", lambda: None)
    monkeypatch.setattr(f208, "prepare", lambda df, seed: {"cols": ["V1"]})
    monkeypatch.setattr(f208, "offline_problem", lambda d: {
        "body": {"device_type": "x"}, "arrays": (np.eye(2), np.ones(2)),
        "sha256": sha})


def test_a_seed_f207_did_not_record_is_refused(tmp_path, monkeypatch):
    p = tmp_path / "f207.json"
    p.write_text('{"rows": [{"seed": 42, "arm": "emulate", "test_auprc": 0.2}]}',
                 encoding="utf-8")
    monkeypatch.setattr(f208, "F207_B5", p)
    with pytest.raises(RuntimeError, match="F207 has no exact row for seed 42"):
        f208.f207_exact(42)


def test_a_dry_run_that_built_too_few_seeds_is_refused(monkeypatch):
    _no_writes(monkeypatch)
    _stub_build(monkeypatch, "a" * 64)
    monkeypatch.setattr(f208, "require_n", lambda n, expected: None)
    monkeypatch.setattr(f208, "SEEDS", _LyingTuple((42,)))
    monkeypatch.setattr(f208, "DRY_SEEDS", ())
    with pytest.raises(RuntimeError, match="1 of 2 seeds built"):
        f208.dry_run()


def _metered_stubs(tmp_path, monkeypatch, rows: list, written=None):
    import json
    import f218_device as f218
    dry = tmp_path / "dry.json"
    dry.write_text(json.dumps({"rows": [{"seed": 42, "problem_sha256": "a" * 64}]}),
                   encoding="utf-8")
    out = tmp_path / "out.json"
    out.write_text(json.dumps({"rows": rows}), encoding="utf-8")
    monkeypatch.setattr(f208, "DRY", dry)
    monkeypatch.setattr(f208, "OUT", out)
    monkeypatch.setattr(f208, "SEEDS", (42,))
    monkeypatch.setattr(f218, "require_balance", lambda balance, cap: None)
    _no_writes(monkeypatch, written)


def test_a_seed_rebuilt_as_a_different_problem_is_refused(tmp_path, monkeypatch):
    _metered_stubs(tmp_path, monkeypatch, [])
    _stub_build(monkeypatch, "b" * 64)
    with pytest.raises(SystemExit, match="REFUSING: seed 42 rebuilt a different problem"):
        f208.run_metered(make_client=lambda: None, balance=lambda c: 1e6)


def test_a_run_with_an_unread_seed_is_not_marked_complete(tmp_path, monkeypatch, capsys):
    written: list = []
    _metered_stubs(tmp_path, monkeypatch, [{"seed": 42, "status": "failed"}], written)
    _stub_build(monkeypatch, "a" * 64)
    assert f208.run_metered(make_client=lambda: None, balance=lambda c: 1e6) == 0
    assert "REFUSING to mark complete: not every seed was read" in capsys.readouterr().out
    assert written[-1]["complete"] is False


def test_a_seed_paid_for_and_never_read_stops_the_run(tmp_path, monkeypatch):
    """PR 173 review: a resume over a paid, unread seed is refused (as f157)."""
    _metered_stubs(tmp_path, monkeypatch, [{"seed": 42, "status": "submitted_reading"}])
    with pytest.raises(SystemExit, match=r"REFUSING: seeds \[42\] were paid for"):
        f208.run_metered(make_client=lambda: None, balance=lambda c: 1e6)


def test_a_paid_seed_is_saved_before_its_response_is_read(monkeypatch):
    """PR 173 review: if the read or the scoring fails after a billed call,
    the row is already saved as paid and unread."""
    import contextlib
    import device_store
    import f218_device as f218
    import run_dirac3s_verify as v

    def read_failed(saved):
        raise RuntimeError("read failed")
    monkeypatch.setattr(f218, "require_not_test", lambda: None)
    monkeypatch.setattr(device_store, "saving",
                        lambda *a: (None, {"job_id": "j", "path": None}))
    monkeypatch.setattr(device_store, "require_saved", read_failed)
    monkeypatch.setattr(v, "_phase2_ledger", contextlib.nullcontext)
    monkeypatch.setattr(f208.eqc_submit, "device",
                        lambda *a, **k: contextlib.nullcontext())
    monkeypatch.setattr(f208.eqc_submit, "metered_fit", lambda *a, **k: {
        "clf": object(), "job_id": "j", "metered_seconds": 1.2, "parsed": True,
        "error": None})
    monkeypatch.setattr(f218, "stored_path", lambda p: None)
    seen: list = []
    with pytest.raises(RuntimeError, match="read failed"):
        f208.send(42, {"Xtr": None, "y": None},
                  {"sha256": "x", "arrays": (np.eye(1), np.ones(1))}, None,
                  lambda row: seen.append(dict(row)))
    assert [r["status"] for r in seen] == ["submitted_reading"]
    assert seen[0]["metered_seconds"] == 1.2


def test_the_unread_save_rule_can_fail():
    _proof('    row["status"] = "submitted_reading"',
           '    row["status"] = "ok"',
           "test_a_paid_seed_is_saved_before_its_response_is_read",
           "unread row not saved")


def test_the_unread_refusal_can_fail():
    _proof("    if unread:", "    if False:",
           "test_a_seed_paid_for_and_never_read_stops_the_run",
           "unread seed resumed")
