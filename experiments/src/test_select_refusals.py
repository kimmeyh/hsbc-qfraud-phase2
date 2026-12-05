"""F210 (Sprint 36 Task H, #167): `select_proofs.py --refusals`.

End to end in a temporary git repository with this repository's
`.coveragerc`: a task diff whose new refusal no test runs is refused, one
whose refusal a test runs passes; each proven red. Zero metered.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import select_proofs as sp  # noqa: E402

SRC = ROOT / "scripts" / "select_proofs.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()

MOD_BASE = "def f(x):\n    return x\n"
MOD_NEW = ("def f(x):\n    if x < 0:\n"
           "        raise ValueError('negative')\n    return x\n")
TEST_HEAD = ("import sys, pathlib\n"
             "sys.path.insert(0, str(pathlib.Path(__file__).resolve()"
             ".parents[2] / 'scripts'))\n"
             "import mod\n\n"
             "def test_f():\n    assert mod.f(1) == 1\n")
TEST_REFUSAL = ("\n\ndef test_negative():\n    import pytest\n"
                "    with pytest.raises(ValueError):\n        mod.f(-1)\n")


def _git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True,
                   text=True)


def _repo(tmp_path, tested: bool) -> Path:
    repo = tmp_path / "repo"
    (repo / "scripts").mkdir(parents=True)
    (repo / "experiments" / "src").mkdir(parents=True)
    shutil.copy(ROOT / ".coveragerc", repo / ".coveragerc")
    (repo / "scripts" / "mod.py").write_text(MOD_BASE, encoding="utf-8")
    test = repo / "experiments" / "src" / "test_mod.py"
    test.write_text(TEST_HEAD, encoding="utf-8")
    _git(repo, "init", "-q", "-b", "base")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "add", "-A")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q",
         "--no-gpg-sign", "-m", "base")
    _git(repo, "checkout", "-q", "-b", "task")
    (repo / "scripts" / "mod.py").write_text(MOD_NEW, encoding="utf-8")
    if tested:
        test.write_text(TEST_HEAD + TEST_REFUSAL, encoding="utf-8")
    return repo


def test_only_measured_modules_are_checked():
    got = sp.measured_modules({"scripts/a.py", "experiments/src/test_a.py",
                               "experiments/phase2/src/b.py", "docs/c.md",
                               "scripts/sub/d.py", ".claude/hooks/e.py",
                               "experiments/src/conftest.py"})
    assert got == [".claude/hooks/e.py", "experiments/phase2/src/b.py",
                   "scripts/a.py"]


def test_an_untested_refusal_is_refused(tmp_path, capsys):
    assert sp.refusals("base", root=_repo(tmp_path, tested=False)) == 1
    assert "raise ValueError('negative')" in capsys.readouterr().out


def test_a_tested_refusal_passes(tmp_path):
    assert sp.refusals("base", root=_repo(tmp_path, tested=True)) == 0


def test_no_changed_module_has_nothing_to_check(tmp_path):
    repo = _repo(tmp_path, tested=False)
    (repo / "scripts" / "mod.py").write_text(MOD_BASE, encoding="utf-8")
    assert sp.refusals("base", root=repo) == 0


def test_an_unknown_base_is_refused(tmp_path):
    repo = _repo(tmp_path, tested=True)
    with pytest.raises(SystemExit, match="git merge-base .* failed"):
        sp.refusals("no_such_branch", root=repo)


def test_refusals_takes_no_other_mode():
    assert sp.main(["--refusals", "--tests"]) == 2


@pytest.mark.parametrize("old, new, node, label", [
    ("            return rc.main([\"refusal_coverage.py\", js])\n",
     "            return 0\n",
     "test_an_untested_refusal_is_refused", "the check never refuses"),
    ("    changed = set(g(\"diff\", \"--name-only\", merge))\n",
     "    changed = set()\n",
     "test_an_untested_refusal_is_refused", "the task's diff is not read"),
    ("        if out.returncode != 0:\n            raise SystemExit(f\"git",
     "        if False:\n            raise SystemExit(f\"git",
     "test_an_unknown_base_is_refused", "a failed git step passed"),
])
def test_the_refusal_check_can_fail(old, new, node, label):
    from injection import Mutation, assert_can_fail, run_pytest
    sys.path.insert(0, str(ROOT / "experiments" / "src"))
    assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_the_passing_case_can_fail():
    """A tested refusal must pass: with the test run dropped, it does not."""
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(
        SRC, "                 \"not proof\", \"-q\", \"-p\", \"no:cacheprovider\", *chosen],\n",
        "                 \"not proof\", \"-q\", \"-p\", \"no:cacheprovider\", \"-k\", \"no_such_test\", *chosen],\n",
        expect_occurrences=1)],
        lambda: run_pytest(f"{THIS}::test_a_tested_refusal_passes", ROOT),
        "the tests never run")
