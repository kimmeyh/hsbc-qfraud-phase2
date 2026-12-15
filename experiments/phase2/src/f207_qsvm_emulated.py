"""F207 (Sprint 37 Task J, #183): Phase 1's B5 QSVM on the Dirac-3
emulator and at the exact optimum of the same problem, ULB.

The entry is P2-A20 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed (2d9d922) before this module and before any result.

Learning question (P2-A10): can B5's sign-augmented primal QSVM score
above B5's device mean (0.212 test AUPRC) with the device replaced by the
fitted emulator, and does the emulator's answer differ from the exact
optimum of the same problem? F208 reads its device block against both.

    <venv python> experiments/phase2/src/f207_qsvm_emulated.py

Zero metered seconds. Emulated, not device evidence. Writes
`experiments/phase2/results/f207_qsvm_emulated.json`.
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

LONG_RUN = False                 # about two minutes
OUT = ROOT / "experiments" / "phase2" / "results" / "f207_qsvm_emulated.json"
SEEDS = tuple(range(42, 52))
ARMS = ("emulate", "exact")
K = 13
B5_DEVICE_MEAN = 0.212           # docs/B4_B5_HARDWARE_RESULT.md
B5_STRATIFIED_MEAN = 0.2213     # B5's ten stratified rows, b5_hardware.json
B5_OUT = ROOT / "experiments" / "results" / "b5_hardware.json"
OUT_B5 = ROOT / "experiments" / "phase2" / "results" / "f207_qsvm_b5_features.json"
SAME_TOL = 1e-6
CAP_S = 45 * 60
SPIKE = {"date": "2026-12-11", "seed": 42, "fit_s": 0.3, "load_s": 23.5}


def require_within_cap(elapsed_s: float, cap_s: float = CAP_S) -> None:
    if elapsed_s > cap_s:
        raise RuntimeError(f"run time {elapsed_s:.0f} s is over the {cap_s} s cap")


def require_complete(rows: list[dict]) -> None:
    """Every seed has both arms before the result is written."""
    have = {(r["seed"], r["arm"]) for r in rows}
    missing = [f"{s}/{a}" for s in SEEDS for a in ARMS if (s, a) not in have]
    if missing:
        raise RuntimeError(f"no row for {missing}; the result is not complete")


def same_as_exact(w_emu, w_exact, tol: float = SAME_TOL) -> bool:
    return bool(np.max(np.abs(np.asarray(w_emu) - np.asarray(w_exact))) <= tol)


def t_interval(values, level: float = 0.95) -> list[float]:
    from scipy import stats
    v = np.asarray(values, float)
    h = stats.t.ppf(0.5 + level / 2, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return [float(v.mean() - h), float(v.mean() + h)]


def fit_arm(arm: str, Xtr, y_pm1):
    import dirac3_emulator as em
    from eqc_models.ml.classifierqsvm import QSVMClassifier
    with em.emulated_solver(arm):
        clf = QSVMClassifier(relaxation_schedule=2, num_samples=1)
        clf.fit(Xtr, y_pm1)
    return clf


def b5_recorded_features(seed: int, path: Path | None = None) -> list[str]:
    """The 13 features B5 recorded for this stratified seed (the P2-A20
    supplement); refused unless exactly one such row has 13."""
    import json
    rows = [r for r in json.loads((path or B5_OUT).read_text(encoding="utf-8"))["rows"]
            if r["protocol"] == "stratified" and r["seed"] == seed]
    if len(rows) != 1 or len(rows[0]["features_used"]) != K:
        raise RuntimeError(f"B5 has no single 13-feature row for seed {seed}")
    return list(rows[0]["features_used"])


def seed_rows(df, seed: int, b5_features: bool = False) -> list[dict]:
    import data
    import outcome_record as orec
    import run_hardware_b5 as b5
    from sklearn.metrics import average_precision_score
    split = data.stratified_split(df, seed=seed)
    cols = (b5_recorded_features(seed) if b5_features else
            data.top_k_features(split.X_train, split.y_train, K, seed=seed))
    tag = "f207b5" if b5_features else "f207"
    Xtr = b5.sign_augment(split.X_train[cols].to_numpy())
    Xva = b5.sign_augment(split.X_val[cols].to_numpy())
    Xte = b5.sign_augment(split.X_test[cols].to_numpy())
    y = np.where(split.y_train.to_numpy() == 1, 1, -1)
    yva, yte = split.y_val.to_numpy(), split.y_test.to_numpy()
    rows = []
    for arm in ARMS:
        t0 = time.perf_counter()
        clf = fit_arm(arm, Xtr, y)

        def score(X):
            return np.clip((clf.predict_raw(X) + 1.0) / 2.0, 0.0, 1.0)
        p_va, p_te = score(Xva), score(Xte)
        w = np.asarray(clf.params, float).ravel()
        rows.append({"seed": seed, "arm": arm, "features": list(cols),
                     "n_variables": 2 * K + 1, "fit_s": round(time.perf_counter() - t0, 2),
                     "weights": w.tolist(),
                     "support": [int(i) for i in np.flatnonzero(w > 1e-12)],
                     "test_auprc": float(average_precision_score(yte, p_te)),
                     "outcome": orec.record(f"{tag}_{arm}", seed, yte, p_te,
                                            y_val=yva, p_val=p_va)})
    return rows


def summary(rows: list[dict]) -> dict:
    out = {}
    for arm in ARMS:
        a = [r["test_auprc"] for r in rows if r["arm"] == arm]
        out[arm] = {"mean_test_auprc": float(np.mean(a)), "t95": t_interval(a),
                    "above_b5_device_mean": float(np.mean(a)) > B5_DEVICE_MEAN}
    by = {(r["seed"], r["arm"]): r for r in rows}
    out["emulator_equals_exact_seeds"] = sum(
        same_as_exact(by[(s, "emulate")]["weights"], by[(s, "exact")]["weights"])
        for s in SEEDS)
    out["mean_auprc_emulate_minus_exact"] = float(np.mean(
        [by[(s, "emulate")]["test_auprc"] - by[(s, "exact")]["test_auprc"]
         for s in SEEDS]))
    out["b5_device_mean"] = B5_DEVICE_MEAN
    return out


def run(replace: str | None = None, b5_features: bool = False) -> dict:
    import data
    import provenance
    out = OUT_B5 if b5_features else OUT
    rid, _ = provenance.start(out, resumable=False, replace=replace)
    t0 = time.perf_counter()
    df = data.load_ulb()
    rows = []
    for seed in SEEDS:
        rows += seed_rows(df, seed, b5_features)
        print(f"seed {seed}: " + ", ".join(f"{r['arm']} {r['test_auprc']:.4f}"
                                          for r in rows[-2:]), flush=True)
        require_within_cap(time.perf_counter() - t0)
    require_complete(rows)
    if len(rows) != 2 * len(SEEDS):
        raise RuntimeError(f"{len(rows)} rows, expected {2 * len(SEEDS)}")
    doc = {"card": "F207", "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "dataset": "ulb",
           "label": "exploratory; emulated, not device evidence",
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A20",
           "spike": SPIKE, "problem": "B5: sign-augmented primal QSVM, k=13, "
                                     "27 variables, relaxation_schedule 2, num_samples 1",
           "rows": rows, "summary": summary(rows),
           "seconds": round(time.perf_counter() - t0, 1), "complete": True}
    if b5_features:
        doc["features"] = "B5's recorded feature list per seed (P2-A20 supplement)"
        doc["summary"]["b5_stratified_mean"] = B5_STRATIFIED_MEAN
    return provenance.write_result(out, doc, __file__, list(SEEDS), rid,
                                   replace=replace)


def main(argv=None) -> int:
    import argparse
    import json
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    ap.add_argument("--b5-features", action="store_true")
    a = ap.parse_args(argv)
    doc = run(a.replace, a.b5_features)
    print(json.dumps(doc["summary"]))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
