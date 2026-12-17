"""F177 change b: `scripts/select_proofs.py` selects local tests when the
test or a file it names changed (D17: shared machinery selects only the
tests that name it), plus the repository guards. Its red proofs run only
for the test files the branch adds or changes, with no sample (Sprint 36
D8 option 1). Each rule is proven red."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "scripts" / "select_proofs.py"
sys.path.insert(0, str(ROOT / "scripts"))

import select_proofs as sp  # noqa: E402

SOURCES = {
    "experiments/src/test_a.py": 'SRC = PHASE2 / "f157_spectra_algorithms.py"\n',
    "experiments/src/test_b.py": "import outcome_record as orec\n",
    "experiments/src/test_c.py": "x = 1\n",
}
TESTS = sorted(SOURCES)


def pick(changed):
    return sp.select(set(changed), TESTS, read=SOURCES.__getitem__)


def test_a_changed_test_file_is_selected():
    assert pick(["experiments/src/test_c.py"]) == ["experiments/src/test_c.py"]


def test_a_named_file_selects_the_tests_that_name_it():
    assert pick(["experiments/phase2/src/f157_spectra_algorithms.py"]) == [
        "experiments/src/test_a.py"]
    assert pick(["experiments/phase2/src/outcome_record.py"]) == [
        "experiments/src/test_b.py"]


def test_shared_machinery_selects_only_the_tests_that_name_it():
    # D17 option 1 (c): it selected every file before, about 4 hours here.
    sources = dict(SOURCES)
    sources["experiments/src/test_injection.py"] = "import injection\n"
    tests = sorted(sources)
    assert sp.select({"experiments/src/injection.py"}, tests,
                     read=sources.__getitem__) == [
        "experiments/src/test_injection.py"]
    assert pick(["conftest.py"]) == []


def test_a_proof_run_takes_only_the_changed_test_files():
    # Sprint 36 D8 option 1: a file the test names is not a trigger for
    # its proofs. Under the old rule this sprint selected 101 proof files.
    changed = {"experiments/phase2/src/f157_spectra_algorithms.py",
               "experiments/src/test_c.py", "docs/SPRINT_CHECKLIST.md"}
    assert sp.select_proofs(changed, TESTS) == ["experiments/src/test_c.py"]
    assert sp.select_proofs({"conftest.py"}, TESTS) == []


def test_a_proof_run_uses_the_changed_files_rule(monkeypatch):
    seen = {}
    monkeypatch.setattr(sp, "changed_files", lambda base: {
        "experiments/src/test_c.py",
        "experiments/phase2/src/f157_spectra_algorithms.py"})
    monkeypatch.setattr(sp, "test_files", lambda: TESTS)
    monkeypatch.setattr(sp, "_read", SOURCES.__getitem__)
    monkeypatch.setattr(sp.subprocess, "run", lambda cmd, **k: seen.update(
        cmd=cmd) or type("R", (), {"returncode": 0})())
    assert sp.main(["--run"]) == 0
    assert seen["cmd"][-1:] == ["experiments/src/test_c.py"]
    assert "experiments/src/test_a.py" not in seen["cmd"]


def test_there_is_no_sample_flag():
    with pytest.raises(SystemExit):
        sp.main(["--sample"])
    assert not hasattr(sp, "sample")


def test_local_tests_add_the_guards_and_the_directory_rule():
    src = dict(SOURCES)
    src["experiments/src/test_evidence_immutability.py"] = "x = 1\n"
    src["experiments/src/test_results.py"] = (
        'R = ROOT / "experiments" / "phase2" / "results"\n')
    src["experiments/src/test_other.py"] = 'P = "experiments/phase2/other/x.json"\n'
    tests = sorted(src)
    got = sp.select_tests({"experiments/phase2/results/a.json"}, tests,
                          read=src.__getitem__)
    assert got == ["experiments/src/test_evidence_immutability.py",
                   "experiments/src/test_results.py"]
    got = sp.select_tests({"experiments/phase2/other/x.json"}, tests,
                          read=src.__getitem__)
    assert "experiments/src/test_other.py" in got
    assert not sp.names_directory("x", "README.md")


def test_a_document_change_selects_no_test_locally():
    # F242 (Sprint 37): CI's test job runs every document guard on every
    # push, so the local gate does not run them a second time.
    src = dict(SOURCES)
    src["experiments/src/test_learning.py"] = 'DOCS = ROOT / "docs" / "learning"\n'
    src["experiments/src/test_plan.py"] = 'P = "docs/SPRINT_CHECKLIST.md"\n'
    tests = sorted(src)
    got = sp.select_tests({"docs/learning/a.md", "docs/SPRINT_CHECKLIST.md"},
                          tests, read=src.__getitem__)
    assert got == []


def test_the_always_guards_run_on_a_document_only_change():
    # PR 173 Copilot review: a document change selects none of its guards,
    # but the ALWAYS guards still run on every gate.
    src = dict(SOURCES)
    for t in sp.ALWAYS:
        src[t] = "x = 1\n"
    got = sp.select_tests({"docs/learning/a.md"}, sorted(src),
                          read=src.__getitem__)
    assert got == sorted(sp.ALWAYS)


def test_a_changed_test_file_is_selected_beside_a_document():
    src = dict(SOURCES)
    src["experiments/src/test_plan.py"] = 'P = "docs/SPRINT_CHECKLIST.md"\n'
    tests = sorted(src)
    got = sp.select_tests({"docs/SPRINT_CHECKLIST.md",
                           "experiments/src/test_plan.py"},
                          tests, read=src.__getitem__)
    assert got == ["experiments/src/test_plan.py"]


def test_the_english_guard_is_not_run_on_every_local_change():
    assert "experiments/src/test_us_english.py" not in sp.ALWAYS


def test_a_shallow_folder_or_a_python_file_selects_no_directory_tests():
    # Almost every test names `docs` or `experiments/src`.
    src = 'D = ROOT / "docs"\nS = "experiments/src"\n'
    assert not sp.names_directory(src, "docs/SPRINT_CHECKLIST.md")
    assert not sp.names_directory(src, "experiments/src/test_x.py")
    assert sp.names_directory('S = "experiments/src"\n',
                              "experiments/src/notes.md")


def test_tests_mode_refuses_the_proof_flags(monkeypatch):
    # Nothing may run if the refusal is gone: a real run here selects
    # this file, whose test calls main again, without end.
    def no_run(*a, **k):
        raise AssertionError("main ran tests instead of refusing")
    monkeypatch.setattr(sp, "changed_files", no_run)
    monkeypatch.setattr(sp.subprocess, "run", no_run)
    assert sp.main(["--tests", "--run"]) == 2


def test_a_push_gate_run_refuses_a_dirty_tree(monkeypatch):
    # Sprint 33 i3: the refusal comes before any selection or run.
    def no_run(*a, **k):
        raise AssertionError("main ran tests on a dirty tree")
    monkeypatch.setattr(sp, "other_changes", lambda: ["docs/x.md"])
    monkeypatch.setattr(sp, "names_head", lambda base: False)
    monkeypatch.setattr(sp, "changed_files", no_run)
    monkeypatch.setattr(sp.subprocess, "run", no_run)
    assert sp.main(["--tests", "--base", "origin/develop"]) == 2
    assert sp.main(["--tests"]) == 2


def test_every_name_for_heads_commit_is_a_task_run():
    # F202 (Sprint 34): `@` and `HEAD~0` were refused although they name
    # the same commit as `HEAD`.
    head = sp.git("rev-parse", "HEAD")[0]
    for base in ("HEAD", "@", "HEAD~0", head):
        assert sp.names_head(base), base


def test_another_commit_is_not_a_task_run(monkeypatch):
    def fake(*args):
        return ["1" * 40] if args[-1] == "HEAD" else ["2" * 40]
    monkeypatch.setattr(sp, "git", fake)
    assert not sp.names_head("origin/develop")


def test_a_base_git_cannot_resolve_stops_the_run():
    with pytest.raises(SystemExit, match="rev-parse"):
        sp.names_head("no-such-ref-f202")


def test_a_task_run_on_a_dirty_tree_is_not_refused(monkeypatch):
    monkeypatch.setattr(sp, "other_changes", lambda: ["docs/x.md"])
    monkeypatch.setattr(sp, "changed_files", lambda base: set())
    monkeypatch.setattr(sp, "select_tests", lambda changed: [])
    monkeypatch.setattr(sp, "git", lambda *a: ["0" * 40])
    assert sp.main(["--tests", "--base", "HEAD"]) == 0
    assert sp.main(["--tests", "--", "-k", "x"]) == 0


def test_an_unrelated_change_selects_nothing():
    assert pick(["docs/phase2/F95_SCHEDULE4.md"]) == []
    assert pick(["experiments/phase2/src/f95_other.py"]) == []


def test_a_module_stem_matches_only_as_a_name():
    assert sp.names_file("import data as dmod\n", "experiments/src/data.py")
    assert not sp.names_file("metadata = 1\n", "experiments/src/data.py")


def test_the_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest

    def test(name):
        return lambda: run_pytest(f"{THIS}::{name}", ROOT)
    assert_can_fail([Mutation(SRC, "        if t in changed:\n",
                              "        if False:\n", expect_occurrences=1)],
                    test("test_a_changed_test_file_is_selected"),
                    "a changed test file left out")
    assert_can_fail([Mutation(SRC, "    if name in source:\n",
                              "    if False:\n", expect_occurrences=1)],
                    test("test_a_named_file_selects_the_tests_that_name_it"),
                    "a mutated file named by path left out")
    for old, new, name, label in (
            ("        if any(names_file(src, c) for c in changed if c != t):\n",
             "        if any(names_file(src, c) for c in changed if c != t) "
             "or 'conftest' in str(changed):\n",
             "test_shared_machinery_selects_only_the_tests_that_name_it",
             "a shared-machinery change selecting every file"),
            ("    return [t for t in tests if t in changed]\n",
             "    return select(changed, tests)\n",
             "test_a_proof_run_takes_only_the_changed_test_files",
             "a proof run selecting the tests that name a changed file"),
            ("        chosen = select_proofs(changed)\n",
             "        chosen = select(changed)\n",
             "test_a_proof_run_uses_the_changed_files_rule",
             "main's proof run bypassing the changed-files rule"),
            ("    code = {c for c in changed if not is_document(c)}\n",
             "    code = set(changed)\n",
             "test_a_document_change_selects_no_test_locally",
             "a document change selecting its guards locally"),
            ('ALWAYS = ("experiments/src/test_evidence_immutability.py",\n',
             'ALWAYS = ("experiments/src/test_us_english.py",\n'
             '          "experiments/src/test_evidence_immutability.py",\n',
             "test_the_english_guard_is_not_run_on_every_local_change",
             "the English guard back in every local run"),
            ("    chosen |= {t for t in ALWAYS if t in tests}\n", "",
             "test_local_tests_add_the_guards_and_the_directory_rule",
             "the repository guards left out of a local run"),
            ("        if t not in chosen and any(names_directory(read(t), c)\n",
             "        if False and any(names_directory(read(t), c)\n",
             "test_local_tests_add_the_guards_and_the_directory_rule",
             "a guard over a changed directory left out"),
            ('    if Path(changed).suffix == ".py" or len(parts) < 2:\n',
             "    if not parts:\n",
             "test_a_shallow_folder_or_a_python_file_selects_no_directory_tests",
             "a shallow folder or a Python file selecting by directory"),
            ("    if args.tests and args.run:\n",
             "    if False:\n",
             "test_tests_mode_refuses_the_proof_flags",
             "--tests with --run read as a proof run"),
            ("        if dirty:\n", "        if False:\n",
             "test_a_push_gate_run_refuses_a_dirty_tree",
             "a push-gate run started on a dirty tree"),
            ('            == git("rev-parse", "HEAD"))\n',
             '            or True)\n',
             "test_another_commit_is_not_a_task_run",
             "any base read as HEAD's commit"),
            ('    return (git("rev-parse", "--verify", "--quiet", base + "^{commit}")\n',
             '    return (base == "HEAD" and [""]\n',
             "test_every_name_for_heads_commit_is_a_task_run",
             "the base compared by spelling, not by commit")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        test(name), label)


# Sprint 31 D16 option 1: each changed refusal has a test and a proof.

def test_a_failed_git_command_is_refused():
    import pytest
    with pytest.raises(SystemExit, match="git no-such-subcommand failed"):
        sp.git("no-such-subcommand")


def test_the_git_refusal_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    # The line is unique with its message: F210 added a second
    # `if out.returncode != 0:` in `refusals` (Sprint 36), which made the
    # bare line match twice and this proof refuse to run.
    assert_can_fail([Mutation(SRC,
                              "    if out.returncode != 0:\n"
                              "        raise SystemExit(f\"git {' '.join(args)} failed: {out",
                              "    if False:\n"
                              "        raise SystemExit(f\"git {' '.join(args)} failed: {out",
                              expect_occurrences=1)],
                    lambda: run_pytest(
                        f"{THIS}::test_a_failed_git_command_is_refused", ROOT),
                    "a failed git command read as no changes")


# Sprint 37 i2: the push gate runs the refusal check.

def _gate(monkeypatch, code=1, head=False):
    calls = []
    monkeypatch.setattr(sp, "names_head", lambda base: head)
    monkeypatch.setattr(sp, "refusals",
                        lambda base: calls.append(base) or code)
    return calls


def test_the_push_gate_runs_the_refusal_check(monkeypatch):
    calls = _gate(monkeypatch, code=1)
    assert sp.gate_refusals("origin/b", {"scripts/x.py"}, []) == 1
    assert calls == ["origin/b"]


def test_the_refusal_check_is_skipped_where_it_cannot_apply(monkeypatch):
    calls = _gate(monkeypatch)
    assert sp.gate_refusals("origin/b", {"docs/x.md"}, []) == 0
    assert sp.gate_refusals("origin/b", {"scripts/x.py"}, ["-k", "x"]) == 0
    calls_head = _gate(monkeypatch, head=True)
    assert sp.gate_refusals("HEAD", {"scripts/x.py"}, []) == 0
    assert calls == [] and calls_head == []


def test_a_failed_refusal_check_is_not_recorded(monkeypatch, capsys):
    _gate(monkeypatch, code=1)
    monkeypatch.setattr(sp, "other_changes", lambda: [])
    monkeypatch.setattr(sp, "changed_files", lambda base: {"scripts/x.py"})
    monkeypatch.setattr(sp, "select_tests", lambda changed: [])
    monkeypatch.setattr(sp, "git", lambda *a: ["0" * 40])
    monkeypatch.setattr(sp, "fingerprint", lambda rev: "f" * 64)
    monkeypatch.setattr(sp, "note_pass", lambda *a: "NOTE_PASS_CALLED")
    assert sp.main(["--tests", "--base", "origin/b"]) == 1
    assert "NOTE_PASS_CALLED" not in capsys.readouterr().err


def test_the_gate_refusal_rule_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SRC, "        rc = gate_refusals(args.base, "
                              + "changed, extra)\n", "        pass\n",
                              expect_occurrences=1)],
                    lambda: run_pytest(
                        f"{THIS}::test_a_failed_refusal_check_is_not_recorded",
                        ROOT), "the gate skips the refusal check")
    assert_can_fail([Mutation(SRC, "    if extra or names_head(base) or not "
                              + "measured_modules(changed):\n",
                              "    if extra or names_head(base):\n",
                              expect_occurrences=1)],
                    lambda: run_pytest(
                        f"{THIS}::test_the_refusal_check_is_skipped_where_it_"
                        "cannot_apply", ROOT),
                    "the check runs on a document-only push")
