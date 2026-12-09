"""F218 (Sprint 36 Task E, #164; amendments P2-A11 and P2-A13): Experiment
3's device run on Dirac-3S, on the form F223 chose.

P2-A13 chose the continuous form with the native sum constraint
(`f223_forms.json`). This module sends exactly that problem, one call per
instance, through the send path already proven on Dirac-3S: the library's
`ClassifierBase.solve` with `sum_constraint` 1, under `eqc_submit.device`
and `device_store.saving` (F142, F95, F155). Each reading is P2-A11's (the
m largest weights, solved again on the real problem) and sits beside
F223's emulator, exact-rounded, greedy and best-classical rows.

Usage:
    <venv python> experiments/phase2/src/f218_device.py --dry-run
    <venv python> experiments/phase2/src/f218_device.py --metered   # Criterion H

`--dry-run` builds the six problems, checks them against F223's record,
runs F104's gate and sends each through `eqc_submit.offline_solver`: zero
metered. `--metered` needs the block approved by the team lead
(SPRINT_36_DECISIONS.md D3) and refuses when the balance cannot be read or
is below the cap.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import device_resolution as dres  # noqa: E402
import eqc_submit  # noqa: E402
import f223_forms as f223  # noqa: E402
import f25_emulator as fe  # noqa: E402

CARD = "F218"
OUT = ROOT / "experiments" / "phase2" / "results" / "f218_device.json"


def stored_path(path) -> str | None:
    """The stored response's path relative to the results folder, as
    run_dirac3s_units records it: a public result never names a local
    folder (Sprint 36: the first F218 block recorded absolute paths)."""
    if not path:
        return None
    return Path(path).resolve().relative_to(OUT.parent).as_posix()
F223_OUT = f223.OUT
LONG_RUN = True                  # device queue time is unknown
DEVICE = eqc_submit.PHASE2_DEVICE
SETTINGS = {"sum_constraint": 1.0, "relaxation_schedule": 2,
            "num_samples": fe.NUM_SAMPLES}
# 42/mid first: the instance P2-A11's confirmatory test reads.
ORDER = ((42, "mid"), (42, "free"), (43, "free"), (43, "mid"),
         (44, "free"), (44, "mid"))
CONFIRMATORY = (42, "mid")
BEAT_BY = 1e-6                   # P2-A11: beats greedy by more than this
CAP_S = 120.0                    # the block cap asked in D3; P2-A11 caps 600
KEPT_TOL = 1e-12


# ------------------------------------------------------------ the problem

def make_model(J, C):
    """The problem as the library's classifier path sends it: (J, C) with
    sum_constraint 1 and the device settings. `fit` makes ONE call and
    returns the response, which `eqc_submit.metered_fit` expects."""
    import eqc_models.ml.classifierbase as cb

    class Exp3Problem(cb.ClassifierBase):
        def __init__(self):
            # As QBoostClassifier does: ClassifierBase.__init__ calls
            # super(self), which raises (eqc-models 0.22.1), so the
            # attributes `solve` reads are set here.
            self.relaxation_schedule = SETTINGS["relaxation_schedule"]
            self.num_samples = SETTINGS["num_samples"]
            self.solver_access = "cloud"
            self.api_url = os.environ.get("QCI_API_URL")
            self.api_token = os.environ.get("QCI_TOKEN")
            self.ip_addr = self.port = None
            self.set_model(np.asarray(J, dtype=np.float64),
                           np.asarray(C, dtype=np.float64),
                           SETTINGS["sum_constraint"])

        def fit(self, X=None, y=None):
            _, resp = self.solve()
            return resp

    return Exp3Problem()


def require_same_problem(f223_row: dict, J, C) -> dict:
    """The rebuilt problem must be the one F223 measured: its rounding
    record must match to KEPT_TOL, or the device would get a different
    problem from the one the emulator was run on."""
    kept = dres.rounding_kept(J, C)
    rec = f223_row["rounding_kept"]
    off = {k: (rec[k], kept[k]) for k in rec
           if abs(float(rec[k]) - float(kept[k])) > KEPT_TOL}
    if off:
        raise RuntimeError(f"{f223_row['seed']}/{f223_row['instance']}: the "
                           f"rebuilt problem differs from F223's ({off}); "
                           "nothing sent")
    return kept


def require_continuous_choice(f223_doc: dict) -> None:
    if f223_doc.get("chosen_form") != "continuous_sum":
        raise RuntimeError(f"F223 chose {f223_doc.get('chosen_form')!r}; this "
                           "runner sends the continuous form only")
    if not f223_doc.get("complete"):
        raise RuntimeError("F223's result is not complete; nothing sent")


def require_within_cap(spent: float, next_high: float, cap: float = CAP_S):
    """Stop before a call whose high estimate would pass the cap."""
    if spent + next_high > cap:
        raise RuntimeError(f"{spent:.1f} s spent + {next_high:.1f} s for the "
                           f"next call passes the {cap:.0f} s cap; stopping")


def require_balance(balance, cap: float = CAP_S) -> None:
    """The allocation must be readable and cover the cap."""
    if balance is None:
        raise RuntimeError("the allocation balance cannot be read, so each "
                           "call's cost cannot be measured; nothing sent")
    if balance < cap:
        raise RuntimeError(f"the balance ({balance} s) is below the cap "
                           f"({cap:.0f} s); nothing sent")


# ---------------------------------------------------------------- pricing

# F142's measured Dirac-3S fits (f142_dirac3s_verify.json, 8 samples,
# schedule 2): 91 variables 6 s; 560 variables 21-22 s; 833 variables 31 s.
PRICE_POINTS = ((91, 6.0), (560, 22.0), (833, 31.0))


def price(n: int) -> dict:
    """Expected seconds for one call of n variables: the least-squares
    line through F142's points, never below its 6 s floor. High is
    expected + 50%."""
    x = np.array([p[0] for p in PRICE_POINTS], float)
    y = np.array([p[1] for p in PRICE_POINTS], float)
    b, a = np.polyfit(x, y, 1)
    exp = max(6.0, float(a + b * n))
    return {"expected_s": round(exp, 1), "high_s": round(1.5 * exp, 1)}


def block(problems: list[dict]) -> dict:
    per = [{"unit": p["unit"], "n_variables": p["n"], **price(p["n"])}
           for p in problems]
    return {"calls": len(per), "per_call": per,
            "expected_s": round(sum(p["expected_s"] for p in per), 1),
            "high_s": round(sum(p["high_s"] for p in per), 1),
            "cap_s": CAP_S}


# ---------------------------------------------------------------- reading

def read_samples(J, C, m, resp) -> dict:
    """Each returned sample read as P2-A11 reads it, the best of them, the
    spread and how many reach the best."""
    sols = eqc_submit.samples_of(resp)
    if not sols:
        raise RuntimeError("the response holds no samples")
    reads = [f223.reading(J, C, m, np.asarray(s)) for s in sols]
    objs = sorted(r["objective"] for r in reads)
    best = min(reads, key=lambda r: r["objective"])
    return {"n_samples": len(reads), "best": best,
            "samples": [{"support": r["support"], "objective": r["objective"],
                         "nonzero_before_cut": r["nonzero_before_cut"],
                         "sum": float(np.sum(s)),
                         "energy_true": float(np.asarray(s) @ J @ np.asarray(s)
                                              + C @ np.asarray(s))}
                        for r, s in zip(reads, sols)],
            "spread": {"min": objs[0], "median": float(np.median(objs)),
                       "max": objs[-1]},
            "n_reach_best": sum(abs(o - objs[0]) <= fe.TOL for o in objs)}


def beside(f223_row: dict, dev: dict) -> dict:
    """The device's best reading against F223's methods on this instance."""
    obj, sup = dev["best"]["objective"], dev["best"]["support"]
    out = {}
    for k, m in f223_row["methods"].items():
        out[k] = {"gap": obj - m["objective"],
                  "shared": fe.shared(sup, m["support"])}
    return out


def confirmatory(f223_row: dict, dev: dict) -> dict:
    """P2-A11's one test: the device's reading beats greedy's by more than
    BEAT_BY of the objective on 42/mid."""
    g = f223_row["methods"]["greedy"]["objective"]
    margin = g - dev["best"]["objective"]
    return {"instance": "42/mid", "greedy_objective": g,
            "device_objective": dev["best"]["objective"],
            "margin": margin, "beat_by": BEAT_BY, "met": bool(margin > BEAT_BY)}


# ------------------------------------------------------------ the problems

def problems(f223_doc, inst, lam) -> list[dict]:
    """The six problems in ORDER, each checked against F223's record and
    gated by F104 (recorded; D5 option 4: the gate never refuses)."""
    import device_store
    rows = {(r["seed"], r["instance"]): r for r in f223_doc["rows"]}
    out = []
    for s, c in ORDER:
        H, y, m, Hn = inst[(s, c)]
        J, C = f223.sent_arrays("continuous_sum", *fe.ec.problem(H, y, lam),
                                m, c)
        kept = require_same_problem(rows[(s, c)], J, C)
        model = make_model(J, C)
        sha = device_store.problem_sha256(device_store.problem_arrays(model))
        out.append({"unit": f"{s}_{c}", "seed": s, "instance": c, "m": m,
                    "n": int(len(C)), "J": J, "C": C, "Hn": Hn,
                    "sha256": sha, "rounding_kept": kept,
                    "gate": dres.resolution_gate(J, C)})
    return out


def dry_run(probs: list[dict]) -> list[dict]:
    """Each problem through the offline solver: the request body is built,
    nothing leaves the machine."""
    rec: list = []
    with eqc_submit.offline_solver(rec, device_type=DEVICE):
        for p in probs:
            make_model(p["J"], p["C"]).fit()
    if len(rec) != len(probs):
        raise RuntimeError(f"{len(rec)} dry-run bodies for {len(probs)} "
                           "problems")
    return rec


# -------------------------------------------------------------- metered

def require_not_test() -> None:
    """No test process ever sends (Sprint 21: two tests submitted jobs)."""
    if "PYTEST_CURRENT_TEST" in os.environ or "pytest" in sys.modules:
        raise RuntimeError("REFUSING: a metered call from a test process")


def metered(p: dict, client, on_submitted) -> dict:
    """One Dirac-3S call, ONE attempt, stored through device_store."""
    require_not_test()
    import device_store
    import metered_call as mc
    import run_dirac3s_verify as v
    wrap, saved = device_store.saving(
        CARD, p["unit"], DEVICE, p["sha256"],
        {"kind": "hamiltonian", "arrays": (p["J"], p["C"])})
    pr = price(p["n"])

    def make_record(attempt):
        return mc.CallRecord(label=f"f218_{p['unit']}_a{attempt + 1}",
                             degree=2, n_variables=p["n"],
                             n_samples=SETTINGS["num_samples"],
                             expected_seconds=pr["high_s"])

    t0 = time.perf_counter()
    with v._phase2_ledger(), eqc_submit.device(DEVICE, wrap=wrap):
        fit = eqc_submit.metered_fit(lambda: make_model(p["J"], p["C"]),
                                     None, None, make_record, client,
                                     max_attempts=1,
                                     zero_cost_is_unparsed=True)
    row = {"card": CARD, "unit": p["unit"], "seed": p["seed"],
           "instance": p["instance"], "device_type": DEVICE,
           "evidence_tag": "HW", "job_id": fit["job_id"] or saved.get("job_id"),
           "metered_seconds": fit["metered_seconds"],
           "metered_seconds_parsed": fit["parsed"],
           "wall_seconds_including_queue": round(time.perf_counter() - t0, 1),
           "settings": SETTINGS, "problem_sha256": p["sha256"],
           "rounding_kept": p["rounding_kept"], "gate": p["gate"],
           "stored": stored_path(saved.get("path"))}
    if fit["resp"] is None:
        row.update({"status": "failed", "error": fit["error"]})
        on_submitted(row)
        return row
    row["status"] = "submitted_reading"
    on_submitted(row)
    device_store.require_saved(saved)
    row["response"] = fit["resp"]
    row["status"] = "ok"
    return row


def read_row(row: dict, p: dict, f223_row: dict, ynx) -> dict:
    """The device's readings beside F223's, with the outcome block."""
    import outcome_record as orec
    dev = read_samples(p["J"], p["C"], p["m"], row.pop("response"))
    w = dev["best"].pop("w")
    row.update({"device": dev, "beside_f223": beside(f223_row, dev),
                "outcome": orec.record(f"f218_device_{p['unit']}", p["seed"],
                                       ynx, fe.score(w, p["Hn"])),
                "label": ("confirmatory" if (p["seed"], p["instance"])
                          == CONFIRMATORY else "exploratory")})
    if (p["seed"], p["instance"]) == CONFIRMATORY:
        row["confirmatory_test"] = confirmatory(f223_row, dev)
    return row


def run_metered(make_client=None, fit=None, balance=None, build=None) -> int:
    """The approved block. Stubs let every refusal be tested with nothing
    sent."""
    import provenance
    import run_dirac3s_verify as v
    make_client = make_client or v._client
    fit = fit or metered
    balance = balance or eqc_submit._balance_or_none
    f223_doc = json.loads(F223_OUT.read_text(encoding="utf-8"))
    require_continuous_choice(f223_doc)
    probs, ynx, months = (build or _build)(f223_doc)
    client = make_client()
    require_balance(balance(client))
    run_id, _ = provenance.start(OUT)
    rows: list = []
    if OUT.exists():
        rows = json.loads(OUT.read_text(encoding="utf-8")).get("rows", [])
    f223_rows = {(r["seed"], r["instance"]): r for r in f223_doc["rows"]}
    spent = sum(float(r.get("metered_seconds") or 0) for r in rows)

    def save(complete=False):
        doc = result_doc(rows, months, block(probs), complete)
        provenance.write_result(OUT, doc, __file__, list(fe.SEEDS), run_id)

    unread = [r["unit"] for r in rows if r.get("status") == "submitted_reading"]
    if unread:
        raise SystemExit(f"REFUSING: {unread} were paid for but never read; "
                         "read each from its stored response before resuming "
                         "(PR 170 review)")
    for p in probs:
        if any(r["unit"] == p["unit"] for r in rows):
            continue                               # never pay twice
        require_within_cap(spent, price(p["n"])["high_s"])

        def on_submitted(row):
            if row not in rows:
                rows.append(row)
            save()

        row = fit(p, client, on_submitted)
        spent += float(row.get("metered_seconds") or 0)
        if row["status"] == "failed":
            save()
            print(f"STOPPING: {p['unit']} failed ({row.get('error')}); not "
                  "retried")
            return 1
        read_row(row, p, f223_rows[(p["seed"], p["instance"])], ynx)
        save()
        print(f"  {p['unit']}: {row['metered_seconds']} s, job {row['job_id']}",
              flush=True)
    # Complete only when every unit was read: a failed row kept from an
    # earlier attempt is skipped above, never counted as done (PR 170 review).
    read = {r["unit"] for r in rows if r.get("status") == "ok"}
    done = read == {f"{s}_{c}" for s, c in ORDER}
    save(complete=done)
    if done:
        print("complete", flush=True)
    return 0


def result_doc(rows, months, blk, complete) -> dict:
    conf = next((r.get("confirmatory_test") for r in rows
                 if (r["seed"], r["instance"]) == CONFIRMATORY), None)
    return {"card": CARD, "sprint": 36, "phase": 2, "evidence_tag": "HW",
            "device_type": DEVICE, "dataset": "ieee_cis",
            "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md "
                     "P2-A11, P2-A13",
            "form": "continuous_sum", "settings": SETTINGS,
            "beside": "experiments/phase2/results/f223_forms.json",
            "block": blk, "metered_seconds": round(sum(
                float(r.get("metered_seconds") or 0) for r in rows), 1),
            "eval_month": months[0], "test_month": months[1],
            "confirmatory_test": conf, "rows": rows, "complete": complete}


def _build(f223_doc):
    f176_doc = json.loads(fe.F176_OUT.read_text(encoding="utf-8"))
    lam = f176_doc["rows"][0]["lam_mult"]
    f = fe.load_folds()
    inst = fe.build_instances(f)
    return problems(f223_doc, inst, lam), f["ynx"], (f["eval_month"],
                                                     f["next_month"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--metered", action="store_true")
    a = ap.parse_args(argv)
    if a.metered:
        require_not_test()
        return run_metered()
    f223_doc = json.loads(F223_OUT.read_text(encoding="utf-8"))
    require_continuous_choice(f223_doc)
    probs, _, _ = _build(f223_doc)
    rec = dry_run(probs)
    blk = block(probs)
    for p, r in zip(probs, rec):
        print(f"  {p['unit']:8s} n={p['n']:4d} sha={p['sha256'][:12]} "
              f"gate_pass={p['gate']['pass']} "
              f"kept={p['rounding_kept']['min_corr_kept']:.3f} "
              f"device={r['device_type']} samples={r['num_samples']}")
    print("BLOCK", json.dumps(blk))
    return 0


if __name__ == "__main__":
    sys.exit(main())
