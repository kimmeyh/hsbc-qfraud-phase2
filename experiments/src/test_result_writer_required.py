"""New Phase 2 modules write JSON only through `provenance.write_result`.

Sprint 28 IMP-6 (team lead, 2026-10-24). PR #46's review found the same
defect in four places: f110 appended duplicate rows on a rerun, f111 and
f152 overwrote a recorded result in their default mode, and the backfill
replaced a result before checking it. Each was fixed in its own module.
`write_result` makes the safe write the only short one: it adds the
provenance block, refuses to replace another run's result without a stated
reason, and checks the written file before it takes the result's place.

The static rule, per module under `experiments/phase2/src`: a direct JSON
file write is a call to `json.dump(`, or a `.write_text(` or `.write(`
whose argument calls `json.dumps` or a helper whose name ends `_dump`.
Modules from before the rule keep their counted writes; a count may fall,
never rise (`frozen_list.check`), and a module not listed must have none.
The counts include log lines written with `json.dumps`, which are not
results; a new module writes its log lines from text it builds first, or
the count blocks it.

Stated gap: a write whose text was built in an earlier statement
(`text = json.dumps(...)`, then `.write_text(text)` or `fh.write(text)`)
is not counted. `backfill_outcomes.py` writes that way; a module written
to evade the rule could too.
"""
from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
PHASE2 = ROOT / "experiments" / "phase2" / "src"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import frozen_list as fl  # noqa: E402
import provenance as prov  # noqa: E402

GENERATOR = PHASE2 / "provenance.py"

# Direct JSON writes per module on 2026-10-24, before the rule. A count may
# fall when a module moves to write_result; never add a name or raise one.
JSON_WRITES_BEFORE_RULE = {
    "device_store.py": 1, "emulator_sparsity.py": 1, "exp3_controls.py": 1,
    "f102_downsized_pair.py": 1, "f103_tier1.py": 1, "f104_gate_check.py": 1,
    "f106_dequant.py": 1, "f107_shots.py": 1, "f108_ceiling.py": 1,
    "f109_ladder.py": 1, "f110_scaling.py": 1, "f111_loke_protocol.py": 1,
    "f112_intervals.py": 1, "f114_calibrated_plugin.py": 1,
    "f115_cost_scaling.py": 1, "f126_sparsity_rule.py": 2,
    "f130_levers.py": 2, "f142_readout.py": 1, "f144_proxy_twin.py": 2,
    "f145_build_drift.py": 1, "f151_hgb_cause.py": 2,
    "f152_exp2_score.py": 5, "f153_exp3_design.py": 1,
    "f154_confusion.py": 1, "f162_in_pocket.py": 1, "ieee_harness.py": 2,
    "lever_screen.py": 2, "oracle_gap.py": 1,
    "recover_device_samples.py": 1, "run_dirac3s_verify.py": 3,
    "sample_size.py": 1, "soft_votes.py": 1, "validate_emulator.py": 1,
}
# The table as frozen on 2026-10-24, re-frozen 2026-10-25 before the merge
# when the improvement review found the fh.write(json.dumps(...)) shape
# (f152 and ieee_harness log lines). Never edit; lower the table above.
ORIGINAL_JSON_WRITES_2026_10_24 = {
    "device_store.py": 1, "emulator_sparsity.py": 1, "exp3_controls.py": 1,
    "f102_downsized_pair.py": 1, "f103_tier1.py": 1, "f104_gate_check.py": 1,
    "f106_dequant.py": 1, "f107_shots.py": 1, "f108_ceiling.py": 1,
    "f109_ladder.py": 1, "f110_scaling.py": 1, "f111_loke_protocol.py": 1,
    "f112_intervals.py": 1, "f114_calibrated_plugin.py": 1,
    "f115_cost_scaling.py": 1, "f126_sparsity_rule.py": 2,
    "f130_levers.py": 2, "f142_readout.py": 1, "f144_proxy_twin.py": 2,
    "f145_build_drift.py": 1, "f151_hgb_cause.py": 2,
    "f152_exp2_score.py": 5, "f153_exp3_design.py": 1,
    "f154_confusion.py": 1, "f162_in_pocket.py": 1, "ieee_harness.py": 2,
    "lever_screen.py": 2, "oracle_gap.py": 1,
    "recover_device_samples.py": 1, "run_dirac3s_verify.py": 3,
    "sample_size.py": 1, "soft_votes.py": 1, "validate_emulator.py": 1,
}
ORIGINAL_JSON_WRITES_SHA256 = (
    "b1cb963e600675734ffd51d9c189247d450a16728cd798d729924af772992f94")


def _calls_dumps(node) -> bool:
    for n in ast.walk(node):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
            if name == "dumps" or name.endswith("_dump"):
                return True
    return False


def json_writes(src: str) -> int:
    n = 0
    for node in ast.walk(ast.parse(src)):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if isinstance(f, ast.Attribute) and f.attr == "dump" \
                and isinstance(f.value, ast.Name) and f.value.id == "json":
            n += 1
        elif isinstance(f, ast.Attribute) and f.attr in ("write_text", "write") \
                and node.args and _calls_dumps(node.args[0]):
            n += 1
    return n


def counts(src_dir: Path = PHASE2) -> dict[str, int]:
    out = {}
    for p in sorted(src_dir.glob("*.py")):
        n = json_writes(p.read_text(encoding="utf-8"))
        if n:
            out[p.name] = n
    return out


def problems(src_dir: Path = PHASE2) -> list[str]:
    now = counts(src_dir)
    return [f"{name}: {n} direct JSON writes, "
            f"{JSON_WRITES_BEFORE_RULE.get(name, 0)} allowed"
            for name, n in sorted(now.items())
            if n > JSON_WRITES_BEFORE_RULE.get(name, 0)]


# ------------------------------------------------------------ the real tree
def test_new_json_writes_go_through_write_result():
    bad = problems()
    assert not bad, ("write results with provenance.write_result "
                     f"(Sprint 28 IMP-6): {bad}")


def test_the_frozen_table_only_shrinks():
    bad = fl.check(JSON_WRITES_BEFORE_RULE, ORIGINAL_JSON_WRITES_2026_10_24,
                   ORIGINAL_JSON_WRITES_SHA256)
    assert not bad, bad
    for name in JSON_WRITES_BEFORE_RULE:
        assert (PHASE2 / name).exists(), f"{name} is gone; remove it"


def test_the_scan_counts_each_shape():
    src = "\n".join(["OUT.write_text(json.dumps(doc, indent=1))",
                     "json.dump(doc, fh)",
                     "P.write_text(_dump(res), encoding='utf-8')",
                     "fh.write(json.dumps(doc))",
                     "LOG.write_text('plain text')",
                     "fh.write('plain text')",
                     "print(json.dumps(doc))"])
    assert json_writes(src) == 4


def test_the_scan_flags_a_new_writer(tmp_path):
    (tmp_path / "f170_new.py").write_text(
        "OUT.write_text(json.dumps({'auprc': 1}))", encoding="utf-8")
    assert problems(tmp_path) == [
        "f170_new.py: 1 direct JSON writes, 0 allowed"]


# ------------------------------------------------------------ write_result
# Made by new_run_id, so this process may rewrite with them (F165).
RUN1, RUN2 = prov.new_run_id(), prov.new_run_id()


def _write(tmp_path, run, replace=None, doc=None):
    return prov.write_result(tmp_path / "r.json", doc or {"auprc": 0.5},
                             GENERATOR, [42], run, replace=replace)


def test_a_new_result_carries_a_complete_block(tmp_path):
    out = _write(tmp_path, RUN1, doc={"n": np.int64(3), "ok": np.bool_(True)})
    back = json.loads((tmp_path / "r.json").read_text(encoding="utf-8"))
    assert back == out and back["n"] == 3 and back["ok"] is True
    assert prov.problems(back["provenance"]) == []
    assert back["provenance"]["run_id"] == RUN1


def test_the_same_run_may_rewrite_its_own_file(tmp_path):
    _write(tmp_path, RUN1)
    _write(tmp_path, RUN1, doc={"auprc": 0.6})
    back = json.loads((tmp_path / "r.json").read_text(encoding="utf-8"))
    assert back["auprc"] == 0.6 and "replaces" not in back["provenance"]


def test_another_runs_result_is_refused_and_left_alone(tmp_path):
    _write(tmp_path, RUN1)
    before = (tmp_path / "r.json").read_bytes()
    with pytest.raises(FileExistsError):
        _write(tmp_path, RUN2, doc={"auprc": 0.1})
    assert (tmp_path / "r.json").read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["r.json"]


def test_a_result_from_before_the_rule_is_refused(tmp_path):
    (tmp_path / "r.json").write_text('{"auprc": 0.9}', encoding="utf-8")
    with pytest.raises(FileExistsError):
        _write(tmp_path, RUN1)


def test_a_stated_replacement_is_recorded(tmp_path):
    first = _write(tmp_path, RUN1)["provenance"]["generator_commit"]
    out = _write(tmp_path, RUN2, replace="the full run replaces the pilot")
    assert out["provenance"]["replaces"] == {
        "reason": "the full run replaces the pilot", "previous_run_id": RUN1,
        "previous_generator_commit": first}
    # A later write of the same run keeps the record of what it replaced.
    out = _write(tmp_path, RUN2, doc={"auprc": 0.7})
    assert out["provenance"]["replaces"]["previous_run_id"] == RUN1


def test_a_second_replacement_keeps_the_first(tmp_path):
    first = _write(tmp_path, RUN1, replace=None)
    one = _write(tmp_path, RUN2, replace="one")["provenance"]["replaces"]
    two = _write(tmp_path, "c" * 32, replace="two")["provenance"]["replaces"]
    assert two["previous_replaces"] == one
    assert one["previous_generator_commit"] == \
        first["provenance"]["generator_commit"]


def test_the_replacement_chain_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for key in ("generator_commit", "replaces"):
        assert_can_fail(
            [Mutation(Path(prov.__file__),
                      'for key in ("generator_commit", "replaces"):',
                      f"for key in ({key!r},):", expect_occurrences=1)],
            lambda: run_pytest(
                f"{Path(__file__).relative_to(ROOT).as_posix()}::"
                "test_a_second_replacement_keeps_the_first", ROOT),
            f"a replacement that keeps only {key}")


def test_a_blank_reason_or_run_id_is_refused(tmp_path):
    with pytest.raises(ValueError):
        _write(tmp_path, RUN1, replace="  ")
    with pytest.raises(ValueError):
        _write(tmp_path, "")
    assert not (tmp_path / "r.json").exists()


def test_a_constant_run_id_is_refused(tmp_path):
    # A runner passing a fixed name would rewrite its earlier result on
    # every rerun with no reason recorded (improvement review).
    with pytest.raises(ValueError):
        _write(tmp_path, "f170")
    assert not (tmp_path / "r.json").exists()
    assert prov.RUN_ID.fullmatch(prov.new_run_id())


# ------------------------------------------- run id kept for resume (F165)
_RESUME_SCRIPT = """\
import sys
sys.path.insert(0, {phase2!r})
import provenance as prov
path = {path!r}
rid = prov.run_id_for(path, resume={resume})
prov.write_result(path, {{"auprc": {auprc}}}, {generator!r}, [42], rid)
print(rid)
"""


def _run_process(tmp_path, resume, auprc):
    import subprocess
    script = _RESUME_SCRIPT.format(phase2=str(PHASE2),
                                   path=str(tmp_path / "r.json"),
                                   resume=resume, auprc=auprc,
                                   generator=str(GENERATOR))
    return subprocess.run([sys.executable, "-c", script], capture_output=True,
                          text=True, cwd=str(ROOT))


def test_a_resume_in_a_new_process_continues_its_own_file(tmp_path):
    first = _run_process(tmp_path, False, 0.5)
    assert first.returncode == 0, first.stderr
    again = _run_process(tmp_path, True, 0.6)
    assert again.returncode == 0, again.stderr
    back = json.loads((tmp_path / "r.json").read_text(encoding="utf-8"))
    assert again.stdout.strip() == first.stdout.strip()
    assert back["auprc"] == 0.6
    assert back["provenance"]["run_id"] == first.stdout.strip()
    assert back["provenance"]["resumed"] == 1
    assert "replaces" not in back["provenance"]


def _at(monkeypatch, commit: str, clean: bool) -> None:
    monkeypatch.setattr(prov, "_git", lambda *a: commit if a[0] == "rev-parse"
                        else ("" if clean else " M generator.py"))


def test_a_resume_at_another_commit_keeps_the_first(tmp_path, monkeypatch):
    # PR 74 review: a resume re-stamped the block's commit, so a result
    # built under two commits named only the last (Sprint 30 IMP-5).
    rid = prov.run_id_for(tmp_path / "r.json")
    _at(monkeypatch, "a" * 40, True)
    _write(tmp_path, rid, doc={"rows": [1], "complete": False})
    _write(tmp_path, rid, doc={"rows": [1, 2], "complete": False})
    block = json.loads((tmp_path / "r.json").read_text(
        encoding="utf-8"))["provenance"]
    assert "later_commits" not in block      # one commit, nothing added
    _at(monkeypatch, "b" * 40, False)
    _write(tmp_path, rid, doc={"rows": [1, 2, 3], "complete": False})
    _write(tmp_path, rid, doc={"rows": [1, 2, 3, 4], "complete": False})
    # A last write back at the first commit keeps the later one listed.
    _at(monkeypatch, "a" * 40, True)
    _write(tmp_path, rid, doc={"rows": [1, 2, 3, 4, 5], "complete": True})
    block = json.loads((tmp_path / "r.json").read_text(
        encoding="utf-8"))["provenance"]
    assert block["generator_commit"] == "a" * 40
    assert block["generator_clean"] is True
    assert block["later_commits"] == [{"generator_commit": "b" * 40,
                                       "generator_clean": False}]


def test_a_copied_id_is_refused(tmp_path, monkeypatch):
    rid = prov.run_id_for(tmp_path / "r.json")
    _write(tmp_path, rid)
    before = (tmp_path / "r.json").read_bytes()
    copied = json.loads(before)["provenance"]["run_id"]
    (tmp_path / "r.json.run_id").unlink()
    monkeypatch.setattr(prov, "_ISSUED", set())      # a new process
    with pytest.raises(FileExistsError, match="did not make or resume"):
        _write(tmp_path, copied, doc={"auprc": 0.1})
    assert (tmp_path / "r.json").read_bytes() == before


def test_a_new_start_is_a_new_run_and_a_resume_needs_a_start(tmp_path):
    with pytest.raises(FileNotFoundError):
        prov.run_id_for(tmp_path / "r.json", resume=True)
    first = prov.run_id_for(tmp_path / "r.json")
    _write(tmp_path, first)
    second = prov.run_id_for(tmp_path / "r.json")
    assert second != first
    with pytest.raises(FileExistsError, match="another run"):
        _write(tmp_path, second, doc={"auprc": 0.1})


# ------------------------------------------- start: decided before any work
def _recorded(tmp_path, complete):
    rid, resume = prov.start(tmp_path / "r.json")
    assert not resume
    _write(tmp_path, rid, doc={"rows": [1], "complete": complete})
    return rid


def test_start_makes_a_new_run_when_there_is_no_result(tmp_path):
    rid, resume = prov.start(tmp_path / "r.json")
    assert not resume and prov.RUN_ID.fullmatch(rid)
    assert (tmp_path / "r.json.run_id").read_text().strip() == rid
    rid2, _ = prov.start(tmp_path / "s.json", resumable=False)
    assert not (tmp_path / "s.json.run_id").exists() and rid2 != rid


def test_start_resumes_its_own_unfinished_run(tmp_path):
    rid = _recorded(tmp_path, complete=False)
    again, resume = prov.start(tmp_path / "r.json")
    assert resume and again == rid


def test_start_refuses_a_complete_result_before_any_work(tmp_path):
    _recorded(tmp_path, complete=True)
    side = (tmp_path / "r.json.run_id").read_bytes()
    with pytest.raises(FileExistsError, match="nothing was computed"):
        prov.start(tmp_path / "r.json")
    assert (tmp_path / "r.json.run_id").read_bytes() == side


def test_start_refuses_a_result_with_no_matching_sidecar(tmp_path):
    # A fresh clone: the result is tracked, the sidecar is not.
    _recorded(tmp_path, complete=False)
    (tmp_path / "r.json.run_id").unlink()
    with pytest.raises(FileExistsError, match="nothing was computed"):
        prov.start(tmp_path / "r.json")
    assert not (tmp_path / "r.json.run_id").exists()
    # A sidecar from another run beside it.
    (tmp_path / "r.json.run_id").write_text(RUN2 + "\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="nothing was computed"):
        prov.start(tmp_path / "r.json")


def test_start_refuses_any_result_for_a_run_that_cannot_resume(tmp_path):
    _recorded(tmp_path, complete=False)
    with pytest.raises(FileExistsError, match="nothing was computed"):
        prov.start(tmp_path / "r.json", resumable=False)


def test_start_with_a_stated_reason_replaces_and_records_it(tmp_path):
    """Sprint 31 Task N: a deliberate replacement starts in code, and the
    writer records the reason beside the replaced run's id."""
    old = _recorded(tmp_path, complete=True)
    rid, resume = prov.start(tmp_path / "r.json", resumable=False,
                             replace="rows gain their job ids")
    assert not resume and rid != old
    out = _write(tmp_path, rid, replace="rows gain their job ids")
    assert out["provenance"]["replaces"] == {
        "reason": "rows gain their job ids", "previous_run_id": old,
        "previous_generator_commit": out["provenance"]["generator_commit"]}
    with pytest.raises(ValueError, match="state why"):
        prov.start(tmp_path / "r.json", replace="  ")


# Only provenance.py makes or resumes an id; a module asks `start` (PR 63
# review: five modules each decided `resume` themselves, after the work).
ID_CALLS = ("new_run_id", "run_id_for")


def id_callers(src_dir: Path = PHASE2) -> list[str]:
    out = []
    for p in sorted(src_dir.glob("*.py")):
        if p.name == "provenance.py":
            continue
        for node in ast.walk(ast.parse(p.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call):
                f = node.func
                name = f.attr if isinstance(f, ast.Attribute) \
                    else getattr(f, "id", "")
                if name in ID_CALLS:
                    out.append(f"{p.name}: calls {name}")
    return out


def test_modules_take_their_run_id_from_start():
    bad = id_callers()
    assert not bad, f"use provenance.start (PR 63 review): {bad}"


def test_the_id_scan_flags_a_direct_call(tmp_path):
    (tmp_path / "f170_new.py").write_text(
        "import provenance\nrid = provenance.new_run_id()\n", encoding="utf-8")
    assert id_callers(tmp_path) == ["f170_new.py: calls new_run_id"]


# A function that passes a replace reason to `write_result` passes it to
# `provenance.start` too: `start` refuses a recorded result before any work,
# so a reason given only to `write_result` is never reached (PR 173 review:
# eight Sprint 37 modules accepted `--replace` and refused every rerun).
def replace_not_started(src_dir: Path = PHASE2) -> list[str]:
    out = []
    for p in sorted(src_dir.glob("*.py")):
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for fn in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
            calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call)
                     and isinstance(n.func, ast.Attribute)]
            if not any(c.func.attr == "write_result"
                       and any(k.arg == "replace" for k in c.keywords)
                       for c in calls):
                continue
            for c in calls:
                if (c.func.attr == "start"
                        and getattr(c.func.value, "id", "") == "provenance"
                        and not any(k.arg == "replace" for k in c.keywords)):
                    out.append(f"{p.name}:{c.lineno} {fn.name}")
    return out


def test_a_replace_reason_reaches_start():
    bad = replace_not_started()
    assert not bad, f"pass replace= to provenance.start too: {bad}"


def test_the_replace_scan_flags_a_start_without_it(tmp_path):
    (tmp_path / "f999_new.py").write_text(
        "import provenance\n"
        "def run(replace=None):\n"
        "    rid, _ = provenance.start(OUT, resumable=False)\n"
        "    provenance.write_result(OUT, {}, __file__, [42], rid, replace=replace)\n",
        encoding="utf-8")
    assert replace_not_started(tmp_path) == ["f999_new.py:3 run"]
    (tmp_path / "f999_new.py").write_text(
        "import provenance\n"
        "def run(replace=None):\n"
        "    rid, _ = provenance.start(OUT, resumable=False, replace=replace)\n"
        "    provenance.write_result(OUT, {}, __file__, [42], rid, replace=replace)\n",
        encoding="utf-8")
    assert replace_not_started(tmp_path) == []


def test_the_sidecar_is_ignored():
    import subprocess
    out = subprocess.run(["git", "check-ignore", "-q",
                          "experiments/phase2/results/x.json.run_id"],
                         cwd=str(ROOT))
    assert out.returncode == 0, "a run-id sidecar would be committed"


def test_an_unknown_type_stops_the_write(tmp_path):
    with pytest.raises(TypeError):
        _write(tmp_path, RUN1, doc={"x": object()})
    assert list(tmp_path.iterdir()) == []


def test_a_file_that_does_not_read_back_is_refused(tmp_path, monkeypatch):
    _write(tmp_path, RUN1)
    before = (tmp_path / "r.json").read_bytes()
    real = Path.write_text

    def corrupting(self, text, *a, **kw):
        return real(self, text.replace('"auprc": 0.6', '"auprc": 0.4'),
                    *a, **kw)
    monkeypatch.setattr(Path, "write_text", corrupting)
    with pytest.raises(OSError):
        _write(tmp_path, RUN1, doc={"auprc": 0.6})
    assert (tmp_path / "r.json").read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["r.json"]


# ------------------------------------------------------------ rules can fail
SELF = Path(__file__)
WRITER = PHASE2 / "provenance.py"


def _fails(path, old, new, node, label):
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(path, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_the_refusal_can_fail():
    _fails(WRITER, "            if replace is None:\n",
           "            if False:\n",
           "test_another_runs_result_is_refused_and_left_alone",
           "another run's result replaced")


def test_the_run_id_shape_check_can_fail():
    _fails(WRITER, "    if not isinstance(run_id, str) or not "
                   "RUN_ID.fullmatch(run_id):\n",
           "    if not run_id:\n",
           "test_a_constant_run_id_is_refused", "a constant run id")


def test_the_read_back_check_can_fail():
    _fails(WRITER, "        if back != json.loads(text):\n",
           "        if False:\n",
           "test_a_file_that_does_not_read_back_is_refused",
           "a file that does not read back")


def test_the_copied_id_refusal_can_fail():
    _fails(WRITER, "            if run_id not in _ISSUED:\n",
           "            if False:\n",
           "test_a_copied_id_is_refused", "a copied id accepted")


def test_the_resume_can_fail():
    _fails(WRITER, "    _ISSUED.add(rid)\n    return rid\n\n\ndef _first_line",
           "    return rid\n\n\ndef _first_line",
           "test_a_resume_in_a_new_process_continues_its_own_file",
           "a resumed id not accepted")


def test_the_first_commit_can_fail():
    node = "test_a_resume_at_another_commit_keeps_the_first"
    _fails(WRITER, "                block.update(first)\n",
           "                pass\n", node, "a resume re-stamping the commit")
    _fails(WRITER, "                if now_at != first and now_at not in "
                   "later:\n",
           "                if False:\n", node, "a later commit not recorded")
    _fails(WRITER, "            later = list(prior.get(\"later_commits\", "
                   "[]))\n",
           "            later = []\n", node,
           "a later commit dropped by the next write")


def test_the_new_start_can_fail():
    _fails(WRITER, "    if not resume:\n",
           "    if not resume and not side.exists():\n",
           "test_a_new_start_is_a_new_run_and_a_resume_needs_a_start",
           "a rerun silently resuming the last run")


def test_the_start_complete_term_can_fail():
    _fails(WRITER, '        complete = isinstance(old, dict) and '
                   'old.get("complete") is True\n',
           "        complete = False\n",
           "test_start_refuses_a_complete_result_before_any_work",
           "a complete result resumed")


def test_the_start_sidecar_term_can_fail():
    _fails(WRITER, "                and _first_line(sidecar(path)) == old_run:\n",
           "                and True:\n",
           "test_start_refuses_a_result_with_no_matching_sidecar",
           "a result resumed with no matching sidecar")


def test_the_start_refusal_can_fail():
    _fails(WRITER, "        raise FileExistsError(\n"
                   '            f"{path.name} holds {state}',
           "        if False: raise FileExistsError(\n"
           '            f"{path.name} holds {state}',
           "test_start_refuses_any_result_for_a_run_that_cannot_resume",
           "a rerun over a recorded result")


def test_the_start_replace_can_fail():
    node = "test_start_with_a_stated_reason_replaces_and_records_it"
    _fails(WRITER, "    if replace is not None:\n        if not str(replace)",
           "    if False:\n        if not str(replace)", node,
           "a stated replacement refused at the start")
    _fails(WRITER, "        if not str(replace).strip():\n            raise",
           "        if False:\n            raise", node,
           "a blank reason accepted at the start")


def test_the_id_scan_can_fail():
    _fails(SELF, "                if name in ID_CALLS:\n",
           "                if False:\n",
           "test_the_id_scan_flags_a_direct_call", "a direct id call")


def test_the_ignore_rule_can_fail():
    _fails(ROOT / ".gitignore",
           "experiments/phase2/results/**/*.run_id",
           "experiments/phase2/results/**/*.not_a_sidecar",
           "test_the_sidecar_is_ignored", "the sidecar not ignored")


def test_the_module_scan_can_fail():
    _fails(SELF, "            if n > JSON_WRITES_BEFORE_RULE.get(name, 0)]\n",
           "            if False]\n",
           "test_the_scan_flags_a_new_writer", "a new direct writer")


def test_the_frozen_table_can_fail():
    _fails(SELF, '    "f152_exp2_score.py": 5, "f153_exp3_design.py": 1,\n'
                 '    "f154_confusion.py": 1, "f162_in_pocket.py": 1, '
                 '"ieee_harness.py": 2,\n    "lever_screen.py": 2, '
                 '"oracle_gap.py": 1,\n    "recover_device_samples.py": 1, '
                 '"run_dirac3s_verify.py": 3,\n    "sample_size.py": 1, '
                 '"soft_votes.py": 1, "validate_emulator.py": 1,\n}\n# The',
           '    "f152_exp2_score.py": 5, "f153_exp3_design.py": 1,\n'
           '    "f154_confusion.py": 1, "f162_in_pocket.py": 2, '
           '"ieee_harness.py": 2,\n    "lever_screen.py": 2, '
           '"oracle_gap.py": 1,\n    "recover_device_samples.py": 1, '
           '"run_dirac3s_verify.py": 3,\n    "sample_size.py": 1, '
           '"soft_votes.py": 1, "validate_emulator.py": 1,\n}\n# The',
           "test_the_frozen_table_only_shrinks", "a count raised")
