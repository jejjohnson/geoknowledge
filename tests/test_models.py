"""What the stored models assume, slot by slot."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, models


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


def described(knowledge_base: entries.KnowledgeBase) -> list[entries.Entry]:
    """The strategies that say what they assume as a model."""
    return [s for s in entries.by_part(knowledge_base, "strategy") if "model" in s]


def test_every_card_has_a_model(knowledge_base):
    answered = {
        s["model"]["card"] for s in described(knowledge_base) if "card" in s["model"]
    }
    cards = {card["id"] for card in entries.by_part(knowledge_base, "card")}
    assert answered == cards


def test_every_word_of_the_model_levels_is_in_one_slot(knowledge_base):
    slotted = [e for e in entries.by_part(knowledge_base, "level") if "slots" in e]
    assert {level["id"] for level in slotted} == {
        level for level, _ in models.LEVELS.values()
    }
    for level in slotted:
        assert models.check_slots(level) == []


@pytest.mark.parametrize(
    ("path", "value", "complaint"),
    [
        (("card",), "card.sea", "which is not a card"),
        (("keeps",), [], "does not say 'keeps'"),
        (("architecture", "space"), None, "does not fill 'space'"),
        (("architecture", "space"), "a_town", "not a word of its bank"),
        (("processes", 0, "process"), "diffusion", "diffusion inside one box"),
        (("processes", 0, "flow"), "weather", "'weather' is not a flow"),
        (("processes", 0, "grade"), "D", "not A, B or C"),
        (("processes", 1, "grade"), "A", "names no law"),
        (("leaves_out",), ["recovery"], "both a process and left out"),
        (("uncertainty", 0, "sits_in"), "nowhere", "nowhere and somewhere"),
        (("uncertainty", 0, "shape"), None, "does not fill 'shape'"),
    ],
)
def test_a_broken_model_is_reported(knowledge_base, path, value, complaint):
    strategy = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"])
    *parents, key = path
    part = strategy["model"]
    for parent in parents:
        part = part[parent]
    if value is None:
        del part[key]
    else:
        part[key] = value
    found = models.check(knowledge_base, strategy)
    assert any(complaint in problem for problem in found)


def test_a_flow_that_is_not_modelled_must_be_left_out(knowledge_base):
    strategy = copy.deepcopy(knowledge_base["slab_ocean_temperature_model"])
    strategy["model"]["leaves_out"].remove("sunlight")
    assert models.check(knowledge_base, strategy) == [
        "slab_ocean_temperature_model: "
        "neither runs nor leaves out sunlight of card.ocean"
    ]


def test_a_steady_model_has_no_step_to_doubt(knowledge_base):
    strategy = copy.deepcopy(knowledge_base["slab_ocean_temperature_model"])
    strategy["model"]["architecture"]["time"] = "steady"
    strategy["model"]["data"]["memory"] = "no_past"
    assert models.check(knowledge_base, strategy) == [
        "slab_ocean_temperature_model: a steady model has no step to doubt"
    ]


def test_the_two_epidemic_models_share_their_physics(knowledge_base):
    one = knowledge_base["susceptible_infected_recovered_model"]["model"]
    two = knowledge_base["epidemic_ensemble_forecast"]["model"]
    slots = {slot for slot, _, _ in models.differences(one, two)}
    assert slots == {
        "time",
        "doubt in nowhere",
        "doubt in the_observation",
        "doubt in the_start",
        "doubt in the_parameters",
        "data: sample",
        "data: family",
        "data: hidden",
    }


def test_a_law_is_a_principle(knowledge_base):
    strategy = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"])
    strategy["model"]["processes"][0] |= {"law": "forecast", "grade": "A"}
    assert models.check(knowledge_base, strategy) == [
        "epidemic_ensemble_forecast: "
        "infection names 'forecast' as its law, which is not one"
    ]


def test_an_empty_law_is_no_line_of_the_page(knowledge_base):
    model = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"]["model"])
    model["processes"][0] |= {"law": None, "grade": "C"}
    said = models.filled(model)
    assert "infection: law" not in said
    assert all(said.values())


def test_an_empty_law_is_no_law(knowledge_base):
    strategy = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"])
    strategy["model"]["processes"][0] |= {"law": None, "grade": "A"}
    assert models.check(knowledge_base, strategy) == [
        "epidemic_ensemble_forecast: infection names no law, so its grade is C"
    ]


def test_the_order_things_are_written_in_is_no_difference(knowledge_base):
    one = knowledge_base["slab_ocean_temperature_model"]["model"]
    two = copy.deepcopy(one)
    two["keeps"] = [dict(reversed(kept.items())) for kept in two["keeps"]]
    two["processes"].reverse()
    two["leaves_out"].reverse()
    assert models.differences(one, two) == []


def test_two_processes_of_one_flow_are_told_apart(knowledge_base):
    filled = models.filled(knowledge_base["slab_ocean_temperature_model"]["model"])
    assert filled["exchange_with_the_air (exchange): reads"] == "own_element"
    assert filled["exchange_with_the_air (input): reads"] == "another_field"


def test_the_page_of_a_model_says_what_it_assumes():
    page = (ROOT / "pages/strategies/slab_ocean_temperature_model.md").read_text()
    assert "It answers `card.ocean`." in page
    assert "| space | one box |" in page


@pytest.mark.parametrize(
    ("changes", "complaint"),
    [
        ({"memory": "no_past"}, "no memory, but doubt in the start or the step"),
        ({"grouped_by": "by_season"}, "samples that each cover it already"),
        ({"given": []}, "lists nothing under 'given'"),
        ({"given": ["place"]}, "does not fill 'joined'"),
        ({"given": ["nothing_given", "place"]}, "given nothing and something"),
        ({"given": ["the_moon"]}, "not a word of its bank"),
        ({"joined": "the_average_follows"}, "follows nothing, and says how"),
        ({"hidden": "nothing_hidden"}, "but hides nothing behind it"),
        ({"family": "round"}, "not a word of its bank"),
        ({"colour": "blue"}, "data has no slot 'colour'"),
    ],
)
def test_a_broken_view_from_the_data_is_reported(knowledge_base, changes, complaint):
    strategy = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"])
    strategy["model"]["data"] |= changes
    found = models.check(knowledge_base, strategy)
    assert any(complaint in problem for problem in found)


def test_the_two_views_may_not_contradict_each_other(knowledge_base):
    equations = copy.deepcopy(knowledge_base["susceptible_infected_recovered_model"])
    equations["model"]["architecture"] |= {"time": "steady", "edge": "values_given"}
    equations["model"]["data"]["hidden"] = "a_noisy_truth"
    name = equations["id"]
    assert models.check(knowledge_base, equations) == [
        f"{name}: steady, but it remembers",
        f"{name}: a truth behind the noise, but no doubt anywhere",
        f"{name}: values given at the edge, but the data follow nothing",
    ]


def test_a_model_with_no_card_says_nothing_of_the_physics(knowledge_base):
    strategy = copy.deepcopy(knowledge_base["optimal_interpolation"])
    assert models.check(knowledge_base, strategy) == []
    strategy["model"]["keeps"] = [{"kept": "energy"}]
    assert models.check(knowledge_base, strategy) == [
        "optimal_interpolation: a model with no card is described by its data alone"
    ]


def test_the_physics_says_what_the_view_from_the_data_leaves_undecided(knowledge_base):
    model = copy.deepcopy(knowledge_base["epidemic_ensemble_forecast"]["model"])
    assert models.read_across(model) == {"each step": "exact"}
    model["data"] |= {"memory": "undecided", "hidden": "undecided"}
    assert models.read_across(model) == {
        "memory": "one_step",
        "hidden": "a_noisy_truth",
        "each step": "exact",
    }
    model["processes"][0]["reads"] = "undecided"  # it may read the past
    assert "memory" not in models.read_across(model)


@pytest.mark.parametrize(
    "name", ["epidemic_ensemble_forecast", "slab_ocean_temperature_model"]
)
def test_what_is_read_across_agrees_with_what_is_stored(knowledge_base, name):
    model = copy.deepcopy(knowledge_base[name]["model"])
    stored = model.pop("data")
    for slot, word in models.read_across(model).items():
        if slot in stored:
            assert stored[slot] in (word, [word])
