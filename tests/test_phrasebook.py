"""The Phrasebook, checked against the bindings, the parses and selection."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, phrasebook, selection


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT / "kb")


def test_every_lifted_grouped_or_sized_binding_is_in_exactly_one_idiom(
    knowledge_base,
):
    bindings = [
        (clause["id"], strategy)
        for clause in entries.by_part(knowledge_base, "clause")
        for strategy, binding in clause.get("bindings", {}).items()
        if binding.get("lifted_over") or binding.get("grouped") or binding.get("dims")
    ]
    filed = [
        use for idiom in phrasebook.binding_idioms(knowledge_base) for use in idiom.uses
    ]
    assert sorted(filed) == sorted(bindings)
    assert len(filed) == len(set(filed))


def test_lifting_over_draws_changes_the_mood(knowledge_base):
    found = {(i.pattern, i.over): i for i in phrasebook.binding_idioms(knowledge_base)}
    draws = found[("lifted_over_draw", selection.DRAW)]
    assert draws.changes_mood
    assert not any(
        i.changes_mood for k, i in found.items() if k[0] != "lifted_over_draw"
    )
    for clause, strategy in draws.uses:
        binding = knowledge_base[clause]["bindings"][strategy]
        assert selection.DRAW in binding["lifted_over"]


def test_every_phrase_of_an_accepted_reading_is_listed(knowledge_base):
    listed = {
        (idiom.pattern, idiom.over, use)
        for idiom in phrasebook.idioms(knowledge_base)
        if idiom.pattern.endswith("_phrase")
        for use in idiom.uses
    }
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for parse in sentence["parses"]:
            if parse.get("status") == "rejected":
                continue
            for item in parse["clauses"]:
                if isinstance(item, dict):
                    kind = next(key for key in entries.PHRASES if key in item)
                    key = (
                        f"{kind}_phrase",
                        str(item[kind]),
                        (sentence["id"], parse["id"]),
                    )
                    assert key in listed
