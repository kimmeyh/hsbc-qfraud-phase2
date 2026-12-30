"""Every third-party import must be declared in requirements.txt.

CI failed on its first real run with `ModuleNotFoundError: No module named
'pypdf'`. The package is imported by three modules including a test, and it
worked locally only because it had been installed into the venv ad hoc and
never written down. Auditing the rest of the tree then found scipy in the same
state -- `score_gates.py` imports it, so the gate report could not have been
regenerated from a clean environment either.

That is a hole in the exact document appendix C and the QCi letter point at for
reproduction: "the repository carries the pinned environment". Anyone building
from requirements.txt would have hit the same wall we did.

CI catches this now, but only on push, and only for packages some test happens
to import. This runs locally in milliseconds and covers every module.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[1]
# .claude/hooks joined in Sprint 37 (F237): test_block_recursive_grep.py
# imports its hook as a module.
FIRST_PARTY_DIRS = (SRC, ROOT / "scripts", ROOT / "experiments" / "phase2" / "src",
                    ROOT / ".claude" / "hooks")
REQS = ROOT / "experiments" / "requirements.txt"

# import name -> distribution name, where they differ.
ALIASES = {
    "sklearn": "scikit-learn",
    "yaml": "pyyaml",
    "dateutil": "python-dateutil",
    "dotenv": "python-dotenv",
    "eqc_models": "eqc-models",
    "qci_client": "qci-client",
    "PIL": "pillow",
    "imblearn": "imbalanced-learn",
    "qiskit_aer": "qiskit-aer",          # F236, Sprint 36
    "qbraid_core": "qbraid-core",        # F244, Sprint 37
    "huggingface_hub": "huggingface-hub",  # F246, Sprint 38
}

# Optional groups: a requirements file, and the only modules that may import
# what it declares (F246: torch is large, and CI does not need it).
OPTIONAL = {ROOT / "experiments" / "requirements-tfm.txt": {"f246_tfm.py"}}

# Imports that are legitimately absent from requirements.txt.
EXEMPT = {
    "pytest",          # declared, but also the runner itself
}


def _declared(reqs: Path = REQS) -> set[str]:
    out = set()
    for line in reqs.read_text(encoding="utf-8").splitlines():
        line = line.split("#")[0].strip()
        if line and not line.startswith("--"):
            out.add(re.split(r"[><=\[!]", line)[0].strip().lower())
    return out


def _local_modules() -> set[str]:
    """First-party module names, from BOTH source directories.

    `scripts/` was missing until 2026-09-20, so a test importing a module from
    there (test_status_footer.py -> scripts/status_footer.py, via a sys.path
    insert) was reported as an undeclared THIRD-PARTY package. The advice that
    came with the failure was to add it to requirements.txt, which would have
    been wrong: there is no such distribution on PyPI, and pip install would
    fail on the next fresh clone.

    Both directories hold first-party code and both are imported by tests, so
    both belong here.

    `experiments/phase2/src/` joined them in Sprint 22 (F123's Phase 2 tree),
    for the same reason: tests import its modules via a sys.path insert.
    """
    return {p.stem for d in FIRST_PARTY_DIRS for p in d.glob("*.py")}


def _imports() -> dict[str, set[str]]:
    """{distribution name: {files importing it}} for third-party imports.

    Parsed from the AST, not matched with a regex. A line-anchored regex reads
    prose inside docstrings as code -- the first version of this scan reported
    packages named "the", "a" and "months", because sentences in module
    docstrings begin with words like "import the ...". The AST sees only real
    import statements.
    """
    import ast

    stdlib = set(sys.stdlib_module_names)
    local = _local_modules()
    found: dict[str, set[str]] = {}

    files = [p for d in FIRST_PARTY_DIRS for p in d.glob("*.py")]
    for f in files:
        try:
            tree = ast.parse(f.read_text(encoding="utf-8", errors="ignore"))
        except SyntaxError:
            continue
        mods: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                mods.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                # level > 0 is a relative import, always local
                if node.level == 0 and node.module:
                    mods.add(node.module.split(".")[0])
        for mod in mods:
            if mod in stdlib or mod in local or mod.startswith("_"):
                continue
            dist = ALIASES.get(mod, mod).lower()
            if dist in EXEMPT:
                continue
            found.setdefault(dist, set()).add(f.name)
    return found


def _undeclared(used: dict[str, set[str]]) -> dict[str, list[str]]:
    """Imports in neither requirements.txt nor an optional group that names
    every module importing them."""
    declared = _declared()
    groups = [(_declared(f), mods) for f, mods in OPTIONAL.items()]
    return {k: sorted(v) for k, v in used.items() if k not in declared
            and not any(k in d and v <= mods for d, mods in groups)}


def test_an_optional_package_is_allowed_only_in_its_module():
    assert _undeclared({"tabpfn": {"f246_tfm.py"}}) == {}
    assert _undeclared({"tabpfn": {"f246_tfm.py", "x.py"}}) == {
        "tabpfn": ["f246_tfm.py", "x.py"]}
    assert _undeclared({"nowhere": {"f246_tfm.py"}}) == {
        "nowhere": ["f246_tfm.py"]}


def test_the_optional_rule_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    this = Path(__file__)
    old = "and not any(k in d and " + "v <= mods for d, mods in groups)}"
    assert_can_fail(
        [Mutation(this, old, "and not any(k in d for d, mods in groups)}",
                  expect_occurrences=1)],
        lambda: run_pytest(f"{this.relative_to(ROOT).as_posix()}::"
                           "test_an_optional_package_is_allowed_only_in_its_module",
                           ROOT), "an optional package allowed anywhere")


def test_every_third_party_import_is_declared():
    """A package the code imports but requirements.txt omits is a build that
    only works on the machine where someone happened to pip install it."""
    missing = _undeclared(_imports())
    assert not missing, (
        f"imported but NOT in requirements.txt: {missing}. CI found pypdf this "
        f"way after it had been missing for weeks; anyone building from the "
        f"pinned environment appendix C promises would hit the same wall.")


def test_the_scan_sees_the_packages_we_know_are_used():
    """Guard the guard: a broken regex must not pass vacuously."""
    used = _imports()
    for expected in ("numpy", "pypdf", "scipy"):
        assert expected in used, (
            f"{expected} not detected by the import scan; the regex has "
            f"probably drifted and this test would pass on anything")
