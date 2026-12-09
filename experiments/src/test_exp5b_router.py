"""Experiment 5b (F197, Sprint 36 Task G, #166): the router criterion with
P2-A3's measure. Stubbed scores only; no dataset, zero metered."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
sys.path.insert(0, str(ROOT / "experiments" / "phase2" / "src"))

import exp5_router as e5  # noqa: E402
import exp5b_router as e5b  # noqa: E402

SRC = ROOT / "experiments" / "phase2" / "src" / "exp5b_router.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()


def _data(n=4000, seed=0):
    rng = np.random.default_rng(seed)
    y = (rng.random(n) < 0.05).astype(int)
    seg = np.array(list("WCRHS"))[rng.integers(0, 5, n)]
    seg[np.flatnonzero(seg == "W")] = "C"            # W: no rows
    seg[:3] = "W"
    y[:3] = 0                                         # W: no positives
    return y, seg


def _stub(monkeypatch, y, perfect_champion=False):
    rng = np.random.default_rng(1)
    noise = {lane: rng.random(len(y)) for lane in
             (e5.CHAMPION, e5.REFERENCE, e5.PROXY)}
    noise[e5.REFERENCE] = noise[e5.CHAMPION]        # HGB: no edge

    def scores(lane, seed):
        s = 0.3 * y + noise[lane]
        if perfect_champion and lane == e5.CHAMPION:
            s = y + 0.0 * noise[lane]
        return y, s, {"path": lane, "sha256": "0"}
    monkeypatch.setattr(e5, "scores", scores)
    monkeypatch.setattr(e5, "SEEDS", (42, 43, 44))


def test_the_default_measure_is_still_recall():
    y, seg = _data()
    s = np.arange(len(y), dtype=float)
    r = e5.edges(y, s, s, seg == "C", 42, 1)
    assert "lane_recall" in r and r["edge"] == 0.0
    a = e5.edges(y, s, s, seg == "C", 42, 1, lambda *a: 0.5, "auprc")
    assert a["lane_auprc"] == 0.5


def test_a_segment_without_room_is_not_scored(monkeypatch):
    y, seg = _data()
    _stub(monkeypatch, y, perfect_champion=True)
    rooms = e5b.room(y, seg)
    assert rooms["C"]["room"] is False
    lane = {"C": {"per_seed": [{"edge": 0.5}], "criterion": {"accepted": True}}}
    assert e5b.not_scored(lane, rooms) == {
        "C": "saturated: the champion's AUPRC leaves no room"}
    assert e5b.accepted(lane, e5b.not_scored(lane, rooms)) == []


def test_a_segment_without_a_control_is_not_scored():
    rooms = {"W": {"room": True}, "C": {"room": True}}
    lane = {"W": {"per_seed": [{"edge": None}, {"edge": None}],
                  "criterion": {"accepted": False}},
            "C": {"per_seed": [{"edge": 0.1}],
                  "criterion": {"accepted": True}}}
    assert e5b.not_scored(lane, rooms) == {"W": "no feasible matched control"}
    assert e5b.accepted(lane, {"W": "x"}) == ["C"]


def test_mismatched_labels_write_nothing():
    e5b.require_aligned({"pass": True})
    with pytest.raises(SystemExit, match="REFUSING"):
        e5b.require_aligned({"pass": False, "mismatched": ["hgb/42"]})


def test_the_run_scores_every_lane_with_the_new_measure(monkeypatch):
    y, seg = _data()
    _stub(monkeypatch, y)
    monkeypatch.setattr(e5, "outcomes", lambda lanes: {"lanes": list(lanes)})
    doc = e5b.run(y, seg)
    assert doc["alignment"]["pass"] and "proxy" in doc
    assert "lane_auprc" in doc["proxy"]["C"]["per_seed"][0]
    assert "W" in doc["not_scored"] and "C" not in doc["not_scored"]
    assert doc["outcomes"]["lanes"] == [e5.CHAMPION, e5.REFERENCE, e5.PROXY]


def test_an_accepted_reference_stops_before_the_proxy(monkeypatch):
    y, seg = _data()
    _stub(monkeypatch, y)
    monkeypatch.setattr(e5, "outcomes", lambda lanes: {})
    monkeypatch.setattr(e5b, "accepted", lambda lane, skipped: ["C"])
    doc = e5b.run(y, seg)
    assert "proxy" not in doc and "HGB is accepted" in doc["stopped"]
    assert doc["label"] == "exploratory"


def test_a_fired_falsifier_labels_the_run_exploratory():
    lab, why = e5b.label(["S"])
    assert lab == "exploratory" and "falsifier fired" in why
    lab, why = e5b.label([])
    assert lab == "confirmatory" and "prediction held" in why


def test_an_incomplete_run_is_not_marked_complete(monkeypatch):
    monkeypatch.setattr(e5, "SEEDS", (42, 43))
    full = {s: {"per_seed": [{}, {}]} for s in e5.SEGMENTS}
    assert e5b.mark_complete({"reference": full, "proxy": full})["complete"]
    assert e5b.mark_complete({"reference": full, "stopped": "x"})["complete"]
    short = dict(full, S={"per_seed": [{}]})
    for doc in ({"reference": full, "proxy": short},
                {"reference": full},
                {"reference": {k: v for k, v in full.items() if k != "W"},
                 "stopped": "x"}):
        with pytest.raises(SystemExit, match="REFUSING: the run is not"):
            e5b.mark_complete(doc)
        assert "complete" not in doc


def test_a_rerun_replaces_only_with_a_stated_reason(monkeypatch):
    import provenance
    seen = []

    def start(path, **kw):
        seen.append(kw.get("replace"))
        raise SystemExit("stopped before any work")
    monkeypatch.setattr(provenance, "start", start)
    for argv, want in (([], None), (["--replace", "a stated reason"],
                                    "a stated reason")):
        with pytest.raises(SystemExit, match="stopped"):
            e5b.main(argv)
        assert seen[-1] == want


def test_each_rule_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("    return ap.parse_args(argv).replace\n",
             "    return \"a reason fixed in the module\"\n",
             "test_a_rerun_replaces_only_with_a_stated_reason",
             "a fixed replace reason"),
            ("        if not rooms[seg][\"room\"]:\n", "        if False:\n",
             "test_a_segment_without_room_is_not_scored",
             "a saturated segment scored"),
            ("        elif all(r[\"edge\"] is None for r in v[\"per_seed\"]):\n",
             "        elif False:\n",
             "test_a_segment_without_a_control_is_not_scored",
             "W scored"),
            ("    if not alignment[\"pass\"]:\n", "    if False:\n",
             "test_mismatched_labels_write_nothing",
             "mismatched labels written"),
            ("    if hit:\n", "    if False:\n",
             "test_an_accepted_reference_stops_before_the_proxy",
             "the proxy scored past an accepted reference"),
            ("    if gaps:\n        raise SystemExit(f\"REFUSING: the run is not",
             "    if False:\n        raise SystemExit(f\"REFUSING: the run is not",
             "test_an_incomplete_run_is_not_marked_complete",
             "an incomplete run marked complete"),
            ("    if accepted_segments:\n        return (\"exploratory\",",
             "    if False:\n        return (\"exploratory\",",
             "test_a_fired_falsifier_labels_the_run_exploratory",
             "a fired falsifier labeled confirmatory")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda: run_pytest(f"{THIS}::{node}", ROOT), label)
