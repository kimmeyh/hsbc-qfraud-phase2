"""F208 (Sprint 37 Task K, #184): B5's QSVM fitted on Dirac-3S, ULB, ten
seeds, the block approved on its own (Criterion H).

The entry is P2-A26 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before any device call.

The problem is B5's exactly (`run_hardware_b5`): the sign-augmented
primal QSVM on the 13 features B5 recorded for each stratified seed (the
P2-A20 supplement), 27 variables, relaxation schedule 2, one sample,
sent through eqc-models' `QSVMClassifier`. F207 ran the same problem on
the emulator and on the exact solver (`f207_qsvm_b5_features.json`).

    <venv python> experiments/phase2/src/f208_qsvm_device.py --dry-run
    <venv python> experiments/phase2/src/f208_qsvm_device.py --metered

`--dry-run` builds each seed's problem through the offline solver and
checks that seeds 42 and 43 reproduce F207's exact-arm AUPRC: zero
metered. `--metered` needs the block approved by the team lead.
PAID CALLS ARE NEVER REPEATED: one attempt per seed; a seed with any row
or a stored intent is never sent again (`device_store.saving`).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(HERE))

import eqc_submit  # noqa: E402

LONG_RUN = True                  # device queue time is unknown
CARD = "F208"
RESULTS = ROOT / "experiments" / "phase2" / "results"
OUT = RESULTS / "f208_qsvm_device.json"
DRY = RESULTS / "f208_qsvm_device_dry_run.json"
F207_B5 = RESULTS / "f207_qsvm_b5_features.json"
DEVICE = eqc_submit.PHASE2_DEVICE
SEEDS = tuple(range(42, 52))
DRY_SEEDS = (42, 43)
CAP_S = 120.0
REPRODUCE_TOL = 1e-9


# ------------------------------------------------------------- refusals
def require_reproduces(exact: float, stored: float, tol: float = REPRODUCE_TOL) -> None:
    if not abs(exact - stored) <= tol:
        raise RuntimeError(f"the exact solve gives AUPRC {exact:.6f}, F207's "
                           f"exact arm {stored:.6f}; not the same problem")


def require_n(n: int, expected: int) -> None:
    if n != expected:
        raise RuntimeError(f"{n} variables built, {expected} expected (B5)")


# ---------------------------------------------------------------- build
def prepare(df, seed: int) -> dict:
    import data
    import f207_qsvm_emulated as f207
    import run_hardware_b5 as b5
    split = data.stratified_split(df, seed=seed)
    cols = f207.b5_recorded_features(seed)
    return {"cols": cols,
            "Xtr": b5.sign_augment(split.X_train[cols].to_numpy()),
            "Xva": b5.sign_augment(split.X_val[cols].to_numpy()),
            "Xte": b5.sign_augment(split.X_test[cols].to_numpy()),
            "y": np.where(split.y_train.to_numpy() == 1, 1, -1),
            "yva": split.y_val.to_numpy().astype(int),
            "yte": split.y_test.to_numpy().astype(int)}


def make_clf():
    import run_hardware_b5 as b5
    from eqc_models.ml.classifierqsvm import QSVMClassifier
    return QSVMClassifier(relaxation_schedule=b5.RELAXATION_SCHEDULE,
                          num_samples=b5.NUM_SAMPLES,
                          api_url=os.environ.get("QCI_API_URL"),
                          api_token=os.environ.get("QCI_TOKEN"))


def offline_problem(d: dict) -> dict:
    """The request body built offline, and the problem's arrays and hash."""
    import device_store
    sent: list = []
    with eqc_submit.offline_solver(sent, device_type=DEVICE):
        clf = make_clf()
        clf.fit(d["Xtr"], d["y"])
    arrays = device_store.problem_arrays(clf)
    return {"body": sent[0], "arrays": arrays,
            "sha256": device_store.problem_sha256(arrays)}


def scored(name: str, seed: int, clf, d: dict) -> dict:
    import outcome_record as orec
    from sklearn.metrics import average_precision_score

    def score(X):
        return np.clip((clf.predict_raw(X) + 1.0) / 2.0, 0.0, 1.0)
    p_va, p_te = score(d["Xva"]), score(d["Xte"])
    w = np.asarray(clf.params, float).ravel()
    return {"test_auprc": float(average_precision_score(d["yte"], p_te)),
            "weights": w.tolist(),
            "support": [int(i) for i in np.flatnonzero(w > 1e-12)],
            "outcome": orec.record(name, seed, d["yte"], p_te,
                                   y_val=d["yva"], p_val=p_va)}


def f207_exact(seed: int) -> float:
    d = json.loads(F207_B5.read_text(encoding="utf-8"))
    for r in d["rows"]:
        if r["seed"] == seed and r["arm"] == "exact":
            return float(r["test_auprc"])
    raise RuntimeError(f"F207 has no exact row for seed {seed}")


# ------------------------------------------------------------- dry run
def dry_run(replace: str | None = None) -> dict:
    import data
    import f207_qsvm_emulated as f207
    import provenance
    import run_hardware_b5 as b5
    rid, _ = provenance.start(DRY, resumable=False, replace=replace)
    df = data.load_ulb()
    rows = []
    for seed in SEEDS:
        d = prepare(df, seed)
        prob = offline_problem(d)
        n = int(len(prob["arrays"][1]))
        require_n(n, b5.n_variables(f207.K))
        row = {"seed": seed, "n_variables": n, "problem_sha256": prob["sha256"],
               "device_type": prob["body"].get("device_type"),
               "features": d["cols"]}
        if seed in DRY_SEEDS:
            ex = scored(f"f208_dry_exact_{seed}", seed, f207.fit_arm("exact", d["Xtr"], d["y"]), d)
            require_reproduces(ex["test_auprc"], f207_exact(seed))
            row["exact_test_auprc"] = ex["test_auprc"]
            row["exact_outcome"] = ex["outcome"]
        rows.append(row)
        print(seed, n, prob["sha256"][:12], row.get("exact_test_auprc"), flush=True)
    if len(rows) != len(SEEDS):
        raise RuntimeError(f"{len(rows)} of {len(SEEDS)} seeds built")
    import f218_device as f218
    per = f218.price(rows[0]["n_variables"])
    doc = {"card": CARD, "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "kind": "dry run", "device_type": DEVICE,
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A26",
           "rows": rows,
           "block": {"calls": len(rows), "cap_s": CAP_S,
                     "quote": "no Dirac-3S anchor within 2x of 27 variables; "
                              "bounded by call count",
                     "planning_high_s_per_call": per["high_s"]},
           "complete": True}
    return provenance.write_result(DRY, doc, __file__, list(SEEDS), rid,
                                   replace=replace)


# -------------------------------------------------------------- metered
def send(seed: int, d: dict, prob: dict, client, on_submitted) -> dict:
    import device_store
    import f218_device as f218
    import metered_call as mc
    import run_dirac3s_verify as v
    f218.require_not_test()
    unit = f"qsvm_{seed}"
    wrap, saved = device_store.saving(CARD, unit, DEVICE, prob["sha256"],
                                      {"kind": "hamiltonian", "arrays": prob["arrays"]})
    high = f218.price(len(prob["arrays"][1]))["high_s"]

    def make_record(attempt):
        return mc.CallRecord(label=f"f208_{unit}_a{attempt + 1}", degree=2,
                             n_variables=len(prob["arrays"][1]), n_samples=1,
                             expected_seconds=high)
    t0 = time.perf_counter()
    with v._phase2_ledger(), eqc_submit.device(DEVICE, wrap=wrap):
        fit = eqc_submit.metered_fit(make_clf, d["Xtr"], d["y"], make_record,
                                     client, max_attempts=1,
                                     zero_cost_is_unparsed=True)
    row = {"card": CARD, "unit": unit, "seed": seed, "device_type": DEVICE,
           "evidence_tag": "HW", "job_id": fit["job_id"] or saved.get("job_id"),
           "metered_seconds": fit["metered_seconds"],
           "metered_seconds_parsed": fit["parsed"],
           "wall_seconds_including_queue": round(time.perf_counter() - t0, 1),
           "problem_sha256": prob["sha256"],
           "stored": f218.stored_path(saved.get("path"))}
    if fit["clf"] is None:
        row.update({"status": "failed", "error": fit["error"]})
        on_submitted(row)
        return row
    # Saved before the response is read, so a failure in the read or the
    # scoring leaves a row that a resume refuses (PR 173 review; as f157).
    row["status"] = "submitted_reading"
    on_submitted(row)
    device_store.require_saved(saved)
    row["status"] = "ok"
    row["device"] = scored(f"f208_device_{seed}", seed, fit["clf"], d)
    return row


def run_metered(make_client=None, balance=None) -> int:
    import data
    import f218_device as f218
    import provenance
    import run_dirac3s_verify as v
    dry = json.loads(DRY.read_text(encoding="utf-8"))
    sha_dry = {r["seed"]: r["problem_sha256"] for r in dry["rows"]}
    client = (make_client or v._client)()
    f218.require_balance((balance or eqc_submit._balance_or_none)(client), CAP_S)
    run_id, _ = provenance.start(OUT)
    rows = json.loads(OUT.read_text(encoding="utf-8")).get("rows", []) if OUT.exists() else []
    unread = [r["seed"] for r in rows if r.get("status") == "submitted_reading"]
    if unread:
        raise SystemExit(f"REFUSING: seeds {unread} were paid for but never read")
    spent = sum(float(r.get("metered_seconds") or 0) for r in rows)
    df = data.load_ulb()

    def save(complete=False):
        doc = {"card": CARD, "sprint": 37, "phase": 2, "evidence_tag": "HW",
               "device_type": DEVICE, "cap_s": CAP_S,
               "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A26",
               "metered_seconds": round(spent, 3), "rows": rows, "complete": complete}
        provenance.write_result(OUT, doc, __file__, list(SEEDS), run_id)

    for seed in SEEDS:
        if any(r["seed"] == seed for r in rows):
            continue                                   # never pay twice
        d = prepare(df, seed)
        prob = offline_problem(d)
        if prob["sha256"] != sha_dry.get(seed):
            raise SystemExit(f"REFUSING: seed {seed} rebuilt a different problem "
                             "from the dry run; nothing sent")
        f218.require_within_cap(spent, f218.price(len(prob["arrays"][1]))["high_s"], CAP_S)

        def on_submitted(row):
            if row not in rows:
                rows.append(row)
            save()
        row = send(seed, d, prob, client, on_submitted)
        if row not in rows:
            rows.append(row)
        spent += float(row.get("metered_seconds") or 0)
        save()
        if row["status"] == "failed":
            print(f"STOPPING: seed {seed} failed ({row.get('error')}); not retried")
            return 1
        print(f"  seed {seed}: {row['metered_seconds']} s, AUPRC "
              f"{row['device']['test_auprc']:.4f}", flush=True)
    done = {r["seed"] for r in rows if r.get("status") == "ok"} == set(SEEDS)
    if not done:
        print("REFUSING to mark complete: not every seed was read", flush=True)
    save(complete=done)
    if done:
        print("complete", flush=True)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--metered", action="store_true")
    ap.add_argument("--replace", default=None)
    a = ap.parse_args(argv)
    if a.dry_run:
        print(json.dumps(dry_run(a.replace)["block"]))
        return 0
    return run_metered()


if __name__ == "__main__":
    sys.exit(main())
