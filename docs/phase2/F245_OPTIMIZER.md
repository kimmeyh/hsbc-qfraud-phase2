# F245 part 1: full-gate circuit optimizers on our circuits

Sprint 37 Task Q (#190). Module `experiments/phase2/src/f245_optimizer.py`;
result `experiments/phase2/results/f245_optimizer.json`. Simulated, zero
metered; run time 191 s. Part 2 (the QML packages) is
`docs/phase2/F245_QML_PACKAGES.md`.

## BLUF

- **Measured [SIM]. No optimizer removes a two-qubit gate.** F106's
  8-qubit circuit (8 seeds, one test row each) keeps 48 CX, and the same
  architecture keeps 72 at 12 qubits and 96 at 16. Each RZZ needs 2 CX,
  and the ring of RZZ gates is already minimal in this gate set.
- **Single-qubit gates fall by half.** Qiskit's transpiler at level 1
  is the smallest on all 10 circuits: 456 gates to 216 on F106's circuit
  (depth 120 to 90), a 53% cut on every circuit.
- **Every result is exact**: fidelity against the original within
  1e-14 of 1, so none was refused at the 1 - 1e-10 floor.
- **What it changes**: on a simulator the cut saves little (the
  two-qubit gates dominate). On a device, single-qubit gates are cheaper
  and less noisy than CX, so the device-facing lever is the RZZ ring
  itself, not the optimizer. Later full-gate cards compile with Qiskit
  level 1 and record the counts.

## Counts, F106 seed 42 and the 16-qubit architecture

All counted after translation to one basis (cx, rz, sx, x).

| Optimizer | F106 gates | F106 depth | 16q gates | 16q depth | Compile s (16q) |
|---|---|---|---|---|---|
| Original | 456 | 120 | 912 | 192 | n/a |
| Qiskit level 0 | 456 | 120 | 912 | 192 | 0.002 |
| Qiskit level 1 | **216** | **90** | **432** | **162** | 0.004 |
| Qiskit level 2 | 248 | 106 | 474 | 184 | 0.008 |
| Qiskit level 3 | 248 | 106 | 474 | 184 | 0.008 |
| TKET FullPeepholeOptimise | 328 | 188 | 656 | 356 | 1.71 |
| PennyLane compile | 336 | 105 | 672 | 177 | 0.032 |

## Limits

- Counts depend on the shared basis translation: TKET's and PennyLane's
  outputs are translated by Qiskit at level 0, which may expand their
  native gates. Their native counts are not compared here.
- No hardware coupling map, so no routing; a device's layout adds SWAPs
  the counts above do not include.
- Optimizers that are approximate by design (BQSKit, Clifford+T
  synthesis) were not run; part 2 says why.
