"""Every question, decision and improvement is stored in full (F203).

Sprint 35 Task D (#150). The team lead, 2026-11-22: "please store all
quesitons [sic], decisions and Improvement in full. If you still need an answer
to one and it has scrolled off the screen, always re-ask with the full
contents every time". And 2026-11-29 (F219): "always re-ask the full
questions/decisions/improvements before asking for their answers".

A re-ask pastes the stored entry, so an entry missing a field is re-asked
missing it. This check reads each sprint's decisions file and
retrospective and fails an entry without its required fields:

- a decision `## D<n>.`: What, Why it matters, Kind, Cost, Recommendation
  and Options (CLAUDE.md, the first "Things Claude Should NOT Do" entry);
- a question `## Q<n>.`: What and Options;
- an improvement `### i<n>.` in a retrospective: What it is, Source, What
  it prevents (or catches), Prevention or control, Extends, Long-term
  value, Evidence, Pros and cons, Effort, lettered options, and one marked
  Recommendation (`docs/SPRINT_RETROSPECTIVE.md` step 5).

From Sprint 35 on, a decisions file must hold at least one entry, so a
file whose headings the pattern does not read (`## D1:`, `### D1.`)
fails instead of passing with nothing checked (PR #145 review).

Files written before the rule existed and missing a field are listed in
`EXEMPT`, a list that may only shrink (hash and count).

WHAT THIS DOES NOT CATCH: an exempt file is skipped whole, so an entry
added to it later is not checked; an improvement outside a
retrospective's `###` heading is not checked; and a field is matched as
text, so a quoted field name satisfies it.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))
import frozen_list as fl  # noqa: E402

SPRINTS = ROOT / "docs" / "sprints"
THIS = Path(__file__).relative_to(ROOT).as_posix()

D_FIELDS = ("**What", "**Why it matters", "**Kind", "**Cost",
            "**Recommendation", "**Options")
Q_FIELDS = ("**What", "**Options")
I_FIELDS = ("**What it is", "**Source", "**Prevention or control",
            "**Extends", "**Long-term value", "**Evidence",
            "**Pros and cons", "**Effort", "(Recommendation)")
FIRST_COUNTED_SPRINT = 35   # decisions files from here must hold an entry
SPRINT_NO = re.compile(r"SPRINT_(\d+)_")
I_PREVENTS = ("**What it prevents", "**What it catches")
I_OPTION = re.compile(r"(?m)^\s*- a\. ")

# The files on 2026-11-29 with an entry missing a field, all written before
# this check; Sprint 35's file passes.
ORIGINAL_EXEMPT_2026_11_29 = frozenset((
    "SPRINT_29_DECISIONS.md", "SPRINT_30_DECISIONS.md",
    "SPRINT_31_RETROSPECTIVE.md", "SPRINT_32_RETROSPECTIVE.md",
    "SPRINT_33_RETROSPECTIVE.md", "SPRINT_34_DECISIONS.md",
    "SPRINT_34_RETROSPECTIVE.md",
))
ORIGINAL_EXEMPT_SHA256 = (
    "bcc132e1e41c7789322fed06bef090daffd28d7490ea68bb704b32d4b0311e18")
EXEMPT = ORIGINAL_EXEMPT_2026_11_29


def entries(text: str, level: str, kinds: str):
    """(id, body) for each heading `<level> <K><n>.` with K in kinds; the
    body runs to the next heading of the same or a higher level."""
    pat = re.compile(rf"(?m)^{level} ([{kinds}]\d+)\.")
    stop = re.compile(rf"(?m)^#{{1,{len(level)}}} ")
    out = []
    for m in pat.finditer(text):
        rest = text[m.end():]
        nxt = stop.search(rest)
        out.append((m.group(1), rest[:nxt.start()] if nxt else rest))
    return out


def missing(kind: str, body: str) -> list[str]:
    if kind == "D":
        return [f for f in D_FIELDS if f not in body]
    if kind == "Q":
        return [f for f in Q_FIELDS if f not in body]
    miss = [f for f in I_FIELDS if f not in body]
    if not any(f in body for f in I_PREVENTS):
        miss.append("**What it prevents")
    if not I_OPTION.search(body):
        miss.append("option a.")
    return miss


def counted(name: str) -> bool:
    m = SPRINT_NO.match(name)
    return bool(m) and int(m.group(1)) >= FIRST_COUNTED_SPRINT


def file_problems(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    found = []
    if path.name.endswith("_DECISIONS.md"):
        found = entries(text, "##", "DQ")
        if not found and counted(path.name):
            return [f"{path.name}: no `## D<n>.` or `## Q<n>.` entry read"]
    elif path.name.endswith("_RETROSPECTIVE.md"):
        found = entries(text, "###", "i")
    return [f"{path.name} {eid}: missing {', '.join(miss)}"
            for eid, body in found
            for miss in [missing(eid[0], body)] if miss]


def violations(folder: Path = SPRINTS, exempt: frozenset = EXEMPT) -> list[str]:
    bad = []
    for p in sorted(folder.glob("SPRINT_*.md")):
        if p.name in exempt:  # written before the rule
            continue
        bad += file_problems(p)
    return bad


def test_every_stored_entry_has_its_fields():
    bad = violations()
    assert not bad, ("These entries lack a required field, so a re-ask "
                     "pasted from the file would lack it too (F203): "
                     + "; ".join(bad))


def test_the_exempt_list_only_shrinks():
    assert len(ORIGINAL_EXEMPT_2026_11_29) == 7
    assert not fl.check(EXEMPT, ORIGINAL_EXEMPT_2026_11_29,
                        ORIGINAL_EXEMPT_SHA256)
    for name in EXEMPT:
        assert (SPRINTS / name).exists(), name
        assert file_problems(SPRINTS / name), (
            f"{name} now passes; remove it from EXEMPT")


# ---------------------------------------------------- each field, each kind

FULL_D = """## D1. A choice

**What.** x
**Why it matters.** x
**Kind per option.** x
**Cost per option.** x
**Recommendation: 1.** x
**Options.**

1. one
"""
FULL_Q = """## Q1. A question

**What.** x

**Options.**

1. yes
"""
FULL_I = """### i1. An improvement

- **What it is:** x
- **Source:** x
- **What it prevents:** x
- **Prevention or control:** x
- **Extends:** x
- **Long-term value:** x
- **Evidence:** x
- **Pros and cons:** x
- **Effort:** x
  - a. do it **(Recommendation)**
  - b. skip
"""


def _write(tmp_path, name, text):
    (tmp_path / name).write_text(text, encoding="utf-8")


def test_complete_entries_pass(tmp_path):
    _write(tmp_path, "SPRINT_99_DECISIONS.md", FULL_D + "\n" + FULL_Q)
    _write(tmp_path, "SPRINT_99_RETROSPECTIVE.md", FULL_I)
    assert violations(tmp_path, frozenset()) == []


DROPS = ([("D", "**What.** x\n"), ("D", "**Why it matters.** x\n"),
          ("D", "**Kind per option.** x\n"), ("D", "**Cost per option.** x\n"),
          ("D", "**Recommendation: 1.** x\n"), ("D", "**Options.**\n")]
         + [("Q", "**What.** x\n"), ("Q", "**Options.**\n")]
         + [("i", f"- {f}:** x\n") for f in (
             "**What it is", "**Source", "**What it prevents",
             "**Prevention or control", "**Extends", "**Long-term value", "**Evidence", "**Pros and cons", "**Effort")]
         + [("i", " **(Recommendation)**"), ("i", "  - a. do it")])


def test_each_dropped_field_is_caught(tmp_path):
    texts = {"D": FULL_D, "Q": FULL_Q, "i": FULL_I}
    for kind, drop in DROPS:
        text = texts[kind]
        assert drop in text, drop
        name = ("SPRINT_99_RETROSPECTIVE.md" if kind == "i"
                else "SPRINT_99_DECISIONS.md")
        for p in tmp_path.glob("*.md"):
            p.unlink()
        _write(tmp_path, name, text.replace(drop, ""))
        assert len(violations(tmp_path, frozenset())) == 1, (kind, drop)


def test_an_exempt_file_is_skipped(tmp_path):
    _write(tmp_path, "SPRINT_98_DECISIONS.md", "## D1. x\n\nnothing\n")
    assert violations(tmp_path, frozenset()) != []
    assert violations(tmp_path, frozenset({"SPRINT_98_DECISIONS.md"})) == []


def test_a_decisions_file_with_no_entry_read_fails(tmp_path):
    _write(tmp_path, "SPRINT_99_DECISIONS.md", "## D1: a choice\n\nx\n")
    assert len(violations(tmp_path, frozenset())) == 1
    _write(tmp_path, "SPRINT_99_DECISIONS.md", "## D1. x\n\nnothing\n")
    assert "no `## D<n>.`" not in "".join(violations(tmp_path, frozenset()))


def test_an_older_decisions_file_with_no_entry_is_not_counted(tmp_path):
    _write(tmp_path, "SPRINT_20_DECISIONS.md", "### Decision 1\n\nx\n")
    assert violations(tmp_path, frozenset()) == []


def test_catches_what_it_should_catches_too(tmp_path):
    _write(tmp_path, "SPRINT_99_RETROSPECTIVE.md",
           FULL_I.replace("**What it prevents", "**What it catches"))
    assert violations(tmp_path, frozenset()) == []


def _proof(old: str, new: str, node: str, label: str) -> None:
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(ROOT / THIS, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_each_kind_can_fail():
    for old, new, label in (
            ('        return [f for f in D_FIELDS if f not in body]\n',
             '        return []\n', "decisions unchecked"),
            ('        return [f for f in Q_FIELDS if f not in body]\n',
             '        return []\n', "questions unchecked"),
            ('    miss = [f for f in I_FIELDS if f not in body]\n',
             '    miss = []\n', "improvement fields unchecked"),
            ('        miss.append("**What it prevents")\n',
             '        pass\n', "what-it-prevents unchecked"),
            ('        miss.append("option a.")\n',
             '        pass\n', "options unchecked")):
        _proof(old, new, "test_each_dropped_field_is_caught", label)


def test_the_entry_count_can_fail():
    _proof("        if not found and counted(path.name):\n",
           "        if False:\n",
           "test_a_decisions_file_with_no_entry_read_fails",
           "an empty decisions file passes")


def test_the_exemption_can_fail():
    _proof("        if p.name in exempt:  # written before the rule\n",
           "        if False:\n", "test_an_exempt_file_is_skipped",
           "the exempt list ignored")
