"""The Rosetta Stone, checked against the notation keys, the links and the bench."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from geokb._src import entries, rosetta, validate


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT / "kb")


def test_every_cell_comes_from_a_key_or_a_link(knowledge_base):
    strategies = entries.by_part(knowledge_base, "strategy")
    for verb, rows in rosetta.grid(knowledge_base).items():
        for name, cells in rows.items():
            members = [
                s["id"] for s in strategies if (s.get("scale_of") or s["id"]) == name
            ]
            sources = set()
            for member in members:
                sources |= set(rosetta.written_in(knowledge_base, member))
            assert set(cells) == sources, (verb, name)


def test_a_filter_finds_the_forms_a_notation_lacks():
    kb = {
        "numpy": {"id": "numpy", "part": "notation"},
        "jax": {"id": "jax", "part": "notation"},
        "a": {"id": "a", "part": "strategy", "verb": "v", "notations": {"numpy": "x"}},
        "b": {
            "id": "b",
            "part": "strategy",
            "verb": "v",
            "notations": {"numpy": "x", "jax": "x"},
        },
        "l": {"id": "l", "part": "implementation", "strategy": "a", "notation": "jax"},
        "c": {"id": "c", "part": "strategy", "verb": "w", "notations": {"jax": "x"}},
    }
    rows = rosetta.grid(kb)
    lacking = [
        name
        for verb in rows.values()
        for name, cells in verb.items()
        if "numpy" in cells and "jax" not in cells
    ]
    # a's JAX form is its linked code
    assert lacking == []
    assert rosetta.written_in(kb, "a") == {"jax": ["code"], "numpy": ["form"]}


def test_one_method_at_two_scales_shares_a_row(knowledge_base):
    rows = rosetta.grid(knowledge_base)
    verb = knowledge_base["sample_mean"]["verb"]
    assert "sample_mean" in rows[verb]
    assert "distributed_mean" not in rows[knowledge_base["distributed_mean"]["verb"]]
    found = rosetta.row(knowledge_base, "sample_mean")
    assert {item["strategy"] for item in found["scales"]} == {
        "sample_mean",
        "distributed_mean",
    }


def test_a_checked_translation_shows_on_both_sides(knowledge_base):
    found = rosetta.row(knowledge_base, "local_optimal_interpolation")
    assert found["notations"]["numpy"]["checked"]
    assert found["notations"]["jax"]["checked"]


def test_the_validator_refuses_a_loose_check(knowledge_base):
    strategy = dict(knowledge_base["matched_filter"])
    strategy["notations"] = {
        key: code for key, code in strategy["notations"].items() if key != "jax"
    }
    strategy["checked"] = [
        {"notation": "jax", "against": "jax", "by": {"repo": "me", "commit": "abc"}}
    ]
    named = validate.notation_of(knowledge_base)
    problems = validate._check_checked(knowledge_base, strategy, named)
    assert len(problems) == 6


def _bench() -> Path | None:
    """A geobench checkout: $GEOBENCH, or a sibling of this repository."""
    for path in (os.environ.get("GEOBENCH"), ROOT.parent / "geobench"):
        if path and (Path(path) / ".git").exists():
            return Path(path)
    return None


def test_every_checked_record_names_a_test_that_exists(knowledge_base):
    bench = _bench()
    if bench is None:
        pytest.skip("no geobench checkout: set GEOBENCH to one")
    for strategy in entries.by_part(knowledge_base, "strategy"):
        for record in strategy.get("checked", []):
            by = record["by"]
            path, _, test = by["test"].partition("::")
            shown = subprocess.run(
                ["git", "-C", str(bench), "show", f"{by['commit']}:{path}"],
                capture_output=True,
                text=True,
                check=False,
            )
            assert shown.returncode == 0, (strategy["id"], by)
            assert f"def {test}(" in shown.stdout, (strategy["id"], test)
