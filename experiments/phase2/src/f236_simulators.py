"""F236 part 1 (Sprint 36 Task I, #168): F106's circuit on PennyLane and
Qiskit Aer, against the in-house NumPy statevector.

An exact statevector simulator computes the state exactly, so three
independent ones must agree: a difference is a bug, not physics. For each
of F106's eight seeds, the circuit is rebuilt from the stored
`params_flat` (`f106_dequant.json`) and:

- the NumPy simulator's test scores are recomputed for every test row and
  compared with the stored scores (`predictions/f106_circuit_<seed>.npz`);
- on a fixed sample of test rows, the state from PennyLane
  (`default.qubit` and `lightning.qubit`) and Qiskit Aer (`statevector`)
  is compared with the NumPy state by fidelity |<a|b>|^2, required at
  least 1 - 1e-10, and each simulator's score is compared with NumPy's;
- the time per row is recorded for each simulator on this CPU, and the
  forward-pass cost of one F106 fit (750 steps of 512 rows) is
  extrapolated from it, labeled extrapolated.

Simulated, not device evidence. Zero metered.

    <venv python> experiments/phase2/src/f236_simulators.py
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import f106_dequant as g  # noqa: E402

OUT = ROOT / "experiments" / "phase2" / "results" / "f236_simulators.json"
F106_OUT = g.OUT
PRED = ROOT / "experiments" / "phase2" / "predictions"
LONG_RUN = False                 # minutes, one straight run
FIDELITY_MIN = 1 - 1e-10
SCORE_TOL = 1e-9                 # a simulator's score against NumPy's
STORED_TOL = 1e-12               # NumPy's scores against the stored ones
N_SAMPLE = 32                    # test rows per seed for the libraries
SIMULATORS = ("pennylane_default", "pennylane_lightning", "qiskit_aer")


# ------------------------------------------------------------ the circuit

def gates(params, phi) -> list[tuple]:
    """F106's gate sequence for one row as library-neutral gates:
    ("ry", q, angle), ("rz", q, angle), ("zz", q1, q2, angle) with
    RZZ(angle) = exp(-i angle / 2 Z Z), qubit 0 the most significant."""
    Q = g.N_QUBITS
    out = []
    for layer in range(g.N_LAYERS):
        out += [("ry", q, float(phi[q]) / 2) for q in range(Q)]
        out += [("zz", q, (q + 1) % Q, 2.0 * float(params.lam[layer]))
                for q in range(Q)]
        out += [("ry", q, float(phi[q]) / 2) for q in range(Q)]
        for q in range(Q):
            out += [("ry", q, float(params.rot[layer, q, 0])),
                    ("rz", q, float(params.rot[layer, q, 1]))]
    return out


def state_numpy(params, phi) -> np.ndarray:
    return g.state(params, np.asarray(phi)[None, :])[0]


def state_pennylane(params, phi, device: str) -> np.ndarray:
    import pennylane as qml
    dev = qml.device(device, wires=g.N_QUBITS)

    @qml.qnode(dev)
    def circuit():
        for gate in gates(params, phi):
            if gate[0] == "ry":
                qml.RY(gate[2], wires=gate[1])
            elif gate[0] == "rz":
                qml.RZ(gate[2], wires=gate[1])
            else:
                qml.IsingZZ(gate[3], wires=[gate[1], gate[2]])
        return qml.state()
    return np.asarray(circuit())


def state_qiskit(params, phi) -> np.ndarray:
    """Qiskit orders qubits least significant first, so F106's qubit q is
    Qiskit's qubit Q - 1 - q; the amplitudes then index as NumPy's."""
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator
    Q = g.N_QUBITS
    qc = QuantumCircuit(Q)
    for gate in gates(params, phi):
        if gate[0] == "ry":
            qc.ry(gate[2], Q - 1 - gate[1])
        elif gate[0] == "rz":
            qc.rz(gate[2], Q - 1 - gate[1])
        else:
            qc.rzz(gate[3], Q - 1 - gate[1], Q - 1 - gate[2])
    qc.save_statevector()
    sim = AerSimulator(method="statevector")
    return np.asarray(sim.run(transpile(qc, sim)).result().get_statevector())


def state(sim: str, params, phi) -> np.ndarray:
    if sim == "pennylane_default":
        return state_pennylane(params, phi, "default.qubit")
    if sim == "pennylane_lightning":
        return state_pennylane(params, phi, "lightning.qubit")
    if sim == "qiskit_aer":
        return state_qiskit(params, phi)
    raise ValueError(f"unknown simulator {sim!r}")


def fidelity(a, b) -> float:
    return float(abs(np.vdot(np.asarray(a), np.asarray(b))) ** 2)


def score(params, psi) -> float:
    """F106's score from a state: sigmoid(b + <Z> . w)."""
    z = g.expectations(np.asarray(psi)[None, :])[0]
    return float(1 / (1 + np.exp(-(params.b + z @ params.w))))


def require_agree(sim: str, fids: list, diffs: list) -> None:
    """Every sampled state at least FIDELITY_MIN, every score within
    SCORE_TOL of NumPy's."""
    if min(fids) < FIDELITY_MIN:
        raise RuntimeError(f"{sim}: fidelity {min(fids):.12f} is below "
                           f"{FIDELITY_MIN}; the simulators disagree")
    if max(diffs) > SCORE_TOL:
        raise RuntimeError(f"{sim}: a score differs from NumPy's by "
                           f"{max(diffs):.3e}")


def require_stored(seed: int, p, stored) -> float:
    """NumPy's recomputed scores must match F106's stored ones."""
    if p.shape != stored.shape:
        raise RuntimeError(f"seed {seed}: {p.shape} scores against "
                           f"{stored.shape} stored")
    d = float(np.max(np.abs(p - stored)))
    if d > STORED_TOL:
        raise RuntimeError(f"seed {seed}: the recomputed scores differ from "
                           f"the stored ones by {d:.3e}")
    return d


# ---------------------------------------------------------------- the run

def seed_row(df, rec: dict) -> dict:
    s = rec["seed"]
    d = g.prepare(df, s)
    if list(d["feats"]) != rec["features"]:
        raise RuntimeError(f"seed {s}: the features differ from F106's")
    params = g.Params(float(d["ytr"].mean()), s)
    params.set_flat(np.asarray(rec["params_flat"], dtype=np.float64))
    t0 = time.perf_counter()
    p = g.predict(params, d["Pte"])
    numpy_all_s = time.perf_counter() - t0
    stored = np.load(PRED / f"f106_circuit_{s}.npz")["p_test"]
    max_stored = require_stored(s, p, stored)
    rows = np.sort(np.random.default_rng(s).choice(len(p), N_SAMPLE,
                                                   replace=False))
    ref = {int(i): state_numpy(params, d["Pte"][i]) for i in rows}
    out = {"seed": s, "n_test": int(len(p)), "sample_rows": rows.tolist(),
           "numpy": {"max_abs_diff_to_stored": max_stored,
                     "seconds_all_test_rows": round(numpy_all_s, 3),
                     "seconds_per_row": numpy_all_s / len(p)}}
    for sim in SIMULATORS:
        fids, diffs = [], []
        t0 = time.perf_counter()
        for i in rows:
            psi = state(sim, params, d["Pte"][i])
            fids.append(fidelity(psi, ref[int(i)]))
            diffs.append(abs(score(params, psi) - p[i]))
        per_row = (time.perf_counter() - t0) / len(rows)
        require_agree(sim, fids, diffs)
        out[sim] = {"min_fidelity": min(fids), "max_score_diff": max(diffs),
                    "seconds_per_row": per_row,
                    "forward_seconds_per_fit_extrapolated":
                        per_row * g.STEPS * g.BATCH}
    return out


def result_doc(rows, seconds) -> dict:
    """The result, marked complete only if every F106 seed is present
    once with every simulator (Sprint 31 i2)."""
    seeds = sorted(r["seed"] for r in rows)
    if seeds != sorted(g.SEEDS) or any(s not in r for r in rows
                                       for s in SIMULATORS):
        raise RuntimeError(f"REFUSING: the run is not complete: seeds "
                           f"{seeds} against {sorted(g.SEEDS)}, or a "
                           "simulator is missing; nothing written")
    sims = {s: {"min_fidelity": min(r[s]["min_fidelity"] for r in rows),
                "max_score_diff": max(r[s]["max_score_diff"] for r in rows),
                "median_seconds_per_row": float(np.median(
                    [r[s]["seconds_per_row"] for r in rows]))}
            for s in SIMULATORS}
    return {"card": "F236", "part": 1, "sprint": 36, "phase": 2,
            "evidence_tag": "SIM", "label": "simulated, not device evidence",
            "metered_seconds": 0, "dataset": "ulb",
            "circuit": "F106 (experiments/phase2/src/f106_dequant.py), "
                       f"{g.N_QUBITS} qubits, {g.N_LAYERS} layers, the "
                       "stored params_flat",
            "fidelity_min_required": FIDELITY_MIN,
            "score_tol": SCORE_TOL, "stored_tol": STORED_TOL,
            "n_sample_per_seed": N_SAMPLE, "simulators": sims,
            "rows": rows, "seconds": seconds, "complete": True}


def run() -> None:
    import data
    import json
    import provenance
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    f106 = json.loads(F106_OUT.read_text(encoding="utf-8"))
    df = data.load_ulb()
    rows = []
    for rec in f106["rows"]:
        rows.append(seed_row(df, rec))
        r = rows[-1]
        print(rec["seed"], {s: (r[s]["min_fidelity"], r[s]["seconds_per_row"])
                            for s in SIMULATORS}, flush=True)
    doc = result_doc(rows, round(time.perf_counter() - t0, 1))
    provenance.write_result(OUT, doc, __file__, list(g.SEEDS), rid)
    print("complete", flush=True)


if __name__ == "__main__":
    run()
