"""CI's one job keeps its selection (Sprint 36 D8 option 1).

The push job runs every test except the red proofs and the `slow` test,
on every pull request push. No job runs the red proofs: a proof has
one-time value and runs locally in the commit that writes or changes its
test. The job has no time limit: a slow run is analyzed and CI changed,
not cut off with its work thrown away. A push job that drops more than
the proofs, a second job, a proof step or a time limit fails here.

`conftest.py` marks a proof from its source, following the module's own
helpers (`_proof(...)` in `test_outcome_record_required.py`), so a proof
that reaches `assert_can_fail` through a helper is marked too.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"
CONFTEST = ROOT / "conftest.py"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(Path(__file__).resolve().parent))


def _text() -> str:
    return WORKFLOW.read_text(encoding="utf-8").replace("\r\n", "\n")


def _jobs() -> dict[str, str]:
    body = _text().split("\njobs:\n", 1)[1]
    out, name = {}, None
    for ln in body.splitlines():
        if ln.startswith("  ") and not ln.startswith("   ") \
                and ln.rstrip().endswith(":") and not ln.lstrip().startswith("#"):
            name = ln.strip()[:-1]
            out[name] = ""
        elif name is not None:
            out[name] += ln + "\n"
    return out


def _pytest_lines(job: str) -> list[str]:
    return [ln.strip() for ln in job.splitlines()
            if ln.strip().startswith("run: pytest")]


def test_the_push_job_leaves_out_only_the_proofs_and_slow():
    assert _pytest_lines(_jobs()["test"]) == [
        'run: pytest -m "not proof and not slow" -q --durations=25']


def test_ci_is_one_job_with_no_proofs_and_no_time_limit():
    jobs = _jobs()
    text = _text()
    # Sprint 36 D8 option 1: the full job and its proof step are gone.
    assert list(jobs) == ["test"]
    assert "select_proofs.py" not in text
    assert "assert_can_fail" not in text
    # "we need to prevent a 20 minute CI, not stop it" (team lead).
    assert "timeout-minutes" not in text
    # The push job, with its refusal gate, on every pull request push,
    # so the merged HEAD is gated (PR 92 review).
    assert "    if: github.event_name == 'pull_request'\n" in jobs["test"]
    assert "types: [opened, synchronize, reopened, ready_for_review]" in text
    assert "Test run must leave the tree clean" in jobs["test"]


# F194 (Sprint 32): `--branch-coverage`, so a branch no test took is a
# violation (`.coveragerc` sets `branch = True`).
DIFF_COVER = ("diff-cover coverage.xml --compare-branch=origin/develop "
              "--branch-coverage --format json:diff-cover.json")
# D16 option 1: the job fails only on an untested changed refusal line.
REFUSALS = "python scripts/refusal_coverage.py diff-cover.json"


def test_the_push_job_fails_a_changed_line_no_test_ran():
    """F177 change c (Sprint 31 D8), narrowed by D16 option 1: every
    process the tests start measures itself, and a changed refusal line
    no test ran fails the job. Each term is proven red below."""
    job = _jobs()["test"]
    assert "fetch-depth: 0" in job  # diff-cover needs origin/develop
    tests = job.split("- name: Tests\n", 1)[1].split("\n      - ", 1)[0]
    assert "COVERAGE_PROCESS_START: ${{ github.workspace }}/.coveragerc" in tests
    assert sum(DIFF_COVER in ln for ln in job.splitlines()) == 1
    step = job.split("- name: Diff coverage\n", 1)[1]
    assert [ln.strip() for ln in step.splitlines() if ln.strip()][-1] \
        == REFUSALS
    assert "--fail-under" not in step
    # Last, so its red cannot skip the guard and clean-tree steps.
    names = [ln.strip() for ln in job.splitlines()
             if ln.strip().startswith("- name:")]
    assert names[-1] == "- name: Diff coverage"
    # A test's removed probe module must not fail the report (d2cb10a).
    import configparser
    rc = configparser.ConfigParser(interpolation=None)
    rc.read(ROOT / ".coveragerc", encoding="utf-8")
    assert rc.getboolean("report", "ignore_errors", fallback=False)


def test_the_diff_coverage_step_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    test = f"{THIS}::test_the_push_job_fails_a_changed_line_no_test_ran"
    for old, new, label in (
            ("          fetch-depth: 0   # diff-cover", "          fetch-depth: 1   # diff-cover",
             "a shallow checkout diff-cover cannot compare"),
            ("          COVERAGE_PROCESS_START: ${{ github.workspace }}/.coveragerc\n",
             "",
             "the tests run without measuring coverage"),
            ("          python scripts/refusal_coverage.py diff-cover.json\n",
             "          python scripts/refusal_coverage.py diff-cover.json || true\n",
             "an untested refusal allowed"),
            ("--format json:diff-cover.json --include",
             "--format json:diff-cover.json --fail-under=100 --include",
             "every untested changed line failed again")):
        assert_can_fail([Mutation(WORKFLOW, old, new, expect_occurrences=1)],
                        lambda: run_pytest(test, ROOT), label)
    # The new text must not contain the old, or the injection refuses, so
    # the appended step comes with `python3` for `python` on the line above.
    assert_can_fail([Mutation(WORKFLOW,
                              "          python scripts/refusal_coverage.py diff-cover.json\n",
                              "          python3 scripts/refusal_coverage.py diff-cover.json\n"
                              "      - name: After it\n        run: true\n",
                              expect_occurrences=1)],
                    lambda: run_pytest(test, ROOT),
                    "a step after diff coverage, which its red would skip")
    assert_can_fail([Mutation(ROOT / ".coveragerc", "ignore_errors = True",
                              "ignore_errors = False", expect_occurrences=1)],
                    lambda: run_pytest(test, ROOT),
                    "a removed probe module fails the report")


def _conftest():
    spec = importlib.util.spec_from_file_location("_root_conftest", CONFTEST)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_a_proof_is_marked_directly_and_through_a_helper():
    import test_f166_docs
    import test_outcome_record_required as orr
    is_proof = _conftest().is_proof
    item = lambda f: SimpleNamespace(function=f)  # noqa: E731
    assert is_proof(item(test_f166_docs.test_the_page_check_can_fail))
    assert is_proof(item(
        orr.test_a_new_exempt_name_is_caught_even_with_the_count_raised))
    assert not is_proof(item(
        test_f166_docs.test_the_committed_pages_are_what_the_generator_renders))
    assert not is_proof(item(orr.test_the_exempt_list_only_shrinks))


def test_a_test_named_like_a_helper_is_not_a_proof():
    # PR 74 review: a substring match found the helper `_fails(` in
    # `def test_the_wrong_endpoint_fails():` and dropped a regular guard
    # from the push job.
    import test_phase2_figures_resolve as pfr
    is_proof = _conftest().is_proof
    assert not is_proof(SimpleNamespace(
        function=pfr.test_the_wrong_endpoint_fails))
    assert is_proof(SimpleNamespace(
        function=pfr.test_the_per_document_pool_can_fail))


def test_the_selection_and_marking_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    node = f"{THIS}::test_a_proof_is_marked_directly_and_through_a_helper"
    named = f"{THIS}::test_a_test_named_like_a_helper_is_not_a_proof"
    for path, old, new, label, target in (
            (CONFTEST, "                if n not in calls and called & calls:\n",
             "                if False:\n",
             "a proof behind a helper left unmarked", node),
            (CONFTEST, 'PROOF_CALLS = frozenset({"assert_can_fail", "run_pytest"})\n',
             "PROOF_CALLS = frozenset()\n",
             "no direct call marks a proof", node),
            (CONFTEST, "    return bool(_called(fn) & _proof_calls(inspect.getmodule(fn)))\n",
             "    return True\n",
             "every test marked a proof", node),
            (CONFTEST, "    return bool(_called(fn) & _proof_calls(inspect.getmodule(fn)))\n",
             "    return any(c + '(' in inspect.getsource(fn)\n"
             "               for c in _proof_calls(inspect.getmodule(fn)))\n",
             "a test named like a helper marked by substring", named)):
        assert_can_fail([Mutation(path, old, new, expect_occurrences=1)],
                        lambda target=target: run_pytest(target, ROOT), label)
    for old, new, test, label in (
            ('pytest -m "not proof and not slow" -q --durations=25\n',
             'pytest -m "not proof and not slow and not hook" -q --durations=25\n',
             "test_the_push_job_leaves_out_only_the_proofs_and_slow",
             "the push job leaves out more than the proofs"),
            ("    if: github.event_name == 'pull_request'\n",
             "    if: github.event_name == 'pull_request' && "
             "github.event.pull_request.draft\n",
             "test_ci_is_one_job_with_no_proofs_and_no_time_limit",
             "the refusal gate skipped after ready for review"),
            # Each new text holds none of its old text (the injection
            # refuses a target that survives the write).
            ("    runs-on: ubuntu-latest\n",
             "    timeout-minutes: 20\n    runs-on: ubuntu-latest  \n",
             "test_ci_is_one_job_with_no_proofs_and_no_time_limit",
             "a time limit returns"),
            ("          python scripts/refusal_coverage.py diff-cover.json\n",
             "          python3 scripts/refusal_coverage.py diff-cover.json\n"
             "\n  full:\n    runs-on: ubuntu-latest\n    steps:\n"
             "      - run: pytest -m proof\n",
             "test_ci_is_one_job_with_no_proofs_and_no_time_limit",
             "a second job"),
            ("          python scripts/refusal_coverage.py diff-cover.json\n",
             "          python3 scripts/refusal_coverage.py diff-cover.json\n"
             "      - name: Red proofs\n"
             "        run: python scripts/select_proofs.py --run\n",
             "test_ci_is_one_job_with_no_proofs_and_no_time_limit",
             "a step that runs the proofs")):
        assert_can_fail([Mutation(WORKFLOW, old, new, expect_occurrences=1)],
                        lambda test=test: run_pytest(f"{THIS}::{test}", ROOT),
                        label)
