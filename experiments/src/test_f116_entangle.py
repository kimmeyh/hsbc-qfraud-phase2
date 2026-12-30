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


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("        if not entangle:" + NL + "            grad[:L] = 0.0" + NL,
             "", "test_off_holds_every_ring_angle_at_zero",
             "OFF still trains its ring angles"),
            ("    if np.any(np.asarray(params.lam) != 0.0):" + NL,
             "    if False:" + NL, "test_a_nonzero_ring_angle_is_refused",
             "a nonzero ring angle passed")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)
