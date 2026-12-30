"""Which test files to run for this branch: their red proofs (F177
change b, Sprint 31 D8) or their ordinary tests (Sprint 31 D17 option 1).

    <venv python> scripts/select_proofs.py              list the files
    <venv python> scripts/select_proofs.py --run        run their proofs
    <venv python> scripts/select_proofs.py --tests      run their tests
    <venv python> scripts/select_proofs.py --base REF   compare with REF
    Arguments after `--` go to pytest (`-- --junitxml=out.xml`).

A red proof's answer changes only when its own test file, a file it
mutates, or the proof machinery changes
(`docs/testing/F180_PROOFS_AND_RISK_BASED_TESTING.md`). So a test file
is selected when, against the merge base with `--base` (default
`origin/develop`), plus uncommitted and untracked files:
  - the test file itself changed, or
  - a changed file is named in the test file's source, by its file name
    (`f157_spectra_algorithms.py`) or by its module stem as an import or
    a quoted string (`f157_spectra_algorithms`).
A change to the shared machinery (`injection.py`, a `conftest.py`,
`pytest.ini`) selects the test files that name it, not every file: it
selected all 58 proof files before D17, about 4 hours here (Sprint 31).

The rules above choose the ordinary tests of `--tests`. `--run`, the red
proofs, takes only the test files the branch adds or changes (Sprint 36
D8 option 1): a red proof has one-time value, proven when its test is
written or changed, so a change to a file the test names does not rerun
it. No CI job runs the proofs, and there is no rotating sample.

F255: `--run` runs the proofs in a disposable copy (`make_copy`), never
in this tree, and `injection.py` refuses to write in a tree without the
copy's `.proof_copy` marker, so a stopped proof cannot leave a mutated
guard in the tracked files.

`--tests` runs the ordinary (non-proof) tests of the selected files, plus
the repository guards in `ALWAYS` and any test file whose source names a
changed file's directory (D17 a). A changed document (`.md`) selects
nothing locally: its guards run once, in CI (F242, Sprint 37). CI's push job runs every non-proof test
on every push; it is the safety net for what this selection misses.

A passing `--tests` run records the tree it tested and its merge base, in
the git directory, for `.githooks/pre-push` (`check_pre_push.py`, Sprint
32 i2). Nothing is recorded when the run was narrowed by arguments after
`--`, when a file other than `UNTESTED_OK` is changed or untracked (the
tests would not have run on a committed tree), or when the tree changed
during the run. `--base origin/<branch>` tests only what is not pushed.
A run that can be recorded also runs the `--refusals` step when a
measured module changed, and records the pass only when that step passes
too (Sprint 37 i2, `gate_refusals`).

A `--tests` run that could be recorded (a `--base` that is not HEAD's
commit, nothing after `--`) refuses at once, naming the paths, when a file
other than `UNTESTED_OK` is changed or untracked: it ran for minutes and
then could not count (Sprint 33 i3). `--base HEAD` still tests the
uncommitted changes of a task (`docs/SPRINT_CHECKLIST.md`), and so does
any other name for HEAD's commit (`@`, `HEAD~0`, its hash): the base is
compared by `git rev-parse`, not by its spelling (F202, Sprint 34).
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = "experiments/src"
# Cheap guards over the whole repository, run on every local change.
# test_us_english.py, a document-only guard, left this list with F242
# (Sprint 37): CI's `test` job runs it on every push.
ALWAYS = ("experiments/src/test_evidence_immutability.py",
          # A new test file or proof is checked by these, which name no
          # file; both missed a local run and failed CI on 0fdcb67.
          "experiments/src/test_test_inventory.py",
          "experiments/src/test_no_duplicate_proofs.py")


def git(*args: str) -> list[str]:
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                         text=True)
    if out.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return [ln for ln in out.stdout.splitlines() if ln.strip()]


# Sprint state, not code: tracked, and changed by the task timer through
# the whole sprint, so a clean tree is never reached while a task runs.
# It is the one path a pushed tree may differ from the tested one in.
UNTESTED_OK = (".claude/sprint_status.json",)
MARKER = "select_proofs_passed"          # under the git directory
MARKER_KEEP = 50


def fingerprint(rev: str) -> str:
    """The tree at `rev`, less `UNTESTED_OK`, as one hash."""
    lines = [ln for ln in git("ls-tree", "-r", rev)
             if ln.split("\t", 1)[1] not in UNTESTED_OK]
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def names_head(base: str) -> bool:
    """True when `base` resolves to HEAD's commit: a task run, whatever
    the spelling (`HEAD`, `@`, `HEAD~0`, a hash). A name git cannot
    resolve stops the run (`git` raises)."""
    return (git("rev-parse", "--verify", "--quiet", base + "^{commit}")
            == git("rev-parse", "HEAD"))


def other_changes() -> list[str]:
    """Changed or untracked paths besides `UNTESTED_OK`."""
    paths = [ln[3:].strip('"') for ln in
             git("status", "--porcelain", "--untracked-files=all")]
    return [p for p in paths if p not in UNTESTED_OK]


def marker_path() -> Path:
    p = Path(git("rev-parse", "--git-path", MARKER)[0])
    return p if p.is_absolute() else ROOT / p


def passed_runs() -> list[tuple[str, str]]:
    """(fingerprint, merge base) of each recorded passing run."""
    p = marker_path()
    if not p.exists():
        return []
    return [tuple(ln.split()[:2]) for ln in
            p.read_text(encoding="utf-8").splitlines() if len(ln.split()) >= 2]


def note_pass(before: str | None, merge: str, extra: list[str]) -> str:
    """Record a passing `--tests` run for the pre-push hook, or say why not."""
    if extra:
        return "not recorded for push: arguments after -- narrowed the run"
    if before is None or other_changes():
        return ("not recorded for push: files besides "
                f"{', '.join(UNTESTED_OK)} are changed or untracked; commit "
                "them and run again")
    if fingerprint("HEAD") != before:
        return "not recorded for push: HEAD changed during the run"
    runs = passed_runs() + [(before, merge)]
    marker_path().write_text("".join(f"{f} {m}\n" for f, m in
                                     runs[-MARKER_KEEP:]), encoding="utf-8")
    return f"recorded for push: HEAD's tree, tested from {merge[:9]}"


def changed_files(base: str) -> set[str]:
    merge = git("merge-base", base, "HEAD")[0]
    files = set(git("diff", "--name-only", merge))      # committed + staged + tree
    files |= set(git("ls-files", "--others", "--exclude-standard"))
    return {f.replace("\\", "/") for f in files}


def test_files() -> list[str]:
    return sorted(p.relative_to(ROOT).as_posix()
                  for p in (ROOT / TESTS).glob("test_*.py"))


def _read(f: str) -> str:
    return (ROOT / f).read_text(encoding="utf-8")


def names_file(source: str, changed: str) -> bool:
    name = Path(changed).name
    if name in source:
        return True
    stem = Path(changed).stem
    if Path(changed).suffix != ".py" or not stem.isidentifier():
        return False
    return re.search(rf"(?:\bimport\s+{re.escape(stem)}\b|\bfrom\s+"
                     rf"{re.escape(stem)}\b|[\"']{re.escape(stem)}[\"'])",
                     source) is not None


def names_directory(source: str, changed: str) -> bool:
    """The test names the changed file's directory, as a path string
    ("docs/learning") or a Path join ("docs" / "learning").

    Only a changed non-Python file in a folder two or more levels deep
    counts: a Python file is found by name, and almost every test names
    `docs` or `experiments/src`, which selected 110 of 163 files for one
    task's change on Sprint 31."""
    parts = Path(changed).parent.parts
    if Path(changed).suffix == ".py" or len(parts) < 2:
        return False
    return ("/".join(parts) in source
            or '" / "'.join(parts) in source)


def select(changed: set[str], tests: list[str] | None = None,
           read=_read) -> list[str]:
    tests = test_files() if tests is None else tests
    out = []
    for t in tests:
        if t in changed:
            out.append(t)
            continue
        src = read(t)
        if any(names_file(src, c) for c in changed if c != t):
            out.append(t)
    return out


def select_proofs(changed: set[str],
                  tests: list[str] | None = None) -> list[str]:
    """The red proofs to run: only the test files the branch adds or
    changes (Sprint 36 D8 option 1). A file the test names is not a
    trigger; a proof's value is one-time, when its test is written."""
    tests = test_files() if tests is None else tests
    return [t for t in tests if t in changed]


def is_document(path: str) -> bool:
    """A markdown document. Its guards run once, in CI (F242)."""
    return Path(path).suffix == ".md"


def select_tests(changed: set[str], tests: list[str] | None = None,
                 read=_read) -> list[str]:
    """The local gate's tests. A change to a document selects none of
    its guards here: CI's `test` job runs every non-proof test on every
    push, so a document guard ran twice (F242, Sprint 37; Sprint 36 D9
    option 1). The `ALWAYS` guards still run on every gate, a
    document-only change included (PR 173 Copilot review: this line
    first said a document change "selects nothing"). A changed test file
    is still selected, whatever it guards."""
    tests = test_files() if tests is None else tests
    code = {c for c in changed if not is_document(c)}
    chosen = set(select(code, tests, read))
    chosen |= {t for t in ALWAYS if t in tests}
    for t in tests:
        if t not in chosen and any(names_directory(read(t), c)
                                   for c in code):
            chosen.add(t)
    return sorted(chosen)


# F210 (Sprint 36 Task H): the refusal check at a task's end, as CI's
# diff-coverage step runs it (`ci.yml`), on the changed modules' own tests.
MEASURED = ("experiments/src/", "experiments/phase2/src/", "scripts/",
            ".claude/hooks/")


def measured_modules(changed: set[str]) -> list[str]:
    """The changed source files CI's diff-coverage step measures: Python
    files directly in its `--include` folders, not tests or conftests."""
    out = []
    for f in sorted(changed):
        p = Path(f)
        if (p.suffix == ".py"
                and any(f.startswith(d) and "/" not in f[len(d):]
                        for d in MEASURED)
                and not p.name.startswith("test_")
                and p.name != "conftest.py"):
            out.append(f)
    return out


def refusals(base: str, root: Path = ROOT, run=subprocess.run) -> int:
    """F210: run the changed modules' own test files under branch
    coverage, write diff-cover's JSON against the merge base with `base`,
    then apply `refusal_coverage.py`. Its exit code is returned: 0 every
    changed refusal ran, 1 one did not, 2 the check could not tell (a
    failing test, a failed step). Coverage data and reports go to a
    temporary folder, never the working tree."""
    import os
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import refusal_coverage as rc

    def g(*args):
        out = run(["git", *args], cwd=root, capture_output=True, text=True)
        if out.returncode != 0:
            raise SystemExit(f"git {' '.join(args)} failed: "
                             f"{out.stderr.strip()}")
        return [ln for ln in out.stdout.splitlines() if ln.strip()]

    merge = g("merge-base", base, "HEAD")[0]
    changed = set(g("diff", "--name-only", merge))
    changed |= set(g("ls-files", "--others", "--exclude-standard"))
    changed = {f.replace("\\", "/") for f in changed}
    modules = measured_modules(changed)
    if not modules:
        print("--refusals: no changed module is measured; nothing to check")
        return 0
    tests = sorted(p.relative_to(root).as_posix()
                   for p in (root / TESTS).glob("test_*.py"))
    chosen = select(set(modules) | {t for t in changed if t in tests},
                    tests, lambda t: (root / t).read_text(encoding="utf-8"))
    print(f"--refusals: {len(modules)} changed module(s), "
          f"{len(chosen)} test file(s)", file=sys.stderr)
    with tempfile.TemporaryDirectory(prefix="refusals_") as tmp:
        env = dict(os.environ, COVERAGE_DATA_DIR=tmp)
        rcfile = f"--rcfile={root / '.coveragerc'}"
        py = sys.executable
        t = run([py, "-m", "coverage", "run", rcfile, "-m", "pytest", "-m",
                 "not proof", "-q", "-p", "no:cacheprovider", *chosen],
                cwd=root, env=env)
        if t.returncode not in (0, 5):          # 5: no tests collected
            print("--refusals: the tests failed, so coverage cannot tell "
                  "which refusals ran", file=sys.stderr)
            return 2
        xml, js = str(Path(tmp) / "coverage.xml"), str(Path(tmp) / "dc.json")
        steps = (
            ("coverage combine", [py, "-m", "coverage", "combine", rcfile,
                                  "-q"]),
            ("coverage xml", [py, "-m", "coverage", "xml", rcfile, "-q",
                              "-o", xml]),
            ("diff-cover", [py, "-c", "import sys; from diff_cover."
                            "diff_cover_tool import main; sys.exit(main())",
                            xml, f"--compare-branch={merge}",
                            "--branch-coverage", "--format", f"json:{js}",
                            "--include", *[d + "*.py" for d in MEASURED]]))
        for name, cmd in steps:
            if run(cmd, cwd=root, env=env).returncode != 0:
                print(f"--refusals: {name} failed", file=sys.stderr)
                return 2
        cwd = os.getcwd()
        os.chdir(root)
        try:
            return rc.main(["refusal_coverage.py", js])
        finally:
            os.chdir(cwd)


def gate_refusals(base: str, changed: set[str], extra: list[str]) -> int:
    """Sprint 37 i2: a `--tests` run that can be recorded for a push (a
    base other than HEAD's commit, nothing after `--`) also runs the
    `--refusals` step when the diff changes a measured module, so a push
    whose changed refusals no test ran is refused by the pre-push hook,
    not found by CI afterwards (33 lines in 11 modules in Sprint 37).
    Returns 0 when the step is not needed or passed, else its code."""
    if extra or names_head(base) or not measured_modules(changed):
        return 0
    code = refusals(base)
    if code != 0:
        print("--tests: not recorded for push: the refusal check "
              f"exited {code}", file=sys.stderr)
    return code


PROOF_COPY = ".proof_copy"       # the marker `injection.check_writable` reads


def copy_path() -> Path:
    """A short path: the scratchpad path plus the device-sample file names
    passes Windows' 260-character limit (F255)."""
    import tempfile
    return Path(tempfile.gettempdir()) / "qfp_proofs"


def require_not_a_copy(root: Path, dest: Path) -> None:
    """Refuse to make a copy from inside a proof copy, or over the tree it
    copies. Measured 2026-12-29: a test that called `main(["--run"])`
    inside the copy made a new copy at the default path, which deleted
    the copy its own proof run was using, and five proofs failed."""
    if (Path(root) / PROOF_COPY).is_file():
        raise SystemExit(f"{root} is a proof copy; a copy is made only from "
                         "the working tree (F255)")
    r, d = Path(root).resolve(), Path(dest).resolve()
    if d == r or r in d.parents or d in r.parents:
        raise SystemExit(f"the copy {d} would overlap the tree {r}")


def make_copy(dest: Path | None = None, root: Path = ROOT,
              run=subprocess.run) -> Path:
    """F255: a disposable copy of the tree for the red proofs.

    A detached `git worktree` of HEAD, with the uncommitted and untracked
    files copied over it and deleted files removed, then the `.proof_copy`
    marker. `injection.py` refuses to write in any tree without that marker,
    so a stopped proof (TaskStop, a closed terminal) can leave a mutated
    guard only here. The copy is kept after the run for inspection; a
    stale one is removed and made again at the next run's start."""
    import shutil
    dest = Path(dest or copy_path())
    require_not_a_copy(root, dest)

    def g(*args, check=True):
        out = run(["git", *args], cwd=root, capture_output=True, text=True)
        if check and out.returncode != 0:
            raise SystemExit(f"git {' '.join(args)} failed: "
                             f"{out.stderr.strip()}")
        return [ln for ln in out.stdout.splitlines() if ln.strip()]

    if dest.exists():
        g("worktree", "remove", "--force", str(dest), check=False)
        if dest.exists():
            shutil.rmtree(dest)
    g("worktree", "prune")
    # The repository's bytes, not a CRLF checkout: with core.autocrlf
    # true, a worktree's files get CRLF while this tree's are LF, and every
    # injection target that holds a newline then misses (Sprint 38: seven
    # proofs failed in the copy only).
    g("-c", "core.autocrlf=false", "worktree", "add", "--detach", str(dest),
      "HEAD")
    changed = g("diff", "--name-only", "--no-renames", "HEAD")
    changed += g("ls-files", "--others", "--exclude-standard")
    for rel in sorted(set(changed)):
        src, dst = root / rel, dest / rel
        if src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        elif dst.exists():
            dst.unlink()                # deleted in the working tree
    (dest / PROOF_COPY).write_text(
        "Disposable copy for red proofs (F255). Safe to delete.\n",
        encoding="utf-8")
    return dest


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    argv = argv[:argv.index("--")] if "--" in argv else argv
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="origin/develop")
    ap.add_argument("--run", action="store_true",
                    help="run the selected files' proofs (-m proof)")
    ap.add_argument("--tests", action="store_true",
                    help="run the selected files' non-proof tests")
    ap.add_argument("--refusals", action="store_true",
                    help="F210: the changed modules' tests under branch "
                         "coverage, then refusal_coverage.py")
    args = ap.parse_args(argv)
    if args.refusals:
        if args.tests or args.run:
            print("--refusals takes no --tests or --run", file=sys.stderr)
            return 2
        return refusals(args.base)
    if args.tests and args.run:
        print("--tests runs ordinary tests; it takes no --run",
              file=sys.stderr)
        return 2
    if args.tests and not extra and not names_head(args.base):
        dirty = other_changes()
        if dirty:
            print("--tests would not count for a push: these paths are "
                  "changed or untracked:\n  " + "\n  ".join(dirty) +
                  "\nCommit them and run again, or use --base HEAD to test "
                  "uncommitted changes during a task", file=sys.stderr)
            return 2
    changed = changed_files(args.base)
    if args.tests:
        before = None if other_changes() else fingerprint("HEAD")
        merge = git("merge-base", args.base, "HEAD")[0]
        chosen = select_tests(changed)
        marker, what = "not proof", "test file(s) to run locally"
    else:
        chosen = select_proofs(changed)
        marker, what = "proof", "test file(s) with proofs to run"
    for t in chosen:
        print(t)
    print(f"{len(chosen)} {what}", file=sys.stderr)
    if not (args.run or args.tests):
        return 0
    # F255: proofs run in a disposable copy, the ordinary tests here.
    where = make_copy() if (args.run and chosen) else ROOT
    if where != ROOT:
        print(f"proofs run in the copy {where}", file=sys.stderr)
    rc = 0 if not chosen else subprocess.run(
        [sys.executable, "-m", "pytest", "-m", marker, "-q", "-p",
         "no:cacheprovider", *extra, *chosen], cwd=where).returncode
    if args.tests and rc == 0:
        rc = gate_refusals(args.base, changed, extra)
    if args.tests and rc == 0:
        print(note_pass(before, merge, extra), file=sys.stderr)
    return rc


if __name__ == "__main__":
    sys.exit(main())
