"""Break the thing, CHECK THE BYTES, then run the guard.

F89, Sprint 18 Task D. The rule "prove a guard FAILS, do not claim it works
because the suite is green" has been in CLAUDE.md since Sprint 16. Sprint 17
violated it SIX TIMES, every one by its own author, and in each case the
injection reported success while proving nothing:

  1. A `delim in quoted` branch in the F82 hook was unreachable dead code, so
     deleting it broke no test.
  2. `test_bypass_token_allows` passed for two different wrong reasons in
     succession -- first a body the hook allows anyway, then a trailing comment
     that defeated the opener pattern.
  3. The gate report's `0.7671` appears THREE times; `replace(..., 1)` left two
     behind and the assertion still found it.
  4. The missing-phase marker asserted a phrase `build()` supplies as a
     fallback anyway.
  5. The frozen-clock mutation hit `main()` while the test called `build()`.
  6. A hook payload of `{}` exited at an early gate, so all four cases read as
     ALLOW.

Cases 3 and 6 are what this module makes impossible. Cases 1, 2, 4 and 5 are
test-design faults that no helper can catch, and `assert_can_fail` addresses
them differently: by insisting the baseline is green, the mutation is real, and
the suite goes RED, rather than by trusting any one of those.

THE RULE THIS ENCODES: a mutation must be verified THROUGH THE SAME ACCESSOR
THE TEST USES. It is not enough that the file changed on disk; what matters is
that the value the assertion reads is gone.
"""
from __future__ import annotations

import subprocess
import sys
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterator


def _read(path: Path) -> str:
    """The file's text with its line endings exactly as on disk.

    `Path.read_text` folds CRLF to LF and `Path.write_text` expands LF to the
    platform's line ending. On Windows that pair rewrote an LF-only file (a
    shell hook) with CRLF -- breaking its shebang, so a mutation failed for the
    wrong reason -- and then passed the restore check, because the read folded
    the CRLF back (found in PR #159 review work, Sprint 22). newline=""
    disables both translations.
    """
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


PROOF_COPY = ".proof_copy"      # F255: the marker `select_proofs.py --run` writes


def _work_tree(path: Path) -> Path | None:
    """The git work tree holding `path` (a folder with `.git`, a folder in a
    main checkout or a file in a worktree), or None outside any tree."""
    for parent in Path(path).resolve().parents:
        if (parent / ".git").exists():
            return parent
    return None


def check_writable(path: Path) -> None:
    """F255 (Sprint 37 i7 option d): refuse to write a file in a git work
    tree that is not a proof copy.

    A proof run that is stopped (TaskStop, a closed terminal) never reaches
    `injected`'s restore, and the mutated, vacuous guard stays in the
    tracked tree. It happened once, on 2026-12-15, to
    `test_decisions_stored_in_full.py`. `scripts/select_proofs.py --run`
    runs the proofs in a disposable worktree marked with `.proof_copy`, so
    a stopped run leaves its damage only there. A file outside any work
    tree (a test's temporary folder) is not refused. F227's in-memory
    mutations write nothing and are not affected.
    """
    tree = _work_tree(path)
    if tree is not None and not (tree / PROOF_COPY).is_file():
        raise InjectionError(
            f"refusing to write {path}: {tree} is not a proof copy (no "
            f"{PROOF_COPY} marker). A stopped proof would leave this file "
            "mutated in the tracked tree. Run proofs with "
            "`scripts/select_proofs.py --run`, which makes the copy (F255).")


def _write(path: Path, text: str) -> None:
    check_writable(path)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    _drop_bytecode(path)


def _drop_bytecode(path: Path) -> None:
    """Remove a module's cached bytecode after every write.

    Python reuses `__pycache__` when the source's mtime and size match the
    cache. A mutation that keeps the size ("= 2" to "= 1") and a restore in
    the same second both match, so a reload ran the MUTATED bytecode against
    restored source. Measured in Sprint 26 IMP-4: after a passing proof, the
    script on disk read 2 and the imported module read 1, and the next run's
    baseline failed. Removing the cache makes every import read the bytes
    on disk.

    Pytest keeps a second cache for a test module it rewrites for
    assertions (`<name>.cpython-312-pytest-<version>.pyc`), validated the
    same way. Sprint 28: a same-size mutation of a TEST module left that
    cache stale, so CI ran the mutated test after the restore and three
    proofs reported "did not return to GREEN". Every `<name>.*.pyc` beside
    the module is removed.
    """
    if path.suffix != ".py":
        return
    import importlib.util
    try:
        cached = Path(importlib.util.cache_from_source(str(path)))
    except (NotImplementedError, ValueError):
        return                          # no cache tag: nothing is cached
    try:
        cached.unlink(missing_ok=True)
        for other in cached.parent.glob(f"{path.stem}.*.pyc"):
            other.unlink(missing_ok=True)
    except OSError as exc:
        # A cache that cannot be removed (a locked file on Windows) leaves
        # the defect this function exists for in place, so the injection's
        # result would mean nothing (PR #21 review).
        raise InjectionError(
            f"could not drop cached bytecode for {path}: {exc}") from exc


class InjectionError(RuntimeError):
    """The injection itself was invalid, so its result means nothing.

    Deliberately distinct from a test failure. A test that fails tells you
    something about the code; an injection that could not be applied tells you
    only that you learned nothing, and must never be reported as a pass.
    """


@dataclass
class Mutation:
    """One edit to one file, with the checks that make its result meaningful."""

    path: Path
    old: str
    new: str
    expect_occurrences: int | None = None

    def apply(self) -> str:
        """Replace EVERY occurrence and verify none survives.

        `replace(old, new, 1)` is banned here by construction. The gate
        report's 0.7671 case failed exactly that way: three occurrences, one
        replaced, the assertion still satisfied by the other two, and the
        injection reported as a passing guard.
        """
        original = _read(self.path)
        count = original.count(self.old)

        if count == 0:
            raise InjectionError(
                f"injection target not found in {self.path.name}: "
                f"{self.old[:70]!r}. The target moved; this injection would "
                "have reported success while changing nothing.")
        if self.expect_occurrences is not None and count != self.expect_occurrences:
            raise InjectionError(
                f"expected {self.expect_occurrences} occurrence(s) of the "
                f"target in {self.path.name}, found {count}. Either the file "
                "changed or the injection is aimed at the wrong thing.")

        mutated = original.replace(self.old, self.new)
        if mutated == original:
            raise InjectionError(
                f"the mutation changed nothing in {self.path.name}; old and "
                "new are equivalent")

        _write(self.path, mutated)

        on_disk = _read(self.path)
        remaining = on_disk.count(self.old)
        if remaining:
            raise InjectionError(
                f"{remaining} occurrence(s) of the target SURVIVE in "
                f"{self.path.name} after the write. The guard may still read "
                "one of them, which is how an injection passes while proving "
                "nothing.")
        return original


@contextmanager
def injected(*mutations: Mutation) -> Iterator[None]:
    """Apply mutations, yield, then restore and VERIFY the restore.

    A test that mutates a tracked file and dies without restoring leaves the
    repository in the broken state. Restoration is asserted, not assumed.
    """
    if not mutations:
        raise InjectionError("no mutations supplied")

    for m in mutations:
        check_writable(m.path)      # F255: before any write, so no restore runs
    originals: list[tuple[Path, str]] = []
    try:
        for m in mutations:
            # RECORD BEFORE APPLYING. apply() writes the file and only then
            # checks that no occurrence of the target survived, so a mutation
            # whose `new` contains `old` -- or any future write-then-raise
            # path -- leaves the file mutated and raises. Appending its RETURN
            # value meant that file was never recorded, so this finally could
            # not restore it, contradicting the docstring above.
            #
            # Measured, not reasoned: injecting "VALUE" -> "XVALUEX" left the
            # file reading "XVALUEX = 1" with no restore. Found by Copilot on
            # PR #139.
            originals.append((m.path, _read(m.path)))
            m.apply()
        yield
    finally:
        for path, text in reversed(originals):
            _write(path, text)
            if _read(path) != text:
                raise InjectionError(
                    f"FAILED TO RESTORE {path}. The working tree is dirty and "
                    "the file it guards may be unprotected.")


def in_memory(m: Mutation) -> bool:
    """F227: may this mutation be applied at import, not on disk? A Python
    module that is not a test file or a conftest. A test file is imported
    by pytest's own rewriting loader, and any other file (a hook script, a
    document) is read by path, so those still write the file."""
    p = Path(m.path)
    return (p.suffix == ".py" and not p.name.startswith("test_")
            and p.name != "conftest.py")


def _check_in_memory(m: Mutation) -> None:
    """The checks `Mutation.apply` makes, on the text, with no write."""
    original = _read(m.path)
    count = original.count(m.old)
    if count == 0:
        raise InjectionError(
            f"injection target not found in {Path(m.path).name}: "
            f"{m.old[:70]!r}. The target moved; this injection would have "
            "reported success while changing nothing.")
    if m.expect_occurrences is not None and count != m.expect_occurrences:
        raise InjectionError(
            f"expected {m.expect_occurrences} occurrence(s) of the target in "
            f"{Path(m.path).name}, found {count}. Either the file changed or "
            "the injection is aimed at the wrong thing.")
    mutated = original.replace(m.old, m.new)
    if mutated == original:
        raise InjectionError(
            f"the mutation changed nothing in {Path(m.path).name}; old and new "
            "are equivalent")
    if m.old in mutated:
        raise InjectionError(
            f"occurrence(s) of the target SURVIVE in {Path(m.path).name} after "
            "the replacement")


_ACTIVE: dict = {}       # the in-memory spec `run_pytest` passes on, if any


def _run_in_memory(mutations: list[Mutation], run: Callable[[], bool]):
    """Run with the module mutations applied by `injection_hook` at import
    and the rest written. Returns (passed, every module mutation reached
    the guard's process)."""
    import json
    import os
    import tempfile
    import injection_hook as hook
    mem = [m for m in mutations if in_memory(m)]
    disk = [m for m in mutations if not in_memory(m)]
    for m in mem:
        _check_in_memory(m)
    fd, spec = tempfile.mkstemp(prefix="injection_", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump([{"path": str(Path(m.path).resolve()), "old": m.old,
                        "new": m.new} for m in mem], fh)
        _ACTIVE["spec"] = spec
        try:
            if disk:
                with injected(*disk):
                    passed = run()
            else:
                passed = run()
        finally:
            _ACTIVE.clear()
        applied = set()
        if os.path.exists(spec + ".applied"):
            with open(spec + ".applied", encoding="utf-8") as fh:
                applied = {line.strip() for line in fh if line.strip()}
        reached = all(hook.key(Path(m.path).resolve()) in applied for m in mem)
        return passed, reached
    finally:
        for p in (spec, spec + ".applied"):
            try:
                os.unlink(p)
            except OSError:
                pass


def assert_can_fail(mutations: list[Mutation],
                    run: Callable[[], bool],
                    label: str = "") -> dict:
    """Assert the guard is GREEN, goes RED under mutation, and returns GREEN.

    `run` returns True for pass. All three legs are checked because any one of
    them alone is satisfiable by a vacuous test: a guard that is already red
    proves nothing by going red, and one that stays red after restoration has
    been left broken.

    F227 (Sprint 36): a mutation of an imported module is applied in memory
    first, by `injection_hook` in the proof's pytest process, so the
    working tree is not touched and proofs can overlap. It counts only if
    the hook reports it applied every module mutation AND the guard went
    red. Otherwise (the module is run in a subprocess, loaded by path, or
    `run` does not use `run_pytest`) the proof falls back to writing the
    files, as before, and the file-writing mutations are printed. Returns
    {"mode": "memory" or "file", "file_writing": [paths written]}.
    """
    what = f" [{label}]" if label else ""

    if not run():
        raise InjectionError(
            f"the guard is ALREADY FAILING before any mutation{what}; its "
            "behaviour under injection would mean nothing")

    mode = "file"
    if any(in_memory(m) for m in mutations):
        passed, reached = _run_in_memory(mutations, run)
        if reached and not passed:
            mode = "memory"
    if mode == "file":
        with injected(*mutations):
            if run():
                raise AssertionError(
                    f"VACUOUS GUARD{what}: the suite stayed GREEN with the "
                    "thing it guards broken. A test that cannot fail is worse "
                    "than no test, because it buys false confidence.")
        writing = [str(m.path) for m in mutations]
    else:
        writing = [str(m.path) for m in mutations if not in_memory(m)]
    if writing:
        print(f"file-writing mutation(s){what}: {sorted(set(writing))}",
              file=sys.stderr)

    if not run():
        raise InjectionError(
            f"the guard did not return to GREEN after restoration{what}; the "
            "working tree may still be mutated")
    return {"mode": mode, "file_writing": sorted(set(writing))}


def run_pytest(target: str, root: Path | None = None) -> bool:
    """True when the target passes. The usual `run` for assert_can_fail.

    Takes a node id, not a whole suite: pointing this at everything makes a
    green result meaningless, because an unrelated failure elsewhere would
    read as the guard firing.

    Inside `assert_can_fail`'s in-memory leg it loads `injection_hook`
    into the pytest process and names the mutations through
    `INJECTION_SPEC` (F227).
    """
    import os
    cmd = [sys.executable, "-m", "pytest", target, "-q", "-p", "no:cacheprovider"]
    env = dict(os.environ)
    env.pop("INJECTION_SPEC", None)      # a proof nested in a proof run
    if _ACTIVE.get("spec"):
        here = str(Path(__file__).resolve().parent)
        env["PYTHONPATH"] = os.pathsep.join(
            [here] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else []))
        env["INJECTION_SPEC"] = _ACTIVE["spec"]
        cmd += ["-p", "injection_hook"]
    r = subprocess.run(cmd, cwd=str(root or Path.cwd()), capture_output=True,
                       text=True, env=env)
    return r.returncode == 0
