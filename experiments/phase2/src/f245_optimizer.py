"""F245 part 1 (Sprint 37 Task Q, #190): full-gate circuit optimizers on
our circuits, each result kept only when proven equivalent.

Learning question (P2-A10): how much smaller can our full-gate circuits
be made, by which optimizer, with the state unchanged? A large cut
lowers the gate count every later simulator and device card pays for;
no cut says the circuits are already near minimal in this gate set.

Circuits: F106's 8-qubit circuit with each seed's stored parameters, on
one fixed test row per seed; and the same architecture at 12 and 16
qubits with seeded random angles (F187's larger widths, from F236's
timing). Optimizers: Qiskit's transpiler at levels 0 to 3, TKET's
`FullPeepholeOptimise(allow_swaps=False)`, and PennyLane's `compile`.
Every output goes through OpenQASM 2 into one Qiskit circuit, so each is
counted in the same basis (cx, rz, sx, x) and its state compared with
the original's. A result with fidelity under 1 - 1e-10 is refused
(`require_equivalent`), and never kept as the smallest.

    <venv python> experiments/phase2/src/f245_optimizer.py

Simulated, zero metered. Writes
`experiments/phase2/results/f245_optimizer.json`.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = False                  # minutes
OUT = ROOT / "experiments" / "phase2" / "results" / "f245_optimizer.json"
FIDELITY_MIN = 1 - 1e-10
BASIS = ["cx", "rz", "sx", "x"]
WIDE = (12, 16)
WIDE_SEED = 245
N_LAYERS = 3
OPTIMIZERS = ("qiskit_0", "qiskit_1", "qiskit_2", "qiskit_3",
              "tket_full_peephole", "pennylane_compile")


# ------------------------------------------------------------- refusals
def require_equivalent(name: str, fid: float) -> None:
    """An optimized circuit must have the original's state (P2-A10's
    'state unchanged'); otherwise it is refused and not kept."""
    if not fid >= FIDELITY_MIN:
        raise RuntimeError(f"{name}: fidelity {fid!r} is under 1 - 1e-10; "
                           "the optimized circuit is not kept")


def smallest(results: dict) -> str:
    """The optimizer with the fewest two-qubit gates, then fewest gates,
    among those proven equivalent."""
    ok = {k: v for k, v in results.items() if v.get("equivalent")}
    if not ok:
        raise RuntimeError("no optimizer produced an equivalent circuit")
    return min(ok, key=lambda k: (ok[k]["two_qubit"], ok[k]["gates"], k))


# -------------------------------------------------------------- circuits
def layered_gates(n: int, lam, rot, phi) -> list[tuple]:
    """F106's architecture at width n (`f236_simulators.gates`)."""
    out = []
    for layer in range(len(lam)):
        out += [("ry", q, float(phi[q]) / 2) for q in range(n)]
        out += [("zz", q, (q + 1) % n, 2.0 * float(lam[layer])) for q in range(n)]
        out += [("ry", q, float(phi[q]) / 2) for q in range(n)]
        for q in range(n):
            out += [("ry", q, float(rot[layer, q, 0])), ("rz", q, float(rot[layer, q, 1]))]
    return out


def to_qiskit(n: int, gate_list):
    from qiskit import QuantumCircuit
    qc = QuantumCircuit(n)
    for g in gate_list:
        if g[0] == "ry":
            qc.ry(g[2], n - 1 - g[1])
        elif g[0] == "rz":
            qc.rz(g[2], n - 1 - g[1])
        else:
            qc.rzz(g[3], n - 1 - g[1], n - 1 - g[2])
    return qc


def f106_circuits() -> list[dict]:
    import json
    import data
    import f106_dequant as g
    import f236_simulators as f236
    f106 = json.loads(g.OUT.read_text(encoding="utf-8"))
    df = data.load_ulb()
    out = []
    for rec in f106["rows"]:
        s = rec["seed"]
        d = g.prepare(df, s)
        params = g.Params(float(d["ytr"].mean()), s)
        params.set_flat(np.asarray(rec["params_flat"], dtype=np.float64))
        row = int(np.random.default_rng(s).integers(len(d["Pte"])))
        out.append({"name": f"f106_seed{s}_row{row}", "qubits": g.N_QUBITS,
                    "circuit": to_qiskit(g.N_QUBITS, f236.gates(params, d["Pte"][row]))})
    return out


def wide_circuits() -> list[dict]:
    out = []
    for n in WIDE:
        rng = np.random.default_rng([WIDE_SEED, n])
        gl = layered_gates(n, rng.uniform(-1, 1, N_LAYERS),
                           rng.uniform(-np.pi, np.pi, (N_LAYERS, n, 2)),
                           rng.uniform(0, np.pi, n))
        out.append({"name": f"architecture_{n}q", "qubits": n,
                    "circuit": to_qiskit(n, gl)})
    return out


# ------------------------------------------------------------ optimizers
def optimize(name: str, qc):
    """Returns the optimized circuit as a Qiskit circuit."""
    from qiskit import qasm2, transpile
    if name.startswith("qiskit_"):
        return transpile(qc, basis_gates=BASIS, optimization_level=int(name[-1]),
                         seed_transpiler=0)
    src = qasm2.dumps(transpile(qc, basis_gates=["rz", "ry", "rzz"],
                                optimization_level=0))
    if name == "tket_full_peephole":
        from pytket.passes import FullPeepholeOptimise
        from pytket.qasm import circuit_from_qasm_str, circuit_to_qasm_str
        tc = circuit_from_qasm_str(src)
        FullPeepholeOptimise(allow_swaps=False).apply(tc)
        return qasm2.loads(circuit_to_qasm_str(tc, header="qelib1"),
                           custom_instructions=qasm2.LEGACY_CUSTOM_INSTRUCTIONS)
    if name == "pennylane_compile":
        import pennylane as qml
        n = qc.num_qubits
        ops = []
        for inst in transpile(qc, basis_gates=["rz", "ry", "rzz"],
                              optimization_level=0).data:
            w = [n - 1 - qc.find_bit(b).index for b in inst.qubits]
            a = float(inst.operation.params[0])
            op = {"ry": qml.RY, "rz": qml.RZ, "rzz": qml.IsingZZ}[inst.operation.name]
            ops.append(op(a, wires=w))
        tape = qml.tape.QuantumScript(ops, [qml.state()])
        (out,), _ = qml.compile(tape)
        from qiskit import QuantumCircuit
        res = QuantumCircuit(n)
        for op in out.operations:
            q = [n - 1 - int(x) for x in op.wires]
            p = [float(x) for x in op.parameters]
            nm = op.name
            if nm == "RY":
                res.ry(p[0], q[0])
            elif nm == "RZ":
                res.rz(p[0], q[0])
            elif nm == "IsingZZ":
                res.rzz(p[0], q[0], q[1])
            elif nm == "Rot":
                res.rz(p[0], q[0]); res.ry(p[1], q[0]); res.rz(p[2], q[0])
            elif nm == "CNOT":
                res.cx(q[0], q[1])
            else:
                raise RuntimeError(f"pennylane_compile returned {nm}, not mapped")
        return res
    raise ValueError(name)


def counts(qc) -> dict:
    from qiskit import transpile
    b = transpile(qc, basis_gates=BASIS, optimization_level=0)
    ops = b.count_ops()
    two = sum(1 for i in b.data if i.operation.num_qubits == 2)
    return {"gates": int(sum(ops.values())), "two_qubit": int(two),
            "depth": int(b.depth())}


def fidelity(a, b) -> float:
    from qiskit.quantum_info import Statevector
    return float(abs(np.vdot(Statevector(a).data, Statevector(b).data)) ** 2)


def circuit_row(c: dict) -> dict:
    qc = c["circuit"]
    row = {"name": c["name"], "qubits": c["qubits"], "original": counts(qc),
           "optimizers": {}}
    for name in OPTIMIZERS:
        t0 = time.perf_counter()
        try:
            opt = optimize(name, qc)
            secs = time.perf_counter() - t0
            fid = fidelity(qc, opt)
            entry = {**counts(opt), "compile_s": round(secs, 3), "fidelity": fid}
            try:
                require_equivalent(name, fid)
                entry["equivalent"] = True
            except RuntimeError as err:
                entry.update({"equivalent": False, "refused": str(err)})
        except Exception as err:       # an optimizer that fails is recorded, not fatal
            entry = {"equivalent": False, "error": f"{type(err).__name__}: {err}"[:300]}
        row["optimizers"][name] = entry
    row["smallest"] = smallest(row["optimizers"])
    o, s = row["original"], row["optimizers"][row["smallest"]]
    row["two_qubit_cut"] = 1 - s["two_qubit"] / o["two_qubit"]
    row["gate_cut"] = 1 - s["gates"] / o["gates"]
    return row


def run(replace: str | None = None) -> dict:
    import provenance
    import f106_dequant as g
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    rows = []
    circuits = f106_circuits() + wide_circuits()
    for c in circuits:
        rows.append(circuit_row(c))
        r = rows[-1]
        print(r["name"], r["original"], "->", r["smallest"],
              {k: v.get("two_qubit") for k, v in r["optimizers"].items()}, flush=True)
    if len(rows) != len(circuits):
        raise RuntimeError(f"{len(rows)} of {len(circuits)} circuits ran")
    doc = {"card": "F245", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "label": "simulated, not device evidence",
           "basis": BASIS, "fidelity_min": FIDELITY_MIN, "rows": rows,
           "summary": {"smallest_counts": {k: sum(r["smallest"] == k for r in rows)
                                           for k in OPTIMIZERS},
                       "mean_two_qubit_cut": float(np.mean([r["two_qubit_cut"] for r in rows])),
                       "mean_gate_cut": float(np.mean([r["gate_cut"] for r in rows])),
                       "refused_or_failed": sorted(
                           f"{r['name']}/{k}" for r in rows
                           for k, v in r["optimizers"].items() if not v.get("equivalent"))},
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__,
                                   list(g.SEEDS) + [WIDE_SEED], rid, replace=replace)


def main(argv=None) -> int:
    import argparse
    import json
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    doc = run(ap.parse_args(argv).replace)
    print(json.dumps(doc["summary"]))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
