"""F205, F204 and F206 (Sprint 37 Tasks B, L and M) and F256's device
block (Sprint 38 Task I, D4): F157's CVQBoost proxy
lanes fitted on Dirac-3S, each block approved on its own (Criterion H).

The entries are P2-A23 (F205, IEEE-CIS), P2-A24 (F204, ULB) and P2-A25
(F206, SPECTRA) in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`,
committed before any device call.

Each unit is one seed of one dataset. The pool and the problem are the
proxy lane's own, built by the lane's own code (`f174_ieee_algorithms.
proxy_fit`, `f166_ulb_algorithms.fit_proxy`), with the configuration every
proxy lane chose (`full`): the lane's simplex solve is intercepted
(`capturing`), so the device receives exactly the problem the proxy
solves, J = HH'/n + 2I and C = -2Hy/n (the proxy's Hamiltonian divided by
n_train, which keeps its minimizer). The exact solve and the device's
best sample (by objective on the real problem) are both scored by the
lane's own scorer on the lane's own test rows.

    <venv python> experiments/phase2/src/f157_device_lanes.py --card F205 --dry-run
    <venv python> experiments/phase2/src/f157_device_lanes.py --card F205 --metered

`--dry-run` builds every unit's problem, checks n against the quote, runs
the resolution screen and sends each through `eqc_submit.offline_solver`:
zero metered. `--metered` needs the block approved by the team lead and
refuses when the balance cannot be read or is below the block's cap.
PAID CALLS ARE NEVER REPEATED: one attempt per unit; a unit with any row
or a stored intent is never sent again (`device_store.saving`).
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
SEEDS = tuple(range(42, 52))
SPECTRA = ("energy_steel", "maintenance_ai4i", "oilgas_gasturbine",
           "telecom_churn")
CONFIG = "full"
SETTINGS = {"sum_constraint": 1.0, "relaxation_schedule": 2, "num_samples": 8}
IEEE_MONTHS = (4, 5)             # month 4 as F174; month 5 as F238
DRY_SEEDS = (42, 43)             # built, screened and checked in the dry run
REPRODUCE_TOL = 1e-9
COST_MARGIN = 1.3                # over the block's dearest call so far
# The dearest call on record at SETTINGS (f256_device.json, 435 variables).
# Cost does not follow size alone: 833 variables cost at most 34 s
# (f204_device.json), so this is a floor for every size.
DEAREST_RECORDED_S = 52.0
CARDS = {
    "F205": {"datasets": ("ieee_cis",), "cap_s": 340.0, "entry": "P2-A23",
             "screen": "enforce"},
    # P2-A29 (D11, 2026-12-12): F204's screen is reported, not enforced.
    # P2-A30 (D15, 2026-12-13): F204's cap is 390 s, for seed 51.
    "F204": {"datasets": ("ulb",), "cap_s": 390.0, "entry": "P2-A24, P2-A29, P2-A30",
             "screen": "report"},
    "F206": {"datasets": SPECTRA, "cap_s": 1300.0, "entry": "P2-A25",
             "screen": "enforce"},
    # Sprint 38 D4 option 1 (2026-12-30): QCi's note, reading (a)'s
    # logistic pool. The dry run builds all ten problems.
    "F256": {"datasets": ("ulb_note",), "cap_s": 300.0,
             "entry": "P2-A39 (device supplement)", "screen": "report",
             "sprint": 38, "config": "f256 reading (a), pool lg",
             "dry_seeds": SEEDS},
}


def out_path(card: str) -> Path:
    return RESULTS / f"{card.lower()}_device.json"


def dry_path(card: str) -> Path:
    return RESULTS / f"{card.lower()}_device_dry_run.json"


# ------------------------------------------------------------- refusals
def require_card(card: str) -> dict:
    if card not in CARDS:
        raise RuntimeError(f"{card} is not one of {sorted(CARDS)}")
    return CARDS[card]


def require_same_problem(J, C, sha_dry: str | None) -> None:
    """A unit the dry run built must be rebuilt as exactly that problem."""
    import device_store
    if sha_dry is None:
        return
    sha = device_store.problem_sha256((J, C))
    if sha != sha_dry:
        raise RuntimeError(f"the rebuilt problem {sha[:12]} is not the dry "
                           f"run's {sha_dry[:12]}; nothing sent")


def require_screen(screen: dict) -> None:
    """A problem that fails A31's resolution screen is not sent."""
    if not screen.get("pass"):
        raise RuntimeError(f"the resolution screen fails ({screen}); nothing sent")


def screen_gate(cfg: dict, screen: dict) -> dict:
    """The card's screen rule: `enforce` refuses a failing unit (P2-A23);
    `report` returns the screen to be stored and sends anyway (P2-A29).
    A card naming neither is refused."""
    mode = cfg.get("screen")
    if mode == "enforce":
        require_screen(screen)
    elif mode != "report":
        raise RuntimeError(f"screen rule {mode!r} is neither enforce nor report")
    return screen


def require_reproduces(exact: float, stored: float, tol: float = REPRODUCE_TOL) -> None:
    """The captured problem is the proxy lane's own: its exact solve
    reproduces the lane's stored test AUPRC (the plan's reference, the
    proxy beside itself)."""
    if not abs(exact - stored) <= tol:
        raise RuntimeError(f"the exact solve gives AUPRC {exact:.6f}, the stored "
                           f"proxy lane {stored:.6f}; not the lane's problem")


def stored_auprc(dataset: str, seed: int) -> float:
    """The proxy lane's recorded test AUPRC for one unit."""
    if dataset == "ulb_note":
        import f256_qci_note as f256
        d = json.loads(f256.OUT.read_text(encoding="utf-8"))
        for r in d["rows"]:
            if r["seed"] == seed and r["reading"] == "a":
                return float(r["lanes"]["qboost_lg"]["real_rate"]["auprc"])
        raise RuntimeError(f"no stored proxy row for {dataset} seed {seed}")
    f = {"ieee_cis": "f174_ieee_algorithms", "ulb": "f166_ulb_algorithms"}.get(
        dataset, "f157_spectra_algorithms")
    d = json.loads((RESULTS / f"{f}.json").read_text(encoding="utf-8"))
    for r in d["rows"]:
        if r["seed"] == seed and r.get("dataset", dataset) == dataset:
            return float(r["lanes"]["proxy"]["test"]["auprc"])
    raise RuntimeError(f"no stored proxy row for {dataset} seed {seed}")


# -------------------------------------------------------------- capture
@contextmanager
def capturing(store: list, solver=None):
    """Intercept the proxy lane's `qubo_proxy.solve_simplex_qp`: record
    (H, y, lam) and the exact weights, and return `solver`'s weights (the
    exact ones when `solver` is None)."""
    import qubo_proxy as qp
    orig = qp.solve_simplex_qp

    def hook(H, y, lam, *a, **kw):
        w_exact = orig(H, y, lam, *a, **kw)
        J, C = qp.hamiltonian(H, y, lam)
        n = len(y)
        rec = {"J": J / n, "C": C / n, "w_exact": w_exact, "n_train": n}
        store.append(rec)
        if solver is None:
            return w_exact
        return solver(rec)
    qp.solve_simplex_qp = hook
    try:
        yield
    finally:
        qp.solve_simplex_qp = orig


# ---------------------------------------------------------------- data
_IEEE = None


def ieee_fold():
    """F174's features fitted on months 0-3; months 4 and 5 scored."""
    global _IEEE
    if _IEEE is None:
        import data as dmod
        import f174_ieee_algorithms as f174
        import ieee_loader
        import ieee_splits
        df, _ = ieee_loader.dedupe_ieee(dmod.load_ieee_cis_train())
        month = ieee_splits.month_of(df)
        tr = df.index[month.isin([0, 1, 2, 3])]
        ev = df.index[month.isin(list(IEEE_MONTHS))]
        if month.loc[tr].max() >= min(IEEE_MONTHS):
            raise RuntimeError("training months reach the scored months")
        d = f174.fold_data(df, ieee_splits.TemporalFold(tr, ev, (0, 1, 2, 3), 4))
        rows = df.loc[ev]
        _IEEE = {"d": d, "month": month.loc[ev].to_numpy(),
                 "segment": rows["ProductCD"].astype(str).to_numpy()}
    return _IEEE


def fit_unit(dataset: str, seed: int, solver=None) -> dict:
    """The lane's own fit for one unit, with its solve intercepted.
    Returns the captured problem and the test scores and labels."""
    store: list = []
    with capturing(store, solver):
        if dataset == "ulb":
            import f166_ulb_algorithms as f166
            # F166's own build plan (F159's parallel build, equal pools)
            f = f166.fit_proxy(CONFIG, seed, f166.parallel_ok())
            tests = {"test": (f["yte"], f["p_te"])}
            val = (f["yva"], f["p_va"])
        elif dataset == "ulb_note":
            import f256_qci_note as f256
            f = f256.device_unit(seed)
            tests, val = f["tests"], None
        elif dataset == "ieee_cis":
            import f174_ieee_algorithms as f174
            g = ieee_fold()
            d = g["d"]
            f = f174.proxy_fit(CONFIG, seed, d["Xtr"], d["ytr"])
            p = f["score"](d["Xev"])
            y = d["yev"].astype(int)
            tests = {}
            for m in IEEE_MONTHS:
                sel = g["month"] == m
                tests[f"month_{m}"] = (y[sel], p[sel])
                s = sel & (g["segment"] == "S")
                tests[f"month_{m}_S"] = (y[s], p[s])
            val = None
        else:
            import f157_spectra_algorithms as f157s
            import f174_ieee_algorithms as f174
            T = f157s.data(dataset, seed)["test"]
            f = f174.proxy_fit(CONFIG, seed, T["Xtr"], T["ytr"])
            tests = {"test": (T["yev"], f["score"](T["Xev"]))}
            val = None
    if len(store) != 1:
        raise RuntimeError(f"{len(store)} solves captured for one unit")
    return {"problem": store[0], "tests": tests, "val": val,
            "features": f.get("features"), "n_learners": f.get("n_learners")}


def units(card: str) -> list[tuple[str, int]]:
    return [(ds, s) for ds in require_card(card)["datasets"] for s in SEEDS]


def unit_name(dataset: str, seed: int) -> str:
    return f"{dataset}_{seed}"


# ------------------------------------------------------------- scoring
def scored(name: str, seed: int, tests: dict) -> dict:
    import outcome_record as orec
    from sklearn.metrics import average_precision_score, roc_auc_score
    out = {}
    for k, (y, p) in tests.items():
        y = np.asarray(y).astype(int)
        ok = 0 < y.sum() < len(y)
        out[k] = {"n": int(len(y)), "positives": int(y.sum()),
                  "auprc": float(average_precision_score(y, p)) if ok else None,
                  "auroc": float(roc_auc_score(y, p)) if ok else None,
                  "outcome": orec.record(f"{name}_{k}", seed, y, p) if ok else None}
    return out


def best_sample(J, C, resp) -> dict:
    """The device's samples, each projected to the simplex it was asked
    for, and the best by objective on the real problem."""
    sols = eqc_submit.samples_of(resp)
    if not sols:
        raise RuntimeError("the response holds no samples")
    ws = []
    for x in sols:
        w = np.maximum(np.asarray(x, float).reshape(-1), 0.0)
        if len(w) != len(C):
            raise RuntimeError(f"a sample of length {len(w)} for {len(C)} variables")
        ws.append(w / w.sum() if w.sum() > 0 else w)
    objs = [float(w @ J @ w + C @ w) for w in ws]
    i = int(np.argmin(objs))
    return {"w": ws[i], "objectives": objs, "best": i}


# ------------------------------------------------------------- dry run
def gate_high_s(n: int) -> float:
    """The per-call high figure the metered cap check enforces. The dry
    run's block shows it too, so the cap approved and the cap enforced use
    one estimator (PR 173 review: the block was sized with
    `qpu_cost_model.quote` and gated with `f218_device.price`, so F204's
    approved 340 s could not admit its tenth call). Never below the
    dearest call on record at these settings (PR 194 review)."""
    import f218_device as f218
    return max(float(f218.price(n)["high_s"]), DEAREST_RECORDED_S)


def next_call_high_s(n: int, rows: list[dict]) -> float:
    """The figure the cap check uses for the next call: the price's high
    figure, or the block's own costliest call plus 30% when that is
    higher. F256's first calls cost 39 and 42 s against a high of 26.5 s,
    and its third cost 24% more than the dearest before it. A call that
    costs more than this can still end past the cap by the excess."""
    seen = [float(r.get("metered_seconds") or 0) for r in rows]
    return max([gate_high_s(n)] + [COST_MARGIN * s for s in seen])


def committed_s(rows: list[dict], n_held: int, high: float) -> float:
    """What the block may already have cost, for the cap check: measured
    seconds; the next call's high figure for a call whose cost was not
    read (`metered_fit` records a nominal 10 s for it); and the same for
    each held unit, which the vendor may have billed."""
    total = n_held * high
    for r in rows:
        s = float(r.get("metered_seconds") or 0)
        total += s if r.get("metered_seconds_parsed", True) else max(s, high)
    return total


def block_quote(n_by_dataset: dict, seeds=SEEDS) -> dict:
    """The block's quote: every unit priced from its dataset's size, with
    the cap check's own per-call figure and the cap under which that check
    admits every call, in any order, if none costs more than its high
    figure."""
    import math

    from qpu_cost_model import quote
    per, lo, hi, dear = {}, 0.0, 0.0, []
    for ds, n in n_by_dataset.items():
        q = quote(n, SETTINGS["num_samples"],
                  relaxation_schedule=SETTINGS["relaxation_schedule"])
        per[ds] = {"n_variables": n, "quote": q}
        if not q.get("known"):
            raise RuntimeError(f"no quote for {n} variables; bound the block "
                               "by call count instead")
        per[ds]["gate_high_s"] = gate_high_s(n)
        lo += len(seeds) * float(q["low_s"])
        hi += len(seeds) * float(q["high_s"])
        dear += [max(gate_high_s(n), float(q["high_s"]))] * len(seeds)
    cap = sum(dear) - min(dear) + COST_MARGIN * max(dear)
    return {"calls": len(seeds) * len(n_by_dataset), "per_dataset": per,
            "quote_low_s": round(lo, 1), "quote_high_s": round(hi, 1),
            "cap_check": "committed + the next call's high figure <= cap; "
                         "committed counts an unread or held call at that "
                         "figure, which is gate_high_s or "
                         f"{COST_MARGIN} times the dearest call so far",
            "cap_admitting_every_call_s": math.ceil(cap * 10) / 10}


def dry_run(card: str) -> dict:
    """Seeds 42 and 43 of each dataset: built by the lane's own code,
    checked against the lane's stored AUPRC, screened and sent through the
    offline solver. The block is quoted from their sizes."""
    import device_store
    import f218_device as f218
    import provenance
    import run_dirac3s_verify as v
    cfg = require_card(card)
    path = dry_path(card)
    rid, _ = provenance.start(path, resumable=False)
    dry_seeds = cfg.get("dry_seeds", DRY_SEEDS)
    rows, n_by = [], {}
    for ds in cfg["datasets"]:
        for seed in dry_seeds:
            t0 = time.perf_counter()
            u = fit_unit(ds, seed)
            J, C = u["problem"]["J"], u["problem"]["C"]
            rec = f218.dry_run([{"J": J, "C": C}])
            scr = v.resolution_screen(J, C)
            ex = scored(f"{card.lower()}_exact_{ds}", seed, u["tests"])
            key = "month_4" if ds == "ieee_cis" else "test"
            stored = stored_auprc(ds, seed)
            require_reproduces(ex[key]["auprc"], stored)
            if n_by.setdefault(ds, int(len(C))) != len(C):
                raise RuntimeError(f"{ds}: {len(C)} variables on seed {seed}, "
                                   f"{n_by[ds]} on another seed")
            rows.append({"unit": unit_name(ds, seed), "dataset": ds, "seed": seed,
                         "n_variables": int(len(C)), "n_learners": u["n_learners"],
                         "body_n_variables": rec[0].get("n_variables"),
                         "device_type": rec[0].get("device_type"),
                         "screen": {k: scr[k] for k in scr if k != "detail"},
                         "problem_sha256": device_store.problem_sha256((J, C)),
                         "exact": ex, "stored_proxy_auprc": stored,
                         "seconds": round(time.perf_counter() - t0, 1)})
            # reported here; the metered run enforces it (P2-A23 to P2-A25)
            print(rows[-1]["unit"], len(C), round(ex[key]["auprc"], 6), stored,
                  scr["pass"], rows[-1]["seconds"], flush=True)
    if len(rows) != len(cfg["datasets"]) * len(dry_seeds):
        raise RuntimeError(f"{len(rows)} dry-run units built")
    blk = block_quote(n_by)
    blk["cap_s"] = cfg["cap_s"]
    blk["screen_failures"] = [r["unit"] for r in rows if not r["screen"]["pass"]]
    doc = {"card": card, "sprint": cfg.get("sprint", 37), "phase": 2,
           "evidence_tag": "SIM",
           "metered_seconds": 0, "kind": "dry run", "device_type": DEVICE,
           "entry": f"experiments/phase2/PREREGISTRATION_AMENDMENTS.md {cfg['entry']}",
           "settings": SETTINGS, "config": cfg.get("config", CONFIG),
           "dry_seeds": list(dry_seeds),
           "rows": rows, "block": blk, "complete": True}
    return provenance.write_result(path, doc, __file__, list(dry_seeds), rid)


# -------------------------------------------------------------- metered
def send(card: str, unit: str, J, C, sha: str, n: int, client, on_submitted) -> dict:
    """One Dirac-3S call, ONE attempt, stored through device_store."""
    import device_store
    import f218_device as f218
    import metered_call as mc
    import run_dirac3s_verify as v
    f218.require_not_test()
    wrap, saved = device_store.saving(card, unit, DEVICE, sha,
                                      {"kind": "hamiltonian", "arrays": (J, C)})
    high = f218.price(n)["high_s"]

    def make_record(attempt):
        return mc.CallRecord(label=f"{card.lower()}_{unit}_a{attempt + 1}",
                             degree=2, n_variables=n,
                             n_samples=SETTINGS["num_samples"],
                             expected_seconds=high)
    t0 = time.perf_counter()
    with v._phase2_ledger(), eqc_submit.device(DEVICE, wrap=wrap):
        fit = eqc_submit.metered_fit(lambda: f218.make_model(J, C), None, None,
                                     make_record, client, max_attempts=1,
                                     zero_cost_is_unparsed=True)
    row = {"card": card, "unit": unit, "device_type": DEVICE, "evidence_tag": "HW",
           "job_id": fit["job_id"] or saved.get("job_id"),
           "metered_seconds": fit["metered_seconds"],
           "metered_seconds_parsed": fit["parsed"],
           "wall_seconds_including_queue": round(time.perf_counter() - t0, 1),
           "settings": SETTINGS, "problem_sha256": sha,
           "stored": f218.stored_path(saved.get("path"))}
    if fit["resp"] is None:
        row.update({"status": "failed", "error": fit["error"]})
        on_submitted(row)
        return row
    row["status"] = "submitted_reading"
    on_submitted(row)
    device_store.require_saved(saved)
    row["response"] = fit["resp"]
    return row


def held(sha: str | None) -> bool:
    """A unit whose send was started and never returned, or whose response
    was stored and never read into a row (a stopped process). The others
    go on; the block stays incomplete."""
    import device_store
    if sha is None:
        return False
    found = device_store.lookup(sha)
    return bool(found["intents"] or found["responses"])


def run_metered(card: str, make_client=None, balance=None) -> int:
    import f218_device as f218
    import provenance
    import run_dirac3s_verify as v
    cfg = require_card(card)
    dry = json.loads(dry_path(card).read_text(encoding="utf-8"))
    sha_dry = {r["unit"]: r["problem_sha256"] for r in dry["rows"]}
    client = (make_client or v._client)()
    f218.require_balance((balance or eqc_submit._balance_or_none)(client), cfg["cap_s"])
    out = out_path(card)
    run_id, _ = provenance.start(out)
    rows = json.loads(out.read_text(encoding="utf-8")).get("rows", []) if out.exists() else []
    unread = [r["unit"] for r in rows if r.get("status") == "submitted_reading"]
    if unread:
        raise SystemExit(f"REFUSING: {unread} were paid for but never read")
    done_units = {r["unit"] for r in rows}
    holds = {u for u in (unit_name(d, s) for d, s in units(card))
             if u not in done_units and held(sha_dry.get(u))}

    def save(complete=False):
        doc = {"card": card, "sprint": cfg.get("sprint", 37), "phase": 2,
               "evidence_tag": "HW", "device_type": DEVICE,
               "settings": SETTINGS, "config": cfg.get("config", CONFIG),
               "entry": f"experiments/phase2/PREREGISTRATION_AMENDMENTS.md {cfg['entry']}",
               "cap_s": cfg["cap_s"],
               "metered_seconds": round(sum(float(r.get("metered_seconds") or 0)
                                            for r in rows), 3),
               "rows": rows, "held_units": sorted(holds),
               "complete": complete}
        if complete and card == "F256":
            import f256_qci_note as f256
            doc["analysis"] = f256.device_analysis(rows)
        provenance.write_result(out, doc, __file__, list(SEEDS), run_id)

    for ds, seed in units(card):
        unit = unit_name(ds, seed)
        if any(r["unit"] == unit for r in rows):
            continue                                   # never pay twice
        if unit in holds:
            print(f"HELD {unit}: an intent or a response with no row; it is "
                  "not sent again without the team lead's re-approval",
                  flush=True)
            continue
        sent: dict = {}

        def solver(rec):
            J, C = rec["J"], rec["C"]
            require_same_problem(J, C, sha_dry.get(unit))
            sent["screen"] = screen_gate(cfg, v.resolution_screen(J, C))
            high = next_call_high_s(len(C), rows)
            f218.require_within_cap(committed_s(rows, len(holds), high), high,
                                    cfg["cap_s"])

            def on_submitted(row):
                if row not in rows:
                    rows.append(row)
                save()
            import device_store
            sha = device_store.problem_sha256((J, C))
            row = send(card, unit, J, C, sha, len(C), client, on_submitted)
            sent["row"] = row
            if row["status"] == "failed":
                raise RuntimeError(f"{unit} failed: {row.get('error')}")
            b = best_sample(J, C, row.pop("response"))
            ex = rec["w_exact"]
            row.update({"objective_best": b["objectives"][b["best"]],
                        "objective_exact": float(ex @ J @ ex + C @ ex),
                        "sample_objectives": b["objectives"],
                        "max_weight_gap_to_exact": float(np.abs(b["w"] - ex).max())})
            return b["w"]
        try:
            u = fit_unit(ds, seed, solver)
        except RuntimeError as exc:
            save()
            print(f"STOPPING at {unit}: {exc}; not retried", flush=True)
            return 1
        row = sent["row"]
        row.update({"dataset": ds, "seed": seed, "status": "ok",
                    "screen": sent["screen"],
                    "device": scored(f"{card.lower()}_device_{ds}", seed, u["tests"])})
        save()
        print(f"  {unit}: {row['metered_seconds']} s, job {row['job_id']}", flush=True)
    done = {r["unit"] for r in rows if r.get("status") == "ok"} == \
        {unit_name(d, s) for d, s in units(card)}
    if not done:
        print("REFUSING to mark complete: not every unit was read", flush=True)
    save(complete=done)
    if done:
        print("complete", flush=True)
    return 0 if done else 1


def analyze_f256() -> dict:
    """F256's reading over the units read so far, written into its own
    unfinished result. Sends nothing."""
    import f256_qci_note as f256
    import provenance
    out = out_path("F256")
    rid, _ = provenance.start(out)
    doc = json.loads(out.read_text(encoding="utf-8"))
    doc.pop("provenance", None)
    ok = [r for r in doc["rows"] if r.get("status") == "ok"]
    if len(ok) < 2:
        raise SystemExit("REFUSING: fewer than two units read")
    doc["analysis"] = {"seeds": [r["seed"] for r in ok],
                       **f256.device_analysis(ok)}
    provenance.write_result(out, doc, __file__, doc["analysis"]["seeds"], rid)
    return doc["analysis"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--card", required=True, choices=sorted(CARDS))
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--metered", action="store_true")
    g.add_argument("--analyze", action="store_true",
                   help="F256 only: the reading over the units read; sends nothing")
    a = ap.parse_args(argv)
    if a.analyze:
        if a.card != "F256":
            raise SystemExit("--analyze reads F256 only")
        print(json.dumps(analyze_f256()))
        return 0
    if a.dry_run:
        doc = dry_run(a.card)
        print(json.dumps(doc["block"]))
        return 0
    return run_metered(a.card)


if __name__ == "__main__":
    sys.exit(main())
