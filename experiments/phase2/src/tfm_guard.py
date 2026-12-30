"""F249 (Sprint 38 Task D, #198): checks for tabular foundation model runs.

Two checks, each returning the problems it finds (an empty list passes):

- `check_result(doc)`: every TFM lane in a result names its model, its
  weight version and the weight file's SHA-256. A TFM's output depends on
  weights a vendor can replace under the same package version, so a
  result without them cannot be reproduced or audited (Sprint 37 D7;
  EvidenceBasedDB `mancilla-tfm-production-blockers`).
- `check_module(source)`: a TFM module imports no API client
  (`tabpfn_client`, `neuralk`, an NVIDIA NIM endpoint), in any import
  form: direct, aliased, dotted or `from` import (Sprint 32 i3). An API
  client sends the rows to a third party, which this project does not do.

`experiments/src/test_tfm_guard.py` applies both to every TFM result and
module in the repository.
"""
from __future__ import annotations

import ast

TFM_FIELDS = ("model_name", "weight_version", "weight_sha256")
API_CLIENTS = ("tabpfn_client", "neuralk", "neuralk_ai")
NIM_MARKERS = ("integrate.api.nvidia.com", "nvcf.nvidia.com",
               "ai.api.nvidia.com")
TFM_PACKAGES = ("tabpfn", "tabicl", "tabpfn_client", "neuralk")


def tfm_lanes(doc: dict) -> list[tuple[str, dict]]:
    """(where, lane) for every lane dict that a TFM produced: a lane whose
    key or `model_name` names a TFM. An entry under `against` that holds a
    `published` figure is a comparison with someone else's number, not a
    run here, so it has no weights to name (F253)."""
    found = []

    def walk(node, where):
        if isinstance(node, dict):
            for k, v in node.items():
                if where.endswith("/against") and isinstance(v, dict) \
                        and "published" in v:
                    continue
                if isinstance(v, dict) and (
                        any(p in str(k).lower() for p in ("tabpfn", "tabicl"))
                        or any(p in str(v.get("model_name", "")).lower()
                               for p in ("tabpfn", "tabicl"))):
                    found.append((f"{where}/{k}", v))
                else:
                    walk(v, f"{where}/{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{where}[{i}]")
    walk(doc, "")
    return found


def check_result(doc: dict) -> list[str]:
    problems = []
    for where, lane in tfm_lanes(doc):
        for f in TFM_FIELDS:
            v = lane.get(f)
            if not isinstance(v, str) or not v.strip():
                problems.append(f"{where}: no {f}")
        sha = lane.get("weight_sha256")
        if isinstance(sha, str) and sha.strip() and (
                len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha)):
            problems.append(f"{where}: weight_sha256 is not a SHA-256")
    return problems


def _root(name: str) -> str:
    return name.split(".")[0]


def check_module(source: str) -> list[str]:
    problems = []
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if _root(a.name) in API_CLIENTS:
                    problems.append(f"line {node.lineno}: imports {a.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module and _root(node.module) in API_CLIENTS:
                problems.append(f"line {node.lineno}: imports from "
                                f"{node.module}")
        elif isinstance(node, ast.Call):
            f = node.func
            name = getattr(f, "id", None) or getattr(f, "attr", None)
            if name in ("__import__", "import_module") and node.args:
                a = node.args[0]
                if isinstance(a, ast.Constant) and isinstance(a.value, str) \
                        and _root(a.value) in API_CLIENTS:
                    problems.append(f"line {node.lineno}: imports {a.value} "
                                    "dynamically")
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            if any(m in node.value for m in NIM_MARKERS):
                problems.append(f"line {node.lineno}: names an NVIDIA NIM "
                                "endpoint")
    return problems


def is_tfm_module(source: str) -> bool:
    """Does the module import a TFM package (or an API client)?"""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import) and any(
                _root(a.name) in TFM_PACKAGES for a in node.names):
            return True
        if isinstance(node, ast.ImportFrom) and node.module and \
                _root(node.module) in TFM_PACKAGES:
            return True
    return False
