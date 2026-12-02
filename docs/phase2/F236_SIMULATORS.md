# F236: F106's circuit on PennyLane and Qiskit Aer

Sprint 36 Task I (#168). **Simulated, not device evidence. Zero metered
seconds.** Entries P2-A14 (part 1) and P2-A15 (part 2, shot noise), each
committed before its run. The team lead, 2026-11-30: "would like to do
full-gate experiments on pennylane simulator and qiskit simulators".

## Part 1: three exact simulators agree

Result: `experiments/phase2/results/f236_simulators.json`.
Module: `experiments/phase2/src/f236_simulators.py`.

**Measured.** F106's 8-qubit, 3-layer circuit, rebuilt from each of its
eight seeds' stored parameters, gives the same state and the same scores
on all three libraries:
- NumPy (F106's own simulator) reproduces F106's stored test scores on
  every test row of every seed; the largest difference is 0.0.
- On 32 test rows per seed, the fidelity of each library's state with
  NumPy's is at least 1 - 6.4e-15 for PennyLane `default.qubit` and
  `lightning.qubit`, and at least 1 - 4.2e-15 for Qiskit Aer. Scores
  differ from NumPy's by at most 5.0e-16 (PennyLane) and 1.2e-15 (Aer).
- Qiskit orders qubits least significant first; F106's qubit q is
  Qiskit's qubit 7 - q. A test with a red proof holds that mapping.

**What it teaches.** F106's recorded result stands on a simulator that
two independent libraries confirm. The harness can carry larger
circuits.

**Cost on this laptop's CPU** (Measured; median seconds per row, 8
qubits): NumPy batched 0.0005, `default.qubit` 0.010, `lightning.qubit`
0.017, Aer 0.072. At 8 qubits, per-call overhead dominates the
libraries. At 20 qubits the order reverses: Aer 0.17 s, `lightning.qubit`
0.45 s, `default.qubit` 3.2 s per row (a scratch timing, recorded in
`docs/sprints/SPRINT_36_DECISIONS.md` D4). One F106-style fit at 20
qubits is about 17.7 hours of forward passes (Inferred, extrapolated),
so F187 was re-estimated rather than run (D4 option 2).

## Part 2: shot noise

Result: `experiments/phase2/results/f236_shots.json`.
Module: `experiments/phase2/src/f236_shots.py`. Entry P2-A15.
**Exploratory**: the entry sets no pass or fail rule. 491 seconds of
runs against the 60-minute cap.

**Question.** A gate-based device returns counts from a finite number
of shots, not exact expectations. Does that noise change F106's test
score, and its rank against its six classical twins?

**Sampler check (Measured).** On 32 test rows per seed, Qiskit Aer's
own sampler and this module's multinomial sampler, each at 8,192 shots,
stayed within 0.055 of the exact <Z> on every qubit of every row (the
largest miss was 0.04).

**Results (Measured), over the eight seeds:**
- **1,024 shots**: mean change in AUPRC -0.0047, but single seeds move
  by -0.028 to +0.039. The circuit's rank among itself and its six
  twins changes on 4 of 8 seeds; 8 circuit-to-twin comparisons change
  sign.
- **8,192 shots**: mean change in AUPRC -0.0002, smallest -0.014; the
  rank changes on 2 of 8 seeds; 4 comparisons change sign.
- **Recall at the 0.5% budget** moves by at most one fraud per seed
  (mean change 0.0 at 1,024 shots, -0.0025 at 8,192).

**What it teaches (Inferred).**
- Shot noise does not move the fraud caught at the operating budget,
  but it does move the ranking measure enough to reorder the circuit
  against its twins. That is because the twins sit close to the circuit
  (F106's recorded comparison is "inconclusive"), so small changes flip
  the order.
- A device run of this circuit would need well over 8,192 shots per row
  to keep F106's place among its twins on every seed, or a comparison
  rule that allows for the noise.
- Each arm is one random draw per seed, so the spread of the noise
  effect across draws is not measured.
