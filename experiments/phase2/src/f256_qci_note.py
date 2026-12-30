"""F256 (Sprint 38 Task I, #203): QCi's QBoost-against-XGBoost fraud note
repeated under its own protocol, then at the real fraud rate.

The entry is P2-A39 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before this module's first run. Run for learning (P2-A10).
Zero metered seconds here; the approved Dirac-3S block (Sprint 38 D4) is
sent by `f157_device_lanes.py --card F256`, which builds each problem with
`device_unit` below.

The note (QCi, "Fraud Detection using QCi's Dirac-3", July 2024): QBoost
weights on weak classifiers of one or two features (logistic regression,
decision tree, naive Bayes, Gaussian process), a "balanced" subsample of
"about 3000" ULB rows, 80/20; test accuracy 0.84 and ROC-AUC 0.87 for
both QBoost and XGBoost.

Per seed (42-51), from ULB with exact duplicates removed:
- the 60/20/20 split stratified on the label (our protocol); the
  subsample is drawn from the 60% training fold only:
  (a) every training fraud plus as many non-frauds;
  (b) every training fraud plus non-frauds to SUB_B rows;
- each subsample split 80/20 stratified (the note's protocol);
- QBoost (the proxy: schedule 2, the simplex QP solved exactly) on each
  weak type and their union, and XGBoost at its defaults, fitted on the
  subsample's 80%;
- scored on the subsample's 20% (the note's metrics at 0.5) and on the
  real-rate test fold (ROC-AUC, AUPRC, outcome blocks).

    <venv python> experiments/phase2/src/f256_qci_note.py run
    <venv python> experiments/phase2/src/f256_qci_note.py analyze

Writes `experiments/phase2/results/f256_qci_note.json`.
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
OUT = ROOT / "experiments" / "phase2" / "results" / "f256_qci_note.json"
PRED = ROOT / "experiments" / "phase2" / "predictions" / "f256_qci_note"
SEEDS = tuple(range(42, 52))
READINGS = ("a", "b")
SUB_B = 3000
WEAK = ("lg", "dct", "nb", "gp")
POOLS = WEAK + ("union",)
SCHEDULE = 2
TIE = 0.01
NOTE = {"accuracy": 0.84, "roc_auc": 0.87,
        "qboost": {"precision": 0.96, "recall": 0.70},
        "xgboost": {"precision": 0.87, "recall": 0.78}}
CAP_S = 6 * 3600                  # P2-A32: max(4 h, 3 x 120 min)
# A Gaussian-process learner took 5.9 s on 2,400 rows (2026-12-30), so a
# 435-learner gp pool on reading (b) costs about 43 minutes per seed, and
# each fitted learner keeps several 2,400 x 2,400 matrices: the pool took
# 17 GB before it finished and exhausted the machine. So reading (b) runs
# no gp pool; its union is of the other three (P2-A39 supplement).
GP_B_SEEDS = ()


# ------------------------------------------------------------- refusals
def require_every_fraud(sub_idx, y, pool_idx) -> None:
    """A subsample must hold every fraud of the pool it is drawn from."""
    pool_pos = set(np.asarray(pool_idx)[np.asarray(y)[pool_idx] == 1].tolist())
    have = set(np.asarray(sub_idx).tolist())
    missing = pool_pos - have
    if missing:
        raise ValueError(f"the subsample holds {len(pool_pos) - len(missing)} "
                         f"of the pool's {len(pool_pos)} frauds")


def subsample(y, pool_idx, reading: str, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    pool_idx = np.asarray(pool_idx)
    pos = pool_idx[y[pool_idx] == 1]
    neg = pool_idx[y[pool_idx] == 0]
    n_neg = len(pos) if reading == "a" else SUB_B - len(pos)
    take = np.sort(np.concatenate([pos, rng.choice(neg, n_neg, replace=False)]))
    require_every_fraud(take, y, pool_idx)
    return take


# ------------------------------------------------------------- data
def load():
    import data
    df = data.load_ulb().drop_duplicates().reset_index(drop=True)
    return df


def folds(df, seed: int) -> dict:
    from sklearn.model_selection import train_test_split
    y = df["Class"].to_numpy().astype(int)
    idx = np.arange(len(y))
    tr, rest = train_test_split(idx, test_size=0.40, stratify=y, random_state=seed)
    _, te = train_test_split(rest, test_size=0.50, stratify=y[rest],
                             random_state=seed)
    X = df.drop(columns=["Class"]).to_numpy(dtype="float32")
    return {"X": X, "y": y, "train": np.sort(tr), "test": np.sort(te)}


# ------------------------------------------------------------- lanes
def weak_types(reading: str, seed: int) -> tuple:
    if reading == "b" and seed not in GP_B_SEEDS:
        return tuple(w for w in WEAK if w != "gp")
    return WEAK


def pools(Xs, ys, seed: int, types=WEAK) -> dict:
    import qubo_proxy as qp
    y = np.where(ys == 1, 1, -1)
    out = {}
    for wt in types:
        # GaussianNB takes no random_state; the other three do.
        out[wt] = qp.build_pool(Xs, y, SCHEDULE, wt, "sequential",
                                weak_params={} if wt == "nb" else
                                qp.seeded_weak_params(seed))
    return out


def qboost_scores(clfs: list, Xs, ys, Xeval: dict) -> dict:
    import qubo_proxy as qp
    y = np.where(ys == 1, 1, -1)
    H = np.vstack([qp.h_matrix(c, Xs) for c in clfs])
    lam = qp.LAMBDA_MULT * len(y)
    w = qp.solve_simplex_qp(H, y, lam)
    out = {k: np.clip((w @ np.vstack([qp.h_matrix(c, X) for c in clfs]) + 1) / 2,
                      0.0, 1.0) for k, X in Xeval.items()}
    out["n_learners"] = int(H.shape[0])
    out["n_nonzero_weights"] = int((np.asarray(w) > 1e-9).sum())
    return out


def note_metrics(y, p) -> dict:
    from sklearn.metrics import (accuracy_score, average_precision_score,
                                 f1_score, precision_score, recall_score,
                                 roc_auc_score)
    h = (np.asarray(p) > 0.5).astype(int)
    return {"accuracy": float(accuracy_score(y, h)),
            "precision": float(precision_score(y, h, zero_division=0)),
            "recall": float(recall_score(y, h)), "f1": float(f1_score(y, h)),
            "roc_auc": float(roc_auc_score(y, p)),
            "auprc": float(average_precision_score(y, p))}


def run_seed(df, seed: int) -> list[dict]:
    import outcome_record as orec
    from sklearn.metrics import average_precision_score, roc_auc_score
    from sklearn.model_selection import train_test_split
    from xgboost import XGBClassifier
    F = folds(df, seed)
    X, y = F["X"], F["y"]
    rows = []
    for reading in READINGS:
        t0 = time.perf_counter()
        sub = subsample(y, F["train"], reading, seed)
        s_tr, s_te = train_test_split(sub, test_size=0.20, stratify=y[sub],
                                      random_state=seed)
        types = weak_types(reading, seed)
        clfs = pools(X[s_tr], y[s_tr], seed, types)
        ev = {"sub": X[s_te], "real": X[F["test"]]}
        lanes = {}
        for pool in types + ("union",):
            use = list(clfs.values()) if pool == "union" else [clfs[pool]]
            lanes[f"qboost_{pool}"] = qboost_scores(use, X[s_tr], y[s_tr], ev)
        xgb = XGBClassifier(random_state=seed).fit(X[s_tr], y[s_tr])
        lanes["xgboost"] = {k: xgb.predict_proba(v)[:, 1] for k, v in ev.items()}
        out = {}
        for k, s in lanes.items():
            yr = y[F["test"]]
            out[k] = {"note_protocol": note_metrics(y[s_te], s["sub"]),
                      "real_rate": {
                          "roc_auc": float(roc_auc_score(yr, s["real"])),
                          "auprc": float(average_precision_score(yr, s["real"])),
                          "outcome": orec.record(f"f256_{reading}_{k}", seed, yr,
                                                 s["real"], pred_dir=PRED)}}
            for extra in ("n_learners", "n_nonzero_weights"):
                if extra in s:
                    out[k][extra] = s[extra]
        rows.append({"seed": seed, "reading": reading, "n_sub": int(len(sub)),
                     "n_sub_frauds": int(y[sub].sum()),
                     "n_sub_train": int(len(s_tr)), "n_sub_test": int(len(s_te)),
                     "n_real_test": int(len(F["test"])),
                     "n_real_test_frauds": int(y[F["test"]].sum()),
                     "lanes": out, "seconds": round(time.perf_counter() - t0, 1)})
        print(f"  s{seed} ({reading}) " + " ".join(
            f"{k} {v['note_protocol']['roc_auc']:.3f}/{v['real_rate']['auprc']:.3f}"
            for k, v in out.items()), flush=True)
    return rows


def device_unit(seed: int) -> dict:
    """Reading (a)'s logistic pool for one seed, built and scored as
    `run_seed` does. The caller intercepts the solve."""
    from sklearn.model_selection import train_test_split
    F = folds(load(), seed)
    X, y = F["X"], F["y"]
    sub = subsample(y, F["train"], "a", seed)
    s_tr, s_te = train_test_split(sub, test_size=0.20, stratify=y[sub],
                                  random_state=seed)
    clf = pools(X[s_tr], y[s_tr], seed, ("lg",))["lg"]
    s = qboost_scores([clf], X[s_tr], y[s_tr],
                      {"sub": X[s_te], "real": X[F["test"]]})
    return {"tests": {"test": (y[F["test"]], s["real"]),
                      "note": (y[s_te], s["sub"])},
            "n_learners": s["n_learners"]}


def device_analysis(dev_rows: list[dict]) -> dict:
    """The device lane under the entry's equality rule, against the stored
    XGBoost and the stored exact proxy, reading (a), same seeds."""
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    base = {r["seed"]: r["lanes"] for r in doc["rows"] if r["reading"] == "a"}
    out = {}
    for ref in ("xgboost", "qboost_lg"):
        out[f"device_minus_{ref}_roc_auc"] = {
            where: verdict([r["device"][k]["auroc"]
                            - base[r["seed"]][ref][where]["roc_auc"]
                            for r in dev_rows])
            for where, k in (("note_protocol", "note"), ("real_rate", "test"))}
    out["max_weight_gap_to_exact"] = max(r["max_weight_gap_to_exact"]
                                         for r in dev_rows)
    out["objective_minus_exact"] = [r["objective_best"] - r["objective_exact"]
                                    for r in dev_rows]
    return out


# ------------------------------------------------------------- reading
def verdict(diffs) -> dict:
    """QBoost minus XGBoost ROC-AUC over seeds: a tie when the whole 95%
    t interval lies within +-TIE."""
    from scipy import stats
    d = np.asarray(diffs, dtype=float)
    mean = float(d.mean())
    half = float(stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d)))
    lo, hi = mean - half, mean + half
    if -TIE <= lo and hi <= TIE:
        v = "tie"
    elif hi < 0:
        v = "qboost below"
    elif lo > 0:
        v = "qboost above"
    else:
        v = "not separated"
    return {"n": len(d), "mean": mean, "lo": lo, "hi": hi, "verdict": v}


def analyze(rows: list[dict]) -> dict:
    out = {}
    for reading in READINGS:
        rs = [r for r in rows if r["reading"] == reading]
        if len(rs) < 2:
            continue
        out[reading] = {}
        for pool in POOLS:
            k = f"qboost_{pool}"
            have = [r for r in rs if k in r["lanes"]]
            if len(have) < 2:
                continue
            out[reading][pool] = {
                where: verdict([r["lanes"][k][where]["roc_auc"]
                                - r["lanes"]["xgboost"][where]["roc_auc"]
                                for r in have])
                for where in ("note_protocol", "real_rate")}
        out[reading]["xgboost_mean_roc_auc_note_protocol"] = float(np.mean(
            [r["lanes"]["xgboost"]["note_protocol"]["roc_auc"] for r in rs]))
        out[reading]["xgboost_mean_auprc_real_rate"] = float(np.mean(
            [r["lanes"]["xgboost"]["real_rate"]["auprc"] for r in rs]))
        best = max((p for p in POOLS if all(f"qboost_{p}" in r["lanes"]
                                            for r in rs)),
                   key=lambda p: np.mean(
            [r["lanes"][f"qboost_{p}"]["note_protocol"]["roc_auc"] for r in rs]))
        out[reading]["best_pool_note_protocol"] = best
        out[reading]["best_pool_variables"] = int(
            rs[0]["lanes"][f"qboost_{best}"]["n_learners"])
    return out


def _doc(rows, complete=False):
    return {"card": "F256", "sprint": 38, "phase": 2, "evidence_tag": "SIM",
            "metered_seconds": 0, "dataset": "ulb", "label": "exploratory",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A39",
            "note": NOTE, "tie": TIE, "schedule": SCHEDULE, "sub_b": SUB_B,
            "rows": rows, "complete": complete}


def run() -> None:
    import provenance
    rid, resume = provenance.start(OUT)
    rows = json.loads(OUT.read_text(encoding="utf-8"))["rows"] if resume else []
    df = load()
    t0 = time.perf_counter()
    for seed in SEEDS:
        if seed in {r["seed"] for r in rows}:
            continue
        rows += run_seed(df, seed)
        provenance.write_result(OUT, _doc(rows), __file__,
                                sorted({r["seed"] for r in rows}), rid)
        if time.perf_counter() - t0 > CAP_S:
            raise RuntimeError(f"over the {CAP_S} s cap; rerun resumes")
    doc = _doc(rows, complete=True)
    doc["analysis"] = analyze(rows)
    provenance.write_result(OUT, doc, __file__, list(SEEDS), rid)
    print(json.dumps(doc["analysis"], indent=1), flush=True)
    print("complete", flush=True)


def main(argv=None) -> int:
    mode = (argv or sys.argv[1:] or [""])[0]
    if mode == "run":
        run()
    elif mode == "analyze":
        print(json.dumps(analyze(json.loads(OUT.read_text(encoding="utf-8"))["rows"]),
                         indent=1))
    else:
        raise SystemExit("mode required: run | analyze")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
