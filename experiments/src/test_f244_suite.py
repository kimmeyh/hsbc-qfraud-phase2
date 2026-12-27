"""F244 (Sprint 37 Task P): the free-only and balance-change refusals,
the key loader and the sampling bound of `f244_suite.py`, each refusal
with a red proof. No test calls qBraid."""
from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f244_suite.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f244_suite as f244  # noqa: E402

FREE = SimpleNamespace(perTask=0, perShot=0, perMinute=0)


def test_a_free_simulator_passes():
    f244.require_free("sim", True, FREE)


def test_a_qpu_listed_at_zero_is_refused():
    with pytest.raises(RuntimeError, match="not a simulator"):
        f244.require_free("qpu", False, FREE)


def test_an_unknown_kind_is_refused():
    with pytest.raises(RuntimeError, match="not a simulator"):
        f244.require_free("x", None, FREE)


def test_a_priced_simulator_is_refused():
    with pytest.raises(RuntimeError, match="not listed at 0"):
        f244.require_free("sim", True, SimpleNamespace(perTask=0, perShot=0.0001, perMinute=0))


def test_a_simulator_with_no_price_is_refused():
    with pytest.raises(RuntimeError, match="not listed at 0"):
        f244.require_free("sim", True, None)


def test_an_unchanged_balance_passes():
    f244.require_balance_unchanged(12.5, 12.5)


def test_a_changed_balance_stops_the_sends():
    with pytest.raises(RuntimeError, match="STOPPING"):
        f244.require_balance_unchanged(12.5, 12.4)


def test_an_inexact_simulator_is_refused():
    f244.require_exact("x", 1 - 1e-11)
    with pytest.raises(RuntimeError, match="under 1 - 1e-10"):
        f244.require_exact("x", 1 - 1e-9)


def _clean(monkeypatch, *names):
    """Each name absent now and restored to absent afterwards, whatever
    `qci_env.load` sets."""
    for n in names:
        monkeypatch.setenv(n, "x")
        monkeypatch.delenv(n)


def test_the_key_is_read_without_being_shown(tmp_path, monkeypatch):
    _clean(monkeypatch, "QBRAID_API_KEY", "OTHER")
    env = tmp_path / ".env"
    env.write_text("OTHER=1\nQBRAID_API_KEY='abc123'\n", encoding="utf-8")
    assert f244.load_key(env) == "abc123"


def test_a_missing_key_names_the_variable_only(tmp_path, monkeypatch):
    _clean(monkeypatch, "QBRAID_API_KEY", "UNRELATED_NAME")
    env = tmp_path / ".env"
    env.write_text("UNRELATED_NAME=placeholder-value\n", encoding="utf-8")
    with pytest.raises(RuntimeError) as err:
        f244.load_key(env)
    assert "QBRAID_API_KEY" in str(err.value) and "placeholder" not in str(err.value)


def test_counts_map_to_the_reference_order():
    p = f244.probabilities_from_counts({"01": 3, "10": 1}, 2)
    assert p.tolist() == [0.0, 0.75, 0.25, 0.0]
    r = f244.probabilities_from_counts({"01": 3, "10": 1}, 2, reverse=True)
    assert r.tolist() == [0.0, 0.25, 0.75, 0.0]


def test_exact_frequencies_are_within_the_bound():
    p = np.array([0.5, 0.25, 0.25, 0.0])
    assert f244.within_sampling(p, p, 1024)["within"]


def test_a_wrong_distribution_is_outside_the_bound():
    p = np.array([0.5, 0.25, 0.25, 0.0])
    q = np.array([0.25, 0.25, 0.25, 0.25])
    assert not f244.within_sampling(p, q, 8192)["within"]


def test_a_density_matrix_fidelity_is_its_expectation():
    psi = np.array([1, 1j]) / np.sqrt(2)
    assert f244.state_fidelity(psi, np.outer(psi, psi.conj())) == pytest.approx(1.0)
    assert f244.state_fidelity(psi, np.eye(2) / 2) == pytest.approx(0.5)


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_simulator_refusal_can_fail():
    _proof("    if simulator is not True:", "    if False:",
           "test_a_qpu_listed_at_zero_is_refused", "a QPU sent to")


def test_the_price_refusal_can_fail():
    _proof("    if any(p is None or float(p) != 0 for p in prices):", "    if False:",
           "test_a_priced_simulator_is_refused", "a priced device sent to")


def test_the_balance_refusal_can_fail():
    _proof("    if after != before:", "    if False:",
           "test_a_changed_balance_stops_the_sends", "a balance change ignored")


def test_the_exact_refusal_can_fail():
    _proof("    if not fid >= FIDELITY_MIN:", "    if False:",
           "test_an_inexact_simulator_is_refused", "an inexact simulator kept")


def test_aer_counts_outside_the_sampling_bound_stop_the_run(monkeypatch):
    """Noiseless Aer counts that disagree with the exact state stop `run`
    before anything is written. The problem, the simulator and provenance
    are stand-ins; nothing is sent (`local_only`)."""
    import provenance
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))
    monkeypatch.setattr(provenance, "write_result", lambda *a, **k: {})
    monkeypatch.setattr(f244, "problem", lambda: {
        "state": np.array([0.0, 1.0]), "circuit": None, "qubits": 1, "row": 0})
    monkeypatch.setattr(f244, "EXACT", ())
    monkeypatch.setattr(f244, "SHOTS", (100,))
    monkeypatch.setattr(f244, "aer_counts", lambda qc, n, noise: {"counts": {"0": n}})
    with pytest.raises(RuntimeError, match="aer at 100 shots is outside the sampling bound"):
        f244.run(local_only=True)


def _fake_qbraid(monkeypatch, balances: list, job_terminal: bool, result_error=None):
    """Stand-ins for the qBraid client: nothing is sent."""
    import types

    class Job:
        id = "job"

        def is_terminal_state(self):
            return job_terminal

        def result(self):
            if result_error:
                raise result_error
            raise AssertionError("not reached in these tests")

    class Device:
        profile = SimpleNamespace(simulator=True, pricing=FREE)

        def status(self):
            return "ONLINE"

        def run(self, circuit, shots):
            return Job()

    class Provider:
        def __init__(self, api_key):
            pass

        def get_device(self, device_id):
            return Device()

    class Wallet:
        def __init__(self, api_key):
            self.reads = iter(balances)

        def user_credits_value(self):
            return next(self.reads)
    runtime = types.ModuleType("qbraid.runtime")
    runtime.QbraidProvider = Provider
    client = types.ModuleType("qbraid_core.client")
    client.QbraidClientV1 = Wallet
    monkeypatch.setitem(sys.modules, "qbraid.runtime", runtime)
    monkeypatch.setitem(sys.modules, "qbraid_core.client", client)
    monkeypatch.setattr(f244, "load_key", lambda: "k")
    monkeypatch.setattr(f244, "JOB_WAIT_S", 0)


def test_a_timed_out_job_still_has_its_balance_checked(monkeypatch):
    """PR 173 review: a job that did not finish returned before the balance
    was read, so a charge from it was never compared."""
    _fake_qbraid(monkeypatch, [10.0, 10.0, 9.0], job_terminal=False)
    with pytest.raises(RuntimeError, match="STOPPING: the balance changed"):
        f244.cloud({"circuit": None, "qubits": 2}, None)


def test_a_failed_read_still_has_its_balance_checked(monkeypatch):
    _fake_qbraid(monkeypatch, [10.0, 10.0, 9.0], job_terminal=True,
                 result_error=ValueError("bad payload"))
    with pytest.raises(RuntimeError, match="STOPPING: the balance changed"):
        f244.cloud({"circuit": None, "qubits": 2}, None)


def test_the_balance_on_every_path_rule_can_fail():
    _proof("            require_balance_unchanged(before, wallet.user_credits_value())",
           "            pass",
           "test_a_timed_out_job_still_has_its_balance_checked",
           "a timed-out job's charge ignored")
