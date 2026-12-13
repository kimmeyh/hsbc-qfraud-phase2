"""F229 (Sprint 36 Task B, #161): the dynamic range of every problem in the
device store, against the 23 dB QCi says the device is designed for.

Learning question (card F229, Sprint 35 retrospective i7): were any of our
device problems outside that range? If yes, F218's form is checked first
and the earlier results carry the note; if no, range is ruled out as a
cause. Sources (EvidenceBasedDB): `dirac3-portfolio-optimal-dynamic-range-23db`
(low) and `dirac3-portfolio-dynamic-range-definition` (high).

The range is the library's: 10 log10(max |coefficient| / min nonzero
|coefficient|) over J and C together (`ClassifierBase.get_dynamic_range`;
`dynamic_range_db` here is the same formula, for problems that are not a
classifier, such as F223's integer form). It is NOT the device's
resolution: F104's gate (`device_resolution.resolution_gate`) asks whether
coefficient DIFFERENCES reach the 200:1 step, and a problem can pass the
range and fail the gate (B1, 4.8 dB). Both are read before a run.

Every runner that sent a problem recorded its range at send time. This
module reads those records, matched to each stored response by job id; it
rebuilds nothing. A stored response with no recorded range is listed with
the reason, never filled in.

    <venv python> experiments/phase2/src/f229_dynamic_range.py

Zero metered seconds. Writes `experiments/phase2/results/f229_dynamic_range.json`
through `provenance.write_result`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

OUT = ROOT / "experiments" / "phase2" / "results" / "f229_dynamic_range.json"
# The result must range every stored problem (its test), so each device run
# that adds a stored response is followed by a regeneration that replaces
# the recorded result. Its reason is given for that run (`--replace
# "<reason>"`), never fixed in the module, so a rerun with no new responses
# is refused (PR 170 review).
STORE = ROOT / "experiments" / "phase2" / "results" / "device_samples"
LONG_RUN = False                 # seconds; reads files only
DESIGN_DB = 23.0                 # QCi: the device is designed for under 23 dB
RECORDS = (                      # the result files that recorded each send
    "experiments/results/b4_hardware.json",
    "experiments/results/b5_hardware.json",
    "experiments/phase2/results/f142_dirac3s_verify.json",
    "experiments/phase2/results/f95_schedule4.json",
    "experiments/phase2/results/f155_variable_ceiling.json",
)


# Dry runs that record each unit's range beside its problem hash; the
# metered runs refuse any problem whose hash differs from the dry run's
# (f161_b4_device.require_same_problem), so a stored response is matched
# by its `problem_sha256` (Sprint 37: F161 and F143 store no arrays).
DRY_RUNS = (
    "experiments/phase2/results/f161_b4_device_dry_run.json",
    "experiments/phase2/results/f143_b4_device_dry_run.json",
)


def dynamic_range_db(J, C) -> float:
    """The library's figure for any (J, C)."""
    a = np.abs(np.concatenate([np.ravel(np.asarray(J, dtype=float)),
                               np.ravel(np.asarray(C, dtype=float))]))
    nz = a[a > 0]
    if nz.size == 0:
        raise ValueError("every coefficient is zero; the range is undefined")
    return float(10.0 * np.log10(nz.max() / nz.min()))


def _ranges(o):
    """Each `dynamic_range_db` in a row, at any depth."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "dynamic_range_db":
                yield v
            else:
                yield from _ranges(v)
    elif isinstance(o, list):
        for v in o:
            yield from _ranges(v)


def recorded(records=RECORDS, root: Path = ROOT) -> dict:
    """job id -> {range, source}; refuses a job recorded twice with two
    different ranges, or one row holding two."""
    out: dict = {}
    for rel in records:
        doc = json.loads((root / rel).read_text(encoding="utf-8"))
        for row in doc.get("rows", []):
            job = row.get("job_id")
            vals = {float(v) for v in _ranges(row) if v is not None}
            if not job or not vals:
                continue
            require_one_range(job, vals)
            v = vals.pop()
            if job in out and out[job]["dynamic_range_db"] != v:
                raise RuntimeError(f"job {job} is recorded with two ranges")
            out.setdefault(job, {"dynamic_range_db": v, "source": rel})
    return out


def by_problem(dry_runs=DRY_RUNS, root: Path = ROOT) -> dict:
    """problem hash -> {range, source} from the dry runs; refuses a hash
    recorded with two different ranges."""
    out: dict = {}
    for rel in dry_runs:
        doc = json.loads((root / rel).read_text(encoding="utf-8"))
        for row in doc.get("rows", []):
            sha, v = row.get("hamiltonian_sha256"), row.get("dynamic_range_db")
            if not sha or v is None:
                continue
            if sha in out and out[sha]["dynamic_range_db"] != float(v):
                raise RuntimeError(f"problem {sha[:12]} is recorded with two ranges")
            out.setdefault(sha, {"dynamic_range_db": float(v), "source": rel})
    return out


def require_one_range(job: str, vals: set) -> None:
    if len(vals) != 1:
        raise RuntimeError(f"job {job}'s row holds {len(vals)} different "
                           "ranges; which one was sent is not known")


def stored(store: Path = STORE) -> list[dict]:
    """Each stored response (intents excluded): file, job id, card, unit."""
    out = []
    for f in sorted(store.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        require_job_id(f.name, d)
        out.append({"file": f.name, "job_id": d["job_id"],
                    "card": d.get("card") or d.get("block"),
                    "unit": d.get("unit") or
                    f"{d.get('dataset')}_{d.get('protocol')}_{d.get('seed')}",
                    "device_type": d.get("device_type"),  # None: Phase 1 file
                    "seed": problem_seed(d),
                    "arrays_file": d.get("arrays_file"),
                    "problem_sha256": d.get("problem_sha256")})
    return out


def problem_seed(d: dict):
    """The seed the stored problem was built with, where it says: the
    file's own `seed`, its problem declaration's, or a unit named
    `<name>_<seed>`; None when none of these gives one."""
    for v in (d.get("seed"), (d.get("problem") or {}).get("seed")):
        if isinstance(v, int):
            return v
    tail = str(d.get("unit", "")).rsplit("_", 1)[-1]
    return int(tail) if tail.isdigit() and len(tail) == 2 else None


def require_job_id(name: str, d: dict) -> None:
    if not d.get("job_id"):
        raise RuntimeError(f"{name} has no job id; it cannot be matched")


def from_arrays(arrays_file, store: Path = STORE) -> dict | None:
    """The range of a problem whose (J, C) device_store saved beside its
    response (F218 on), when no send-time record holds it (Sprint 36:
    F218's runner records the arrays, not the range)."""
    if not arrays_file:
        return None
    z = np.load(store / arrays_file)
    if len(z.files) != 2:
        raise RuntimeError(f"REFUSING: {arrays_file} holds {len(z.files)} "
                           "arrays, not (J, C); its range is not computed")
    return {"dynamic_range_db": dynamic_range_db(z["arr_0"], z["arr_1"]),
            "source": f"device_samples/{arrays_file} (the stored problem "
                      "arrays)"}


def rows(stored_rows, rec, design_db: float = DESIGN_DB,
         store: Path = STORE, problems: dict | None = None) -> list[dict]:
    out = []
    problems = problems or {}
    for s in stored_rows:
        r = dict(s)
        hit = (rec.get(s["job_id"]) or from_arrays(s.get("arrays_file"), store)
               or problems.get(s.get("problem_sha256")))
        if hit is None:
            r.update(dynamic_range_db=None, over_design=None,
                     reason="no range recorded for this job id in "
                            + ", ".join(RECORDS))
        else:
            r.update(dynamic_range_db=hit["dynamic_range_db"],
                     source=hit["source"],
                     over_design=hit["dynamic_range_db"] > design_db)
        out.append(r)
    return out


def summary(rs, design_db: float = DESIGN_DB) -> dict:
    by: dict = {}
    for r in rs:
        if r["dynamic_range_db"] is None:
            continue
        b = by.setdefault(r["card"], [])
        b.append(r["dynamic_range_db"])
    return {"design_db": design_db,
            "n_stored": len(rs),
            "n_with_range": sum(r["dynamic_range_db"] is not None for r in rs),
            "n_over_design": sum(bool(r["over_design"]) for r in rs),
            "unranged": [r["file"] for r in rs if r["dynamic_range_db"] is None],
            "by_card": {k: {"n": len(v), "min_db": min(v), "max_db": max(v),
                            "n_over_design": sum(x > design_db for x in v)}
                        for k, v in sorted(by.items())}}


def result_doc(rs) -> dict:
    return {"card": "F229", "sprint": 36, "phase": 2, "evidence_tag": "READ",
            "metered_seconds": 0,
            "about": "the dynamic range of each problem in the device store, "
                     "from the range each runner recorded at send time, "
                     "matched by job id",
            "definition": "10 log10(max |coefficient| / min nonzero "
                          "|coefficient|) over J and C "
                          "(ClassifierBase.get_dynamic_range)",
            "not_resolution": "a range under 23 dB does not mean the device "
                              "resolves the problem; F104's gate "
                              "(device_resolution.resolution_gate) is that "
                              "test",
            "records": list(RECORDS), "dry_runs": list(DRY_RUNS), "rows": rs, "summary": summary(rs)}


def replace_reason(argv) -> str | None:
    """The reason to replace a recorded result, from `--replace`, or None."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    return ap.parse_args(argv).replace


def run(argv=None) -> None:
    import provenance
    reason = replace_reason(sys.argv[1:] if argv is None else argv)
    rid, _ = provenance.start(OUT, resumable=False, replace=reason)
    rs = rows(stored(), recorded(), problems=by_problem())
    doc = result_doc(rs)
    seeds = sorted({r["seed"] for r in rs if r["seed"] is not None})
    provenance.write_result(OUT, doc, __file__, seeds, rid,   # read, not drawn
                            replace=reason)
    print(json.dumps(doc["summary"], indent=1))


if __name__ == "__main__":
    run()
