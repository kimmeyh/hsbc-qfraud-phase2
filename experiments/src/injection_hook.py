"""F227 (Sprint 36 Task F): a proof's mutation applied in memory, at import.

Loaded into a proof's pytest process with `-p injection_hook` by
`injection.run_pytest`. When `INJECTION_SPEC` names a JSON file of
mutations ([{"path", "old", "new"}, ...]), an import finder placed first
on `sys.meta_path` serves each named module from its source with the
mutation applied, compiled under the real file name and never cached.
The file on disk is not touched, so two proofs can run at once.

Each mutation the finder applies is recorded in `<spec>.applied`, one
path per line. `injection.assert_can_fail` reads that record: a mutation
the hook did not apply (the module was loaded another way, or run in a
subprocess) falls back to writing the file. With no `INJECTION_SPEC`,
this module does nothing.
"""
from __future__ import annotations

import importlib.abc
import importlib.machinery
import json
import os
import sys

SPEC_ENV = "INJECTION_SPEC"


def key(path) -> str:
    """One spelling per file, for comparison."""
    return os.path.normcase(os.path.realpath(str(path)))


def mutate(source: str, old: str, new: str) -> str:
    """Every occurrence replaced; refuses a target that is absent or
    survives, as `Mutation.apply` does on disk."""
    if old not in source:
        raise RuntimeError(f"injection target not found in memory: {old[:70]!r}")
    out = source.replace(old, new)
    if old in out:
        raise RuntimeError(f"injection target survives in memory: {old[:70]!r}")
    return out


class _Loader(importlib.machinery.SourceFileLoader):
    def __init__(self, fullname, path, mutations, record):
        super().__init__(fullname, path)
        self._mutations, self._record = mutations, record

    def get_code(self, fullname):
        with open(self.path, encoding="utf-8", newline="") as fh:
            source = fh.read()
        for m in self._mutations:
            source = mutate(source, m["old"], m["new"])
        code = compile(source, self.path, "exec", dont_inherit=True)
        with open(self._record, "a", encoding="utf-8") as fh:
            fh.write(key(self.path) + "\n")
        return code

    def set_data(self, *a, **kw):        # never write bytecode
        return None


class _Finder(importlib.abc.MetaPathFinder):
    def __init__(self, by_path: dict, record: str):
        self._by_path, self._record = by_path, record

    def find_spec(self, fullname, path=None, target=None):
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is None or not spec.origin:
            return None
        muts = self._by_path.get(key(spec.origin))
        if not muts:
            return None
        spec.loader = _Loader(fullname, spec.origin, muts, self._record)
        return spec


def install(spec_path: str) -> _Finder:
    with open(spec_path, encoding="utf-8") as fh:
        mutations = json.load(fh)
    by_path: dict = {}
    for m in mutations:
        by_path.setdefault(key(m["path"]), []).append(m)
    finder = _Finder(by_path, spec_path + ".applied")
    sys.meta_path.insert(0, finder)
    return finder


if os.environ.get(SPEC_ENV):
    install(os.environ[SPEC_ENV])
