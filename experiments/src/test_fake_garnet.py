"""F244 (Sprint 37 Task P): the IQM Garnet noise model ported read-only into
`experiments/phase2/src/fake_garnet.py`: its tables are complete, its
couplings are symmetric and inside the device, and a Bell circuit run
through it is noisy but still mostly correlated."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import fake_garnet as fg  # noqa: E402


def test_every_qubit_has_its_error_figures():
    for table in (fg.PRX, fg.T1, fg.T2, fg.READ0, fg.READ1):
        assert len(table) == fg.QUBITS
    assert all(0 < p < 0.05 for p in fg.PRX)


def test_the_couplings_are_symmetric_and_on_the_device():
    edges = fg.coupling()
    assert len(edges) == 2 * len(fg.CZ)
    s = {tuple(e) for e in edges}
    assert all((b, a) in s for a, b in s)
    assert all(0 <= q < fg.QUBITS for e in edges for q in e)


def test_a_bell_circuit_is_noisy_but_correlated():
    from qiskit import QuantumCircuit
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    counts, depths = fg.run([qc], shots=4000, seed=7)
    c = counts[0]
    same = c.get("00", 0) + c.get("11", 0)
    assert 0.85 * 4000 < same < 4000          # correlated, and not noiseless
    assert depths[0] > 2
