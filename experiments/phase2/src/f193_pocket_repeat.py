"""F193 (Sprint 38 Task G, #201): CVQBoost in the SPECTRA pocket, the
FourierWall2 configuration repeated on the classical proxy.

The entry is P2-A37 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).
Zero metered seconds; step 6 (a device run) is not part of this module.

The configuration (CVQBoost_Findings.md section 10): weak_cls_schedule 3,
sequential pairs, XGBoost weak learners at their defaults (depth 6, 100
trees; `n_jobs=1`, which is faster on 1-3 features and does not change a
learner), lambda = 2 x n_train, the simplex QP solved exactly. All four
SPECTRA datasets, both labels (8 cells); telecom_churn drops `age` (17
features), as FourierWall2 did.

Steps (the entry gives each step's confirm and refute):
  1  seed 20260804 on a 70/30 split stratified on the cell's label
     (the train share is inferred from FourierWall2's lambdas), proxy
     against XGBoost at its defaults; in-pocket wins counted
  2  seeds 42-51 on the 60/20/20 split, proxy minus XGBoost in the pocket
  3  the same rows against XGBoost and HGB tuned on the validation fold
  4  telecom_churn `target` on 10 more seeds (52-61)
  5  the same pools solved at lambda = 20 x n_train

    <venv python> experiments/phase2/src/f193_pocket_repeat.py run
    <venv python> experiments/phase2/src/f193_pocket_repeat.py analyze

Writes `experiments/phase2/results/f193_pocket_repeat.json`.
"""
from __future__ import annotations

import itertools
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
OUT = ROOT / "experiments" / "phase2" / "results" / "f193_pocket_repeat.json"
PRED = ROOT / "experiments" / "phase2" / "predictions" / "f193_pocket_repeat"
NAMES = ("energy_steel", "oilgas_gasturbine", "maintenance_ai4i", "telecom_churn")
LABELS = ("target", "target_real")
CELLS = tuple(itertools.product(NAMES, LABELS))
DROP = {"telecom_churn": "age"}
STEP1_SEED = 20260804
SEEDS = tuple(range(42, 52))
TELECOM_EXTRA = tuple(range(52, 62))
LAMBDA = 2.0
LAMBDA_STEP5 = 20.0
ALPHA = 0.05
CAP_S = 12 * 3600                 # P2-A32: max(4 h, 3 x 240 min)
PUBLISHED_WINS = {"roc": (5, 7), "pr": (6, 7)}   # Findings section 10
XGB_GRID = [{"max_depth": d, "n_estimators": n, "learning_rate": lr}
            for d in (3, 6) for n in (100, 300) for lr in (0.1, 0.03)]
HGB_GRID = [{"l2_regularization": l2, "max_leaf_nodes": m, "learning_rate": lr}
            for l2 in (0.0, 1.0) for m in (15, 31) for lr in (0.1, 0.05)]


# ------------------------------------------------------------- refusals
def check_features(cols) -> None:
    leaked = sorted(set(cols) & {"target", "target_real", "in_pocket"})
    if leaked:
        raise ValueError(f"label columns among the features: {leaked}")


def require_disjoint(*index_sets) -> None:
    seen = set()
    for ix in index_sets:
        s = set(ix)
        if seen & s:
            raise ValueError(f"{len(seen & s)} rows in more than one fold")
        seen |= s


# ------------------------------------------------------------- data
def split(df, label: str, seed: int, kind: str):
    """'70_30' (step 1) or '60_20_20' (steps 2-5), stratified on label."""
    import spectra_segment as ss
    from sklearn.model_selection import train_test_split
    other = [c for c in ("target", "target_real") if c != label]
    y = df[label]
    X = df.drop(columns=other + [label])
    if kind == "70_30":
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.30,
                                              stratify=y, random_state=seed)
        Xva, yva = Xte.iloc[:0], yte.iloc[:0]
    elif kind == "60_20_20":
        s = ss.spectra_split(df, seed, label)
        Xtr, ytr, Xva, yva, Xte, yte = (s.X_train, s.y_train, s.X_val,
                                        s.y_val, s.X_test, s.y_test)
    else:
        raise ValueError(kind)
    require_disjoint(Xtr.index, Xva.index, Xte.index)
    return Xtr, ytr, Xva, yva, Xte, yte


def prepare(name: str, label: str, seed: int, kind: str) -> dict:
    import data
    import spectra_segment as ss
    df = data.load_spectra(name)
    Xtr, ytr, Xva, yva, Xte, yte = split(df, label, seed, kind)
    cols = [c for c in ss.segment_feature_cols(Xtr) if c != DROP.get(name)]
    check_features(cols)

    def X(f):
        if len(f) == 0:
            return np.zeros((0, len(cols)), dtype="float32")
        return ss.coerce_features_to_numeric(f[cols]).to_numpy(dtype="float32")
    return {"features": cols, "Xtr": X(Xtr), "Xva": X(Xva), "Xte": X(Xte),
            "ytr": ytr.to_numpy().astype(int), "yva": yva.to_numpy().astype(int),
            "yte": yte.to_numpy().astype(int),
            "pocket_tr": Xtr[ss.SEGMENT_FLAG].to_numpy().astype(bool),
            "pocket_te": Xte[ss.SEGMENT_FLAG].to_numpy().astype(bool)}


# ------------------------------------------------------------- lanes
def pool(d: dict, seed: int) -> dict:
    import qubo_proxy as qp
    y = np.where(d["ytr"] == 1, 1, -1)
    clf = qp.build_pool(d["Xtr"], y, 3, "xgb", "sequential",
                        weak_params=qp.seeded_weak_params(seed, {"n_jobs": 1}),
                        lambda_coef=LAMBDA * len(y))
    H = {k: qp.h_matrix(clf, d[x]) for k, x in
         (("tr", "Xtr"), ("va", "Xva"), ("te", "Xte")) if len(d[x])}
    return {"H": H, "y_pm1": y, "n_learners": int(len(clf.h_list))}


def proxy_scores(P: dict, lam_mult: float) -> dict:
    import qubo_proxy as qp
    lam = lam_mult * len(P["y_pm1"])
    w = qp.solve_simplex_qp(P["H"]["tr"], P["y_pm1"], lam)
    out = {k: np.clip((w @ H + 1.0) / 2.0, 0.0, 1.0) for k, H in P["H"].items()}
    out["n_nonzero_weights"] = int((np.asarray(w) > 1e-9).sum())
    return out


def classical(model, d: dict) -> dict:
    m = model.fit(d["Xtr"], d["ytr"])
    return {k: m.predict_proba(d[x])[:, 1] for k, x in
            (("tr", "Xtr"), ("va", "Xva"), ("te", "Xte")) if len(d[x])}


def tuned(kind: str, d: dict, seed: int) -> tuple:
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.metrics import average_precision_score
    from xgboost import XGBClassifier
    grid = XGB_GRID if kind == "xgb" else HGB_GRID
    make = ((lambda p: XGBClassifier(random_state=seed, **p)) if kind == "xgb"
            else (lambda p: HistGradientBoostingClassifier(random_state=seed, **p)))
    best = max(grid, key=lambda p: average_precision_score(
        d["yva"], classical(make(p), d)["va"]))
    return classical(make(best), d), best


def pocket(y, p, mask):
    """In-pocket metrics, or None where the pocket holds one class."""
    import f162_in_pocket as f162
    try:
        return f162.pocket_metrics(y, p, mask)
    except ValueError:
        return None


def lane_row(lane, name, label, seed, d, s, extra=None) -> dict:
    import outcome_record as orec
    from sklearn.metrics import average_precision_score, roc_auc_score
    row = {"lane": lane,
           "test_auprc": float(average_precision_score(d["yte"], s["te"])),
           "test_auc_roc": float(roc_auc_score(d["yte"], s["te"])),
           "pocket_test": pocket(d["yte"], s["te"], d["pocket_te"]),
           "pocket_train": pocket(d["ytr"], s["tr"], d["pocket_tr"]),
           "outcome": orec.record(f"f193_{name}_{label}_{lane}", seed, d["yte"],
                                  s["te"], pred_dir=PRED),
           **(extra or {})}
    return row


def run_cell(name: str, label: str, seed: int, kind: str) -> dict:
    from xgboost import XGBClassifier
    t0 = time.perf_counter()
    d = prepare(name, label, seed, kind)
    P = pool(d, seed)
    lanes = {}
    s = proxy_scores(P, LAMBDA)
    lanes["proxy"] = lane_row("proxy", name, label, seed, d, s,
                              {"n_learners": P["n_learners"],
                               "n_nonzero_weights": s["n_nonzero_weights"]})
    lanes["xgboost"] = lane_row("xgboost", name, label, seed, d,
                                classical(XGBClassifier(random_state=seed), d))
    if kind == "60_20_20":
        s = proxy_scores(P, LAMBDA_STEP5)
        lanes["proxy_lambda20"] = lane_row(
            "proxy_lambda20", name, label, seed, d, s,
            {"n_nonzero_weights": s["n_nonzero_weights"]})
        for k in ("xgb", "hgb"):
            sc, best = tuned(k, d, seed)
            lanes[f"{k}_tuned"] = lane_row(f"{k}_tuned", name, label, seed, d,
                                           sc, {"chosen": best})
    print(f"  {name} {label} s{seed} {kind} "
          + " ".join(f"{k}={v['pocket_test']['auprc']:.3f}" if v["pocket_test"]
                     else f"{k}=nan" for k, v in lanes.items())
          + f" {time.perf_counter() - t0:.0f} s", flush=True)
    return {"cell": name, "label": label, "seed": seed, "split": kind,
            "n_features": len(d["features"]), "lanes": lanes,
            "seconds": round(time.perf_counter() - t0, 1)}


# ------------------------------------------------------------- reading
def wins(rows: list[dict], a: str = "proxy", b: str = "xgboost") -> dict:
    """In-pocket wins of a over b on ROC and AUPRC over the valid cells
    (a tie counts as a win, as the Findings counted energy_steel)."""
    out = {"roc": 0, "pr": 0, "valid": 0}
    for r in rows:
        pa, pb = r["lanes"][a]["pocket_test"], r["lanes"][b]["pocket_test"]
        if pa is None or pb is None:
            continue
        out["valid"] += 1
        out["roc"] += pa["auc_roc"] >= pb["auc_roc"]
        out["pr"] += pa["auprc"] >= pb["auprc"]
    return out


def paired(rows, a, b, metric="auprc", m=1) -> dict:
    """Per cell: a minus b in the pocket, exact two-sided Wilcoxon at
    ALPHA / m. 'a above', 'a below' or 'no reliable difference'."""
    from scipy.stats import wilcoxon
    out = {}
    for name, label in CELLS:
        diffs = [r["lanes"][a]["pocket_test"][metric]
                 - r["lanes"][b]["pocket_test"][metric]
                 for r in rows if r["cell"] == name and r["label"] == label
                 and a in r["lanes"] and b in r["lanes"]
                 and r["lanes"][a]["pocket_test"] and r["lanes"][b]["pocket_test"]]
        if len(diffs) < 5:
            continue
        diffs = np.asarray(diffs)
        p = 1.0 if not np.any(diffs) else float(
            wilcoxon(diffs, method="exact").pvalue)
        level = ALPHA / m
        verdict = ("no reliable difference" if p >= level else
                   ("a above" if diffs.mean() > 0 else "a below"))
        out[f"{name}/{label}"] = {"n": len(diffs), "mean": float(diffs.mean()),
                                  "p": p, "level": level, "verdict": verdict}
    return out


def analyze(doc: dict) -> dict:
    step1 = [r for r in doc["rows"] if r["split"] == "70_30"]
    main = [r for r in doc["rows"] if r["split"] == "60_20_20"
            and r["seed"] in SEEDS]
    tele = [r for r in doc["rows"] if r["split"] == "60_20_20"
            and r["cell"] == "telecom_churn" and r["label"] == "target"]
    w = wins(step1)
    m = sum(1 for c in paired(main, "proxy", "xgboost"))
    out = {"step1": {"wins": w, "published": PUBLISHED_WINS,
                     "reproduced": w["roc"] >= 5 and w["pr"] >= 6}}
    out["step2"] = {"auprc": paired(main, "proxy", "xgboost", "auprc", m),
                    "roc": paired(main, "proxy", "xgboost", "auc_roc", m)}
    out["step2"]["cells_proxy_above"] = sorted(
        k for k, v in out["step2"]["auprc"].items() if v["verdict"] == "a above")
    out["step3"] = {f"proxy_minus_{b}": paired(main, "proxy", b, "auprc", 2 * m)
                    for b in ("xgb_tuned", "hgb_tuned")}
    t = {f"proxy_minus_{b}": paired(tele, "proxy", b, "auprc", 2)
         for b in ("xgboost", "hgb_tuned")}
    out["step4"] = {k: v.get("telecom_churn/target") for k, v in t.items()}
    out["step5"] = {"auprc": paired(main, "proxy_lambda20", "xgboost", "auprc", m),
                    "train_test_gap_pocket_auprc": {
                        lane: float(np.mean([
                            r["lanes"][lane]["pocket_train"]["auprc"]
                            - r["lanes"][lane]["pocket_test"]["auprc"]
                            for r in main if r["lanes"][lane]["pocket_train"]
                            and r["lanes"][lane]["pocket_test"]]))
                        for lane in ("proxy", "proxy_lambda20", "xgboost")}}
    return out


def _doc(rows, complete=False):
    return {"card": "F193", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "spectra", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A37",
            "config": {"weak_cls_schedule": 3, "weak_cls_type": "xgb",
                       "pair_build": "sequential", "lambda_mult": LAMBDA,
                       "lambda_mult_step5": LAMBDA_STEP5,
                       "weak_params": {"n_jobs": 1, "random_state": "seed"}},
            "rows": rows, "complete": complete}


def run() -> None:
    import provenance
    rid, resume = provenance.start(OUT)
    rows = json.loads(OUT.read_text(encoding="utf-8"))["rows"] if resume else []
    done = {(r["cell"], r["label"], r["seed"], r["split"]) for r in rows}
    plan = ([(n, lab, STEP1_SEED, "70_30") for n, lab in CELLS]
            + [(n, lab, s, "60_20_20") for s in SEEDS for n, lab in CELLS]
            + [("telecom_churn", "target", s, "60_20_20") for s in TELECOM_EXTRA])
    t0 = time.perf_counter()
    for key in plan:
        if key in done:
            continue
        rows.append(run_cell(*key))
        seeds = sorted({r["seed"] for r in rows})
        provenance.write_result(OUT, _doc(rows), __file__, seeds, rid)
        if time.perf_counter() - t0 > CAP_S:
            raise RuntimeError(f"over the {CAP_S} s cap; rerun resumes")
    doc = _doc(rows, complete=True)
    doc["analysis"] = analyze(doc)
    provenance.write_result(OUT, doc, __file__, sorted({r["seed"] for r in rows}),
                            rid)
    print(json.dumps(doc["analysis"]["step1"]), flush=True)
    print("complete", flush=True)


def main(argv=None) -> int:
    mode = (argv or sys.argv[1:] or [""])[0]
    if mode == "run":
        run()
    elif mode == "analyze":
        print(json.dumps(analyze(json.loads(OUT.read_text(encoding="utf-8"))),
                         indent=1))
    else:
        raise SystemExit("mode required: run | analyze")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
