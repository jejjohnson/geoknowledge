"""Notations as entries (F8 of the browsing-views design): what each is, the libraries
it may use, the scale it serves, how it types each noun kind, and which notation every
strategy key, measured cost and implementation link is in."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_the_keys_group_into_eleven_notations(knowledge_base):
    notations = entries.by_part(knowledge_base, "notation")
    assert {entry["id"] for entry in notations} == {
        "tex",
        "python",
        "numpy",
        "jax",
        "array_api",
        "sql",
        "dask",
        "dvc",
        # arrays in Rust, tables in DuckDB and Polars, beside JAX
        "rust",
        "duckdb",
        "polars",
    }
    named = validate.notation_of(knowledge_base)
    keys = {
        key
        for strategy in entries.by_part(knowledge_base, "strategy")
        for key in strategy.get("notations", {})
    }
    assert len(keys) == 35
    assert keys <= set(named)
    assert named["scipy"] == "numpy" and named["lineax"] == "jax"


def test_every_link_with_code_names_its_notation(knowledge_base):
    for link in entries.by_part(knowledge_base, "implementation"):
        if link["status"] == "not_found":
            continue
        assert knowledge_base[link["notation"]]["part"] == "notation", link["id"]
    assert knowledge_base["plumax.flux_divergence"]["notation"] == "jax"


def test_a_key_no_notation_names_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sample_mean"]["notations"]["fortran"] = "x.mean()"
    problems = validate.validate(changed)
    assert "sample_mean: notation 'fortran' names no notation" in problems


def test_a_library_in_two_notations_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["jax"]["libraries"] = [*changed["jax"]["libraries"], "scipy"]
    problems = validate.validate(changed)
    assert "scipy: named by notations ['jax', 'numpy']" in problems


def test_a_glossary_types_only_noun_kinds(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sql"]["glossary"]["spreadsheet"] = "a sheet"
    problems = validate.validate(changed)
    assert "sql: the glossary types 'spreadsheet', not a noun kind" in problems
