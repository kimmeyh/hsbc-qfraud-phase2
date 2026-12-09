"""Experiment 5b (F197, Sprint 36 Task G, #166): Experiment 5's router
criterion with the measure of amendment P2-A3.

The entry is P2-A3 in `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`;
its saturation check is P2-A5 (`f197_saturation.json`). Everything is
Experiment 5's (`exp5_router.py`: F174's stored month-4 scores, seeds
42-51, the matched control, the downsizing, the criterion) except the
measure: the in-segment edge is a lane's average precision (AUPRC) within
the segment minus the champion's (`f197_saturation.segment_auprc`).

Learning question (P2-A10): does a measure with room above the champion
show any segment where the proxy beats it by more than a random segment
does? Yes would re-open routing for that segment; no closes Experiment 5
on a measure that could have shown an edge, which Experiment 5's could not.

Order: the alignment check; the saturation check (a segment without room
for the champion is reported and not scored); the classical reference
(HGB in the proxy's place, stopping if HGB is accepted anywhere); the
proxy. A segment with no feasible control (W) is reported as not scored.

    <venv python> experiments/phase2/src/exp5b_router.py

Zero metered seconds. Writes `experiments/phase2/results/exp5b_router.json`.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "src"))

import exp5_router as e5  # noqa: E402
import f197_saturation as sat  # noqa: E402

LONG_RUN = False                 # stored scores only; a few minutes
OUT = ROOT / "experiments" / "phase2" / "results" / "exp5b_router.json"
# A recorded result is replaced only with a reason stated for that run
# (`--replace "<reason>"`), never by a reason fixed in the module: a fixed
# reason left the refusal open for every later rerun (PR 170 review). The
# Sprint 36 D5 relabel (the first run, 031c2fc, was labeled confirmatory
# although P2-A3's falsifier fired) was run with its reason in the module.
NAME = "auprc"


def room(y, seg_col) -> dict:
    """P2-A3's saturation check, per segment: the champion's AUPRC within
    it on every seed, and whether the minimum edge has room."""
    out = {}
    for seg in e5.SEGMENTS:
        idx = np.flatnonzero(seg_col == seg)
        a = [sat.segment_auprc(y, e5.scores(e5.CHAMPION, s)[1], idx)
             for s in e5.SEEDS]
        finite = [v for v in a if np.isfinite(v)]
        out[seg] = {"champion_auprc_max": max(finite) if finite else None,
                    "room": bool(all(sat.has_room(v) for v in a))}
    return out


def not_scored(lane: dict, rooms: dict) -> dict:
    """Each segment that is not scored, with the reason: no room for the
    champion (P2-A3), or no feasible control on any seed (W)."""
    out = {}
    for seg, v in lane.items():
        if not rooms[seg]["room"]:
            out[seg] = "saturated: the champion's AUPRC leaves no room"
        elif all(r["edge"] is None for r in v["per_seed"]):
            out[seg] = "no feasible matched control"
    return out


def accepted(lane: dict, skipped: dict) -> list[str]:
    return [s for s, v in lane.items()
            if s not in skipped and v["criterion"]["accepted"]]


def require_aligned(alignment: dict) -> None:
    if not alignment["pass"]:
        raise SystemExit("REFUSING: the stored labels do not match the "
                         f"rebuilt month 4; nothing written: {alignment}")


def run(y=None, seg_col=None) -> dict:
    if y is None:
        y, seg_col = e5.month4_segments()
    doc = {"card": "F197", "experiment": "5b", "sprint": 36, "phase": 2,
           "evidence_tag": "SIM", "metered_seconds": 0,
           "entry": "experiments/phase2/PREREGISTRATION_AMENDMENTS.md P2-A3",
           "measure": "average precision within the segment, lane minus "
                      "champion (sklearn average_precision_score)",
           "scores": "experiments/phase2/predictions/f174_{lane}_{seed}.npz",
           "segments": {s: int((seg_col == s).sum()) for s in e5.SEGMENTS},
           "champion": e5.CHAMPION, "seeds": list(e5.SEEDS),
           "min_edge": e5.MIN_EDGE, "alpha_each": e5.ALPHA,
           "draws": e5.DRAWS}
    doc["alignment"] = e5.aligned(y)
    require_aligned(doc["alignment"])
    doc["saturation"] = room(y, seg_col)
    doc["reference"] = e5.lane_result(e5.REFERENCE, y, seg_col,
                                      sat.segment_auprc, NAME)
    skipped = not_scored(doc["reference"], doc["saturation"])
    doc["not_scored"] = skipped
    hit = accepted(doc["reference"], skipped)
    if hit:
        doc["stopped"] = (f"HGB is accepted on {hit}: the criterion cannot "
                          "tell a model difference from a routing effect "
                          "there; a redesign is written as a decision "
                          "before the proxy's figures are computed")
        doc["outcomes"] = e5.outcomes((e5.CHAMPION, e5.REFERENCE))
        doc["label"] = "exploratory"
        return doc
    doc["proxy"] = e5.lane_result(e5.PROXY, y, seg_col, sat.segment_auprc,
                                  NAME)
    doc["accepted_segments"] = accepted(doc["proxy"], skipped)
    doc["outcomes"] = e5.outcomes((e5.CHAMPION, e5.REFERENCE, e5.PROXY))
    doc["label"], doc["label_reason"] = label(doc["accepted_segments"])
    return doc


def label(accepted_segments: list) -> tuple[str, str]:
    """P2-A3 predicted no accepted segment, so any acceptance fires its
    falsifier, and a fired falsifier labels the run exploratory (CLAUDE.md;
    Sprint 36 D5 option 1). An exploratory result is not claimed as
    evidence of benefit until a held-out check (F238) confirms it."""
    if accepted_segments:
        return ("exploratory",
                f"P2-A3's falsifier fired: accepted on {accepted_segments}; "
                "not evidence of benefit until a held-out check (F238)")
    return "confirmatory", "P2-A3's prediction held: no segment accepted"


def mark_complete(doc: dict) -> dict:
    """Mark the run complete only if every lane it scored holds every
    segment and every seed (Sprint 31 i2)."""
    lanes = ["reference"] + ([] if "stopped" in doc else ["proxy"])
    gaps = [f"{lane}/{s}" for lane in lanes for s in e5.SEGMENTS
            if len(doc.get(lane, {}).get(s, {}).get("per_seed", []))
            != len(e5.SEEDS)]
    if gaps:
        raise SystemExit(f"REFUSING: the run is not complete, missing "
                         f"segments or seeds in {gaps}; nothing written")
    doc["complete"] = True
    return doc


def replace_reason(argv) -> str | None:
    """The reason to replace a recorded result, from `--replace`, or None."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", default=None)
    return ap.parse_args(argv).replace


def main(argv=None) -> int:
    import provenance
    reason = replace_reason(sys.argv[1:] if argv is None else argv)
    rid, _ = provenance.start(OUT, resumable=False, replace=reason)
    doc = mark_complete(run())
    provenance.write_result(OUT, doc, __file__, list(e5.SEEDS), rid,
                            replace=reason)
    print({k: doc.get(k) for k in ("not_scored", "stopped",
                                   "accepted_segments")})
    print("complete", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
