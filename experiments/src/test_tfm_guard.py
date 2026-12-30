"""F249 (Sprint 38 Task D): every TFM result names its weights, and no TFM
module imports an API client. Each check is proven red."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
THIS = Path(__file__).relative_to(ROOT).as_posix()
SRC = ROOT / "experiments" / "phase2" / "src" / "tfm_guard.py"
sys.path.insert(0, str(SRC.parent))
import tfm_guard as g  # noqa: E402

NL = chr(10)
SHA = "a" * 64
GOOD = {"rows": [{"lanes": {"tabicl": {
    "model_name": "TabICLClassifier", "weight_version": "v2.ckpt",
    "weight_sha256": SHA, "test_auprc": 0.4}}}]}


def _without(field):
    doc = json.loads(json.dumps(GOOD))
    del doc["rows"][0]["lanes"]["tabicl"][field]
    return doc


def test_a_complete_tfm_result_passes():
    assert g.check_result(GOOD) == []


@pytest.mark.parametrize("field", g.TFM_FIELDS)
def test_a_tfm_result_missing_a_field_fails(field):
    assert g.check_result(_without(field)) == [f"/rows[0]/lanes/tabicl: no {field}"]


def test_a_malformed_hash_fails():
    doc = json.loads(json.dumps(GOOD))
    doc["rows"][0]["lanes"]["tabicl"]["weight_sha256"] = "abc"
    assert g.check_result(doc) == [
        "/rows[0]/lanes/tabicl: weight_sha256 is not a SHA-256"]


def test_only_a_published_figure_under_against_needs_no_weights():
    quote = {"published": 0.8884, "mean": -0.03}
    ok = {"analysis": {"catboost": {"against": {"tabpfn4_vendor_cv": quote}}}}
    assert g.check_result(ok) == []
    assert len(g.check_result({"lanes": {"tabpfn4": quote}})) == 3
    run = {"analysis": {"against": {"tabpfn4": {"test_auprc": 0.4}}}}
    assert len(g.check_result(run)) == 3


def test_a_lane_named_by_its_model_is_found():
    doc = {"lanes": {"x": {"model_name": "TabPFNClassifier"}}}
    assert len(g.check_result(doc)) == 2


@pytest.mark.parametrize("src", [
    "import tabpfn_client" + NL,
    "import tabpfn_client as tc" + NL,
    "import neuralk.api" + NL,
    "from tabpfn_client import TabPFNClassifier" + NL,
    "from tabpfn_client.estimator import TabPFNClassifier as T" + NL,
    "import importlib" + NL + "importlib.import_module('tabpfn_client')" + NL,
    "m = __import__('neuralk')" + NL,
    "URL = 'https://integrate.api.nvidia.com/v1'" + NL,
])
def test_each_api_client_form_fails(src):
    assert g.check_module(src)


def test_a_local_tfm_module_passes():
    assert g.check_module("from tabpfn import TabPFNClassifier" + NL
                          + "import tabicl as t" + NL) == []


def test_no_module_imports_an_api_client():
    """Every module, not only those that import a TFM package: one that
    used only a hosted URL or a dynamic import was never read."""
    mods = [p for d in ("experiments/phase2/src", "experiments/src", "scripts")
            for p in sorted((ROOT / d).glob("*.py"))
            if p.name not in ("tfm_guard.py", "test_tfm_guard.py")]
    assert any(p.name == "f246_tfm.py" for p in mods) and len(mods) > 100
    bad = {p.name: g.check_module(p.read_text(encoding="utf-8")) for p in mods}
    assert not {k: v for k, v in bad.items() if v}


def test_every_tfm_result_names_its_weights():
    res = ROOT / "experiments" / "phase2" / "results"
    bad = {}
    for p in sorted(res.glob("*.json")):
        text = p.read_text(encoding="utf-8")
        if "tabpfn" not in text.lower() and "tabicl" not in text.lower():
            continue
        found = g.check_result(json.loads(text))
        if found:
            bad[p.name] = found[:5]
    assert not bad


def test_the_checks_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node, label in (
            ("            if not isinstance(v, str) or not v.strip():" + NL,
             "            if False:" + NL,
             "test_a_tfm_result_missing_a_field_fails",
             "a result missing a weight field"),
            ("                len(sha) != 64 or", "                False and",
             "test_a_malformed_hash_fails", "a malformed hash"),
            ("                if _root(a.name) in API_CLIENTS:" + NL,
             "                if False:" + NL,
             "test_each_api_client_form_fails", "a direct import"),
            ("            if node.module and _root(node.module) in API_CLIENTS:"
             + NL, "            if False:" + NL,
             "test_each_api_client_form_fails", "a from import"),
            ("                        and _root(a.value) in API_CLIENTS:" + NL,
             "                        and False:" + NL,
             "test_each_api_client_form_fails", "a dynamic import"),
            ("            if any(m in node.value for m in NIM_MARKERS):" + NL,
             "            if False:" + NL,
             "test_each_api_client_form_fails", "an NIM endpoint"),
            ('if where.endswith("/against") and isinstance(v, dict)',
             "if isinstance(v, dict)",
             "test_only_a_published_figure_under_against_needs_no_weights",
             "a published key anywhere hid a TFM lane")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)
