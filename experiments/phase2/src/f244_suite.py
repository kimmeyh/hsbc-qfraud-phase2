"""F244 (Sprint 37 Task P, #189): the free full-gate simulator suite. One
problem, F106's 8-qubit circuit with its stored parameters, on every
simulator this repository can reach at no cost.

Learning question (P2-A10): do the simulators agree on one stored
circuit, the exact ones to fidelity 1 - 1e-10 and the shot-based ones
within sampling error, before any full-gate card relies on them? Agreement
lets F116, F117, F187 and F191 use any of them; a disagreement names the
one that cannot be used, and why.

The problem: F106's seed-42 circuit on one fixed test row (rng 42); the
reference is the in-house NumPy statevector (`f106_dequant.state`).

- Exact, local: PennyLane `default.qubit` and `lightning.qubit`, Qiskit
  Aer statevector, density matrix and matrix product state. Each must
  reach fidelity 1 - 1e-10 with the reference (`require_exact`).
- Shots, local: Aer at 1,024 and 8,192 shots, within the sampling bound
  (`within_sampling`, required); and a local IQM Garnet noise model
  (`fake_garnet.py`), whose distance is reported, not required: it is a
  noise prediction.
- Shots, qBraid cloud, under decision D5 option 1: a Bell job on
  `qir-sv` first, then the problem on each free simulator at 1,024 and
  8,192 shots. Before each send, `require_free` refuses a device that is
  not a simulator listed at 0 credits; after each job, the balance is
  read again and `require_balance_unchanged` stops every further send if
  it moved. The API key is read from the repository root's `.env`
  (gitignored) at run time; it is never printed, logged or stored, and
  no result records it. Only the balance change is kept.

Device ids and the free-only rule are adapted, read-only, from the qbraid
repository (`scripts/qbraid_free_probe.py`, `experiments/src/
hardware_kernel.check_free`, branch feature/20261201_Sprint_2); nothing
was written there. This module is stricter: a device that is not a
simulator is refused outright.

    <venv python> experiments/phase2/src/f244_suite.py [--local-only]

Simulated, not device evidence; zero metered seconds and zero credits.
Writes `experiments/phase2/results/f244_suite.json`.
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = False                  # minutes, plus cloud queue time
OUT = ROOT / "experiments" / "phase2" / "results" / "f244_suite.json"
KEY_NAME = "QBRAID_API_KEY"
SEED = 42
FIDELITY_MIN = 1 - 1e-10
SHOTS = (1024, 8192)
SAMPLING_Z = 5.0
CLOUD = ("qbraid:qbraid:sim:qir-sv", "ionq:ionq:sim:simulator",
         "qbraid:quobly:sim:alloy-forge", "qperfect:qperfect:sim:mimiq-sv",
         "qperfect:qperfect:sim:mimiq-mps")
BELL_DEVICE = CLOUD[0]
JOB_WAIT_S = 600
EXACT = ("pennylane_default", "pennylane_lightning", "aer_statevector",
         "aer_density_matrix", "aer_mps")


# ------------------------------------------------------------- refusals
def require_free(device_id: str, simulator, pricing) -> None:
    """Send only to a simulator whose listed price per task, per shot and
    per minute are all known and 0 (D5 option 1). A QPU is refused even
    at a listed 0: the qbraid repository found a listed 0 is not proof."""
    if simulator is not True:
        raise RuntimeError(f"REFUSING {device_id}: not a simulator")
    prices = [None if pricing is None else getattr(pricing, k, None)
              for k in ("perTask", "perShot", "perMinute")]
    if any(p is None or float(p) != 0 for p in prices):
        raise RuntimeError(f"REFUSING {device_id}: not listed at 0 credits "
                           f"(per task, shot, minute: {prices})")


def require_balance_unchanged(before: float, after: float) -> None:
    """A job that moved the balance stops every further send."""
    if after != before:
        raise RuntimeError(f"STOPPING: the balance changed by "
                           f"{after - before:+g} credits after a job")


def require_exact(name: str, fid: float) -> None:
    if not fid >= FIDELITY_MIN:
        raise RuntimeError(f"{name}: fidelity {fid!r} is under 1 - 1e-10")


def load_key(path: Path | None = None) -> str:
    """The qBraid key, loaded by the repository's one `.env` reader
    (`qci_env.load`, Sprint 26 IMP-1). Its value is returned to the caller
    only, never printed; a missing key names the variable, not a value."""
    import os
    import qci_env
    path = path or qci_env.ENV
    qci_env.load(path, require=False)
    value = os.environ.get(KEY_NAME, "").strip()
    if not value:
        raise RuntimeError(f"no {KEY_NAME} in the environment or {path.name}")
    return value


# ------------------------------------------------------------- measures
def probabilities_from_counts(counts: dict, n: int, reverse: bool = False) -> np.ndarray:
    """Counts keyed by bit strings (or hex) to a probability vector over
    2**n outcomes; `reverse` reads the string with the other bit order."""
    p = np.zeros(2 ** n)
    for k, v in counts.items():
        s = format(int(k, 16), f"0{n}b") if str(k).startswith("0x") else str(k).replace(" ", "")
        s = s[::-1] if reverse else s
        p[int(s, 2)] += v
    return p / p.sum()


def within_sampling(p_exact, p_hat, shots: int, z: float = SAMPLING_Z) -> dict:
    """Every outcome within z standard errors (with a 1/shots floor):
    |p_hat - p| <= z * sqrt(max(p (1 - p), 1 / shots) / shots)."""
    p = np.asarray(p_exact)
    sd = np.sqrt(np.maximum(p * (1 - p), 1.0 / shots) / shots)
    zmax = float(np.max(np.abs(np.asarray(p_hat) - p) / sd))
    return {"max_z": zmax, "within": zmax <= z,
            "tvd": float(0.5 * np.abs(np.asarray(p_hat) - p).sum())}


def fidelity(a, b) -> float:
    return float(abs(np.vdot(np.asarray(a), np.asarray(b))) ** 2)


# --------------------------------------------------------------- problem
def problem():
    import json
    import data
    import f106_dequant as g
    import f236_simulators as f236
    rec = next(r for r in json.loads(g.OUT.read_text(encoding="utf-8"))["rows"]
               if r["seed"] == SEED)
    d = g.prepare(data.load_ulb(), SEED)
    params = g.Params(float(d["ytr"].mean()), SEED)
    params.set_flat(np.asarray(rec["params_flat"], dtype=np.float64))
    row = int(np.random.default_rng(SEED).integers(len(d["Pte"])))
    phi = d["Pte"][row]
    from f245_optimizer import to_qiskit
    qc = to_qiskit(g.N_QUBITS, f236.gates(params, phi))
    return {"row": row, "params": params, "phi": phi, "qubits": g.N_QUBITS,
            "circuit": qc, "state": f236.state_numpy(params, phi)}


def exact_state(name: str, prob: dict):
    """A state vector, or for the density matrix the matrix itself."""
    import f236_simulators as f236
    from qiskit_aer import AerSimulator
    if name == "pennylane_default":
        return f236.state_pennylane(prob["params"], prob["phi"], "default.qubit")
    if name == "pennylane_lightning":
        return f236.state_pennylane(prob["params"], prob["phi"], "lightning.qubit")
    qc = prob["circuit"].copy()
    method = {"aer_statevector": "statevector", "aer_mps": "matrix_product_state",
              "aer_density_matrix": "density_matrix"}[name]
    if method == "density_matrix":
        qc.save_density_matrix()
    else:
        qc.save_statevector()
    from qiskit import transpile
    sim = AerSimulator(method=method)
    res = sim.run(transpile(qc, sim)).result()
    return np.asarray(res.data(0)["density_matrix" if method == "density_matrix"
                                  else "statevector"])


def state_fidelity(ref, out) -> float:
    out = np.asarray(out)
    if out.ndim == 2:                       # density matrix: <psi|rho|psi>
        return float(np.real(np.conj(ref) @ out @ ref))
    return fidelity(ref, out)


def aer_counts(qc, shots: int, noise: bool) -> dict:
    from qiskit import transpile
    from qiskit_aer import AerSimulator
    m = qc.copy()
    m.measure_all()
    if noise:
        import fake_garnet
        counts, depth = fake_garnet.run([m], shots, SEED)
        return {"counts": counts[0], "depth_after_transpile": depth[0]}
    sim = AerSimulator(seed_simulator=SEED)
    return {"counts": sim.run(transpile(m, sim), shots=shots).result().get_counts()}


# ----------------------------------------------------------------- cloud
def cloud(prob: dict, p_exact) -> dict:   # pragma: no cover - calls qBraid
    from qbraid.runtime import QbraidProvider
    from qbraid_core.client import QbraidClientV1
    from qiskit import QuantumCircuit
    key = load_key()
    provider = QbraidProvider(api_key=key)
    wallet = QbraidClientV1(api_key=key)
    start_balance = wallet.user_credits_value()
    out = {"devices": {}, "jobs": 0}

    def send(device_id: str, circuit, shots: int) -> dict:
        dev = provider.get_device(device_id)
        require_free(device_id, getattr(dev.profile, "simulator", None),
                     getattr(dev.profile, "pricing", None))
        status = str(dev.status()).replace("DeviceStatus.", "")
        if status != "ONLINE":
            return {"status": f"not sent: {status}"}
        before = wallet.user_credits_value()
        job = dev.run(circuit, shots=shots)
        out["jobs"] += 1
        # The balance is compared on every path once a job is sent: a
        # timeout or a failed read must not skip it (PR 173 review).
        try:
            t0 = time.time()
            while not job.is_terminal_state():
                if time.time() - t0 > JOB_WAIT_S:
                    return {"job_id": str(job.id), "status": "not finished in "
                            f"{JOB_WAIT_S} s"}
                time.sleep(5)
            res = job.result()
        finally:
            require_balance_unchanged(before, wallet.user_credits_value())
        counts = {str(k): int(v) for k, v in res.data.get_counts().items()}
        raw = (getattr(res, "details", None) or {}).get("cost")
        return {"job_id": str(job.id), "status": str(job.status()).replace("JobStatus.", ""),
                "reported_cost": None if raw is None else float(raw),
                "counts": counts}

    bell = QuantumCircuit(2)
    bell.h(0)
    bell.cx(0, 1)
    bell.measure_all()
    out["bell"] = send(BELL_DEVICE, bell, 100)
    m = prob["circuit"].copy()
    m.measure_all()
    for device_id in CLOUD:
        entry = {}
        for shots in SHOTS:
            try:
                r = send(device_id, m, shots)
            except RuntimeError:
                raise                       # a refusal or a balance change stops the run
            except Exception as err:
                r = {"status": "failed", "error": f"{type(err).__name__}: {err}"[:300]}
            if "counts" in r:
                n = prob["qubits"]
                fwd = within_sampling(p_exact, probabilities_from_counts(r["counts"], n), shots)
                rev = within_sampling(p_exact, probabilities_from_counts(r["counts"], n, True), shots)
                r["bit_order"] = "as returned" if fwd["tvd"] <= rev["tvd"] else "reversed"
                r["check"] = fwd if fwd["tvd"] <= rev["tvd"] else rev
            entry[str(shots)] = r
        out["devices"][device_id] = entry
    # Only the change is kept: the repository is public.
    out["balance_change"] = round(wallet.user_credits_value() - start_balance, 6)
    require_balance_unchanged(start_balance, start_balance + out["balance_change"])
    return out


# ------------------------------------------------------------------- run
def run(local_only: bool = False, replace: str | None = None) -> dict:
    import provenance
    rid, _ = provenance.start(OUT, resumable=False, replace=replace)
    t0 = time.perf_counter()
    prob = problem()
    ref = prob["state"]
    p_exact = np.abs(ref) ** 2
    exact = {}
    for name in EXACT:
        s0 = time.perf_counter()
        fid = state_fidelity(ref, exact_state(name, prob))
        require_exact(name, fid)
        exact[name] = {"fidelity": fid, "seconds": round(time.perf_counter() - s0, 3)}
    shots = {}
    for noise in (False, True):
        for n in SHOTS:
            r = aer_counts(prob["circuit"], n, noise)
            chk = within_sampling(p_exact, probabilities_from_counts(r["counts"], prob["qubits"]), n)
            if not noise and not chk["within"]:
                raise RuntimeError(f"aer at {n} shots is outside the sampling bound: {chk}")
            shots[f"{'garnet_noise' if noise else 'aer'}_{n}"] = {
                **{k: v for k, v in r.items() if k != "counts"}, "check": chk,
                "counts": {str(k): int(v) for k, v in r["counts"].items()}}
    doc = {"card": "F244", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "label": "simulated, not device evidence",
           "problem": {"circuit": "F106", "seed": SEED, "test_row": prob["row"],
                       "qubits": prob["qubits"], "two_qubit_gates": 48},
           "reference": "f106_dequant.state (NumPy statevector)",
           "fidelity_min": FIDELITY_MIN, "sampling_z": SAMPLING_Z,
           "exact": exact, "shots": shots,
           "cloud": None if local_only else cloud(prob, p_exact),
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    return provenance.write_result(OUT, doc, __file__, [SEED], rid, replace=replace)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--local-only", action="store_true")
    ap.add_argument("--replace", default=None)
    a = ap.parse_args(argv)
    doc = run(a.local_only, a.replace)
    print({k: round(v["fidelity"], 15) for k, v in doc["exact"].items()})
    print({k: (round(v["check"]["max_z"], 2), round(v["check"]["tvd"], 4))
           for k, v in doc["shots"].items()})
    if doc["cloud"]:
        c = doc["cloud"]
        print("cloud jobs", c["jobs"], "balance change", c["balance_change"])
        for d, e in c["devices"].items():
            print(d, {s: (r.get("status"), r.get("check", {}).get("max_z"))
                      for s, r in e.items()})
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
