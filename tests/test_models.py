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
    answered = {s["model"]["card"] for s in described(knowledge_base)}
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
