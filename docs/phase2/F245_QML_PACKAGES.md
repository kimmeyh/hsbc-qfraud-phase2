# F245 part 2: QML packages and circuit optimizers for the gate-based arm

Sprint 37 Task Q (#190). Every outside claim was read from its primary
source on 2026-12-11 (PyPI metadata, official documentation, GitHub
repositories); sources are listed at the end. A PyPI date is the upload
of the first file of the latest release. Claims that could not be
checked are marked **Unverified**. Zero metered seconds.

## BLUF

- **The deciding constraint is this repository's NumPy pin**,
  `numpy>=1.26,<2.0` (`experiments/requirements.txt` line 3, for the
  eqc-models stack). PennyLane 0.45.x, Qiskit 2.6.x, Qiskit Machine
  Learning 0.9.x, sQUlearn 0.12.0 and TensorFlow Quantum 0.7.6 all
  declare `numpy>=2.0` on PyPI. None can be added until the pin is
  lifted, which is its own decision.
- **Added in this sprint**: `pytket` 2.18.5 (it needs `numpy>=1.26.4`,
  checked in the installed metadata) for the optimizer in part 1, and
  `qbraid` 0.13.1 for F244's cloud simulators. qBraid is a runtime and
  format bridge, not a QML package.
- **TensorFlow Quantum is not archived**: 0.7.6 was released
  2026-02-18. It ships a Linux x86_64 wheel only.
- **Not candidates**: TorchQuantum (no release since 2024-02-21, and it
  needs `qiskit<1.0.0`), Qadence (its README says it is not actively
  maintained), CUDA-Q (no native Windows), Classiq (proprietary, an
  invitation-only account).

## Repository constraints used as the filter

- Python 3.12; native Windows locally, ubuntu-latest in CI.
- The lock pins numpy 1.26.4, scipy 1.17.1, pennylane 0.44.1,
  pennylane_lightning 0.44.0, qiskit 2.4.2 and qiskit-aer 0.18.4.
- The workload is F106's 8-qubit circuit (256 amplitudes) with stored
  parameters. Throughput does not separate the candidates; independent
  agreement with the NumPy reference in `f236_simulators.py` does.

## Packages

| Package | Latest (PyPI date) | Status | Python 3.12 / Windows | License | NumPy bound | Fit here |
|---|---|---|---|---|---|---|
| PennyLane | 0.45.1 (2026-06-26) [S1] | Active | Yes / Yes | Apache-2.0 | `>=2.0` in 0.45.1; none in 0.44.1 | In use at 0.44.1; upgrade blocked by the pin |
| pennylane-lightning | 0.45.0 (2026-05-12) [S1] | Active | Yes / cp312 win_amd64 | Apache-2.0 | none stated | In use |
| Qiskit | 2.6.3 (2026-12-03) [S2] | Active | Yes / win_amd64 | Apache-2.0 | `>=2.0` in 2.6.3; `>=1.21` in 2.4.2 | In use at 2.4.2 |
| Qiskit Machine Learning | 0.9.1 (2026-08-19) [S3] | Active; IBM and STFC Hartree co-maintain it [S4] | Yes / Yes | Apache-2.0 | `>=2.0` | Blocked by the pin |
| TensorFlow Quantum | 0.7.6 (2026-02-18) [S5] | Not archived; commits in 2026 [S6] | 3.10 to 3.12 / Linux x86_64 only | Apache-2.0 | `>=2,<3`; pins TF 2.19.1 and cirq 1.5.0 [S7] | No |
| TorchQuantum | 0.1.8 (2024-02-21) [S8] | No release in 22 months | README says 3.7 to 3.9; 3.12 **Unverified** | MIT | needs `qiskit<1.0.0` | No |
| sQUlearn | 0.12.0 (2026-10-26) [S9] | Active | Yes / pure Python; Windows **Unverified** | Apache-2.0 | `>=2.0`, `qiskit>=2.5.2` | Blocked by the pin |
| CUDA-Q | 0.17.0 (2026-11-16) [S10] | Active | Yes / no native Windows, WSL only [S11] | Apache-2.0 | n/a | No |
| qBraid SDK | 0.13.1 (2026-11-25) [S13] | Active | Yes / Yes | Apache-2.0 | `>=1.17` | F244's runtime; not QML |
| Classiq | 1.39.1 (2026-12-08) [S14] | Active | 3.10 to 3.13 | Proprietary | n/a | No: account by invitation [S15] |
| Qadence | 1.11.5 (2025-06-04) [S16] | README: "not actively maintained" | WSL2 suggested on Windows | Pasqal, MIT-derived | n/a | No |
| TensorCircuit-NG | 1.11.0 (2026-11-25) [S17] | Active | Pure Python; Windows **Unverified** | Apache-2.0 | none stated | Possible later |

Notes:
- **PennyLane** documents `backprop`, `adjoint` (statevector, analytic,
  no shots), `parameter-shift`, `finite-diff`, the `hadamard` variants,
  `spsa` and `device` differentiation [S18]. Catalyst ships Linux and
  macOS wheels only [S1].
- **Qiskit Machine Learning** provides `FidelityQuantumKernel`, `QSVC`,
  `QSVR`, `EstimatorQNN`, `SamplerQNN`, `VQC`, `VQR` and
  `TorchConnector` [S4]; 0.9.0 moved it to Qiskit 2.x and V2 primitives
  [S19].
- **TensorFlow Quantum** is "built and tested on Linux" [S6]; its PyPI
  status is Alpha.
- **sQUlearn** offers quantum kernels, QNNs, reservoir computing and a
  scikit-learn interface, on PennyLane, Qiskit and Qulacs [S9].
- **CUDA-Q** binaries come from `cuda-quantum-cu12`, manylinux only
  [S10]; a CPU target `qpp-cpu` exists [S11].
- **qBraid** converts among Qiskit, Cirq, Braket, PyQuil, pytket,
  PennyLane, OpenQASM 2 and 3, PyQIR and CUDA-Q, and submits to vendor
  devices through `QbraidProvider` [S21].
- **TensorCircuit-NG** has JAX, TensorFlow and PyTorch back ends, with
  automatic differentiation and a vmapped parameter-shift mode [S17].

## Circuit optimizers

| Optimizer | Version | How it treats the unitary |
|---|---|---|
| Qiskit `transpile`, levels 0 to 3 | 2.6 docs [S12], [S22] | Level 0 none; 1 light; 2 (default) adds commutative cancellation; 3 adds 2-qubit resynthesis. Exact up to numerical tolerance at the default `approximation_degree=1.0`. Level 3's measurement-aware passes act only when measurements are present. |
| pytket `FullPeepholeOptimise` | 2.18.5 (2026-10-08) [S23] | Resynthesizes 2- and 3-qubit sequences. `allow_swaps=True` (the default) can leave an implicit wire permutation, so an amplitude check uses `allow_swaps=False`. Exact up to global phase. |
| PennyLane `compile` | 0.45.1 [S24] | Default pipeline `commute_controlled`, `cancel_inverses`, `merge_rotations`; a fused rotation at or below `atol` (1e-8) is dropped [S25]. Clifford+T decompositions are approximate by design [S26]. |
| BQSKit `compile` | 1.2.1 (2025-08-30) [S27] | Approximate by design (`synthesis_epsilon` 1e-8 per block). |
| Qiskit AI transpiler | 0.19.0 (2026-12-01) [S28] | Targets routing on a coupling map; exactness **Unverified**. |
| PyZX | 0.10.9 (2026-12-02) [S29] | ZX rewriting then extraction; exactness for arbitrary angles **Unverified** from the README. |
| Quarl | not packaged [S30] | A research artifact (2024); not usable here. |

Part 1's module (`experiments/phase2/src/f245_optimizer.py`) runs the
exact ones the lock can hold: Qiskit levels 0 to 3, pytket
`FullPeepholeOptimise(allow_swaps=False)`, and PennyLane 0.44.1's
`compile`. It keeps a result only at fidelity at least 1 - 1e-10 against
the original.

## Recommendation

- **Keep** pytket (added) and qBraid (added for F244). No QML framework
  is added in this sprint.
- **Not now**: PennyLane 0.45, Qiskit 2.6, Qiskit Machine Learning and
  sQUlearn wait on the NumPy pin; TensorFlow Quantum and CUDA-Q are
  Linux-only; TorchQuantum, Qadence, Classiq, BQSKit, the AI transpiler
  and Quarl do not fit, for the reasons in the tables.
- **If the NumPy pin is lifted**: TensorCircuit-NG is the strongest
  candidate for a fourth simulator (JAX vmap over rows), then Qiskit
  Machine Learning as a kernel baseline. Lifting the pin is proposed as
  a decision only if a card needs one of these.

## Sources (read 2026-12-11)

- [S1] https://pypi.org/pypi/pennylane/json, https://pypi.org/pypi/pennylane/0.44.1/json, https://pypi.org/pypi/pennylane-lightning/json, https://pypi.org/pypi/pennylane-catalyst/json, https://pypi.org/pypi/pennylane-qiskit/json
- [S2] https://pypi.org/pypi/qiskit/json, https://pypi.org/pypi/qiskit/2.4.2/json, https://pypi.org/pypi/qiskit-aer/json
- [S3] https://pypi.org/pypi/qiskit-machine-learning/json
- [S4] https://github.com/qiskit-community/qiskit-machine-learning
- [S5] https://pypi.org/pypi/tensorflow-quantum/json
- [S6] https://github.com/tensorflow/quantum
- [S7] https://www.tensorflow.org/quantum/install
- [S8] https://pypi.org/pypi/torchquantum/json, https://github.com/mit-han-lab/torchquantum
- [S9] https://pypi.org/pypi/squlearn/json, https://squlearn.github.io/
- [S10] https://pypi.org/pypi/cudaq/json, https://pypi.org/pypi/cuda-quantum-cu12/json
- [S11] https://nvidia.github.io/cuda-quantum/latest/using/quick_start.html
- [S12] https://quantum.cloud.ibm.com/docs/en/api/qiskit/compiler
- [S13] https://pypi.org/pypi/qbraid/json
- [S14] https://pypi.org/pypi/classiq/json
- [S15] https://docs.classiq.io/latest/getting-started/registration_installations/
- [S16] https://pypi.org/pypi/qadence/json, https://github.com/pasqal-io/qadence
- [S17] https://pypi.org/pypi/tensorcircuit-ng/json, https://github.com/tensorcircuit/tensorcircuit-ng
- [S18] https://docs.pennylane.ai/en/stable/introduction/interfaces.html
- [S19] https://stfc.github.io/qiskit-machine-learning/release_notes
- [S20] https://nvidia.github.io/cuda-quantum/latest/api/languages/python_api.html
- [S21] https://docs.qbraid.com/v2/sdk
- [S22] https://quantum.cloud.ibm.com/docs/en/guides/set-optimization
- [S23] https://pypi.org/pypi/pytket/json, https://raw.githubusercontent.com/CQCL/tket/main/pytket/binders/passes.cpp
- [S24] https://docs.pennylane.ai/en/stable/code/api/pennylane.compile.html
- [S25] https://docs.pennylane.ai/en/stable/code/api/pennylane.transforms.merge_rotations.html
- [S26] https://docs.pennylane.ai/en/stable/code/qml_transforms.html
- [S27] https://pypi.org/pypi/bqskit/json
- [S28] https://pypi.org/pypi/qiskit-ibm-transpiler/json
- [S29] https://pypi.org/pypi/pyzx/json
- [S30] https://arxiv.org/abs/2307.10120
