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
LANES = 'LANE_FIELDS = ("model_name", "model", "lane", "algo")'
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


@pytest.mark.parametrize("field", ("model_name", "model", "lane", "algo"))
def test_a_lane_in_a_list_is_found_by_each_field(field):
    """PR 194 review: rows such as {"lane": "tabicl"} were not seen."""
    doc = {"rows": [{field: "tabicl", "test_auprc": 0.4}]}
    assert [w for w, _ in g.tfm_lanes(doc)] == ["/rows[0]"]
    assert g.check_result(doc)


@pytest.mark.parametrize("src", [
    "import tabpfn_client" + NL,
    "import tabpfn_client as tc" + NL,
    "import neuralk.api" + NL,
    "from tabpfn_client import TabPFNClassifier" + NL,
    "from tabpfn_client.estimator import TabPFNClassifier as T" + NL,
    "import importlib" + NL + "importlib.import_module('tabpfn_client')" + NL,
    "m = __import__('neuralk')" + NL,
    "import importlib" + NL
    + "importlib.import_module(name='tabpfn_client')" + NL,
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
    bad, no_lane = {}, []
    for p in sorted(res.glob("*.json")):
        text = p.read_text(encoding="utf-8")
        if "tabpfn" not in text.lower() and "tabicl" not in text.lower():
            continue
        doc = json.loads(text)
        if not g.tfm_lanes(doc):
            no_lane.append(p.name)
        found = g.check_result(doc)
        if found:
            bad[p.name] = found[:5]
    assert not bad
    # A file that names a TFM and yields no lane was not checked. This one
    # quotes a vendor's published figure and runs no TFM.
    assert no_lane == ["f253_ulb_uddin.json"]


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
            ("                if isinstance(v, dict) and named(v):" + NL,
             "                if False:" + NL,
             "test_a_lane_in_a_list_is_found_by_each_field",
             "a lane in a list"),
            *((LANES, LANES.replace(f'"{f}"', '"x"'),
               f"test_a_lane_in_a_list_is_found_by_each_field[{f}]",
               f"a lane named by {f}") for f in g.LANE_FIELDS),
            ("node.args[:1] + [k.value for k in node.keywords" + NL,
             "node.args[:1] + [k.value for k in []" + NL,
             "test_each_api_client_form_fails", "a keyword import"),
            ('if where.endswith("/against") and isinstance(v, dict)',
             "if isinstance(v, dict)",
             "test_only_a_published_figure_under_against_needs_no_weights",
             "a published key anywhere hid a TFM lane")):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        label)


def test_a_lane_at_the_top_of_a_result_is_found():
    assert len(g.check_result({"model_name": "TabPFNClassifier"})) == 2


@pytest.mark.parametrize("field, value, says", [
    pytest.param("weight_sha256", "z" * 64, "not a SHA-256", id="not-hex"),
    pytest.param("weight_version", " ", "no weight_version", id="blank")])
def test_a_field_that_says_nothing_fails(field, value, says):
    doc = json.loads(json.dumps(GOOD))
    doc["rows"][0]["lanes"]["tabicl"][field] = value
    found = g.check_result(doc)
    assert len(found) == 1 and says in found[0]


@pytest.mark.parametrize("client", ["tabpfn_client", "neuralk", "neuralk_ai"])
def test_each_client_package_fails(client):
    assert g.check_module(f"import {client}" + NL)


@pytest.mark.parametrize("host", [
    "integrate.api.nvidia.com", "nvcf.nvidia.com", "ai.api.nvidia.com"])
def test_each_nim_host_fails(host):
    assert g.check_module(f"URL = 'https://{host}/v1'" + NL)


def test_the_reviewed_rules_can_fail():
    from injection import Mutation, assert_can_fail, run_pytest
    for old, new, node in (
            ('    if isinstance(doc, dict) and named(doc):',
             '    if False:',
             'test_a_lane_at_the_top_of_a_result_is_found'),
            ('any(c not in "0123456789abcdef" for c in sha)',
             'False',
             'test_a_field_that_says_nothing_fails[not-hex]'),
            ('if not isinstance(v, str) or not v.strip():',
             'if not isinstance(v, str):',
             'test_a_field_that_says_nothing_fails[blank]'),
            ('"tabpfn_client", "neuralk", "neuralk_ai")',
             '"x", "neuralk", "neuralk_ai")',
             'test_each_client_package_fails[tabpfn_client]'),
            ('"neuralk", "neuralk_ai")',
             '"x", "neuralk_ai")',
             'test_each_client_package_fails[neuralk]'),
            ('"neuralk_ai")',
             '"x")',
             'test_each_client_package_fails[neuralk_ai]'),
            ('"integrate.api.nvidia.com"',
             '"x.invalid"',
             'test_each_nim_host_fails[integrate.api.nvidia.com]'),
            ('"nvcf.nvidia.com"',
             '"x.invalid"',
             'test_each_nim_host_fails[nvcf.nvidia.com]'),
            ('"ai.api.nvidia.com"',
             '"x.invalid"',
             'test_each_nim_host_fails[ai.api.nvidia.com]'),):
        assert_can_fail([Mutation(SRC, old, new, expect_occurrences=1)],
                        lambda node=node: run_pytest(f"{THIS}::{node}", ROOT),
                        f"{node}: the rule removed")
