"""How entries age: looked up, retired, replaced, contradicted."""

from pathlib import Path

import pytest

from geokb._src import ageing, entries, render, validate


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(Path(__file__).resolve().parents[1] / "kb")


@pytest.fixture
def changed(knowledge_base):
    """Change an entry's fields: the new knowledge base, and what is wrong with it."""

    def change(name, **fields):
        trial = {**knowledge_base, name: {**knowledge_base[name], **fields}}
        return trial, set(validate.validate(trial))

    return change


@pytest.mark.parametrize(
    ("fields", "complaint"),
    [
        ({"looked_up": 2026}, "looked_up is not a day in quotes, as '1972-01-01'"),
        ({"looked_up": "last week"}, "looked_up is not a day in quotes"),
        ({"looked_up": "2026-12-29", "sources": []}, "was looked up, but names no"),
        ({"retire_if": " "}, "retire_if says no result"),
        ({"replaced_by": None}, "replaced_by names no entry"),
        ({"replaced_by": "nothing_like_it"}, "unknown entry 'nothing_like_it'"),
        ({"replaced_by": "leap_seconds_are_announced"}, "which is a principle"),
        ({"disagrees_with": {"optimal_interpolation": "x"}}, "disagrees with itself"),
        (
            {"disagrees_with": {"local_optimal_interpolation": ""}},
            "does not say where it and local_optimal_interpolation each hold",
        ),
        ({"disagrees_with": {"nothing_like_it": "x"}}, "unknown entry"),
    ],
)
def test_a_broken_field_is_reported(changed, fields, complaint):
    _, problems = changed("optimal_interpolation", **fields)
    assert any(complaint in problem for problem in problems)


def test_nothing_builds_on_an_entry_that_was_replaced(changed, knowledge_base):
    """Its clauses and the methods it is a step of complain; its code link does not."""
    _, problems = changed(
        "optimal_interpolation", replaced_by="local_optimal_interpolation"
    )
    users = {
        entry["id"]
        for entry in knowledge_base.values()
        for name, role in validate.uses(entry)
        if name == "optimal_interpolation" and role in ("binding", "step")
    }
    assert users
    said = "uses optimal_interpolation, replaced by local_optimal_interpolation"
    assert {f"{user}: {said}" for user in users} <= problems
    links = {e["id"] for e in knowledge_base.values() if e["part"] == "implementation"}
    assert not any(p.partition(":")[0] in links and said in p for p in problems)


def test_what_took_over_has_not_been_replaced_itself(changed):
    trial, _ = changed(
        "optimal_interpolation", replaced_by="local_optimal_interpolation"
    )
    trial["local_optimal_interpolation"] = {
        **trial["local_optimal_interpolation"],
        "replaced_by": "optimal_interpolation",
    }
    entry = trial["optimal_interpolation"]
    assert ageing.check(trial, entry, []) == [
        "optimal_interpolation: is replaced by local_optimal_interpolation, "
        "which was replaced too"
    ]


def test_a_link_does_not_excuse_building_on_another_system(changed):
    """A disagreement may cross systems; a step may not, even with one it is with."""
    ocean, epidemic = "slab_ocean_temperature_model", "epidemic_ensemble_forecast"
    said = {epidemic: "One is of the sea, the other of a town."}
    _, linked = changed(ocean, disagrees_with=said)
    _, both = changed(ocean, disagrees_with=said, steps=[epidemic])
    across = f"builds on {epidemic} "
    assert not any(across in problem for problem in linked)
    assert any(across in problem for problem in both)


def test_a_page_says_how_its_entry_ages(changed):
    trial, _ = changed(
        "local_optimal_interpolation",
        disagrees_with={"optimal_interpolation": "The first holds far from data."},
        replaced_by="optimal_interpolation",
        looked_up="2026-12-29",
        retire_if="It is no faster.",
    )
    page = render.strategy_page(trial, "local_optimal_interpolation")
    assert (
        "**Replaced by [`optimal_interpolation`](optimal_interpolation.md).**" in page
    )
    assert "Last looked up on 2026-12-29." in page
    assert "## What would retire it\n\nIt is no faster." in page
    other = render.strategy_page(trial, "optimal_interpolation")
    assert "- `optimal_interpolation`: The first holds far from data." in page
    assert "- `local_optimal_interpolation`: The first holds far from data." in other
