"""F218 (Sprint 36 Task E, #164): the Dirac-3S runner for Experiment 3's
continuous form. Every refusal, the reading, the pricing and the run's
order, with stubs; nothing is sent (the runner refuses in a test process).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import device_resolution as dres  # noqa: E402
import f218_device as f218  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "f218_device.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _problem(n=6, seed=0):
    rng = np.random.default_rng(seed)
    H = rng.normal(size=(n, 40))
    return H @ H.T / 40 + 2 * np.eye(n), rng.normal(size=n) * 0.5


# ------------------------------------------------------------- refusals

def test_a_metered_call_from_a_test_process_is_refused():
    with pytest.raises(RuntimeError, match="REFUSING"):
        f218.metered({}, None, None)


def test_a_rebuilt_problem_that_differs_from_f223s_is_refused():
    J, C = _problem()
    row = {"seed": 42, "instance": "mid", "rounding_kept": dres.rounding_kept(J, C)}
    assert f218.require_same_problem(row, J, C) == row["rounding_kept"]
    with pytest.raises(RuntimeError, match="differs from F223"):
        f218.require_same_problem(row, J * 1.01 + 0.01, C)


def test_only_a_complete_continuous_choice_is_sent():
    f218.require_continuous_choice({"chosen_form": "continuous_sum",
                                    "complete": True})
    with pytest.raises(RuntimeError, match="continuous form only"):
        f218.require_continuous_choice({"chosen_form": "integer_T8m",
                                        "complete": True})
    with pytest.raises(RuntimeError, match="not complete"):
        f218.require_continuous_choice({"chosen_form": "continuous_sum"})


def test_a_call_that_would_pass_the_cap_is_refused():
    f218.require_within_cap(100.0, 20.0)
    with pytest.raises(RuntimeError, match="passes the 120 s cap"):
        f218.require_within_cap(100.0, 20.1)


def test_an_unreadable_or_short_balance_is_refused():
    f218.require_balance(120)
    with pytest.raises(RuntimeError, match="cannot be read"):
        f218.require_balance(None)
    with pytest.raises(RuntimeError, match="below the cap"):
        f218.require_balance(119)


# --------------------------------------------------------- price, reading

def test_the_price_follows_f142_with_a_floor():
    assert f218.price(10)["expected_s"] == 6.0
    p = f218.price(833)
    assert 28 <= p["expected_s"] <= 34 and p["high_s"] >= p["expected_s"] * 1.49
    b = f218.block([{"unit": "a", "n": 60}, {"unit": "b", "n": 136}])
    assert b["calls"] == 2 and b["cap_s"] == 120.0
    assert b["high_s"] < b["cap_s"]


def test_each_sample_is_read_by_its_m_largest_weights():
    J, C = _problem()
    resp = {"results": {"solutions": [[0.5, 0.3, 0.1, 0.1, 0, 0],
                                      [0, 0, 0.1, 0.1, 0.3, 0.5]]}}
    got = f218.read_samples(J, C, 2, resp)
    assert got["n_samples"] == 2
    assert [s["support"] for s in got["samples"]] == [[0, 1], [4, 5]]
    assert got["best"]["objective"] == got["spread"]["min"]
    with pytest.raises(RuntimeError, match="no samples"):
        f218.read_samples(J, C, 2, {"results": {"solutions": []}})


def test_the_confirmatory_test_needs_a_margin_over_greedy():
    row = {"methods": {"greedy": {"objective": -1.0}}}
    assert f218.confirmatory(row, {"best": {"objective": -1.0 - 2e-6}})["met"]
    assert not f218.confirmatory(row, {"best": {"objective": -1.0 - 1e-6}})["met"]


def test_the_dry_run_sends_the_problem_to_dirac3s_offline():
    J, C = _problem()
    rec = f218.dry_run([{"J": J, "C": C}])
    assert rec[0]["device_type"] == "dirac-3s"
    assert rec[0]["num_samples"] == 8
    assert rec[0]["rounding_kept"] == dres.rounding_kept(J, C)


def test_a_dry_run_that_records_too_few_bodies_is_refused(monkeypatch):
    """The real offline solver, recording into a list the run never sees:
    one problem fitted, no body kept, so the count check must refuse."""
    real = f218.eqc_submit.offline_solver
    monkeypatch.setattr(f218.eqc_submit, "offline_solver",
                        lambda rec, **kw: real([], **kw))
    J, C = _problem()
    with pytest.raises(RuntimeError, match="0 dry-run bodies for 1 problems"):
        f218.dry_run([{"J": J, "C": C}])


# ------------------------------------------------------------ the run order

def _stubs(tmp_path, monkeypatch, status="ok", balance=1000):
    J, C = _problem()
    probs = [{"unit": f"{s}_{c}", "seed": s, "instance": c, "m": 2, "n": 6,
              "J": J, "C": C, "Hn": np.ones((6, 4)), "sha256": "0" * 64,
              "rounding_kept": {}, "gate": {}} for s, c in f218.ORDER]
    f223_doc = {"chosen_form": "continuous_sum", "complete": True,
                "rows": [{"seed": s, "instance": c,
                          "methods": {"greedy": {"objective": 0.0,
                                                 "support": [0, 1]}}}
                         for s, c in f218.ORDER]}
    f223_path = tmp_path / "f223.json"
    f223_path.write_text(json.dumps(f223_doc), encoding="utf-8")
    monkeypatch.setattr(f218, "F223_OUT", f223_path)
    monkeypatch.setattr(f218, "OUT", tmp_path / "f218.json")
    written = []
    import provenance
    monkeypatch.setattr(provenance, "start", lambda p, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result",
                        lambda p, doc, *a, **k: written.append(doc))
    monkeypatch.setattr(f218, "read_row", lambda row, *a: row)
    sent = []

    def fit(p, client, on_submitted):
        sent.append(p["unit"])
        row = {"unit": p["unit"], "seed": p["seed"], "instance": p["instance"],
               "status": status, "metered_seconds": 7.0, "job_id": "j"}
        on_submitted(row)
        return row
    kw = dict(make_client=lambda: object(), fit=fit,
              balance=lambda c: balance,
              build=lambda d: (probs, None, ("m1", "m2")))
    return kw, sent, written


def test_the_run_sends_each_instance_once_in_order(tmp_path, monkeypatch):
    kw, sent, written = _stubs(tmp_path, monkeypatch)
    assert f218.run_metered(**kw) == 0
    assert sent == [f"{s}_{c}" for s, c in f218.ORDER]
    assert written[-1]["complete"] and written[-1]["metered_seconds"] == 42.0


def test_a_short_balance_sends_nothing(tmp_path, monkeypatch):
    kw, sent, _ = _stubs(tmp_path, monkeypatch, balance=10)
    with pytest.raises(RuntimeError, match="below the cap"):
        f218.run_metered(**kw)
    assert sent == []


def test_a_failed_call_stops_the_run(tmp_path, monkeypatch):
    kw, sent, written = _stubs(tmp_path, monkeypatch, status="failed")
    assert f218.run_metered(**kw) == 1
    assert sent == ["42_mid"] and not written[-1]["complete"]


def test_a_recorded_unit_is_never_sent_again(tmp_path, monkeypatch):
    kw, sent, _ = _stubs(tmp_path, monkeypatch)
    (tmp_path / "f218.json").write_text(json.dumps(
        {"rows": [{"unit": "42_mid", "metered_seconds": 7.0,
                   "seed": 42, "instance": "mid"}]}), encoding="utf-8")
    assert f218.run_metered(**kw) == 0
    assert "42_mid" not in sent and len(sent) == 5


def test_a_resume_over_a_failed_row_is_not_complete(tmp_path, monkeypatch):
    kw, sent, written = _stubs(tmp_path, monkeypatch)
    (tmp_path / "f218.json").write_text(json.dumps(
        {"rows": [{"unit": "42_free", "status": "failed", "seed": 42,
                   "instance": "free"}]}), encoding="utf-8")
    assert f218.run_metered(**kw) == 0
    assert "42_free" not in sent and not written[-1]["complete"]


def test_a_paid_row_never_read_stops_the_resume(tmp_path, monkeypatch):
    kw, sent, written = _stubs(tmp_path, monkeypatch)
    (tmp_path / "f218.json").write_text(json.dumps(
        {"rows": [{"unit": "42_mid", "status": "submitted_reading",
                   "seed": 42, "instance": "mid"}]}), encoding="utf-8")
    with pytest.raises(SystemExit, match="never read"):
        f218.run_metered(**kw)
    assert sent == [] and written == []


# ------------------------------------------------------------ red proofs

def test_the_stored_path_is_relative_to_the_results_folder():
    p = f218.OUT.parent / "device_samples" / "f218_42_mid_x.json"
    assert f218.stored_path(p) == "device_samples/f218_42_mid_x.json"
    assert f218.stored_path(str(p)) == "device_samples/f218_42_mid_x.json"
    assert f218.stored_path(None) is None
    with pytest.raises(ValueError):
        f218.stored_path(f218.ROOT.parent / "elsewhere.json")


def test_each_refusal_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ('    if "PYTEST_CURRENT_TEST" in os.environ or "pytest" in sys.modules:\n',
             "    if False:\n",
             "test_a_metered_call_from_a_test_process_is_refused",
             "a send from a test process"),
            ("    if off:\n", "    if False:\n",
             "test_a_rebuilt_problem_that_differs_from_f223s_is_refused",
             "a different problem sent"),
            ('    if f223_doc.get("chosen_form") != "continuous_sum":\n',
             "    if False:\n",
             "test_only_a_complete_continuous_choice_is_sent",
             "an integer choice sent as continuous"),
            ("    if spent + next_high > cap:\n", "    if False:\n",
             "test_a_call_that_would_pass_the_cap_is_refused",
             "the cap passed"),
            ("    if balance < cap:\n", "    if False:\n",
             "test_an_unreadable_or_short_balance_is_refused",
             "a short balance"),
            ("        if any(r[\"unit\"] == p[\"unit\"] for r in rows):\n",
             "        if False:\n",
             "test_a_recorded_unit_is_never_sent_again",
             "a recorded unit paid again"),
            ("    if unread:\n", "    if False:\n",
             "test_a_paid_row_never_read_stops_the_resume",
             "a paid row left unread"),
            ('    read = {r["unit"] for r in rows if r.get("status") == "ok"}\n',
             '    read = {r["unit"] for r in rows}\n',
             "test_a_resume_over_a_failed_row_is_not_complete",
             "a failed row counted as done"),
            ("    if len(rec) != len(probs):\n", "    if False:\n",
             "test_a_dry_run_that_records_too_few_bodies_is_refused",
             "a missing dry-run body"),
            ('    return {"instance": "42/mid", "greedy_objective": g,\n'
             '            "device_objective": dev["best"]["objective"],\n'
             '            "margin": margin, "beat_by": BEAT_BY, "met": bool(margin > BEAT_BY)}\n',
             '    return {"instance": "42/mid", "greedy_objective": g,\n'
             '            "device_objective": dev["best"]["objective"],\n'
             '            "margin": margin, "beat_by": BEAT_BY, "met": bool(margin >= 0)}\n',
             "test_the_confirmatory_test_needs_a_margin_over_greedy",
             "no margin")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda: run_pytest(f"{THIS}::{node}", ROOT), label)
