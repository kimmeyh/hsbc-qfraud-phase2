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
    the same for `egrep` and `fgrep`;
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
PREFIXES = {"command", "sudo", "time", "nohup", "builtin", "exec"}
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
    while toks and (ASSIGNMENT.match(toks[0]) or toks[0] in PREFIXES):
        toks = toks[1:]
    if toks:
        toks[0] = re.split(r"[/\\]", toks[0])[-1]
        if toks[0].lower().endswith(".exe"):
            toks[0] = toks[0][:-4]
    return toks


def pipelines(cmd: str) -> list[list[list[str]]]:
    """Commands, each a list of pipeline stages, each a list of words."""
    clean = strip_quoted(strip_heredoc_bodies(cmd))
    lines = [ln for ln in clean.split("\n") if not ln.strip().startswith("#")]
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
        if tok == "--":
            return False
        if tok in ("--recursive", "--dereference-recursive",
                   "--directories=recurse"):
            return True
        if tok == "-d" and i + 1 < len(args) and args[i + 1] == "recurse":
            return True
        if tok.startswith("-") and not tok.startswith("--") and short_recursive(tok):
            return True
    return False


# Short options that take an argument: the rest of a group is that argument
# (`-epattern`, `-m5`), so an r in it is not the recursive option.
TAKES_ARGUMENT = set("efmABCdD")


def short_recursive(group: str) -> bool:
    """A short-option group (`-rn`, `-irn`, `-Rl`) that holds -r or -R."""
    for ch in group[1:]:
        if ch in "rR":
            return True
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
