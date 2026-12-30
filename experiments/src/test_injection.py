"""The injection helper must catch the injections that fooled Sprint 17.

F89 acceptance. Six injections returned GREEN in Sprint 17, every one a defect
in the verification rather than in the thing verified. This file replays the
two that a helper CAN catch mechanically, and pins the guarantees that make
the other four harder to repeat.

The distinction matters and is not a dodge:

  MECHANICAL (cases 3 and 6) -- a partial replace, and an injection whose
  mutation never reached what the assertion reads. `Mutation.apply()` makes
  both impossible.

  TEST DESIGN (cases 1, 2, 4, 5) -- dead code, a test passing for a second
  wrong reason, an assertion on a fallback value, a mutation aimed at a
  function the test does not call. No helper can detect those from the
  outside; `assert_can_fail` addresses them by refusing to accept a green
  result as evidence.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
from injection import (InjectionError, Mutation, assert_can_fail,  # noqa: E402
                       injected, run_pytest)


@pytest.fixture()
def sample(tmp_path: Path) -> Path:
    p = tmp_path / "sample.txt"
    p.write_text("alpha 0.7671 beta\nmid 0.7671 line\ntail 0.7671 end\n",
                 encoding="utf-8")
    return p


# ------------------------------------------------- case 3: partial replace

def test_every_occurrence_is_replaced_not_just_the_first(sample):
    """SPRINT 17 CASE 3. The gate report's 0.7671 appears three times.
    `replace(..., 1)` left two behind and the assertion still found it, so the
    injection reported a passing guard while proving nothing."""
    m = Mutation(sample, "0.7671", "REDACTED")
    with injected(m):
        text = sample.read_text(encoding="utf-8")
        assert "0.7671" not in text, "an occurrence survived the injection"
        assert text.count("REDACTED") == 3


def test_a_surviving_occurrence_is_an_error_not_a_pass(sample, monkeypatch):
    """If a replace could leave the target reachable, that must raise rather
    than hand back a result the caller will read as success."""
    import injection
    real = injection._write

    def partial(path, data):                     # emulate replace(..., 1)
        if path == sample:
            data = sample.read_text(encoding="utf-8").replace("0.7671", "X", 1)
        return real(path, data)

    monkeypatch.setattr(injection, "_write", partial)
    with pytest.raises(InjectionError, match="SURVIVE"):
        Mutation(sample, "0.7671", "X").apply()


def test_a_missing_target_aborts(sample):
    """SPRINT 17, TWICE: an injection whose target had moved printed
    '77 passed' while injecting nothing."""
    with pytest.raises(InjectionError, match="target not found"):
        Mutation(sample, "not-present-anywhere", "X").apply()


def test_an_unexpected_occurrence_count_aborts(sample):
    """Guards against aiming at the wrong thing: if the caller expects one
    occurrence and the file has three, the injection is not what they think."""
    with pytest.raises(InjectionError, match="expected 1 occurrence"):
        Mutation(sample, "0.7671", "X", expect_occurrences=1).apply()


def test_a_no_op_mutation_aborts(sample):
    with pytest.raises(InjectionError, match="changed nothing"):
        Mutation(sample, "0.7671", "0.7671").apply()


# --------------------------------------------------------- restoration

def test_the_file_is_restored_after_the_block(sample):
    before = sample.read_text(encoding="utf-8")
    with injected(Mutation(sample, "0.7671", "X")):
        assert sample.read_text(encoding="utf-8") != before
    assert sample.read_text(encoding="utf-8") == before


@pytest.mark.parametrize("eol", [b"\n", b"\r\n"])
def test_line_endings_survive_the_mutation_and_the_restore(tmp_path, eol):
    """Compared as BYTES. Read as text, a CRLF file and its LF copy look
    identical, which is how the defect passed the restore check: on Windows
    an LF-only shell hook was rewritten with CRLF, breaking its shebang."""
    p = tmp_path / "hook"
    original = b"#!/bin/sh" + eol + b"VALUE=1" + eol + b"exit 0" + eol
    p.write_bytes(original)
    with injected(Mutation(p, "VALUE=1", "VALUE=2")):
        assert p.read_bytes() == original.replace(b"VALUE=1", b"VALUE=2")
    assert p.read_bytes() == original


def test_the_file_is_restored_even_when_the_body_raises(sample):
    """A test that dies mid-injection must not leave the repository broken.
    Sprint 17's amendment-token test had exactly this exposure."""
    before = sample.read_text(encoding="utf-8")
    with pytest.raises(ValueError):
        with injected(Mutation(sample, "0.7671", "X")):
            raise ValueError("boom")
    assert sample.read_text(encoding="utf-8") == before


def test_multiple_mutations_all_restore(tmp_path):
    a = tmp_path / "a.txt"
    b = tmp_path / "b.txt"
    a.write_text("aaa\n", encoding="utf-8")
    b.write_text("bbb\n", encoding="utf-8")
    with injected(Mutation(a, "aaa", "xxx"), Mutation(b, "bbb", "yyy")):
        assert a.read_text(encoding="utf-8") == "xxx\n"
        assert b.read_text(encoding="utf-8") == "yyy\n"
    assert a.read_text(encoding="utf-8") == "aaa\n"
    assert b.read_text(encoding="utf-8") == "bbb\n"


# ------------------------------------------- case 6: the three-leg check

def test_a_vacuous_guard_is_reported_as_such(sample):
    """SPRINT 17 CASES 1, 2, 4 AND 5 in one shape: the suite stays green with
    the thing it guards broken."""
    with pytest.raises(AssertionError, match="VACUOUS GUARD"):
        assert_can_fail([Mutation(sample, "0.7671", "X")],
                        run=lambda: True, label="always green")


def test_an_already_failing_guard_aborts(sample):
    """SPRINT 17 CASE 6: the hook exited at an early gate, so every case read
    as ALLOW. A guard that is already red proves nothing by going red."""
    with pytest.raises(InjectionError, match="ALREADY FAILING"):
        assert_can_fail([Mutation(sample, "0.7671", "X")],
                        run=lambda: False, label="already red")


def test_a_real_guard_passes_all_three_legs(sample):
    """Green -> red under mutation -> green again."""
    def run() -> bool:
        return "0.7671" in sample.read_text(encoding="utf-8")

    assert_can_fail([Mutation(sample, "0.7671", "X")], run=run, label="real")
    assert run(), "the guard did not return to green"


def test_a_guard_that_stays_red_after_restoration_aborts(tmp_path):
    """Catches a helper that restores the bytes but leaves other state
    broken -- reported rather than silently passing."""
    p = tmp_path / "s.txt"
    p.write_text("value\n", encoding="utf-8")
    calls = {"n": 0}

    def run() -> bool:
        calls["n"] += 1
        return calls["n"] == 1          # green once, then red forever

    with pytest.raises(InjectionError, match="did not return to GREEN"):
        assert_can_fail([Mutation(p, "value", "X")], run=run)


# ------------------------------------------------------------- run_pytest

def test_run_pytest_reports_pass_and_fail(tmp_path):
    ok = tmp_path / "test_ok.py"
    bad = tmp_path / "test_bad.py"
    ok.write_text("def test_a():\n    assert True\n", encoding="utf-8")
    bad.write_text("def test_b():\n    assert False\n", encoding="utf-8")
    assert run_pytest(str(ok), root=tmp_path) is True
    assert run_pytest(str(bad), root=tmp_path) is False


# ---------------------------------------- the helper against a REAL guard

def test_the_helper_proves_a_real_repository_guard_can_fail():
    """End-to-end on live files, not a tmp_path fixture.

    `test_the_blas_field_is_a_blas_not_a_numpy_version` exists because Sprint
    17 shipped a field named `blas` that held a numpy version, and the test
    guarding it asserted only presence and truthiness -- it passed on the
    degraded value. This proves the REPLACEMENT guard is not vacuous, using
    the helper rather than a hand-rolled harness.
    """
    store = ROOT / "experiments" / "src" / "store.py"
    target = "experiments/src/test_row_environment.py"
    node = f"{target}::test_the_blas_field_is_a_blas_not_a_numpy_version"

    if not store.exists():
        pytest.skip("store.py not present")

    assert_can_fail(
        [Mutation(store,
                  'env["blas"] = blas or "unavailable (numpy exposes no BLAS identity)"',
                  'env["blas"] = "numpy-" + str(env["numpy"])',
                  expect_occurrences=1)],
        run=lambda: run_pytest(node, root=ROOT),
        label="blas field reports a real BLAS")


def test_a_mutation_that_writes_then_raises_is_still_restored(tmp_path):
    """apply() writes the file BEFORE checking that no target survived.

    A mutation whose `new` contains `old` trips that check: the file is on
    disk mutated, and apply() raises. The first version recorded the original
    from apply()'s RETURN value, so a mutation that raised was never recorded
    and the `finally` had nothing to restore -- leaving a tracked source file
    silently altered, which is the exact outcome injected() promises to
    prevent.

    Measured before the fix: the file read "XVALUEX = 1" afterwards.
    Found by Copilot on PR #139.
    """
    f = tmp_path / "target.py"
    f.write_text("VALUE = 1\n", encoding="utf-8")

    with pytest.raises(InjectionError):
        with injected(Mutation(f, "VALUE", "XVALUEX")):
            pass

    assert f.read_text(encoding="utf-8") == "VALUE = 1\n", (
        "a mutation that wrote and then raised left the file altered")


def test_a_partial_application_restores_the_mutations_that_landed(tmp_path):
    """Mutation 2 of 2 fails to apply; mutation 1 must still be undone.

    NOT a guard on the PR #139 restore fix: this case passes under the old
    code too, because mutation 2 fails at the target-not-found check before
    any write, so mutation 1's return value was already recorded. Verified by
    reverting the fix and watching this stay green while the test above went
    red.

    It is kept as a behavioral pin on the ordering contract -- `originals` is
    appended per mutation inside the `try`, not built up front -- and labeled
    so nobody later mistakes it for coverage of the write-then-raise path.
    """
    f = tmp_path / "two.py"
    f.write_text("A = 1\nB = 2\n", encoding="utf-8")

    with pytest.raises(InjectionError):
        with injected(Mutation(f, "A = 1", "A = 99"),
                      Mutation(f, "NOT_PRESENT_ANYWHERE", "x")):
            pass

    assert f.read_text(encoding="utf-8") == "A = 1\nB = 2\n", (
        "the first mutation leaked when the second failed to apply")


def test_a_same_size_mutation_is_seen_by_a_reload_and_so_is_the_restore(
        tmp_path, monkeypatch):
    """Sprint 26 IMP-4: Python reuses cached bytecode when the source's mtime
    and size match. "V = 2" -> "V = 1" keeps the size, and the write and the
    restore land in the same second, so without dropping the cache a reload
    ran the mutated module after the restore. Several cycles, because a
    single one can straddle a second boundary and pass by luck."""
    import importlib

    mod = tmp_path / "same_size_target.py"
    mod.write_text("V = 2\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.delitem(sys.modules, "same_size_target", raising=False)
    # By name, not an import statement: test_requirements_complete.py reads
    # import statements, and this module exists only in tmp_path.
    t = importlib.import_module("same_size_target")
    try:
        for _ in range(3):
            with injected(Mutation(mod, "V = 2", "V = 1",
                                   expect_occurrences=1)):
                assert importlib.reload(t).V == 1, "mutation not seen"
            assert importlib.reload(t).V == 2, "stale bytecode after restore"
    finally:
        sys.modules.pop("same_size_target", None)


def test_pytests_rewrite_cache_is_dropped_too(tmp_path):
    """Sprint 28: pytest's assertion-rewrite cache for a test module is a
    second .pyc beside the normal one; a stale one ran a mutated test after
    its restore in CI. Both must go after every write."""
    import importlib.util
    import injection as inj
    mod = tmp_path / "test_target.py"
    mod.write_text("V = 2\n", encoding="utf-8")
    normal = Path(importlib.util.cache_from_source(str(mod)))
    normal.parent.mkdir(exist_ok=True)
    rewrite = normal.parent / "test_target.cpython-312-pytest-8.4.2.pyc"
    keep = normal.parent / "test_target_other.cpython-312.pyc"
    for p in (normal, rewrite, keep):
        p.write_bytes(b"stale")
    inj._drop_bytecode(mod)
    assert not normal.exists() and not rewrite.exists()
    assert keep.exists(), "another module's cache was removed"


def test_the_rewrite_cache_drop_can_fail():
    import injection as inj
    root = Path(__file__).resolve().parents[2]
    inj.assert_can_fail(
        [Mutation(Path(inj.__file__),
                  '        for other in cached.parent.glob(f"{path.stem}.*.pyc"):\n'
                  "            other.unlink(missing_ok=True)\n",
                  "", expect_occurrences=1)],
        lambda: inj.run_pytest(
            "experiments/src/test_injection.py::"
            "test_pytests_rewrite_cache_is_dropped_too", root),
        "pytest's rewrite cache kept")


def test_a_cache_that_cannot_be_dropped_aborts_the_injection(tmp_path,
                                                             monkeypatch):
    """PR #21 review: swallowing the unlink error left the stale bytecode
    in place, so the proof would mean nothing. It must abort instead."""
    import injection as inj
    f = tmp_path / "locked.py"
    f.write_text("V = 2\n", encoding="utf-8")

    def locked(self, missing_ok=False):
        raise PermissionError("locked")
    monkeypatch.setattr(Path, "unlink", locked)
    with pytest.raises(InjectionError, match="could not drop cached bytecode"):
        inj._drop_bytecode(f)
    inj._drop_bytecode(tmp_path / "data.json")      # not a module: no-op


# ------------------------------------- F227: mutations applied in memory

def _module_and_test(tmp_path):
    mod = tmp_path / "target_mod.py"
    mod.write_text("VALUE = 1\n", encoding="utf-8")
    test = tmp_path / "test_target.py"
    test.write_text(
        "import sys, pathlib\n"
        "sys.path.insert(0, str(pathlib.Path(__file__).parent))\n"
        "import target_mod\n\n"
        "def test_value():\n"
        "    assert target_mod.VALUE == 1\n", encoding="utf-8")
    return mod, test


def test_which_mutations_may_run_in_memory(tmp_path):
    import injection as inj
    assert inj.in_memory(Mutation(tmp_path / "mod.py", "a", "b"))
    for name in ("test_mod.py", "conftest.py", "hook.sh", "doc.md"):
        assert not inj.in_memory(Mutation(tmp_path / name, "a", "b"))


def test_an_imported_module_is_mutated_without_touching_the_file(tmp_path):
    """F227 acceptance: the working tree is byte-identical during the
    mutated run, and the guard still goes red."""
    import injection as inj
    mod, test = _module_and_test(tmp_path)
    before = mod.read_bytes()
    seen = []

    def run():
        seen.append(mod.read_bytes())
        return inj.run_pytest(str(test), root=tmp_path)

    got = assert_can_fail([Mutation(mod, "VALUE = 1", "VALUE = 2",
                                     expect_occurrences=1)], run, "memory")
    assert got == {"mode": "memory", "file_writing": []}
    assert seen == [before] * 3 and mod.read_bytes() == before


def test_a_module_the_hook_cannot_reach_falls_back_to_the_file(tmp_path):
    """`run` that does not go through run_pytest never loads the hook, so
    the proof writes the file, as before F227, and says so."""
    mod, _ = _module_and_test(tmp_path)

    def run():
        return "VALUE = 1" in mod.read_text(encoding="utf-8")

    got = assert_can_fail([Mutation(mod, "VALUE = 1", "VALUE = 2")], run, "fb")
    assert got == {"mode": "file", "file_writing": [str(mod)]}
    assert mod.read_text(encoding="utf-8") == "VALUE = 1\n"


def test_a_guard_green_in_memory_falls_back_to_the_file(tmp_path):
    """The hook applies the mutation, but the guard reads the file's text,
    so the in-memory run stays green. That is not a proof: the mutation
    is written to the file and the guard run again."""
    import injection as inj
    mod, _ = _module_and_test(tmp_path)
    test = tmp_path / "test_reads_text.py"
    test.write_text(
        "import sys, pathlib\n"
        "HERE = pathlib.Path(__file__).parent\n"
        "sys.path.insert(0, str(HERE))\n"
        "import target_mod\n\n"
        "def test_text():\n"
        "    assert 'VALUE = 1' in (HERE / 'target_mod.py').read_text()\n",
        encoding="utf-8")
    got = assert_can_fail([Mutation(mod, "VALUE = 1", "VALUE = 2")],
                          lambda: inj.run_pytest(str(test), root=tmp_path))
    assert got == {"mode": "file", "file_writing": [str(mod)]}


def test_an_in_memory_target_that_is_absent_aborts(tmp_path):
    import injection as inj
    mod, test = _module_and_test(tmp_path)
    with pytest.raises(InjectionError, match="target not found"):
        assert_can_fail([Mutation(mod, "VALUE = 9", "VALUE = 2")],
                        lambda: inj.run_pytest(str(test), root=tmp_path))


def test_the_hook_is_what_applies_the_mutation_can_fail():
    """F227 acceptance: break the hook's replacement and the in-memory
    proof above no longer runs in memory."""
    import injection as inj
    hook = Path(inj.__file__).with_name("injection_hook.py")
    inj.assert_can_fail(
        [Mutation(hook, "    out = source.replace(old, new)\n    if old in out:\n",
                  "    out = source\n    if False:\n", expect_occurrences=1)],
        lambda: inj.run_pytest(
            "experiments/src/test_injection.py::"
            "test_an_imported_module_is_mutated_without_touching_the_file",
            ROOT),
        "the hook applies nothing")


# ------------------------------- F227 refusals, each called in process

THIS = Path(__file__).relative_to(ROOT).as_posix()
INJ = ROOT / "experiments" / "src" / "injection.py"
HOOK = ROOT / "experiments" / "src" / "injection_hook.py"


# ------------------------------------- F255: writes only in a proof copy

def _tree(tmp_path, marked):
    """A fake work tree: a `.git` folder, a file, and the marker if asked."""
    (tmp_path / ".git").mkdir()
    if marked:
        (tmp_path / ".proof_copy").write_text("x", encoding="utf-8")
    f = tmp_path / "guarded.py"
    f.write_text("LIMIT = 2\n", encoding="utf-8")
    return f


def test_a_linked_worktree_is_a_work_tree(tmp_path):
    """In a linked worktree `.git` is a file."""
    import injection
    (tmp_path / ".git").write_text("gitdir: x", encoding="utf-8")
    assert injection._work_tree(tmp_path / "a.py") == tmp_path.resolve()


def test_the_worktree_rule_can_fail():
    assert_can_fail(
        [Mutation(ROOT / "experiments" / "src" / "injection.py",
                  '        if (parent / ".git").exists():',
                  '        if (parent / ".git").is_dir():',
                  expect_occurrences=1)],
        lambda: run_pytest(
            f"{THIS}::test_a_linked_worktree_is_a_work_tree", ROOT),
        "a linked worktree not seen as a work tree")


def test_a_write_in_a_work_tree_without_the_marker_is_refused(tmp_path):
    f = _tree(tmp_path, marked=False)
    with pytest.raises(InjectionError, match="not a proof copy"):
        Mutation(f, "LIMIT = 2", "LIMIT = 1").apply()
    assert f.read_text(encoding="utf-8") == "LIMIT = 2\n"


def test_injected_refuses_before_any_write(tmp_path):
    f = _tree(tmp_path, marked=False)
    with pytest.raises(InjectionError, match="not a proof copy"):
        with injected(Mutation(f, "LIMIT = 2", "LIMIT = 1")):
            pass
    assert f.read_text(encoding="utf-8") == "LIMIT = 2\n"


def test_a_write_in_a_marked_copy_is_allowed(tmp_path):
    f = _tree(tmp_path, marked=True)
    with injected(Mutation(f, "LIMIT = 2", "LIMIT = 1")):
        assert f.read_text(encoding="utf-8") == "LIMIT = 1\n"
    assert f.read_text(encoding="utf-8") == "LIMIT = 2\n"


def test_this_tree_is_refused_unless_it_is_a_copy():
    import injection
    if (ROOT / ".proof_copy").is_file():
        injection.check_writable(INJ)         # the copy: allowed
    else:
        with pytest.raises(InjectionError, match="not a proof copy"):
            injection.check_writable(INJ)


def test_the_marker_is_never_tracked():
    import subprocess
    out = subprocess.run(["git", "ls-files", ".proof_copy"], cwd=ROOT,
                         capture_output=True, text=True, check=True)
    assert out.stdout.strip() == "", "a tracked marker disables F255"
    ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    assert "/.proof_copy" in ignore.splitlines()


def test_the_proof_copy_refusal_can_fail():
    assert_can_fail(
        [Mutation(INJ, "    if tree is not None and not (tree / PROOF_COPY)"
                       ".is_file():\n", "    if False:\n",
                  expect_occurrences=1)],
        lambda: run_pytest(
            f"{THIS}::test_a_write_in_a_work_tree_without_the_marker_is_refused",
            ROOT), "a write outside a proof copy")
    assert_can_fail(
        [Mutation(INJ, "        check_writable(m.path)      # F255",
                  "        pass  # F255", expect_occurrences=1),
         Mutation(INJ, "def _write(path: Path, text: str) -> None:\n"
                       "    check_writable(path)\n",
                  "def _write(path: Path, text: str) -> None:\n",
                  expect_occurrences=1)],
        lambda: run_pytest(
            f"{THIS}::test_injected_refuses_before_any_write", ROOT),
        "injected writing before the check")

# conftest.py marks any test that calls `assert_can_fail` by name as a red
# proof, and the push job and diff coverage skip proofs. The vacuous-guard
# test below runs no subprocess (its guard is `lambda: True`), so it is
# called through this alias and stays in the push job and in coverage.
_three_legs = assert_can_fail


def test_check_in_memory_refuses_an_absent_target(tmp_path):
    import injection as inj
    mod, _ = _module_and_test(tmp_path)
    with pytest.raises(InjectionError, match="target not found"):
        inj._check_in_memory(Mutation(mod, "VALUE = 9", "VALUE = 2"))


def test_check_in_memory_refuses_an_unexpected_count(tmp_path):
    import injection as inj
    mod = tmp_path / "twice.py"
    mod.write_text("A = 1\nB = 1\n", encoding="utf-8")
    with pytest.raises(InjectionError, match="expected 1 occurrence"):
        inj._check_in_memory(Mutation(mod, "= 1", "= 2", expect_occurrences=1))


def test_check_in_memory_refuses_a_no_op(tmp_path):
    import injection as inj
    mod, _ = _module_and_test(tmp_path)
    with pytest.raises(InjectionError, match="changed nothing"):
        inj._check_in_memory(Mutation(mod, "VALUE = 1", "VALUE = 1"))


def test_check_in_memory_refuses_a_surviving_target(tmp_path):
    import injection as inj
    mod, _ = _module_and_test(tmp_path)
    with pytest.raises(InjectionError, match="SURVIVE"):
        inj._check_in_memory(Mutation(mod, "VALUE", "XVALUEX"))


def test_a_module_guard_green_in_memory_and_on_file_is_vacuous(tmp_path):
    """A .py module, so the in-memory leg runs first; the hook is never
    loaded, so the proof falls back to the file, and the guard stays green
    there too."""
    mod, _ = _module_and_test(tmp_path)
    with pytest.raises(AssertionError, match="VACUOUS GUARD"):
        _three_legs([Mutation(mod, "VALUE = 1", "VALUE = 2")],
                    run=lambda: True, label="green twice")
    assert mod.read_text(encoding="utf-8") == "VALUE = 1\n"


def test_the_hook_refuses_an_absent_target():
    import injection_hook as hook
    with pytest.raises(RuntimeError, match="not found in memory"):
        hook.mutate("VALUE = 1\n", "VALUE = 9", "VALUE = 2")


def test_the_hook_refuses_a_surviving_target():
    import injection_hook as hook
    with pytest.raises(RuntimeError, match="survives in memory"):
        hook.mutate("VALUE = 1\n", "VALUE", "XVALUEX")


def test_each_f227_refusal_can_fail():
    for path, old, new, node, label in (
            (INJ,
             "    if count == 0:\n        raise InjectionError(\n"
             '            f"injection target not found in {Path(m.path).name}: "\n',
             "    if False:\n        raise InjectionError(\n"
             '            f"injection target not found in {Path(m.path).name}: "\n',
             "test_check_in_memory_refuses_an_absent_target",
             "an absent in-memory target"),
            (INJ,
             "    if m.expect_occurrences is not None and count != m.expect_occurrences:\n",
             "    if False:\n",
             "test_check_in_memory_refuses_an_unexpected_count",
             "an unexpected in-memory count"),
            (INJ,
             "    mutated = original.replace(m.old, m.new)\n    if mutated == original:\n",
             "    mutated = original.replace(m.old, m.new)\n    if False:\n",
             "test_check_in_memory_refuses_a_no_op",
             "an in-memory no-op"),
            (INJ, "    if m.old in mutated:\n", "    if False:\n",
             "test_check_in_memory_refuses_a_surviving_target",
             "a surviving in-memory target"),
            (INJ,
             "            if run():\n                raise AssertionError(\n",
             "            if False:\n                raise AssertionError(\n",
             "test_a_module_guard_green_in_memory_and_on_file_is_vacuous",
             "a vacuous module guard"),
            (HOOK, "    if old not in source:\n", "    if False:\n",
             "test_the_hook_refuses_an_absent_target",
             "the hook's absent target"),
            (HOOK, "    if old in out:\n", "    if False:\n",
             "test_the_hook_refuses_a_surviving_target",
             "the hook's surviving target")):
        assert_can_fail([Mutation(path, old, new, expect_occurrences=1)],
                        lambda: run_pytest(f"{THIS}::{node}", ROOT), label)
