# F244: the free full-gate simulator suite

Sprint 37 Task P (#189). Module `experiments/phase2/src/f244_suite.py`;
result `experiments/phase2/results/f244_suite.json`. **Simulated, not
device evidence.** Zero metered seconds; qBraid balance change **0.0**
credits over 8 cloud jobs. Run time 458 s, cloud queue included. The
problem: F106's seed-42 circuit (8 qubits, 48 CX) on test row 5083, with
its stored parameters; the reference is the in-house NumPy statevector.

## BLUF

- **Measured [SIM]. Every exact simulator agrees with the reference**:
  PennyLane `default.qubit` and `lightning.qubit`, and Qiskit Aer's
  statevector, density-matrix and MPS methods, each at fidelity 1 to
  within rounding (floor 1 - 1e-10).
- **Every noiseless shot-based run is within the sampling bound** (every
  outcome within 5 standard errors): Aer and qBraid's free `qir-sv`,
  IonQ simulator, QPerfect `mimiq-sv` and `mimiq-mps`, 7 cloud runs.
- **Two devices cap shots below the card's 8,192**: `qir-sv` at 2,000
  and Quobly `alloy-forge` at 1,000 (the send was refused by qBraid, so
  nothing ran and nothing was charged). Quobly therefore has no result.
- **IonQ's simulator returns counts closer to exact than sampling
  allows**: total variation distance 0.005 at 8,192 shots, where Aer
  gives 0.058 and the other cloud simulators 0.056 to 0.063.
  **Inferred**: its counts are drawn from the exact distribution with
  little or no sampling noise; it is not a shot-noise model.
- **The IQM Garnet noise model** (a 2022 static calibration, ported
  read-only from the qbraid repository) moves the distribution by TVD
  0.18 at 8,192 shots after transpiling to Garnet's gates and layout
  (depth 145). A noise prediction, not a measurement.
- **The free-only rule held**: `require_free` passed only simulators
  listed at 0 credits, the balance was read before and after every job,
  and every job reported a cost of 0.

## Results

| Simulator | Kind | Shots | Max z | TVD | Within bound |
|---|---|---|---|---|---|
| Aer | local | 1,024 | 3.63 | 0.166 | Yes |
| Aer | local | 8,192 | 3.05 | 0.058 | Yes |
| IQM Garnet noise model | local | 1,024 | 5.94 | 0.276 | No (noise) |
| IQM Garnet noise model | local | 8,192 | 26.95 | 0.181 | No (noise) |
| qBraid `qir-sv` | cloud | 1,024 | 4.11 | 0.167 | Yes |
| qBraid `qir-sv` | cloud | 8,192 | n/a | n/a | Refused: 2,000-shot cap |
| IonQ simulator | cloud | 1,024 | 0.54 | 0.032 | Yes |
| IonQ simulator | cloud | 8,192 | 0.81 | 0.005 | Yes |
| Quobly `alloy-forge` | cloud | both | n/a | n/a | Refused: 1,000-shot cap |
| QPerfect `mimiq-sv` | cloud | 1,024 | 3.98 | 0.161 | Yes |
| QPerfect `mimiq-sv` | cloud | 8,192 | 3.43 | 0.056 | Yes |
| QPerfect `mimiq-mps` | cloud | 1,024 | 3.83 | 0.152 | Yes |
| QPerfect `mimiq-mps` | cloud | 8,192 | 2.88 | 0.063 | Yes |

The pre-flight Bell job on `qir-sv` (100 shots) returned 49 `00` and 51
`11`, cost 0. Every cloud result's bit order matched the reference as
returned.

## What this changes

- F116, F117, F187 and F191 are rewritten in
  `docs/ALL_SPRINTS_MASTER_PLAN.md` to run on this suite (Sprint 38).
- A cloud card states each device's shot cap: `qir-sv` 2,000, Quobly
  1,000.
- IonQ's simulator is not used where shot noise is the question.

## Limits

- One circuit, one input row. Agreement on it does not prove agreement
  on wider or deeper circuits.
- The sampling bound is per outcome, 5 standard errors with a 1/shots
  floor; it is a sanity bound, not a test with a stated error rate.
