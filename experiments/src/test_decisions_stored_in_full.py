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

An improvement may also sit in a decisions file as `## i<n>.` (Sprint 36
i1); it is checked there with the same fields (F233).

Entries written before the rule existed and missing a field are listed
in `EXEMPT` as "<file> <id>" pairs, a list that may only shrink (hash and
count). Until F233 (Sprint 36 Task C, #162) whole files were exempt, so
an entry added to an exempt file later was not checked; it now is.

A field counts only as a bold label at the start of a line (after an
optional "- "), so a field name quoted inside another field's text does
not satisfy it (F233). "(Recommendation)" is a marker, not a label, and
is matched anywhere.

WHAT THIS DOES NOT CATCH: an improvement outside a `###` heading in a
retrospective or a `##` heading in a decisions file; and an exempt pair
whose id is reused by a later entry in the same file.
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

# The entries on 2026-12-01 missing a field under F233's stricter reading,
# all in the seven files exempted whole on 2026-11-29 and all written
# before this check; Sprint 35's and 36's files pass.
ORIGINAL_EXEMPT_2026_12_01 = frozenset((
    "SPRINT_29_DECISIONS.md D1", "SPRINT_29_DECISIONS.md D2",
    "SPRINT_30_DECISIONS.md D2", "SPRINT_30_DECISIONS.md D3",
    "SPRINT_30_DECISIONS.md D4", "SPRINT_30_DECISIONS.md D5",
    "SPRINT_30_DECISIONS.md D6", "SPRINT_30_DECISIONS.md D7",
    "SPRINT_30_DECISIONS.md D8", "SPRINT_30_DECISIONS.md D9",
    "SPRINT_30_DECISIONS.md D10",
    "SPRINT_31_RETROSPECTIVE.md i1", "SPRINT_31_RETROSPECTIVE.md i2",
    "SPRINT_31_RETROSPECTIVE.md i3", "SPRINT_31_RETROSPECTIVE.md i4",
    "SPRINT_31_RETROSPECTIVE.md i5", "SPRINT_31_RETROSPECTIVE.md i6",
    "SPRINT_31_RETROSPECTIVE.md i7",
    "SPRINT_32_RETROSPECTIVE.md i1", "SPRINT_32_RETROSPECTIVE.md i2",
    "SPRINT_32_RETROSPECTIVE.md i3", "SPRINT_32_RETROSPECTIVE.md i4",
    "SPRINT_32_RETROSPECTIVE.md i5",
    "SPRINT_33_RETROSPECTIVE.md i1", "SPRINT_33_RETROSPECTIVE.md i2",
    "SPRINT_33_RETROSPECTIVE.md i3", "SPRINT_33_RETROSPECTIVE.md i4",
    "SPRINT_33_RETROSPECTIVE.md i5",
    "SPRINT_34_DECISIONS.md D5", "SPRINT_34_DECISIONS.md D6",
    "SPRINT_34_DECISIONS.md D7", "SPRINT_34_DECISIONS.md D8",
    "SPRINT_34_DECISIONS.md Q1", "SPRINT_34_DECISIONS.md Q4",
    "SPRINT_34_RETROSPECTIVE.md i3", "SPRINT_34_RETROSPECTIVE.md i4",
    "SPRINT_34_RETROSPECTIVE.md i5", "SPRINT_34_RETROSPECTIVE.md i6",
    "SPRINT_34_RETROSPECTIVE.md i7", "SPRINT_34_RETROSPECTIVE.md i8",
    "SPRINT_34_RETROSPECTIVE.md i9", "SPRINT_34_RETROSPECTIVE.md i10",
))
ORIGINAL_EXEMPT_SHA256 = (
    "9ecdc35ee35b54914b16d2f43ef14763fa6ea16ad8bed8d95057ef72d4f12bca")
EXEMPT = ORIGINAL_EXEMPT_2026_12_01
LABEL_START = r"(?m)^[ \t]*(?:- )?"


def has(body: str, field: str) -> bool:
    """A bold field counts only as a label at a line start (F233)."""
    if field.startswith("**"):
        return re.search(LABEL_START + re.escape(field), body) is not None
    return field in body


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
        return [f for f in D_FIELDS if not has(body, f)]
    if kind == "Q":
        return [f for f in Q_FIELDS if not has(body, f)]
    miss = [f for f in I_FIELDS if not has(body, f)]
    if not any(has(body, f) for f in I_PREVENTS):
        miss.append("**What it prevents")
    if not I_OPTION.search(body):
        miss.append("option a.")
    return miss


def counted(name: str) -> bool:
    m = SPRINT_NO.match(name)
    return bool(m) and int(m.group(1)) >= FIRST_COUNTED_SPRINT


def file_problems(path: Path, exempt: frozenset = frozenset()) -> list[str]:
    text = path.read_text(encoding="utf-8")
    found = []
    if path.name.endswith("_DECISIONS.md"):
        found = entries(text, "##", "DQi")
        if not found and counted(path.name):
            return [f"{path.name}: no `## D<n>.` or `## Q<n>.` entry read"]
    elif path.name.endswith("_RETROSPECTIVE.md"):
        found = entries(text, "###", "i")
    return [f"{path.name} {eid}: missing {', '.join(miss)}"
            for eid, body in found
            if f"{path.name} {eid}" not in exempt  # written before the rule
            for miss in [missing(eid[0], body)] if miss]


def violations(folder: Path = SPRINTS, exempt: frozenset = EXEMPT) -> list[str]:
    bad = []
    for p in sorted(folder.glob("SPRINT_*.md")):
        bad += file_problems(p, exempt)
    return bad


def test_every_stored_entry_has_its_fields():
    bad = violations()
    assert not bad, ("These entries lack a required field, so a re-ask "
                     "pasted from the file would lack it too (F203): "
                     + "; ".join(bad))


def test_the_exempt_list_only_shrinks():
    assert len(ORIGINAL_EXEMPT_2026_12_01) == 42
    assert not fl.check(EXEMPT, ORIGINAL_EXEMPT_2026_12_01,
                        ORIGINAL_EXEMPT_SHA256)
    for pair in EXEMPT:
        name, eid = pair.split(" ")
        assert (SPRINTS / name).exists(), name
        assert any(p.startswith(f"{name} {eid}:")
                   for p in file_problems(SPRINTS / name)), (
            f"{pair} now passes; remove it from EXEMPT")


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


def test_an_exempt_entry_is_skipped_and_only_that_entry(tmp_path):
    _write(tmp_path, "SPRINT_98_DECISIONS.md",
           "## D1. x\n\nnothing\n\n## D2. y\n\nnothing\n")
    assert len(violations(tmp_path, frozenset())) == 2
    assert violations(tmp_path, frozenset({"SPRINT_98_DECISIONS.md D1"})) == [
        "SPRINT_98_DECISIONS.md D2: missing " + ", ".join(D_FIELDS)]


def test_an_improvement_in_a_decisions_file_is_checked(tmp_path):
    body = FULL_I.replace("### i1.", "## i1.")
    _write(tmp_path, "SPRINT_99_DECISIONS.md", FULL_D + "\n" + body)
    assert violations(tmp_path, frozenset()) == []
    _write(tmp_path, "SPRINT_99_DECISIONS.md",
           FULL_D + "\n" + body.replace("- **Evidence:** x\n", ""))
    assert violations(tmp_path, frozenset()) == [
        "SPRINT_99_DECISIONS.md i1: missing **Evidence"]


def test_a_field_named_inside_another_does_not_count(tmp_path):
    quoted = FULL_D.replace("**Cost per option.** x\n", "").replace(
        "**What.** x", "**What.** x, see the **Cost per option.** below")
    _write(tmp_path, "SPRINT_99_DECISIONS.md", quoted)
    assert violations(tmp_path, frozenset()) == [
        "SPRINT_99_DECISIONS.md D1: missing **Cost"]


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
            ('        return [f for f in D_FIELDS if not has(body, f)]\n',
             '        return []\n', "decisions unchecked"),
            ('        return [f for f in Q_FIELDS if not has(body, f)]\n',
             '        return []\n', "questions unchecked"),
            ('    miss = [f for f in I_FIELDS if not has(body, f)]\n',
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
    _proof('            if f"{path.name} {eid}" not in exempt  # written before the rule\n',
           "            if True\n",
           "test_an_exempt_entry_is_skipped_and_only_that_entry",
           "the exempt list ignored")


def test_the_f233_readings_can_fail():
    for old, new, node, label in (
            ('        found = entries(text, "##", "DQi")\n',
             '        found = entries(text, "##", "DQ")\n',
             "test_an_improvement_in_a_decisions_file_is_checked",
             "improvements in a decisions file unread"),
            ("        return re.search(LABEL_START + re.escape(field), body) is not None\n",
             "        return field in body\n",
             "test_a_field_named_inside_another_does_not_count",
             "a field matched anywhere in the text")):
        _proof(old, new, node, label)
