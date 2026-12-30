"""F116 (Sprint 38 Task H, #202): F106's circuit with its entangling
terms on and off, all else identical, on the free simulator suite.

The entry is P2-A38 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).

ON is F106's circuit as trained and stored (`f106_dequant.json`,
`params_flat`, seeds 42-49), scored again on its test rows. OFF is the
same circuit trained by the same code, seed, rows, batches and steps,
with every ring angle lambda held at 0 (exp(0) = I, so no two-qubit
term acts and the state is a product state). The gap is ON minus OFF in
test AUPRC, with a paired stratified bootstrap interval on its mean over
seeds (F106's method).

Suite (F244): for seed 42 on F244's test row, both circuits as exact
states on Qiskit Aer statevector and PennyLane `lightning.qubit`, each
held to fidelity 1 - 1e-10 against the NumPy reference, and as counts
at 1,024 shots on Aer and on qBraid's free `mimiq-sv` (zero credits:
`require_free` before the send, the balance read before and after).
The qBraid key is never printed or stored.

    <venv python> experiments/phase2/src/f116_entangle.py [--local-only]

Simulated, zero metered seconds and zero credits. Writes
`experiments/phase2/results/f116_entangle.json`.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

LONG_RUN = True
OUT = ROOT / "experiments" / "phase2" / "results" / "f116_entangle.json"
PRED = ROOT / "experiments" / "phase2" / "predictions" / "f116_entangle"
SEEDS = tuple(range(42, 50))
N_BOOT = 1000
ALPHA = 0.05
SHOTS = 1024
CLOUD_DEVICE = "qperfect:qperfect:sim:mimiq-sv"
CAP_S = 9 * 3600                  # P2-A32: max(4 h, 3 x 180 min)


def train(Phi, y, seed: int, entangle: bool, steps: int | None = None):
    """f106_dequant.train_circuit, with the ring angles held at 0 when
    entangle is False (their start value and their gradient both 0)."""
    import f106_dequant as g
    steps = g.STEPS if steps is None else steps
    L = g.N_LAYERS
    params = g.Params(float(y.mean()), seed)
    rng = np.random.default_rng(seed)
    x = params.flat()
    if not entangle:
        x[:L] = 0.0
    m1, m2 = np.zeros_like(x), np.zeros_like(x)
    b1, b2 = 0.9, 0.999
    trace = []
    for t in range(1, steps + 1):
        idx = rng.choice(len(y), size=min(g.BATCH, len(y)), replace=False)
        params.set_flat(x)
        loss, grad = g.loss_and_grad(params, Phi[idx], y[idx])
        if not entangle:
            grad[:L] = 0.0
        m1 = b1 * m1 + (1 - b1) * grad
        m2 = b2 * m2 + (1 - b2) * grad * grad
        x = x - g.LR * (m1 / (1 - b1 ** t)) / (np.sqrt(m2 / (1 - b2 ** t)) + 1e-8)
        if t % 100 == 0:
            trace.append([t, round(loss, 5)])
    params.set_flat(x)
    return params, trace


def require_off(params) -> None:
    """The OFF circuit has every ring angle exactly 0."""
    if np.any(np.asarray(params.lam) != 0.0):
        raise ValueError(f"OFF circuit has ring angles {list(params.lam)}")


def stored_on(seed: int):
    import f106_dequant as g
    rec = next(r for r in json.loads(g.OUT.read_text(encoding="utf-8"))["rows"]
               if r["seed"] == seed)
    return rec


def gap_interval(seeds, ys, on, off) -> dict:
    """Paired stratified bootstrap of the mean over seeds of ON - OFF."""
    import metrics
    from sklearn.metrics import average_precision_score
    boot = np.zeros((len(seeds), N_BOOT))
    for i, s in enumerate(seeds):
        y = ys[s]
        rng = np.random.default_rng(1000 + s)
        for j, b in enumerate(metrics.stratified_indices(y, rng, N_BOOT)):
            boot[i, j] = (average_precision_score(y[b], on[s][b])
                          - average_precision_score(y[b], off[s][b]))
    d = np.array([average_precision_score(ys[s], on[s])
                  - average_precision_score(ys[s], off[s]) for s in seeds])
    lo, hi = np.percentile(boot.mean(axis=0), [100 * ALPHA / 2,
                                               100 * (1 - ALPHA / 2)])
    return {"mean_gap_auprc": float(d.mean()), "interval": [float(lo), float(hi)],
            "per_seed_gap": [round(float(v), 5) for v in d],
            "seeds_on_ahead": int((d > 0).sum()), "reading": reading(lo, hi)}


def reading(lo: float, hi: float) -> str:
    if lo > 0:
        return "entanglement helps"
    if hi < 0:
        return "entanglement hurts"
    return "no reliable difference"


# ------------------------------------------------------------- suite
def suite(on_params, off_params, local_only: bool) -> dict:
    import data
    import f106_dequant as g
    import f236_simulators as f236
    import f244_suite as f244
    from f245_optimizer import to_qiskit
    d = g.prepare(data.load_ulb(), 42)
    row = int(np.random.default_rng(42).integers(len(d["Pte"])))
    phi = d["Pte"][row]
    out = {"test_row": row, "circuits": {}}
    for name, params in (("on", on_params), ("off", off_params)):
        ref = f236.state_numpy(params, phi)
        qc = to_qiskit(g.N_QUBITS, f236.gates(params, phi))
        prob = {"params": params, "phi": phi, "qubits": g.N_QUBITS,
                "circuit": qc, "state": ref}
        e = {}
        for sim in ("aer_statevector", "pennylane_lightning"):
            fid = f244.state_fidelity(ref, f244.exact_state(sim, prob))
            f244.require_exact(f"{name}/{sim}", fid)
            e[sim] = fid
        p_exact = np.abs(ref) ** 2
        r = f244.aer_counts(qc, SHOTS, False)
        chk = f244.within_sampling(p_exact, f244.probabilities_from_counts(
            r["counts"], g.N_QUBITS), SHOTS)
        if not chk["within"]:
            raise RuntimeError(f"{name}: aer outside the sampling bound {chk}")
        two_q = sum(1 for gt in f236.gates(params, phi)
                    if gt[0] == "zz" and gt[3] != 0.0)
        out["circuits"][name] = {"exact_fidelity": e, "aer_1024": chk,
                                 "active_two_qubit_terms": two_q,
                                 "cloud": None if local_only else
                                 cloud_one(qc, p_exact)}
    return out


def cloud_one(qc, p_exact) -> dict:   # pragma: no cover - calls qBraid
    """One job on CLOUD_DEVICE, under F244's free-only checks."""
    import f244_suite as f244
    from qbraid.runtime import QbraidProvider
    from qbraid_core.client import QbraidClientV1
    from qbraid_core.exceptions import AuthError
    key = f244.load_key()
    try:
        provider = QbraidProvider(api_key=key)
        wallet = QbraidClientV1(api_key=key)
    except AuthError:
        # The key is refused before any job exists, so nothing was sent
        # and no credit can move. P2-A38 reports this lane; it does not
        # require it.
        return {"status": "not sent: qBraid refused the key"}
    dev = provider.get_device(CLOUD_DEVICE)
    f244.require_free(CLOUD_DEVICE, getattr(dev.profile, "simulator", None),
                      getattr(dev.profile, "pricing", None))
    status = str(dev.status()).replace("DeviceStatus.", "")
    if status != "ONLINE":
        return {"status": f"not sent: {status}"}
    m = qc.copy()
    m.measure_all()
    before = wallet.user_credits_value()
    job = dev.run(m, shots=SHOTS)
    try:
        t0 = time.time()
        while not job.is_terminal_state():
            if time.time() - t0 > f244.JOB_WAIT_S:
                return {"status": f"not finished in {f244.JOB_WAIT_S} s"}
            time.sleep(5)
        res = job.result()
    finally:
        after = wallet.user_credits_value()
        f244.require_balance_unchanged(before, after)
    counts = {str(k): int(v) for k, v in res.data.get_counts().items()}
    n = int(np.log2(len(p_exact)))
    fwd = f244.within_sampling(p_exact, f244.probabilities_from_counts(counts, n), SHOTS)
    rev = f244.within_sampling(p_exact, f244.probabilities_from_counts(counts, n, True), SHOTS)
    return {"device": CLOUD_DEVICE, "balance_change": round(after - before, 6),
            "bit_order": "as returned" if fwd["tvd"] <= rev["tvd"] else "reversed",
            "check": fwd if fwd["tvd"] <= rev["tvd"] else rev}


# ------------------------------------------------------------- run
def run(local_only: bool = False) -> dict:
    import data
    import f106_dequant as g
    import outcome_record as orec
    import provenance
    from sklearn.metrics import average_precision_score, roc_auc_score
    rid, resume = provenance.start(OUT)
    t0 = time.perf_counter()
    df = data.load_ulb()
    rows = json.loads(OUT.read_text(encoding="utf-8"))["rows"] if resume else []
    ys, on, off = {}, {}, {}
    params_on42 = params_off42 = None
    for r in rows:                      # a resume: the saved seeds' scores
        seed = r["seed"]
        ys[seed], on[seed] = load_scores(r["lanes"]["on"])
        _, off[seed] = load_scores(r["lanes"]["off"])
    for seed in SEEDS:
        d = g.prepare(df, seed)
        rec = stored_on(seed)
        p_on = g.Params(float(d["ytr"].mean()), seed)
        p_on.set_flat(np.asarray(rec["params_flat"], dtype=np.float64))
        if seed in ys:
            if seed == 42:
                saved = next(r for r in rows if r["seed"] == 42)
                params_on42 = p_on
                params_off42 = g.Params(float(d["ytr"].mean()), seed)
                params_off42.set_flat(np.asarray(saved["off_params_flat"],
                                                 dtype=np.float64))
                require_off(params_off42)
            continue
        s0 = time.perf_counter()
        p_off, trace = train(d["Ptr"], d["ytr"], seed, entangle=False)
        require_off(p_off)
        train_s = time.perf_counter() - s0
        ys[seed] = d["yte"]
        on[seed], off[seed] = g.predict(p_on, d["Pte"]), g.predict(p_off, d["Pte"])
        if seed == 42:
            params_on42, params_off42 = p_on, p_off
        lanes = {}
        for k, p in (("on", on[seed]), ("off", off[seed])):
            lanes[k] = {"test_auprc": float(average_precision_score(d["yte"], p)),
                        "test_auroc": float(roc_auc_score(d["yte"], p)),
                        "outcome": orec.record(f"f116_{k}", seed, d["yte"], p,
                                               pred_dir=PRED)}
        lanes["on"]["f106_stored_auprc"] = rec["lanes"]["circuit"]["auprc"]
        if abs(lanes["on"]["test_auprc"] - lanes["on"]["f106_stored_auprc"]) > 1e-9:
            raise RuntimeError(f"seed {seed}: ON rescored differs from F106's "
                               "stored circuit AUPRC; the rows or code differ")
        rows.append({"seed": seed, "lanes": lanes, "off_loss_trace": trace,
                     "off_params_flat": [float(v) for v in p_off.flat()],
                     "off_train_seconds": round(train_s, 1)})
        print(f"  s{seed} on {lanes['on']['test_auprc']:.4f} "
              f"(stored {lanes['on']['f106_stored_auprc']:.4f}) "
              f"off {lanes['off']['test_auprc']:.4f} {train_s:.0f} s", flush=True)
        provenance.write_result(OUT, _doc(rows), __file__,
                                [r["seed"] for r in rows], rid)
        if time.perf_counter() - t0 > CAP_S:
            raise RuntimeError(f"over the {CAP_S} s cap; rerun resumes")
    doc = _doc(rows, complete=True)
    doc["gap"] = gap_interval(SEEDS, ys, on, off)
    doc["suite"] = suite(params_on42, params_off42, local_only)
    doc["seconds_last_session"] = round(time.perf_counter() - t0, 1)
    return provenance.write_result(OUT, doc, __file__, list(SEEDS), rid)


def _doc(rows, complete: bool = False) -> dict:
    return {"card": "F116", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ulb", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A38",
            "on": "f106_dequant.json params_flat", "off": "lambda held at 0",
            "rows": rows, "complete": complete}


def load_scores(lane: dict):
    """y and scores of a saved seed, from its outcome block's file, after
    the file's SHA-256 matches the block (so a resume scores the rows the
    block describes)."""
    import hashlib
    t = lane["outcome"]["test_scores"]
    path = ROOT / t["path"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != t["sha256"]:
        raise RuntimeError(f"{t['path']}: scores differ from the saved block")
    z = np.load(path)
    return np.asarray(z["y_test"]), np.asarray(z["p_test"])


def main(argv=None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    doc = run(local_only="--local-only" in args)
    print(json.dumps(doc["gap"]))
    print("complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
