"""F205, F204 and F206 (Sprint 37 Tasks B, L and M): the refusals, the
capture of the proxy lane's own problem and the reading of the device's
samples in `f157_device_lanes.py`; each refusal with a red proof. Nothing
here sends: a metered call from a test process is refused."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "phase2" / "src" / "f157_device_lanes.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(SRC.parent))

import f157_device_lanes as lanes  # noqa: E402


def test_an_unknown_card_is_refused():
    with pytest.raises(RuntimeError, match="is not one of"):
        lanes.require_card("F999")


def test_a_different_problem_is_refused():
    J, C = np.eye(2), np.ones(2)
    import device_store
    lanes.require_same_problem(J, C, device_store.problem_sha256((J, C)))
    lanes.require_same_problem(J, C, None)
    with pytest.raises(RuntimeError, match="is not the dry run"):
        lanes.require_same_problem(J, C, "0" * 64)


def test_a_failed_screen_is_refused():
    lanes.require_screen({"pass": True})
    with pytest.raises(RuntimeError, match="resolution screen fails"):
        lanes.require_screen({"pass": False})


def test_a_problem_that_does_not_reproduce_the_lane_is_refused():
    lanes.require_reproduces(0.5, 0.5)
    with pytest.raises(RuntimeError, match="not the lane's problem"):
        lanes.require_reproduces(0.5, 0.5001)


def test_the_capture_records_the_lane_problem_and_returns_exact():
    import qubo_proxy as qp
    rng = np.random.default_rng(0)
    H = rng.choice([-1.0, 1.0], size=(4, 50))
    y = rng.choice([-1, 1], size=50)
    lam = qp.LAMBDA_MULT * len(y)
    store: list = []
    with lanes.capturing(store):
        w = qp.solve_simplex_qp(H, y, lam)
    J, C = qp.hamiltonian(H, y, lam)
    assert len(store) == 1
    assert np.allclose(store[0]["J"], J / 50) and np.allclose(store[0]["C"], C / 50)
    assert np.allclose(w, store[0]["w_exact"])
    assert qp.solve_simplex_qp.__name__ == "solve_simplex_qp"   # restored


def test_the_capture_returns_the_solver_weights():
    import qubo_proxy as qp
    rng = np.random.default_rng(1)
    H = rng.choice([-1.0, 1.0], size=(3, 20))
    y = rng.choice([-1, 1], size=20)
    with lanes.capturing([], solver=lambda rec: np.array([1.0, 0.0, 0.0])):
        w = qp.solve_simplex_qp(H, y, 40.0)
    assert np.allclose(w, [1.0, 0.0, 0.0])


def test_the_best_sample_is_projected_and_lowest():
    J = np.array([[2.0, 0.0], [0.0, 1.0]])
    C = np.array([0.0, 0.0])
    resp = {"results": {"solutions": [[0.5, 0.5], [0.2, 0.8], [-0.1, 1.1]]}}
    b = lanes.best_sample(J, C, resp)
    assert np.isclose(b["w"].sum(), 1.0) and (b["w"] >= 0).all()
    assert b["objectives"][b["best"]] == min(b["objectives"])


def test_a_response_with_no_samples_is_refused():
    with pytest.raises(RuntimeError, match="no samples"):
        lanes.best_sample(np.eye(2), np.ones(2), {"results": {"solutions": []}})


def test_the_block_quote_counts_every_seed():
    b = lanes.block_quote({"ulb": 833})
    assert b["calls"] == len(lanes.SEEDS)
    assert b["quote_low_s"] <= b["quote_high_s"]


def _admitted(n_by_dataset: dict, cap: float) -> int:
    """Calls the metered cap check admits when each costs its high figure."""
    rows: list = []
    for n in n_by_dataset.values():
        for _ in lanes.SEEDS:
            high = lanes.next_call_high_s(n, rows)
            if lanes.committed_s(rows, 0, high) + high > cap:
                return len(rows)
            rows.append({"metered_seconds": lanes.gate_high_s(n)})
    return len(rows)


@pytest.mark.parametrize("sizes", [
    pytest.param({"ulb": 435}, id="one"),
    pytest.param({"ulb": 435, "ieee_cis": 833}, id="two"),
    pytest.param({"ieee_cis": 833, "ulb": 435}, id="reversed")])
def test_the_blocks_cap_admits_every_call(sizes):
    """PR 173 and PR 194 reviews: the approved block and the cap check used
    different figures. The real check is replayed at the block's cap."""
    b = lanes.block_quote(sizes)
    assert _admitted(sizes, b["cap_admitting_every_call_s"]) == b["calls"]


def test_a_cap_a_second_lower_stops_before_the_last_call():
    b = lanes.block_quote({"ulb": 435})
    assert _admitted({"ulb": 435}, b["cap_admitting_every_call_s"] - 1) == \
        b["calls"] - 1


def test_no_call_is_priced_below_the_dearest_on_record():
    """The recorded device results at these settings hold the figure."""
    import json
    seen = []
    for p in sorted(lanes.RESULTS.glob("f*_device.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        if doc.get("settings") == lanes.SETTINGS:
            seen += [r["metered_seconds"] for r in doc["rows"]]
    assert seen and lanes.DEAREST_RECORDED_S == max(seen)
    assert lanes.gate_high_s(91) == lanes.DEAREST_RECORDED_S


@pytest.mark.parametrize("found, want", [
    pytest.param({"intents": ["x"], "responses": []}, True, id="intent"),
    pytest.param({"intents": [], "responses": ["x"]}, True, id="response"),
    pytest.param({"intents": [], "responses": []}, False, id="neither")])
def test_a_unit_with_an_intent_or_a_response_is_held(monkeypatch, found, want):
    import device_store
    monkeypatch.setattr(device_store, "lookup", lambda sha: found)
    assert lanes.held("a") is want


def test_the_block_figures_can_fail():
    _proof("cap = sum(dear) - min(dear) + COST_MARGIN * max(dear)",
           "cap = sum(dear)", "test_the_blocks_cap_admits_every_call",
           "a cap the check does not admit")
    _proof('return max(float(f218.price(n)["high_s"]), DEAREST_RECORDED_S)',
           'return float(f218.price(n)["high_s"])',
           "test_no_call_is_priced_below_the_dearest_on_record",
           "a price below a recorded cost")
    for old, new, case in (
            ('found["intents"] or found["responses"]', 'found["responses"]',
             "intent"),
            ('found["intents"] or found["responses"]', 'found["intents"]',
             "response")):
        _proof(old, new, "test_a_unit_with_an_intent_or_a_response_is_held"
               f"[{case}]", f"a unit with an {case} was not held")
    _proof("    return 0 if done else 1", "    return 0",
           "test_a_started_send_is_held_and_the_block_stays_incomplete",
           "an incomplete block exited 0")
    _proof('"held_units": sorted(holds)', '"held_units": []',
           "test_a_started_send_is_held_and_the_block_stays_incomplete",
           "a held unit missing from the result")


def test_the_cap_check_uses_the_gate_figure(tmp_path, monkeypatch):
    import f218_device as f218
    import run_dirac3s_verify as v
    _metered_stubs(tmp_path, monkeypatch, [])
    monkeypatch.setattr(v, "resolution_screen", lambda J, C: {"pass": True})
    monkeypatch.setattr(lanes, "gate_high_s", lambda n: 123.0)
    seen: list = []

    def cap(spent, high, cap_s):
        seen.append(high)
        raise RuntimeError("stop here")
    monkeypatch.setattr(f218, "require_within_cap", cap)

    def fit_unit(ds, seed, solver=None):
        solver({"J": np.eye(2), "C": np.ones(2), "w_exact": np.array([0.5, 0.5])})
    monkeypatch.setattr(lanes, "fit_unit", fit_unit)
    lanes.run_metered("F204", make_client=lambda: None, balance=lambda c: 1e6)
    assert seen == [123.0]


def test_the_next_call_is_priced_from_the_block_when_that_is_dearer():
    """F256, 2026-12-30: calls cost 39 and 42 s against a price of 26.5."""
    price = lanes.gate_high_s(435)
    assert lanes.next_call_high_s(435, []) == price
    assert lanes.next_call_high_s(435, [{"metered_seconds": 1.0}]) == price
    rows = [{"metered_seconds": 39.0}, {"metered_seconds": 42.0}]
    assert np.isclose(lanes.next_call_high_s(435, rows), 54.6)


def test_a_started_send_is_held_and_the_block_stays_incomplete(
        tmp_path, monkeypatch, capsys):
    import device_store
    written: list = []
    _metered_stubs(tmp_path, monkeypatch, [], written)
    lanes.dry_path("F204").write_text(
        '{"rows": [{"unit": "ulb_42", "problem_sha256": "a"}]}',
        encoding="utf-8")
    monkeypatch.setattr(device_store, "lookup", lambda sha: {
        "responses": [], "intents": ["x"], "unreadable": []})

    def fit_unit(*a, **k):
        raise AssertionError("a held unit was fitted for a send")
    monkeypatch.setattr(lanes, "fit_unit", fit_unit)
    assert lanes.run_metered("F204", make_client=lambda: None,
                             balance=lambda c: 1e6) == 1
    out = capsys.readouterr().out
    assert "HELD ulb_42" in out and "REFUSING to mark complete" in out
    assert written[-1]["held_units"] == ["ulb_42"]


def test_the_cap_counts_unread_costs_and_held_units():
    """Code review, 2026-12-30: a call whose cost was not read counted as
    10 s, and a held unit as nothing."""
    read = {"metered_seconds": 40.0, "metered_seconds_parsed": True}
    unread = {"metered_seconds": 10.0, "metered_seconds_parsed": False}
    assert lanes.committed_s([read], 0, 52.0) == 40.0
    assert lanes.committed_s([read, unread], 0, 52.0) == 92.0
    assert lanes.committed_s([read], 2, 52.0) == 144.0


def test_the_cap_check_is_given_the_held_units(tmp_path, monkeypatch):
    import device_store
    import f218_device as f218
    import run_dirac3s_verify as v
    _metered_stubs(tmp_path, monkeypatch, [])
    monkeypatch.setattr(lanes, "units", lambda c: [("ulb", 42), ("ulb", 43)])
    lanes.dry_path("F204").write_text(
        '{"rows": [{"unit": "ulb_42", "problem_sha256": "a"}]}',
        encoding="utf-8")
    monkeypatch.setattr(device_store, "lookup", lambda sha: {
        "responses": [], "intents": ["x"], "unreadable": []})
    monkeypatch.setattr(v, "resolution_screen", lambda J, C: {"pass": True})
    monkeypatch.setattr(lanes, "gate_high_s", lambda n: 50.0)
    seen: list = []

    def cap(spent, high, cap_s):
        seen.append((spent, high))
        raise RuntimeError("stop here")
    monkeypatch.setattr(f218, "require_within_cap", cap)
    monkeypatch.setattr(lanes, "fit_unit", lambda ds, seed, solver=None: solver(
        {"J": np.eye(2), "C": np.ones(2), "w_exact": np.array([0.5, 0.5])}))
    lanes.run_metered("F204", make_client=lambda: None, balance=lambda c: 1e6)
    assert seen == [(50.0, 50.0)]


def test_the_committed_cost_can_fail():
    _proof('total += s if r.get("metered_seconds_parsed", True) else max(s, high)',
           "total += s", "test_the_cap_counts_unread_costs_and_held_units",
           "an unread cost counted at its nominal figure")
    _proof("    total = n_held * high", "    total = 0.0",
           "test_the_cap_counts_unread_costs_and_held_units",
           "a held unit counted as free")
    _proof("committed_s(rows, len(holds), high)", "committed_s(rows, 0, high)",
           "test_the_cap_check_is_given_the_held_units",
           "held units not given to the cap check")


def test_analyze_needs_two_units_and_reads_f256_only(tmp_path, monkeypatch):
    import provenance
    out = tmp_path / "out.json"
    out.write_text('{"rows": [{"status": "ok"}]}', encoding="utf-8")
    monkeypatch.setattr(lanes, "out_path", lambda card: out)
    monkeypatch.setattr(provenance, "start", lambda p: ("0" * 32, True))
    with pytest.raises(SystemExit, match="fewer than two"):
        lanes.analyze_f256()
    with pytest.raises(SystemExit, match="F256 only"):
        lanes.main(["--card", "F204", "--analyze"])


def test_the_hold_can_fail():
    _proof("        if unit in holds:", "        if False:",
           "test_a_started_send_is_held_and_the_block_stays_incomplete",
           "a started send was repeated")


def test_the_block_price_rule_can_fail():
    _proof("return max([gate_high_s(n)] + [COST_MARGIN * s for s in seen])",
           "return gate_high_s(n)",
           "test_the_next_call_is_priced_from_the_block_when_that_is_dearer",
           "a dearer block still priced from the line")


def test_the_gate_figure_rule_can_fail():
    _proof("            high = next_call_high_s(len(C), rows)",
           "            high = 1.0",
           "test_the_cap_check_uses_the_gate_figure", "gate figure not used")


def test_a_send_from_a_test_process_is_refused():
    with pytest.raises(RuntimeError, match="REFUSING"):
        lanes.send("F204", "ulb_42", np.eye(2), np.ones(2), "x", 2, None,
                   lambda row: None)


def _proof(old: str, new: str, test: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{test}", ROOT), label)


def test_the_problem_refusal_can_fail():
    _proof("    if sha != sha_dry:", "    if False:",
           "test_a_different_problem_is_refused", "a different problem sent")


def test_the_screen_refusal_can_fail():
    _proof('    if not screen.get("pass"):', "    if False:",
           "test_a_failed_screen_is_refused", "a failed screen sent")


def test_the_reproduce_refusal_can_fail():
    _proof("    if not abs(exact - stored) <= tol:", "    if False:",
           "test_a_problem_that_does_not_reproduce_the_lane_is_refused",
           "a problem that is not the lane's accepted")


def test_f204_and_f256_report_the_screen_and_the_others_enforce_it():
    """P2-A29: F204 sends a unit that fails the screen and stores the
    screen; F205 and F206 still refuse it; an unnamed rule is refused."""
    bad = {"pass": False}
    for card in ("F204", "F256"):          # F256: P2-A39's supplement
        assert lanes.screen_gate(lanes.CARDS[card], bad) is bad
    for card in ("F205", "F206"):
        with pytest.raises(RuntimeError, match="screen fails"):
            lanes.screen_gate(lanes.CARDS[card], bad)
    with pytest.raises(RuntimeError, match="neither"):
        lanes.screen_gate({}, bad)


def test_the_f256_block_is_the_approved_one():
    """Sprint 38 D4 option 1: ten calls, cap 300 s, and every problem
    built and hashed by the dry run, so none is sent unchecked."""
    cfg = lanes.CARDS["F256"]
    assert lanes.units("F256") == [("ulb_note", s) for s in range(42, 52)]
    assert cfg["cap_s"] == 300.0
    assert tuple(cfg["dry_seeds"]) == lanes.SEEDS


def test_the_note_lane_reads_its_own_stored_row():
    import f256_qci_note as f256
    import json
    rows = json.loads(f256.OUT.read_text(encoding="utf-8"))["rows"]
    want = next(r for r in rows if r["seed"] == 42 and r["reading"] == "a")
    assert lanes.stored_auprc("ulb_note", 42) == \
        want["lanes"]["qboost_lg"]["real_rate"]["auprc"]
    with pytest.raises(RuntimeError, match="no stored proxy row"):
        lanes.stored_auprc("ulb_note", 7)


def test_the_screen_rule_can_fail():
    _proof('    if mode == "enforce":', "    if False:",
           "test_f204_and_f256_report_the_screen_and_the_others_enforce_it",
           "an enforcing card sent a unit that fails the screen")


# ------------------------------------------------ the run paths' refusals
# Each test below reaches one refusal inside `stored_auprc`, `ieee_fold`,
# `fit_unit`, `best_sample`, `block_quote`, `dry_run` or `run_metered`,
# with the data loaders, the fits, provenance and the sends replaced by
# small stand-ins: nothing is read from the raw data, nothing is sent and
# nothing is written in the repository.
class _LyingTuple(tuple):
    """Iterates its items but reports one more: a count check that compares
    the loop's output with `len()` of the same object then fails."""

    def __len__(self):
        return super().__len__() + 1


def _no_writes(monkeypatch, written=None):
    import provenance
    monkeypatch.setattr(provenance, "start", lambda *a, **k: ("rid", False))

    def write_result(path, doc, *a, **k):
        if written is not None:
            written.append(doc)
        return doc
    monkeypatch.setattr(provenance, "write_result", write_result)


def test_a_unit_with_no_stored_proxy_row_is_refused(tmp_path, monkeypatch):
    (tmp_path / "f166_ulb_algorithms.json").write_text('{"rows": []}', encoding="utf-8")
    monkeypatch.setattr(lanes, "RESULTS", tmp_path)
    with pytest.raises(RuntimeError, match="no stored proxy row for ulb seed 42"):
        lanes.stored_auprc("ulb", 42)


def test_training_months_reaching_the_scored_months_are_refused(monkeypatch):
    import pandas as pd
    import data as dmod
    import ieee_loader
    import ieee_splits
    df = pd.DataFrame({"x": range(6)})
    monkeypatch.setattr(lanes, "_IEEE", None)
    monkeypatch.setattr(lanes, "IEEE_MONTHS", (2, 3))
    monkeypatch.setattr(dmod, "load_ieee_cis_train", lambda: df)
    monkeypatch.setattr(ieee_loader, "dedupe_ieee", lambda d: (d, None))
    monkeypatch.setattr(ieee_splits, "month_of", lambda d: pd.Series(range(6), index=d.index))
    with pytest.raises(RuntimeError, match="training months reach the scored months"):
        lanes.ieee_fold()


def test_a_fit_that_captures_no_solve_is_refused(monkeypatch):
    import f166_ulb_algorithms as f166
    y = np.array([0, 1])
    monkeypatch.setattr(f166, "parallel_ok", lambda: False)
    monkeypatch.setattr(f166, "fit_proxy", lambda *a, **k: {
        "yte": y, "p_te": y, "yva": y, "p_va": y})
    with pytest.raises(RuntimeError, match="0 solves captured for one unit"):
        lanes.fit_unit("ulb", 42)


def test_a_sample_of_the_wrong_length_is_refused():
    resp = {"results": {"solutions": [[0.2, 0.3, 0.5]]}}
    with pytest.raises(RuntimeError, match="a sample of length 3 for 2 variables"):
        lanes.best_sample(np.eye(2), np.ones(2), resp)


def test_a_size_with_no_quote_is_refused(monkeypatch):
    import qpu_cost_model
    monkeypatch.setattr(qpu_cost_model, "quote", lambda *a, **k: {"known": False})
    with pytest.raises(RuntimeError, match="no quote for 833 variables"):
        lanes.block_quote({"ulb": 833})


def _dry_stubs(monkeypatch, sizes: dict):
    import f218_device as f218
    import run_dirac3s_verify as v
    _no_writes(monkeypatch)
    monkeypatch.setattr(lanes, "dry_path", lambda card: Path("unused"))

    def fit_unit(ds, seed, solver=None):
        n = sizes[seed]
        return {"problem": {"J": np.eye(n), "C": np.ones(n)}, "tests": {},
                "n_learners": n}
    monkeypatch.setattr(lanes, "fit_unit", fit_unit)
    monkeypatch.setattr(f218, "dry_run", lambda probs: [{"n_variables": 2,
                                                         "device_type": "x"}])
    monkeypatch.setattr(v, "resolution_screen", lambda J, C: {"pass": True})
    monkeypatch.setattr(lanes, "scored", lambda *a: {"test": {"auprc": 0.5}})
    monkeypatch.setattr(lanes, "stored_auprc", lambda ds, seed: 0.5)


def test_a_dataset_whose_size_changes_with_the_seed_is_refused(monkeypatch):
    _dry_stubs(monkeypatch, {42: 2, 43: 3})
    with pytest.raises(RuntimeError, match="ulb: 3 variables on seed 43, 2 on another"):
        lanes.dry_run("F204")


def test_a_dry_run_that_built_too_few_units_is_refused(monkeypatch):
    _dry_stubs(monkeypatch, {42: 2, 43: 2})
    monkeypatch.setattr(lanes, "DRY_SEEDS", _LyingTuple((42, 43)))
    with pytest.raises(RuntimeError, match="2 dry-run units built"):
        lanes.dry_run("F204")


def _metered_stubs(tmp_path, monkeypatch, rows: list, written=None):
    import json
    import f218_device as f218
    dry = tmp_path / "dry.json"
    dry.write_text(json.dumps({"rows": []}), encoding="utf-8")
    out = tmp_path / "out.json"
    out.write_text(json.dumps({"rows": rows}), encoding="utf-8")
    monkeypatch.setattr(lanes, "dry_path", lambda card: dry)
    monkeypatch.setattr(lanes, "out_path", lambda card: out)
    monkeypatch.setattr(f218, "require_balance", lambda balance, cap: None)
    monkeypatch.setattr(lanes, "units", lambda card: [("ulb", 42)])
    _no_writes(monkeypatch, written)


def test_a_unit_paid_for_and_never_read_stops_the_run(tmp_path, monkeypatch):
    _metered_stubs(tmp_path, monkeypatch, [{"unit": "ulb_42",
                                            "status": "submitted_reading"}])
    with pytest.raises(SystemExit, match="REFUSING: \\['ulb_42'\\] were paid for"):
        lanes.run_metered("F204", make_client=lambda: None, balance=lambda c: 1e6)


def test_a_failed_send_stops_the_run_and_is_not_retried(tmp_path, monkeypatch, capsys):
    import f218_device as f218
    import run_dirac3s_verify as v
    written: list = []
    _metered_stubs(tmp_path, monkeypatch, [], written)
    monkeypatch.setattr(v, "resolution_screen", lambda J, C: {"pass": True})
    monkeypatch.setattr(f218, "require_within_cap", lambda *a: None)
    monkeypatch.setattr(f218, "price", lambda n: {"high_s": 1.0})

    def send(card, unit, J, C, sha, n, client, on_submitted):
        row = {"unit": unit, "status": "failed", "error": "boom",
               "metered_seconds": 0}
        on_submitted(row)
        return row
    monkeypatch.setattr(lanes, "send", send)

    def fit_unit(ds, seed, solver=None):
        solver({"J": np.eye(2), "C": np.ones(2), "w_exact": np.array([0.5, 0.5])})
        raise AssertionError("the solver should have refused")
    monkeypatch.setattr(lanes, "fit_unit", fit_unit)
    assert lanes.run_metered("F204", make_client=lambda: None,
                             balance=lambda c: 1e6) == 1
    assert "STOPPING at ulb_42: ulb_42 failed: boom; not retried" in capsys.readouterr().out
    assert written and written[-1]["complete"] is False


def test_a_run_with_an_unread_unit_is_not_marked_complete(tmp_path, monkeypatch, capsys):
    written: list = []
    _metered_stubs(tmp_path, monkeypatch, [{"unit": "ulb_42", "status": "failed"}],
                   written)
    assert lanes.run_metered("F204", make_client=lambda: None,
                             balance=lambda c: 1e6) == 1
    assert "REFUSING to mark complete: not every unit was read" in capsys.readouterr().out
    assert written[-1]["complete"] is False


def test_f256s_dry_run_builds_and_hashes_every_unit(monkeypatch):
    """A unit the dry run did not hash is sent unchecked and cannot be
    held, so all ten are built."""
    _dry_stubs(monkeypatch, dict.fromkeys(lanes.SEEDS, 435))
    doc = lanes.dry_run("F256")
    assert [r["unit"] for r in doc["rows"]] == \
        [lanes.unit_name(d, s) for d, s in lanes.units("F256")]
    assert all(r["problem_sha256"] for r in doc["rows"])


def test_an_unread_cost_counts_at_its_own_figure_when_that_is_higher():
    unread = {"metered_seconds": 80.0, "metered_seconds_parsed": False}
    assert lanes.committed_s([unread], 0, 52.0) == 80.0


def test_analyze_reads_only_the_units_that_were_read(tmp_path, monkeypatch):
    import json

    import f256_qci_note as f256
    written: list = []
    _no_writes(monkeypatch, written)
    out = tmp_path / "out.json"
    out.write_text(json.dumps({"rows": [
        {"status": "ok", "seed": 42}, {"status": "failed", "seed": 43},
        {"status": "ok", "seed": 45}]}), encoding="utf-8")
    monkeypatch.setattr(lanes, "out_path", lambda card: out)
    monkeypatch.setattr(f256, "device_analysis", lambda rows: {"n": len(rows)})
    assert lanes.analyze_f256() == {"seeds": [42, 45], "n": 2}


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    dry_seeds = cfg.get("dry_seeds", DRY_SEEDS)',
             '    dry_seeds = DRY_SEEDS',
             'test_f256s_dry_run_builds_and_hashes_every_unit'),
            ('else max(s, high)',
             'else high',
             'test_an_unread_cost_counts_at_its_own_figure_when_that_is_higher'),
            ('    ok = [r for r in doc["rows"] if r.get("status") == "ok"]',
             '    ok = doc["rows"]',
             'test_analyze_reads_only_the_units_that_were_read'),
            ('    if len(ok) < 2:',
             '    if False:',
             'test_analyze_needs_two_units_and_reads_f256_only'),
            ('        if a.card != "F256":',
             '        if False:',
             'test_analyze_needs_two_units_and_reads_f256_only'),
            ('        raise RuntimeError(f"no stored proxy row for {dataset} seed {seed}")\n    f = {',
             '        return 0.0\n    f = {',
             'test_the_note_lane_reads_its_own_stored_row'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
