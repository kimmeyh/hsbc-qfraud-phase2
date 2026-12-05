"""F236 part 2 (Sprint 36 Task I, #168), entry P2-A15: shot noise on
F106's eight stored circuits.

A gate-based device returns counts from a finite number of shots, not
exact expectations. For each of F106's seeds this module rebuilds every
test row's exact state from the stored `params_flat`, draws `shots` basis
states per row by a multinomial over |amplitude|^2, estimates each
qubit's <Z> from the +1/-1 readings, and scores the row with F106's
sigmoid(b + <Z> . w). Each arm (exact, 1,024 and 8,192 shots) gets its
AUPRC, its outcome block and its rank by AUPRC among the circuit and
F106's six recorded classical twins.

Before the noisy arms, the sampler is checked: on 32 test rows per seed,
Qiskit Aer's own sampler and this module's must each give every qubit's
<Z> within 5/sqrt(8,192) of the exact value.

Simulated, not device evidence. Zero metered. Labeled exploratory (no
pass or fail rule, P2-A15).

    <venv python> experiments/phase2/src/f236_shots.py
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
import f236_simulators as sims  # noqa: E402

OUT = ROOT / "experiments" / "phase2" / "results" / "f236_shots.json"
LONG_RUN = False                 # one straight run inside P2-A15's cap
SHOTS = (1024, 8192)
CHECK_SHOTS = 8192
CHECK_TOL = 5 / np.sqrt(CHECK_SHOTS)
TWINS = ("lr", "gam", "ga2m", "hgb", "joint", "rff")
BATCH = 4096                     # rows per state batch (memory)
CAP_S = 3600.0                   # P2-A15: 60 minutes of runs


# ------------------------------------------------------------ the sampler

def probabilities(params, Phi) -> np.ndarray:
    """|amplitude|^2 per row, (n, 2^Q), normalized against rounding."""
    p = np.abs(g.state(params, Phi)) ** 2
    return p / p.sum(axis=1, keepdims=True)


def z_from_counts(counts: np.ndarray) -> np.ndarray:
    """Each qubit's <Z> from basis-state counts (n, 2^Q) -> (n, Q)."""
    counts = np.asarray(counts, dtype=float)
    return (counts @ g.Z.T) / counts.sum(axis=1, keepdims=True)


def sample_z(probs: np.ndarray, shots: int, rng) -> np.ndarray:
    """<Z> estimated from `shots` basis states drawn per row."""
    return z_from_counts(rng.multinomial(shots, probs))


def scores_from_z(params, z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-(params.b + z @ params.w)))


def aer_z(params, phi, shots: int, seed: int) -> np.ndarray:
    """Qiskit Aer's own shot sampler on one row: each qubit's <Z>.
    Qiskit's bitstring puts its highest qubit first, which is F106's
    qubit 0 under part 1's mapping, so int(bits, 2) indexes as NumPy."""
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator
    Q = g.N_QUBITS
    qc = QuantumCircuit(Q)
    for gate in sims.gates(params, phi):
        if gate[0] == "ry":
            qc.ry(gate[2], Q - 1 - gate[1])
        elif gate[0] == "rz":
            qc.rz(gate[2], Q - 1 - gate[1])
        else:
            qc.rzz(gate[3], Q - 1 - gate[1], Q - 1 - gate[2])
    qc.measure_all()
    sim = AerSimulator(method="statevector")
    res = sim.run(transpile(qc, sim), shots=shots,
                  seed_simulator=seed).result().get_counts()
    counts = np.zeros(2 ** Q)
    for bits, c in res.items():
        counts[int(bits.replace(" ", ""), 2)] = c
    return z_from_counts(counts[None, :])[0]


def require_sampler(name: str, z_est, z_exact) -> float:
    """Every qubit's estimate within CHECK_TOL of the exact <Z>."""
    d = float(np.max(np.abs(np.asarray(z_est) - np.asarray(z_exact))))
    if d > CHECK_TOL:
        raise RuntimeError(f"REFUSING: {name}'s <Z> is {d:.4f} from the "
                           f"exact value, over {CHECK_TOL:.4f}; the sampler "
                           "is wrong and no arm is scored")
    return d


def require_within_cap(elapsed: float) -> None:
    if elapsed > CAP_S:
        raise RuntimeError(f"REFUSING: {elapsed:.0f} s used, over P2-A15's "
                           f"{CAP_S:.0f} s cap; the run stops here")


# ------------------------------------------------------------ the measures

def rank(circuit_auprc: float, twins: dict) -> int:
    """1 + the number of twins whose AUPRC is above the circuit's."""
    return 1 + sum(v > circuit_auprc for v in twins.values())


def sign_flips(exact: float, noisy: float, twins: dict) -> list[str]:
    """Twins the circuit led and now trails, or trailed and now leads."""
    return [t for t, v in twins.items() if (exact > v) != (noisy > v)]


def summary(rows: list) -> dict:
    out = {}
    for arm in [str(s) for s in SHOTS]:
        d_auprc = [r["arms"][arm]["auprc"] - r["arms"]["exact"]["auprc"]
                   for r in rows]
        d_recall = [r["arms"][arm]["recall_at_budget"]
                    - r["arms"]["exact"]["recall_at_budget"] for r in rows]
        out[arm] = {
            "mean_delta_auprc": float(np.mean(d_auprc)),
            "min_delta_auprc": float(np.min(d_auprc)),
            "mean_delta_recall_at_budget": float(np.mean(d_recall)),
            "seeds_rank_changed": sum(
                r["arms"][arm]["rank"] != r["arms"]["exact"]["rank"]
                for r in rows),
            "twin_sign_flips": sum(len(r["arms"][arm]["sign_flips"])
                                   for r in rows)}
    return out


# ---------------------------------------------------------------- the run

def seed_row(df, rec: dict, t_start: float) -> dict:
    import outcome_record as orc
    from sklearn.metrics import average_precision_score
    s = rec["seed"]
    d = g.prepare(df, s)
    if list(d["feats"]) != rec["features"]:
        raise RuntimeError(f"seed {s}: the features differ from F106's")
    params = g.Params(float(d["ytr"].mean()), s)
    params.set_flat(np.asarray(rec["params_flat"], dtype=np.float64))
    y, P = d["yte"], d["Pte"]
    twins = {t: float(rec["lanes"][t]["auprc"]) for t in TWINS}
    # The sampler check comes first, on part 1's rows.
    rows = np.sort(np.random.default_rng(s).choice(len(y), sims.N_SAMPLE,
                                                   replace=False))
    pr = probabilities(params, P[rows])
    z_exact = z_from_counts(pr)
    check = {"aer": max(require_sampler(
                 "Qiskit Aer", aer_z(params, P[i], CHECK_SHOTS, s), z_exact[k])
                 for k, i in enumerate(rows)),
             "numpy": require_sampler(
                 "the multinomial sampler",
                 sample_z(pr, CHECK_SHOTS, np.random.default_rng([s, 0])),
                 z_exact)}
    # Every test row, every arm.
    rngs = {sh: np.random.default_rng([s, sh]) for sh in SHOTS}
    z = {"exact": [], **{str(sh): [] for sh in SHOTS}}
    for i in range(0, len(y), BATCH):
        pb = probabilities(params, P[i:i + BATCH])
        z["exact"].append(z_from_counts(pb))
        for sh in SHOTS:
            z[str(sh)].append(sample_z(pb, sh, rngs[sh]))
        require_within_cap(time.perf_counter() - t_start)
    stored = np.load(sims.PRED / f"f106_circuit_{s}.npz")["p_test"]
    out = {"seed": s, "n_test": int(len(y)), "n_positives": int(y.sum()),
           "sampler_check_max_abs_z_diff": check, "twins_auprc": twins,
           "arms": {}}
    exact_auprc = None
    for arm, parts in z.items():
        p = scores_from_z(params, np.vstack(parts))
        if arm == "exact":
            sims.require_stored(s, p, stored)
        auprc = float(average_precision_score(y, p))
        exact_auprc = auprc if arm == "exact" else exact_auprc
        block = orc.record(f"f236_shots_{arm}", s, y, p)
        c = block["at_budget_on_test"]["confusion"]
        out["arms"][arm] = {
            "auprc": auprc, "rank": rank(auprc, twins),
            "recall_at_budget": c["tp"] / (c["tp"] + c["fn"]),
            "sign_flips": ([] if arm == "exact"
                           else sign_flips(exact_auprc, auprc, twins)),
            "outcome": block}
    return out


def result_doc(rows, seconds) -> dict:
    """Marked complete only if every F106 seed is present once with every
    arm (Sprint 31 i2)."""
    arms = {"exact", *(str(s) for s in SHOTS)}
    seeds = sorted(r["seed"] for r in rows)
    if seeds != sorted(g.SEEDS) or any(set(r["arms"]) != arms for r in rows):
        raise RuntimeError(f"REFUSING: the run is not complete: seeds "
                           f"{seeds} against {sorted(g.SEEDS)}, or an arm "
                           "is missing; nothing written")
    return {"card": "F236", "part": 2, "sprint": 36, "phase": 2,
            "evidence_tag": "SIM", "label": "exploratory",
            "label_reason": "P2-A15 sets no pass or fail rule",
            "simulated": "simulated, not device evidence",
            "metered_seconds": 0, "dataset": "ulb",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A15",
            "circuit": "F106, the stored params_flat, every test row",
            "shots": list(SHOTS), "check_shots": CHECK_SHOTS,
            "check_tol": CHECK_TOL, "twins": list(TWINS),
            "summary": summary(rows), "rows": rows, "seconds": seconds,
            "complete": True}


def run() -> None:
    import json
    import data
    import provenance
    rid, _ = provenance.start(OUT, resumable=False)
    t0 = time.perf_counter()
    f106 = json.loads(sims.F106_OUT.read_text(encoding="utf-8"))
    df = data.load_ulb()
    rows = []
    for rec in f106["rows"]:
        rows.append(seed_row(df, rec, t0))
        r = rows[-1]["arms"]
        print(rec["seed"], {a: (round(v["auprc"], 4), v["rank"])
                            for a, v in r.items()}, flush=True)
    doc = result_doc(rows, round(time.perf_counter() - t0, 1))
    provenance.write_result(OUT, doc, __file__, list(g.SEEDS), rid)
    print(doc["summary"], flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    run()
