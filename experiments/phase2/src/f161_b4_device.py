"""F161 and F143 (Sprint 37 Tasks N and O, #187 #188): Phase 1's B4 cells
fitted on Dirac-3S, each block approved on its own (Criterion H).

The entries are P2-A27 (F161) and P2-A28 (F143) in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed before any
device call.

F161: B4's ten scoreable cells (telecom_churn and oilgas_gasturbine,
seeds 42-46, label `target`, covariates plus phases), built by F142's
B4 builder (`run_dirac3s_verify._data`, the frozen cell configuration
with seeded weak learners) and scored by F142's scorer (`_score`: the
lane metrics and B4's in-segment edge against the matched random
control), plus outcome blocks.
F143: telecom_churn with all 18 features (B4 dropped `age`), seeds
42-46, 969 variables (P2-A28 said 987; P2-A29 corrects it); the same
builder with the drop lifted
(`all_features`).

    <venv python> experiments/phase2/src/f161_b4_device.py --card F161 --dry-run
    <venv python> experiments/phase2/src/f161_b4_device.py --card F161 --metered

`--dry-run` builds every unit through the offline solver, screens it
(A31, enforced as F142 did for B4), quotes it and builds seeds 42 and 43
twice to show the build repeats exactly: zero metered. `--metered` needs
the block approved by the team lead. PAID CALLS ARE NEVER REPEATED: one
attempt per unit through `device_store`; a unit with any row or a stored
intent is never sent again.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(HERE))

import eqc_submit  # noqa: E402

LONG_RUN = True                  # device queue time is unknown
RESULTS = ROOT / "experiments" / "phase2" / "results"
DEVICE = eqc_submit.PHASE2_DEVICE
SEEDS = (42, 43, 44, 45, 46)
REPEAT_SEEDS = (42, 43)


def _units(cells, all_features=False):
    return [{"unit": f"b4_{c}_{s}" + ("_all18" if all_features else ""),
             "kind": "spectra", "cell": c, "seed": s, "screen": "enforce",
             "all_features": all_features}
            for c in cells for s in SEEDS]


CARDS = {
    "F161": {"units": _units(("telecom_churn", "oilgas_gasturbine")),
             "cap_s": 340.0, "entry": "P2-A27"},
    "F143": {"units": _units(("telecom_churn",), all_features=True),
             "cap_s": 600.0, "entry": "P2-A28"},
}


def out_path(card: str) -> Path:
    return RESULTS / f"{card.lower()}_b4_device.json"


def dry_path(card: str) -> Path:
    return RESULTS / f"{card.lower()}_b4_device_dry_run.json"


# ------------------------------------------------------------- refusals
def require_card(card: str) -> dict:
    if card not in CARDS:
        raise RuntimeError(f"{card} is not one of {sorted(CARDS)}")
    return CARDS[card]


def require_screen(screen_pass: bool, unit: str) -> None:
    """B4's screen is enforced, as F142 enforced it: a failing unit is not sent."""
    if not screen_pass:
        raise RuntimeError(f"{unit} fails the resolution screen; not sent")


def require_repeats(sha_a: str, sha_b: str, unit: str) -> None:
    """The build repeats exactly (the plan's reference, the proxy beside
    itself): two builds of one unit give one problem."""
    if sha_a != sha_b:
        raise RuntimeError(f"{unit} built two different problems; the pool is "
                           "not reproducible, so nothing is sent")


def require_same_problem(sha: str, sha_dry: str, unit: str) -> None:
    if sha != sha_dry:
        raise RuntimeError(f"{unit} rebuilt a different problem from the dry "
                           "run; nothing sent")


# ---------------------------------------------------------------- build
@contextmanager
def all_features(on: bool):
    """Lift B4's `age` drop on telecom_churn (F143) for one build."""
    import spectra_segment as ss
    if not on:
        yield
        return
    saved = dict(ss._DROP_FEATURE)
    ss._DROP_FEATURE.pop("telecom_churn", None)
    try:
        yield
    finally:
        ss._DROP_FEATURE.clear()
        ss._DROP_FEATURE.update(saved)


def build(u: dict):
    import run_dirac3s_verify as v
    with all_features(u.get("all_features", False)):
        return v._data(u)


def offline(u: dict) -> dict:
    import device_store
    import run_dirac3s_verify as v
    from qpu_cost_model import quote
    Xtr, _, _, y_pm1, _, _, cfg, extra = build(u)
    sent: list = []
    with eqc_submit.offline_solver(sent, device_type=DEVICE):
        clf = v._make_clf(cfg, {})
        clf.fit(Xtr, y_pm1)
    scr = v.resolution_screen(clf._J, clf._C)
    n = int(sent[0]["n_variables"])
    return {"unit": u["unit"], "n_variables": n,
            "n_features": len(extra["features"]),
            "device_type": sent[0]["device_type"],
            "num_samples": cfg["num_samples"],
            "relaxation_schedule": cfg["relaxation_schedule"],
            "dynamic_range_db": sent[0].get("dynamic_range_db"),
            "screen_pass": bool(scr["pass"]),
            "off_diagonal_spread_over_resolvable": scr["off_diagonal_spread_over_resolvable"],
            "linear_spread_over_resolvable": scr["linear_spread_over_resolvable"],
            "quote": quote(n, cfg["num_samples"],
                           relaxation_schedule=cfg["relaxation_schedule"]),
            "hamiltonian_sha256": device_store.problem_sha256(
                device_store.problem_arrays(clf))}


def declaration(u: dict, cfg: dict, features: list) -> dict:
    return {"kind": "cvqboost_pool", "weak_cls_type": cfg["weak_cls_type"],
            "weak_cls_params": cfg["weak_cls_params"], "seed": u["seed"],
            "data": f"SPECTRA {u['cell']}, spectra_segment._prep_spectra(cell, "
                    f"seed){' with age kept' if u.get('all_features') else ''}",
            "weak_cls_schedule": cfg["weak_cls_schedule"],
            "lambda_coef": cfg["lambda_coef"], "features": list(features)}


# ------------------------------------------------------------- dry run
def dry_run(card: str) -> dict:
    import provenance
    cfg = require_card(card)
    path = dry_path(card)
    rid, _ = provenance.start(path, resumable=False)
    rows = []
    for u in cfg["units"]:
        r = offline(u)
        if u["seed"] in REPEAT_SEEDS:
            require_repeats(r["hamiltonian_sha256"], offline(u)["hamiltonian_sha256"], u["unit"])
            r["build_repeats"] = True
        rows.append(r)
        print(u["unit"], r["n_variables"], r["screen_pass"],
              r["quote"].get("low_s"), r["quote"].get("high_s"), flush=True)
    if len(rows) != len(cfg["units"]):
        raise RuntimeError(f"{len(rows)} of {len(cfg['units'])} units built")
    known = all(r["quote"].get("known") for r in rows)
    doc = {"card": card, "sprint": 37, "phase": 2, "evidence_tag": "SIM",
           "metered_seconds": 0, "kind": "dry run", "device_type": DEVICE,
           "entry": f"experiments/phase2/PREREGISTRATION_AMENDMENTS.md {cfg['entry']}",
           "rows": rows,
           "block": {"calls": len(rows), "cap_s": cfg["cap_s"],
                     "screen_failures": [r["unit"] for r in rows if not r["screen_pass"]],
                     "quote_known": known,
                     "quote_low_s": round(sum(float(r["quote"].get("low_s") or 0) for r in rows), 1),
                     "quote_high_s": round(sum(float(r["quote"].get("high_s") or 0) for r in rows), 1)},
           "complete": True}
    return provenance.write_result(path, doc, __file__, list(SEEDS), rid)


# -------------------------------------------------------------- metered
def send(card: str, u: dict, screened: dict, client, on_submitted) -> dict:
    import device_store
    import f218_device as f218
    import outcome_record as orec
    import run_dirac3s_verify as v
    f218.require_not_test()
    require_screen(screened["screen_pass"], u["unit"])
    Xtr, Xva, Xte, y_pm1, y_va01, y_te01, cfg, extra = build(u)
    wrap, saved = device_store.saving(card, u["unit"], DEVICE,
                                      screened["hamiltonian_sha256"],
                                      declaration(u, cfg, extra["features"]))
    api = dict(api_url=os.environ.get("QCI_API_URL"),
               api_token=os.environ.get("QCI_TOKEN"))
    high = screened["quote"].get("high_s") or f218.price(screened["n_variables"])["high_s"]

    def make_record(attempt):
        return v.mc.CallRecord(label=f"{card.lower()}_{u['unit']}_a{attempt + 1}",
                               degree=2, n_variables=screened["n_variables"],
                               n_samples=cfg["num_samples"], expected_seconds=high)
    t0 = time.perf_counter()
    with v._phase2_ledger(), eqc_submit.device(DEVICE, wrap=wrap):
        fit = eqc_submit.metered_fit(lambda: v._make_clf(cfg, api), Xtr, y_pm1,
                                     make_record, client, max_attempts=1,
                                     zero_cost_is_unparsed=True)
    row = {"card": card, "unit": u["unit"], "cell": u["cell"], "seed": u["seed"],
           "device_type": DEVICE, "evidence_tag": "HW",
           "job_id": fit["job_id"] or saved.get("job_id"),
           "metered_seconds": fit["metered_seconds"],
           "metered_seconds_parsed": fit["parsed"],
           "wall_seconds_including_queue": round(time.perf_counter() - t0, 1),
           "n_variables": screened["n_variables"],
           "problem_sha256": screened["hamiltonian_sha256"],
           "stored": f218.stored_path(saved.get("path"))}
    if fit["clf"] is None:
        row.update({"status": "failed", "error": fit["error"]})
        on_submitted(row)
        return row
    row["status"] = "submitted_reading"
    on_submitted(row)
    device_store.require_saved(saved)
    v._score(row, u, fit, cfg, Xtr, Xva, Xte, y_pm1, y_va01, y_te01, extra)
    clf = fit["clf"]

    def score(Xm):
        return np.clip((clf.predict_raw(Xm) + 1.0) / 2.0, 0.0, 1.0)
    row["outcome"] = orec.record(f"{card.lower()}_{u['unit']}", u["seed"],
                                 y_te01, score(Xte), y_val=y_va01, p_val=score(Xva))
    return row


def run_metered(card: str, make_client=None, balance=None) -> int:
    import f218_device as f218
    import provenance
    import run_dirac3s_verify as v
    cfg = require_card(card)
    dry = {r["unit"]: r for r in json.loads(dry_path(card).read_text(encoding="utf-8"))["rows"]}
    client = (make_client or v._client)()
    f218.require_balance((balance or eqc_submit._balance_or_none)(client), cfg["cap_s"])
    out = out_path(card)
    run_id, _ = provenance.start(out)
    rows = json.loads(out.read_text(encoding="utf-8")).get("rows", []) if out.exists() else []
    unread = [r["unit"] for r in rows if r.get("status") == "submitted_reading"]
    if unread:
        raise SystemExit(f"REFUSING: {unread} were paid for but never read")
    spent = sum(float(r.get("metered_seconds") or 0) for r in rows)

    def save(complete=False):
        doc = {"card": card, "sprint": 37, "phase": 2, "evidence_tag": "HW",
               "device_type": DEVICE, "cap_s": cfg["cap_s"],
               "entry": f"experiments/phase2/PREREGISTRATION_AMENDMENTS.md {cfg['entry']}",
               "metered_seconds": round(spent, 3), "rows": rows, "complete": complete}
        provenance.write_result(out, doc, __file__, list(SEEDS), run_id)

    for u in cfg["units"]:
        if any(r["unit"] == u["unit"] for r in rows):
            continue                                   # never pay twice
        now = offline(u)
        require_same_problem(now["hamiltonian_sha256"],
                             dry[u["unit"]]["hamiltonian_sha256"], u["unit"])
        high = now["quote"].get("high_s") or f218.price(now["n_variables"])["high_s"]
        f218.require_within_cap(spent, float(high), cfg["cap_s"])

        def on_submitted(row):
            if row not in rows:
                rows.append(row)
            save()
        row = send(card, u, now, client, on_submitted)
        if row not in rows:
            rows.append(row)
        spent += float(row.get("metered_seconds") or 0)
        if row["status"] == "failed":
            save()
            print(f"STOPPING: {u['unit']} failed ({row.get('error')}); not retried")
            return 1
        row["status"] = "ok"
        save()
        print(f"  {u['unit']}: {row['metered_seconds']} s", flush=True)
    done = {r["unit"] for r in rows if r.get("status") == "ok"} == {u["unit"] for u in cfg["units"]}
    if not done:
        print("REFUSING to mark complete: not every unit was read", flush=True)
    save(complete=done)
    if done:
        print("complete", flush=True)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--card", required=True, choices=sorted(CARDS))
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--metered", action="store_true")
    a = ap.parse_args(argv)
    if a.dry_run:
        print(json.dumps(dry_run(a.card)["block"]))
        return 0
    return run_metered(a.card)


if __name__ == "__main__":
    sys.exit(main())
