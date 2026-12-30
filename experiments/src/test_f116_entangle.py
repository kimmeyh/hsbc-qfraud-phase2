"""F116 (Sprint 38 Task H): OFF holds every ring angle at 0, ON is F106's
own training, and the reading of the interval."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "f116_entangle.py"
sys.path.insert(0, str(SRC.parent))
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import f116_entangle as m  # noqa: E402
import f106_dequant as g  # noqa: E402

NL = chr(10)


def _data(n=40):
    rng = np.random.default_rng(0)
    Phi = rng.uniform(0, np.pi, (n, g.N_QUBITS))
    y = (Phi[:, 0] > np.pi / 2).astype(int)
    return Phi, y


def test_on_is_f106s_own_training():
    Phi, y = _data()
    a, _ = m.train(Phi, y, 42, entangle=True, steps=3)
    b, _ = g.train_circuit(Phi, y, 42, steps=3)
    assert np.array_equal(a.flat(), b.flat())


def test_off_holds_every_ring_angle_at_zero():
    Phi, y = _data()
    p, _ = m.train(Phi, y, 42, entangle=False, steps=3)
    m.require_off(p)
    on, _ = m.train(Phi, y, 42, entangle=True, steps=3)
    assert np.any(on.lam != 0)


def test_a_nonzero_ring_angle_is_refused():
    p = g.Params(0.1, 42)
    with pytest.raises(ValueError, match="ring angles"):
        m.require_off(p)


def test_the_reading():
    assert m.reading(0.01, 0.03) == "entanglement helps"
    assert m.reading(-0.03, -0.01) == "entanglement hurts"
    assert m.reading(-0.01, 0.02) == "no reliable difference"


def _saved_lane(tmp_path, monkeypatch):
    import hashlib
    f = tmp_path / "s.npz"
    np.savez_compressed(f, y_test=np.array([0, 1]), p_test=np.array([.2, .9]))
    monkeypatch.setattr(m, "ROOT", tmp_path)
    return f, {"outcome": {"test_scores": {
        "path": "s.npz", "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}}}


def test_a_resume_reads_the_saved_scores(tmp_path, monkeypatch):
    _, lane = _saved_lane(tmp_path, monkeypatch)
    y, p = m.load_scores(lane)
    assert list(y) == [0, 1] and list(p) == [.2, .9]


def test_a_resume_refuses_changed_scores(tmp_path, monkeypatch):
    f, lane = _saved_lane(tmp_path, monkeypatch)
    np.savez_compressed(f, y_test=np.array([0, 1]), p_test=np.array([.9, .2]))
    with pytest.raises(RuntimeError, match="scores differ"):
        m.load_scores(lane)


def test_a_refused_key_sends_nothing(monkeypatch):
    import f244_suite as f244
    import qbraid.runtime as qr
    from qbraid_core.exceptions import AuthError

    def refuse(*a, **k):
        raise AuthError("refused")
    monkeypatch.setattr(f244, "load_key", lambda: "x")
    monkeypatch.setattr(qr, "QbraidProvider", refuse)
    out = m.cloud_one(None, np.ones(2) / 2)
    assert out == {"status": "not sent: qBraid refused the key"}


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("        if not entangle:" + NL + "            grad[:L] = 0.0" + NL,
             "", "test_off_holds_every_ring_angle_at_zero",
             "OFF still trains its ring angles"),
            ("    if np.any(np.asarray(params.lam) != 0.0):" + NL,
             "    if False:" + NL, "test_a_nonzero_ring_angle_is_refused",
             "a nonzero ring angle passed"),
            ("    if hashlib.sha256(path.read_bytes()).hexdigest() != t[\"sha256\"]:" + NL,
             "    if False:" + NL, "test_a_resume_refuses_changed_scores",
             "a resume read changed scores")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def _stub_run(tmp_path, monkeypatch, stored: float):
    """One seed, everything but the refusals replaced."""
    import data
    import outcome_record
    import provenance
    d = {"Ptr": None, "Pte": None, "ytr": np.array([0, 1]),
         "yte": np.array([0, 1, 0, 1])}
    flat = [float(v) for v in g.Params(0.5, 43).flat()]
    monkeypatch.setattr(m, "OUT", tmp_path / "f116_x.json")
    monkeypatch.setattr(m, "SEEDS", (43,))
    monkeypatch.setattr(data, "load_ulb", lambda: None)
    monkeypatch.setattr(g, "prepare", lambda df, seed: d)
    monkeypatch.setattr(g, "predict", lambda p, P: np.array([.1, .9, .2, .8]))
    monkeypatch.setattr(m, "stored_on", lambda seed: {
        "params_flat": flat, "lanes": {"circuit": {"auprc": stored}}})
    monkeypatch.setattr(m, "train", lambda *a, **k: (g.Params(0.5, 43), []))
    monkeypatch.setattr(m, "require_off", lambda p: None)
    monkeypatch.setattr(m, "gap_interval", lambda *a: {})
    monkeypatch.setattr(m, "suite", lambda *a: {})
    monkeypatch.setattr(outcome_record, "record", lambda *a, **k: {})
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})


def test_a_rescored_circuit_that_differs_from_f106_is_refused(
        tmp_path, monkeypatch):
    _stub_run(tmp_path, monkeypatch, stored=0.5)
    with pytest.raises(RuntimeError, match="ON rescored differs"):
        m.run(True)


def test_a_run_over_the_cap_stops(tmp_path, monkeypatch):
    _stub_run(tmp_path, monkeypatch, stored=1.0)
    monkeypatch.setattr(m, "CAP_S", -1)
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run(True)


def test_sampled_counts_outside_the_bound_are_refused(monkeypatch):
    import data
    import f244_suite as f244
    import f245_optimizer as f245
    monkeypatch.setattr(data, "load_ulb", lambda: None)
    monkeypatch.setattr(g, "prepare", lambda df, seed: {
        "Pte": np.zeros((3, g.N_QUBITS))})
    monkeypatch.setattr(f245, "to_qiskit", lambda n, gates: None)
    monkeypatch.setattr(f244, "exact_state", lambda sim, prob: prob["state"])
    monkeypatch.setattr(f244, "aer_counts", lambda *a: {"counts": {}})
    monkeypatch.setattr(f244, "probabilities_from_counts", lambda *a: None)
    monkeypatch.setattr(f244, "within_sampling", lambda *a: {"within": False})
    p = g.Params(0.5, 42)
    with pytest.raises(RuntimeError, match="aer outside the sampling bound"):
        m.suite(p, p, True)


def test_the_run_refusals_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        if not chk["within"]:',
             '        if False:',
             'test_sampled_counts_outside_the_bound_are_refused'),
            ('        if abs(lanes["on"]["test_auprc"] - lanes["on"]["f106_stored_auprc"]) > 1e-9:',
             '        if False:',
             'test_a_rescored_circuit_that_differs_from_f106_is_refused'),
            ('        if time.perf_counter() - t0 > CAP_S:',
             '        if False:',
             'test_a_run_over_the_cap_stops')):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the refusal removed")


def test_the_cap_stops_only_after_the_work_is_saved(tmp_path, monkeypatch):
    """The error says "rerun resumes", so the row must be on disk first."""
    import provenance
    _stub_run(tmp_path, monkeypatch, stored=1.0)
    saved = []
    monkeypatch.setattr(provenance, "write_result",
                        lambda path, doc, *a, **k: saved.append(doc) or doc)
    monkeypatch.setattr(m, "CAP_S", -1)
    with pytest.raises(RuntimeError, match="over the -1 s cap"):
        m.run(True)
    assert len(saved) == 1 and saved[0]["rows"]


def test_the_gap_is_on_minus_off(monkeypatch):
    monkeypatch.setattr(m, "N_BOOT", 20)
    y = np.array([0, 1] * 20)
    good, bad = y.astype(float), 1.0 - y
    r = m.gap_interval((42,), {42: y}, {42: good}, {42: bad})
    assert r["mean_gap_auprc"] > 0 and r["interval"][0] > 0
    assert r["reading"] == "entanglement helps"


def test_a_resume_keeps_on_and_off_apart(tmp_path, monkeypatch):
    import json

    import provenance
    _stub_run(tmp_path, monkeypatch, stored=1.0)
    m.OUT.write_text(json.dumps({"rows": [
        {"seed": 43, "lanes": {"on": "ON", "off": "OFF"}}]}), encoding="utf-8")
    monkeypatch.setattr(provenance, "start", lambda p: ("0" * 32, True))
    monkeypatch.setattr(m, "load_scores", lambda lane: ("y", lane))
    seen = []
    monkeypatch.setattr(m, "gap_interval",
                        lambda seeds, ys, on, off: seen.append((on, off)))
    m.run(True)
    assert seen == [({43: "ON"}, {43: "OFF"})]


REQUIRE_OFF = m.require_off


def test_a_trained_off_lane_with_a_ring_angle_is_refused(tmp_path, monkeypatch):
    _stub_run(tmp_path, monkeypatch, stored=1.0)
    monkeypatch.setattr(m, "require_off", REQUIRE_OFF)
    with pytest.raises(ValueError, match="ring angles"):
        m.run(True)


def _cloud(monkeypatch, simulator, balances):
    """qBraid replaced whole: a device, one finished job, a balance."""
    import importlib
    from types import SimpleNamespace as NS

    import f244_suite as f244
    import qbraid.runtime as qr
    # `qbraid_core.client` as an attribute is a function of the same name.
    qc = importlib.import_module("qbraid_core.client")
    sent, left = [], list(balances)
    job = NS(is_terminal_state=lambda: True, result=lambda: NS(data=NS(
        get_counts=lambda: {"0": m.SHOTS})))
    dev = NS(profile=NS(simulator=simulator,
                        pricing=NS(perTask=0, perShot=0, perMinute=0)),
             status=lambda: "ONLINE",
             run=lambda c, shots: sent.append(shots) or job)
    monkeypatch.setattr(f244, "load_key", lambda: "x")
    monkeypatch.setattr(qr, "QbraidProvider",
                        lambda api_key: NS(get_device=lambda name: dev))
    monkeypatch.setattr(qc, "QbraidClientV1", lambda api_key: NS(
        user_credits_value=lambda: left.pop(0)))
    circuit = NS(copy=lambda: NS(measure_all=lambda: None))
    return sent, lambda: m.cloud_one(circuit, np.array([1.0, 0.0]))


def test_a_device_that_is_not_a_free_simulator_gets_no_job(monkeypatch):
    sent, call = _cloud(monkeypatch, False, [5.0, 5.0])
    with pytest.raises(RuntimeError, match="not a simulator"):
        call()
    assert sent == []


def test_a_job_that_moves_the_balance_stops_the_run(monkeypatch):
    sent, call = _cloud(monkeypatch, True, [5.0, 4.0])
    with pytest.raises(RuntimeError, match="the balance changed"):
        call()
    assert sent == [m.SHOTS]


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('        provenance.write_result(OUT, _doc(rows), __file__,',
             '        (lambda *a: None)(OUT, _doc(rows), __file__,',
             'test_the_cap_stops_only_after_the_work_is_saved'),
            ('    d = np.array([average_precision_score(ys[s], on[s])',
             '    d = np.array([average_precision_score(ys[s], 1 - on[s])',
             'test_the_gap_is_on_minus_off'),
            ('            boot[i, j] = (average_precision_score(y[b], on[s][b])',
             '            boot[i, j] = (average_precision_score(y[b], 1 - on[s][b])',
             'test_the_gap_is_on_minus_off'),
            ('load_scores(r["lanes"]["on"])',
             'load_scores(r["lanes"]["off"])',
             'test_a_resume_keeps_on_and_off_apart'),
            ('        require_off(p_off)\n',
             '',
             'test_a_trained_off_lane_with_a_ring_angle_is_refused'),
            ('    f244.require_free(CLOUD_DEVICE,',
             '    (lambda *a: None)(CLOUD_DEVICE,',
             'test_a_device_that_is_not_a_free_simulator_gets_no_job'),
            ('        f244.require_balance_unchanged(before, after)',
             '        pass',
             'test_a_job_that_moves_the_balance_stops_the_run'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
