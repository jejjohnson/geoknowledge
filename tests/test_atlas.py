"""The Atlas and the Syllabus, checked against the order edges and selection."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import atlas, entries, evidence


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def bench():
    return evidence.load(ROOT / "evidence")


@pytest.mark.parametrize("scope", [None, "operators", "numerical_methods", "maths"])
def test_a_syllabus_respects_every_step_and_requires_edge(knowledge_base, scope):
    layers = atlas.syllabus(knowledge_base, scope)
    where = {name: index for index, layer in enumerate(layers) for name in layer}
    members = atlas.scope_members(knowledge_base, scope)
    assert set(where) == members
    for before, after in atlas.order_edges(knowledge_base, members):
        assert where[before] < where[after], (before, after)


def test_every_course_has_a_syllabus(knowledge_base):
    for course in atlas.courses(knowledge_base):
        layers = atlas.syllabus(knowledge_base, course)
        taught = {
            s["id"]
            for s in entries.by_part(knowledge_base, "strategy")
            if any(c["name"] == course for c in s.get("courses", []))
        }
        assert taught <= {name for layer in layers for name in layer}


def test_a_cycle_is_refused():
    kb = {
        "a": {"id": "a", "part": "strategy", "steps": ["b"]},
        "b": {"id": "b", "part": "strategy", "steps": ["a"]},
    }
    with pytest.raises(ValueError, match="cycle"):
        atlas.syllabus(kb)


def test_a_method_that_is_its_own_step_is_refused():
    kb = {"a": {"id": "a", "part": "strategy", "steps": ["a"]}}
    with pytest.raises(ValueError, match="cycle"):
        atlas.syllabus(kb)


def test_the_grain_tree_reaches_every_strategy_of_the_chosen_plan(
    knowledge_base, bench
):
    checked = 0
    for sentence in entries.by_part(knowledge_base, "sentence"):
        plan = atlas.chosen_plan(knowledge_base, sentence, bench)
        if plan is None:
            continue
        tree = atlas.grain(knowledge_base, sentence, plan)
        assert set(plan.strategies) <= atlas.strategies_in(tree), sentence["id"]
        checked += 1
    assert checked > 100


def test_across_counts_every_entry_once(knowledge_base):
    found = atlas.across(knowledge_base)
    total = sum(sum(parts.values()) for parts in found["layers"].values())
    assert total == len(knowledge_base)
    links = entries.by_part(knowledge_base, "implementation")
    assert sum(found["coverage"]["status"].values()) == len(links)
