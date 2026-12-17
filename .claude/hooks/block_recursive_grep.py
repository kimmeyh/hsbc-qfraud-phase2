"""PreToolUse hook refusing a recursive grep of the working tree (F237,
Sprint 37 Task E; Sprint 36 i1 option b).

Why: a recursive grep reads every file under the folder, gitignored ones
included. In Sprint 33 (i2) a `grep -rn` matched a line inside
`docs/qci_package/`, a private folder that `.gitignore` keeps out of the
public repository. The allowed forms skip gitignored files: `git grep`, or
the Grep tool on a narrow path.

Refused (one check function each, so each has its own test and red proof):
  - grep with a recursive option: `-r`, `-R`, `--recursive`,
    `--dereference-recursive`, `-d recurse`, `--directories=recurse`, in a
    group (`-rn`, `-Rl`, `-irn`) or after other options (`grep -E -r`);
    the same for `egrep` and `fgrep`; long options and the `recurse` value
    also as GNU's unambiguous prefixes (`--recursiv`, `--dir=rec`), `-d`
    with its argument attached (`-drecurse`); found after a shell keyword
    (`do`, `then`), a wrapper (`env`, `timeout`, `nice`), inside `( )`,
    `$( )` or backticks, and inside a `bash -c '...'` payload (PR 173
    review);
  - `find ... -exec grep` (and `-execdir`);
  - `find ... | xargs grep`;
  - PowerShell `Get-ChildItem -Recurse ... | Select-String` (and the
    aliases `gci`, `dir`, `ls`, `sls`).
Allowed look-alikes: `git grep`, grep on named files, and the text
"grep -r" inside a quoted string (a commit message) or a heredoc body.

Exit 0 = allow. Exit 2 = block, with the reason on stderr.
No override token: a guard that ships with its escape hatch is not a guard
(CLAUDE.md, "Don't ship a guard with an override flag").
"""
from __future__ import annotations

import json
import re
import sys

ALLOW, BLOCK = 0, 2

GREPS = {"grep", "egrep", "fgrep"}
# Words before a command that are not the command: prefixes and the shell
# keywords that open a loop or a branch (PR 173 review: `for ...; do grep -r`
# and `if ...; then grep -r` were allowed).
PREFIXES = {"command", "sudo", "time", "nohup", "builtin", "exec",
            "do", "then", "else", "elif", "if", "while", "until", "!", "{"}
# Wrappers whose own options, and a count or a duration, come before the
# command (`env -i grep`, `timeout 5 grep`, `nice -n 10 grep`).
WRAPPERS = {"env", "timeout", "nice", "stdbuf"}
WRAPPER_ARG = re.compile(r"^(-.*|\d+(\.\d+)?[smhd]?)$")
# A subshell or a command substitution starts a new command.
SUBSHELL = re.compile(r"\$\(|[()`]")
# `bash -c '<command>'`: the quoted payload is a command, checked as one.
SHELL_C = re.compile(
    r"\b(?:bash|sh|zsh|dash|ksh)(?:\.exe)?\s+(?:-[A-Za-z]+\s+)*-[A-Za-z]*c\s+"
    r"(?:'([^']*)'|\"((?:[^\"\\]|\\.)*)\")")
ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
HEREDOC_OPEN = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
QUOTED = re.compile(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"")
# Unescaped ;, &&, ||, & and newlines end a command; | ends a pipeline stage.
COMMAND_SPLIT = re.compile(r"(?<!\\);|&&|\|\||(?<![|>])&(?!&)|\n")
PS_LISTERS = {"get-childitem", "gci", "dir", "ls"}
PS_SEARCHERS = {"select-string", "sls"}
PS_RECURSE = re.compile(r"^-r(e(c(u(r(s(e)?)?)?)?)?)?$", re.IGNORECASE)


def strip_heredoc_bodies(cmd: str) -> str:
    """Drop every heredoc body: its text is data, not a command."""
    out: list[str] = []
    end: str | None = None
    for line in cmd.split("\n"):
        if end is not None:
            if line.strip() == end:
                end = None
            continue
        out.append(line)
        m = HEREDOC_OPEN.search(line)
        if m:
            end = m.group(2)
    return "\n".join(out)


def strip_quoted(cmd: str) -> str:
    """Replace each quoted string with an empty pair: a commit message that
    mentions `grep -r` is not a grep."""
    return QUOTED.sub("''", cmd)


def words(stage: str) -> list[str]:
    """The stage's words with leading assignments and prefixes removed, and
    the command name reduced to its base name (`/usr/bin/grep` -> grep)."""
    toks = stage.split()
    while toks:
        if ASSIGNMENT.match(toks[0]) or toks[0] in PREFIXES:
            toks = toks[1:]
        elif base_name(toks[0]) in WRAPPERS:
            toks = toks[1:]
            while toks and WRAPPER_ARG.match(toks[0]):
                toks = toks[1:]
        else:
            break
    if toks:
        toks[0] = base_name(toks[0])
    return toks


def base_name(word: str) -> str:
    """`/usr/bin/grep` and `grep.exe` -> grep."""
    name = re.split(r"[/\\]", word)[-1]
    return name[:-4] if name.lower().endswith(".exe") else name


def pipelines(cmd: str) -> list[list[list[str]]]:
    """Commands, each a list of pipeline stages, each a list of words."""
    clean = strip_quoted(strip_heredoc_bodies(cmd))
    lines = [ln for ln in clean.split("\n") if not ln.strip().startswith("#")]
    lines = [SUBSHELL.sub("\n", ln) for ln in lines]
    result = []
    for command in COMMAND_SPLIT.split("\n".join(lines)):
        stages = [words(s) for s in command.split("|")]
        stages = [s for s in stages if s]
        if stages:
            result.append(stages)
    return result


def grep_is_recursive(toks: list[str]) -> bool:
    """grep, egrep or fgrep with a recursive option anywhere before `--`."""
    if not toks or toks[0] not in GREPS:
        return False
    args = toks[1:]
    for i, tok in enumerate(args):
        nxt = args[i + 1] if i + 1 < len(args) else None
        if tok == "--":
            return False
        if tok.startswith("--") and long_recursive(tok, nxt):
            return True
        if tok.startswith("-") and not tok.startswith("--") and short_recursive(tok, nxt):
            return True
    return False


# GNU grep accepts any unambiguous prefix of a long option and of the
# `--directories` value (PR 173 review: `--recursiv` was allowed). Each
# shortest prefix below is the shortest no other grep option shares.
LONG_RECURSIVE = (("--recursive", 5), ("--dereference-recursive", 5))


def is_recurse(value: str | None) -> bool:
    """`recurse`, or a prefix of it that `read` does not share."""
    return value is not None and len(value) >= 3 and "recurse".startswith(value)


def long_recursive(tok: str, nxt: str | None) -> bool:
    """`--recursive`, `--dereference-recursive` or `--directories recurse`,
    each in full or abbreviated, the value after `=` or as the next word."""
    name, eq, value = tok.partition("=")
    if any(len(name) >= least and full.startswith(name)
           for full, least in LONG_RECURSIVE):
        return True
    if len(name) >= 4 and "--directories".startswith(name):
        return is_recurse(value if eq else nxt)
    return False


# Short options that take an argument: the rest of a group is that argument
# (`-epattern`, `-m5`), so an r in it is not the recursive option.
TAKES_ARGUMENT = set("efmABCdD")


def short_recursive(group: str, nxt: str | None = None) -> bool:
    """A short-option group (`-rn`, `-irn`, `-Rl`) that holds -r or -R, or
    `-d` whose argument, attached (`-drecurse`) or next, is recurse."""
    for i, ch in enumerate(group[1:], start=1):
        if ch in "rR":
            return True
        if ch == "d":
            return is_recurse(group[i + 1:] or nxt)
        if ch in TAKES_ARGUMENT:
            return False
    return False


def find_execs_grep(toks: list[str]) -> bool:
    """`find ... -exec grep` or `-execdir grep`."""
    if not toks or toks[0] != "find":
        return False
    return any(t in ("-exec", "-execdir") and i + 1 < len(toks)
               and words(toks[i + 1])[0] in GREPS
               for i, t in enumerate(toks))


def find_pipes_to_xargs_grep(stages: list[list[str]]) -> bool:
    """`find ... | xargs grep`: a find stage before an xargs stage whose
    command is grep."""
    seen_find = False
    for toks in stages:
        if toks[0] == "find":
            seen_find = True
        elif seen_find and toks[0] == "xargs":
            if any(t in GREPS for t in toks[1:]):
                return True
    return False


def ps_recurse_to_select_string(stages: list[list[str]]) -> bool:
    """`Get-ChildItem -Recurse ... | Select-String` and its aliases."""
    seen_recurse = False
    for toks in stages:
        name = toks[0].lower()
        if name in PS_LISTERS and any(PS_RECURSE.match(t) for t in toks[1:]):
            seen_recurse = True
        elif seen_recurse and name in PS_SEARCHERS:
            return True
    return False


def check_command(cmd: str) -> str | None:
    """The refused form found in `cmd`, or None."""
    for m in SHELL_C.finditer(strip_heredoc_bodies(cmd)):
        inner = check_command(m.group(1) if m.group(1) is not None else m.group(2))
        if inner:
            return f"{inner} in a shell -c payload"
    for stages in pipelines(cmd):
        for toks in stages:
            if grep_is_recursive(toks):
                return f"recursive {toks[0]}"
            if find_execs_grep(toks):
                return "find -exec grep"
        if find_pipes_to_xargs_grep(stages):
            return "find | xargs grep"
        if ps_recurse_to_select_string(stages):
            return "Get-ChildItem -Recurse | Select-String"
    return None


def read_command() -> str | None:
    """Fail open on malformed input, as the sibling hooks do."""
    try:
        payload = json.loads(sys.stdin.read() or "null")
    except Exception:                                    # noqa: BLE001
        return None
    if not isinstance(payload, dict):
        return None
    ti = payload.get("tool_input")
    if isinstance(ti, dict) and ti.get("command"):
        return str(ti["command"])
    return None


def main() -> int:
    cmd = read_command()
    if not cmd:
        return ALLOW
    form = check_command(cmd)
    if form is None:
        return ALLOW
    sys.stderr.write(
        f"[BLOCKED] {form}: a recursive search reads gitignored folders\n"
        "(F237; Sprint 33 i2, a `grep -rn` matched a line in a private,\n"
        "gitignored folder).\n\n"
        "Use one of the allowed forms, which skip gitignored files:\n"
        "  - `git grep <pattern> -- <path>`\n"
        "  - the Grep tool, on a narrow path\n"
        "  - grep on named files (no recursive option)\n")
    return BLOCK


if __name__ == "__main__":
    sys.exit(main())
