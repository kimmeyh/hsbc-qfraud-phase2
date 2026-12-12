"""F245 part 1 (Sprint 37 Task Q): the equivalence refusal and the
choice of the smallest circuit in `f245_optimizer.py`, each with a red
proof; and every optimizer path keeping a small circuit's state."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f245_optimizer.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f245_optimizer as f245  # noqa: E402


def _small():
    rng = np.random.default_rng(1)
    gl = f245.layered_gates(3, rng.uniform(-1, 1, 1),
                            rng.uniform(-3, 3, (1, 3, 2)), rng.uniform(0, 3, 3))
    return f245.to_qiskit(3, gl)


def test_an_exact_result_passes():
    f245.require_equivalent("x", 1.0)
    f245.require_equivalent("x", 1 - 1e-11)


def test_an_inexact_result_is_refused():
    with pytest.raises(RuntimeError, match="not kept"):
        f245.require_equivalent("x", 1 - 1e-9)


def test_a_nan_fidelity_is_refused():
    with pytest.raises(RuntimeError, match="not kept"):
        f245.require_equivalent("x", float("nan"))


def test_the_smallest_is_chosen_among_equivalent_only():
    res = {"a": {"equivalent": True, "two_qubit": 8, "gates": 50},
           "b": {"equivalent": False, "two_qubit": 2, "gates": 10},
           "c": {"equivalent": True, "two_qubit": 8, "gates": 40}}
    assert f245.smallest(res) == "c"


def test_no_equivalent_result_is_refused():
    with pytest.raises(RuntimeError, match="no optimizer"):
        f245.smallest({"a": {"equivalent": False, "two_qubit": 1, "gates": 1}})


@pytest.mark.parametrize("name", f245.OPTIMIZERS)
def test_every_optimizer_keeps_the_state(name):
    qc = _small()
    assert f245.fidelity(qc, f245.optimize(name, qc)) >= f245.FIDELITY_MIN


def test_a_changed_circuit_has_lower_fidelity():
    qc = _small()
    bad = qc.copy()
    bad.rx(0.3, 0)
    assert f245.fidelity(qc, bad) < f245.FIDELITY_MIN


def test_counts_are_in_the_shared_basis():
    c = f245.counts(_small())
    assert c["two_qubit"] == 6          # 3 RZZ gates, 2 CX each
    assert c["gates"] >= c["two_qubit"] and c["depth"] > 0


# ------------------------------------------------------------ red proofs

def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_equivalence_refusal_can_fail():
    _proof("    if not fid >= FIDELITY_MIN:", "    if False:",
           "test_an_inexact_result_is_refused", "an inexact circuit kept")


def test_the_equivalent_only_filter_can_fail():
    _proof('    ok = {k: v for k, v in results.items() if v.get("equivalent")}',
           "    ok = dict(results)",
           "test_the_smallest_is_chosen_among_equivalent_only",
           "a refused circuit chosen as smallest")
