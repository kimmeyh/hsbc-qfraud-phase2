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
