"""The shared patterns: the first one, what a pattern must say, and the rule that keeps
one a suggestion.

A pattern is maths that came back in more than one system, so it is filed in the general
layer and holds wherever its conditions do. Two systems have to have been seen using it,
every sighting has to name a process the model really has, and nothing may lean on a
pattern: those three are what this file checks.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, patterns


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def one_pattern() -> entries.KnowledgeBase:
    """A pattern seen in two small models, one in each of two systems."""
    return {
        "a_model": {
            "id": "a_model",
            "part": "strategy",
            "_file": "domain/body/drug/strategies.yaml",
            "model": {"processes": [{"process": "decay", "flow": "clearance"}]},
        },
        "another_model": {
            "id": "another_model",
            "part": "strategy",
            "_file": "domain/earth/ocean/strategies.yaml",
            "model": {"processes": [{"process": "exchange", "flow": "to_the_air"}]},
        },
        "a_pattern": {
            "id": "a_pattern",
            "part": "pattern",
            "_file": "general/patterns.yaml",
            "summary": "a store that fades",
            "shape": "x(t) = x_0 e^(-t/tau)",
            "decides": {
                "number": "t / tau",
                "below": "it has hardly moved",
                "around": "two thirds of the way",
                "above": "it has forgotten where it started",
            },
            "like": "a cup of tea cooling",
            "holds_if": "the store is well mixed",
            "fails_if": "the way out saturates",
            "seen_in": [
                {
                    "application": "drug",
                    "strategy": "a_model",
                    "process": "decay",
                    "flow": "clearance",
                    "as": "the blood is cleared",
                },
                {
                    "application": "ocean",
                    "strategy": "another_model",
                    "process": "exchange",
                    "flow": "to_the_air",
                    "as": "the sea gives its heat up",
                },
            ],
        },
    }


class TestWhatAPatternSays:
    def test_a_pattern_seen_in_two_systems_passes(self) -> None:
        base = one_pattern()
        assert patterns.check(base, base["a_pattern"]) == []

    def test_a_pattern_says_its_shape_and_its_conditions(self) -> None:
        base = one_pattern()
        del base["a_pattern"]["shape"]
        del base["a_pattern"]["fails_if"]
        problems = patterns.check(base, base["a_pattern"])
        assert "a_pattern: a pattern says 'shape'" in problems
        assert "a_pattern: a pattern says 'fails_if'" in problems

    def test_the_deciding_number_says_both_sides_of_itself(self) -> None:
        base = one_pattern()
        del base["a_pattern"]["decides"]["above"]
        problems = patterns.check(base, base["a_pattern"])
        assert problems == ["a_pattern: its number does not say above"]

    def test_a_pattern_with_no_deciding_number_is_refused(self) -> None:
        base = one_pattern()
        del base["a_pattern"]["decides"]
        problems = patterns.check(base, base["a_pattern"])
        want = "a_pattern: a pattern says the number that decides what it does"
        assert want in problems


class TestTheSightings:
    def test_one_system_is_not_enough(self) -> None:
        base = one_pattern()
        base["a_pattern"]["seen_in"] = base["a_pattern"]["seen_in"][:1]
        problems = patterns.check(base, base["a_pattern"])
        assert problems == ["a_pattern: seen in one system, body; a pattern needs two"]

    def test_no_sighting_at_all_is_refused(self) -> None:
        base = one_pattern()
        base["a_pattern"]["seen_in"] = []
        problems = patterns.check(base, base["a_pattern"])
        assert problems == ["a_pattern: seen in no system; a pattern needs two"]

    def test_a_sighting_says_which_process_of_which_model(self) -> None:
        base = one_pattern()
        del base["a_pattern"]["seen_in"][0]["as"]
        del base["a_pattern"]["seen_in"][0]["flow"]
        problems = patterns.check(base, base["a_pattern"])
        assert "a_pattern: a sighting does not say flow, as" in problems

    def test_the_model_has_to_have_that_process(self) -> None:
        base = one_pattern()
        base["a_pattern"]["seen_in"][0]["flow"] = "absorption"
        problems = patterns.check(base, base["a_pattern"])
        assert problems == [
            "a_pattern: a_model has no decay of absorption in its model"
        ]

    def test_the_strategy_belongs_to_the_application_it_claims(self) -> None:
        base = one_pattern()
        base["a_pattern"]["seen_in"][0]["application"] = "exercise"
        problems = patterns.check(base, base["a_pattern"])
        assert "a_pattern: a_model is not a strategy of exercise" in problems

    def test_a_sighting_of_something_that_is_not_a_strategy(self) -> None:
        base = one_pattern()
        base["a_pattern"]["seen_in"][0]["strategy"] = "a_pattern"
        problems = patterns.check(base, base["a_pattern"])
        assert "a_pattern: a_pattern is not a strategy" in problems


class TestNothingBuildsOnAPattern:
    def test_a_method_may_not_require_one(self) -> None:
        base = one_pattern()
        base["a_model"]["requires"] = ["a_pattern"]
        assert patterns.check_nothing_builds_on_a_pattern(base) == [
            "a_model: requires the pattern a_pattern; "
            "a pattern is a suggestion, not a law"
        ]

    def test_a_recipe_may_not_take_one_as_a_step(self) -> None:
        base = one_pattern()
        base["another_model"]["steps"] = ["a_pattern"]
        assert patterns.check_nothing_builds_on_a_pattern(base) == [
            "another_model: steps the pattern a_pattern; "
            "a pattern is a suggestion, not a law"
        ]

    def test_a_pattern_may_name_another_pattern(self) -> None:
        base = one_pattern()
        base["a_pattern"]["like"] = "a_pattern"
        base["a_pattern"]["requires"] = ["a_pattern"]
        assert patterns.check_nothing_builds_on_a_pattern(base) == []


class TestTheRealBase:
    def test_the_fading_store_was_seen_in_three_systems(
        self, knowledge_base: entries.KnowledgeBase
    ) -> None:
        pattern = knowledge_base["fading_store"]
        seen = patterns.sightings(knowledge_base, pattern)
        assert sorted(seen) == ["body", "earth", "population"]

    def test_every_pattern_is_filed_in_the_general_layer(
        self, knowledge_base: entries.KnowledgeBase
    ) -> None:
        for pattern in entries.by_part(knowledge_base, "pattern"):
            assert pattern["layer"] == "general"
            assert pattern["_file"] == "general/patterns.yaml"

    def test_no_entry_in_the_base_builds_on_a_pattern(
        self, knowledge_base: entries.KnowledgeBase
    ) -> None:
        assert patterns.check_nothing_builds_on_a_pattern(knowledge_base) == []
