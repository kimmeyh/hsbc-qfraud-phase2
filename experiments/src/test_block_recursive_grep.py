"""Guard tests for .claude/hooks/block_recursive_grep.py (F237, Sprint 37
Task E).

One test per refused form and per allowed look-alike. Each refusal check
and each look-alike rule has a red proof: break it, and its tests go red.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
HOOK = ROOT / ".claude" / "hooks" / "block_recursive_grep.py"
SETTINGS = ROOT / ".claude" / "settings.json"
THIS = Path(__file__).relative_to(ROOT).as_posix()
sys.path.insert(0, str(HOOK.parent))

import block_recursive_grep as hook  # noqa: E402

ALLOW, BLOCK = 0, 2

REFUSED = {
    "grep -r": "grep -r secret .",
    "grep -R": "grep -R secret docs",
    "grep --recursive": "grep --recursive secret .",
    "grep --dereference-recursive": "grep --dereference-recursive x .",
    "grep -d recurse": "grep -d recurse x .",
    "grep --directories=recurse": "grep --directories=recurse x .",
    "grouped -rn": "grep -rn secret .",
    "grouped -Rl": "grep -Rl secret .",
    "grouped -irn": "grep -irn secret docs/",
    "flag after other options": "grep -E -r 'a|b' .",
    "egrep -r": "egrep -r 'a|b' .",
    "fgrep -r": "fgrep -r token .",
    "path to grep": "/usr/bin/grep -r x .",
    "after an assignment": "LC_ALL=C grep -r x .",
    "second command": "cd docs && grep -rn x .",
    "find -exec grep": "find . -name '*.md' -exec grep -l x {} \\;",
    "find -execdir grep": "find . -execdir grep x {} +",
    "find | xargs grep": "find . -name '*.py' | xargs grep -l x",
    "Get-ChildItem -Recurse | Select-String":
        "Get-ChildItem -Recurse -Filter *.md | Select-String 'x'",
    "gci -r | sls": "gci -r *.md | sls x",
    # PR 173 review: forms the first version allowed.
    "inside a for loop": "for f in a; do grep -r x .; done",
    "inside an if": "if true; then grep -r x .; fi",
    "after env": "env grep -r x .",
    "after env with an option": "env -i grep -r x .",
    "after timeout": "timeout 5 grep -r x .",
    "after nice -n": "nice -n 10 grep -r x .",
    "in a subshell": "(grep -r x .)",
    "in a command substitution": "echo $(grep -r x .)",
    "in backticks": "echo `grep -r x .`",
    "in bash -c": "bash -c 'grep -rn x .'",
    "in sh -c, double-quoted": 'sh -c "grep -r x ."',
    "abbreviated --recursive": "grep --recursiv x .",
    "shortest --recursive": "grep --rec x .",
    "abbreviated --dereference-recursive": "grep --deref x .",
    "--directories recurse as two words": "grep --directories recurse x .",
    "abbreviated --directories": "grep --dir=recurse x .",
    "abbreviated recurse value": "grep --directories=rec x .",
    "-d with recurse attached": "grep -drecurse x .",
    "-d last in a group": "grep -id recurse x .",
}

ALLOWED = {
    "git grep": "git grep -n secret -- docs",
    "git grep -r look-alike": "git grep -rn x",
    "grep on named files": "grep -n secret docs/a.md docs/b.md",
    # The r sits inside -e's argument; only TAKES_ARGUMENT tells them apart.
    "grep with an argument holding r": "grep -eerror docs/a.md",
    "grep -m with a count": "grep -m5 -n x a.md",
    # The ; inside the quotes would split off a grep command if quoted
    # text were not stripped first.
    "quoted commit message": 'git commit -m "docs: stop; grep -rn x ."',
    "single-quoted text": "echo 'grep -rn is refused'",
    "heredoc body": "cat > notes.md <<'EOF'\ngrep -rn x .\nEOF",
    "unquoted heredoc body": "cat > notes.md <<EOF\nfind . | xargs grep x\nEOF",
    "comment line": "# grep -r x .\nls",
    "git ls-files | xargs grep": "git ls-files '*.md' | xargs grep -l x",
    "Get-ChildItem without -Recurse": "Get-ChildItem docs | Select-String x",
    "grep after --": "grep -n -- -r a.md",
    "--regexp is not --recursive": "grep --regexp=x a.md",
    "-d read": "grep -dread x a.md",
    # `re` abbreviates both `read` and `recurse`; GNU grep refuses it as
    # ambiguous, so it is not a recursive search.
    "-d with an ambiguous value": "grep -d re x a.md",
    "-d skip": "grep -d skip x a.md",
    "--directories=skip": "grep --directories=skip x a.md",
    "timeout before a plain grep": "timeout 5 grep -n x a.md",
    "bash -c with git grep": "bash -c 'git grep -n x'",
    "parentheses in quoted text": 'echo "(grep -r x .)"',
}


def run_hook(command: str, tool: str = "Bash") -> int:
    payload = json.dumps({"tool_name": tool, "tool_input": {"command": command}})
    r = subprocess.run([sys.executable, str(HOOK)], input=payload,
                       capture_output=True, text=True, cwd=str(ROOT))
    return r.returncode


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_a_refused_form_is_refused(name):
    assert hook.check_command(REFUSED[name]) is not None, name


@pytest.mark.parametrize("name", sorted(ALLOWED))
def test_a_look_alike_is_allowed(name):
    assert hook.check_command(ALLOWED[name]) is None, name


def test_the_hook_blocks_through_its_entry_point():
    assert run_hook("grep -rn x .") == BLOCK
    assert run_hook("Get-ChildItem -Recurse | Select-String x",
                    tool="PowerShell") == BLOCK


def test_the_hook_allows_through_its_entry_point():
    assert run_hook("git grep -n x") == ALLOW


def test_malformed_input_is_allowed():
    r = subprocess.run([sys.executable, str(HOOK)], input="not json",
                       capture_output=True, text=True, cwd=str(ROOT))
    assert r.returncode == ALLOW


def test_the_hook_has_no_override_token():
    src = HOOK.read_text(encoding="utf-8")
    assert "allow_recursive_grep" not in src
    assert "def main" in src


def test_the_settings_run_the_hook_on_bash_and_powershell():
    cfg = json.loads(SETTINGS.read_text(encoding="utf-8"))
    entries = [e for e in cfg["hooks"]["PreToolUse"]
               if e.get("matcher") == "Bash|PowerShell"]
    commands = [h["command"] for e in entries for h in e["hooks"]]
    assert any("block_recursive_grep.py" in c for c in commands)


# ------------------------------------------------------------ red proofs

def _proof(old: str, new: str, tests: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(HOOK, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{tests}"), label)


def test_the_short_option_refusal_can_fail():
    _proof('        if ch in "rR":\n            return True',
           '        if ch in "rR":\n            return False',
           'test_a_refused_form_is_refused[grouped -rn]', "short -r")


def test_the_long_option_refusal_can_fail():
    _proof('LONG_RECURSIVE = (("--recursive", 5), ("--dereference-recursive", 5))',
           'LONG_RECURSIVE = (("--dereference-recursive", 5),)',
           'test_a_refused_form_is_refused[grep --recursive]', "--recursive")


def test_the_long_prefix_rule_can_fail():
    _proof("    if any(len(name) >= least and full.startswith(name)",
           "    if any(len(name) >= least and full == name",
           'test_a_refused_form_is_refused[abbreviated --recursive]',
           "abbreviated long option")


def test_the_directories_rule_can_fail():
    _proof('        return is_recurse(value if eq else nxt)',
           '        return False',
           'test_a_refused_form_is_refused[--directories recurse as two words]',
           "--directories recurse")


def test_the_attached_d_rule_can_fail():
    _proof('            return is_recurse(group[i + 1:] or nxt)',
           '            return False',
           'test_a_refused_form_is_refused[-d with recurse attached]',
           "-d recurse attached")


def test_the_recurse_value_rule_can_fail():
    _proof('    return value is not None and len(value) >= 3 and "recurse".startswith(value)',
           '    return value is not None and "recurse".startswith(value)',
           'test_a_look_alike_is_allowed[-d with an ambiguous value]',
           "recurse value prefix")


def test_the_keyword_prefix_rule_can_fail():
    _proof('            "do", "then", "else", "elif", "if", "while", "until", "!", "{"}',
           '            "then", "else", "elif", "if", "while", "until", "!", "{"}',
           'test_a_refused_form_is_refused[inside a for loop]', "do keyword")


def test_the_wrapper_rule_can_fail():
    _proof('WRAPPERS = {"env", "timeout", "nice", "stdbuf"}',
           'WRAPPERS = {"env", "nice", "stdbuf"}',
           'test_a_refused_form_is_refused[after timeout]', "timeout wrapper")


def test_the_wrapper_argument_rule_can_fail():
    _proof("            while toks and WRAPPER_ARG.match(toks[0]):",
           "            while False:",
           'test_a_refused_form_is_refused[after nice -n]', "wrapper arguments")


def test_the_subshell_rule_can_fail():
    _proof("    lines = [SUBSHELL.sub(",
           "    lines = [(lambda new, ln: ln)(",
           'test_a_refused_form_is_refused[in a command substitution]',
           "command substitution")


def test_the_shell_c_rule_can_fail():
    _proof("    for m in SHELL_C.finditer(strip_heredoc_bodies(cmd)):",
           "    for m in []:",
           'test_a_refused_form_is_refused[in bash -c]', "bash -c payload")


def test_the_egrep_refusal_can_fail():
    _proof('GREPS = {"grep", "egrep", "fgrep"}', 'GREPS = {"grep", "fgrep"}',
           'test_a_refused_form_is_refused[egrep -r]', "egrep")


def test_the_flag_after_options_refusal_can_fail():
    _proof("    for i, tok in enumerate(args):",
           "    for i, tok in enumerate(args[:1]):",
           'test_a_refused_form_is_refused[flag after other options]',
           "flag after options")


def test_the_find_exec_refusal_can_fail():
    _proof('            if find_execs_grep(toks):\n                return "find -exec grep"',
           '            if False:\n                return "find -exec grep"',
           'test_a_refused_form_is_refused[find -exec grep]', "find -exec")


def test_the_xargs_refusal_can_fail():
    _proof('        if find_pipes_to_xargs_grep(stages):',
           '        if False:',
           'test_a_refused_form_is_refused[find | xargs grep]', "xargs grep")


def test_the_powershell_refusal_can_fail():
    _proof('        if ps_recurse_to_select_string(stages):',
           '        if False:',
           'test_a_refused_form_is_refused[Get-ChildItem -Recurse | Select-String]',
           "Get-ChildItem -Recurse")


def test_the_quoted_text_rule_can_fail():
    _proof('    return QUOTED.sub("\'\'", cmd)', "    return cmd",
           'test_a_look_alike_is_allowed[quoted commit message]', "quoted text")


def test_the_heredoc_rule_can_fail():
    _proof("        if end is not None:", "        if False:",
           'test_a_look_alike_is_allowed[heredoc body]', "heredoc body")


def test_the_argument_rule_can_fail():
    _proof("        if ch in TAKES_ARGUMENT:\n            return False",
           "        if False:\n            return False",
           'test_a_look_alike_is_allowed[grep with an argument holding r]',
           "option argument")
