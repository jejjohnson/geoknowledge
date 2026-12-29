"""The three sentences of a drug in the blood, the first application of a third system.

Each joins and selects the method the pharmacokinetics literature uses, the dose
question reaches a lever of the card, and what the drug stands on is general or its own.
"""

from __future__ import annotations

import copy
from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, validate
from tests.helpers import clause_verdicts, feasible_plans, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "how_fast_does_this_person_clear_it": "population_prior_fit",
    "how_much_is_in_the_blood_at_six_hours": "gut_and_blood_model",
    "which_dose_stays_in_the_safe_range": "smallest_dose_in_the_window",
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize(("name", "strategy"), CHOSEN.items())
def test_each_sentence_joins_and_selects_its_method(knowledge_base, name, strategy):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == (strategy,)


@pytest.mark.parametrize(
    "name",
    ["how_much_is_in_the_blood_at_six_hours", "which_dose_stays_in_the_safe_range"],
)
def test_without_a_model_of_the_body_there_is_no_plan(knowledge_base, name):
    sentence = copy.deepcopy(knowledge_base[name])
    sentence["declares"]["forward_model_available"] = False
    assert feasible_plans(knowledge_base, sentence) == []


def test_a_decision_on_expected_loss_is_the_wrong_answer(knowledge_base):
    # the question asks for the least total cost, not the least expected loss
    sentence = knowledge_base["which_dose_stays_in_the_safe_range"]
    verdicts = clause_verdicts(knowledge_base, sentence, "choose_the_dose")
    assert verdicts["expected_loss_decision"] == "wrong_answer"


def test_the_dose_question_is_named_by_the_lever_it_turns(knowledge_base):
    lever = knowledge_base["card.drug"]["decision"]["dose"]
    assert "which_dose_stays_in_the_safe_range" in lever["asked_in"]
    assert lever["harm"]


def test_what_the_drug_stands_on_is_general_or_its_own(knowledge_base):
    # nothing of the body reads the Earth or a population, and the rest is general
    homes = {
        name: entries.home(knowledge_base[name])
        for strategy in CHOSEN.values()
        for name in [strategy, *knowledge_base[strategy].get("steps", [])]
    }
    own = ("body", "drug")
    body = {name for name, home in homes.items() if home == own}
    assert body == {"gut_and_blood_model", "smallest_dose_in_the_window"}
    assert all(
        knowledge_base[name]["layer"] == "general" for name in homes.keys() - body
    )


def test_the_two_stores_and_what_is_cleared_add_up_to_the_dose(knowledge_base):
    card = knowledge_base["card.drug"]
    assert list(card["state"]) == ["in_the_gut", "in_the_blood", "cleared"]
    assert all(rate["loop"] == "balancing" for rate in card["rates"].values())
    assert all(
        store in card["state"]
        for rate in card["rates"].values()
        for store in rate["changes"]
    )


# The dose planner's two numerical traps, as the entry states its formulas: the level
# crests between two doses, and two equal rates would divide by zero.
SETTINGS = {"lowest": 10.0, "highest": 20.0}


def _crest_and_dose(absorption: float, clearance: float, volume: float, spacing: int):
    """The entry's closed form for one spacing: where the settled level crests, and
    the dose whose trough sits at the level that works."""
    gap = absorption - clearance
    absorption = clearance + (1e-6 if abs(gap) < 1e-6 else gap)
    shape = absorption / (volume * (absorption - clearance))

    def level(hour):
        built_up = lambda rate: np.exp(-rate * hour) / -np.expm1(-rate * spacing)
        return shape * (built_up(clearance) - built_up(absorption))

    rise = -np.expm1(-clearance * spacing)
    fall = -np.expm1(-absorption * spacing)
    crest = np.log(absorption * rise / (clearance * fall)) / (absorption - clearance)
    crest = min(max(crest, 0.0), float(spacing))
    dose = SETTINGS["lowest"] / level(spacing)
    return dose * level(crest), dose * level(np.linspace(0, spacing, 200_001)).max()


@pytest.mark.parametrize(
    "rates", [(5.0, 2.0, 30.0), (1.5, 0.08, 30.0), (0.5, 0.5, 30.0)]
)
@pytest.mark.parametrize("spacing", [1, 6, 24])
def test_the_peak_between_two_doses_is_not_missed(rates, spacing):
    # sampling the level once an hour would miss a crest that falls between two hours
    peak, densest = _crest_and_dose(*rates, spacing)
    # the closed form sits at or just above the densest sampling, never below it
    assert peak == pytest.approx(densest, rel=1e-4)
    assert peak >= densest * (1 - 1e-9)


def test_two_equal_rates_still_give_a_plan():
    # absorption == clearance divides by zero, so the entry holds the two apart
    peak, _ = _crest_and_dose(1.0, 1.0, 30.0, 1)
    assert np.isfinite(peak)
    assert SETTINGS["lowest"] < peak < SETTINGS["highest"]


# The chain of two stores, as the entry states it: one exponential is factored out, so
# nothing cancels when the rates are close, and the formula holds when they are equal.
def _chain(times, rate_in: float, rate_out: float, start: float, dtype):
    times = np.asarray(times, dtype)
    slower = dtype(min(rate_in, rate_out))
    spread = np.abs(dtype(rate_in) - dtype(rate_out)) * times
    safe = np.where(spread == 0.0, dtype(1.0), spread)
    share = np.where(spread == 0.0, dtype(1.0), -np.expm1(-safe) / safe)
    return start * rate_in * times * np.exp(-slower * times) * share


@pytest.mark.parametrize("gap", [0.0, 1e-7, 1e-3, 0.5])
def test_the_chain_holds_when_the_two_rates_are_close_in_float32(gap):
    # subtracting two exponentials of nearly equal rates loses every digit in float32
    out = _chain([0.1, 1.0, 5.0], 1.0 + gap, 1.0, 1.0, np.float32)
    exact = _chain([0.1, 1.0, 5.0], 1.0 + gap, 1.0, 1.0, np.float64)
    assert np.all(out > 0.0)
    assert out == pytest.approx(exact, rel=1e-5)


def test_the_chain_is_the_textbook_curve_when_the_rates_differ():
    # a(t) = A₀ k_in (e^−k_out t − e^−k_in t) / (k_in − k_out), away from the limit
    times = np.array([0.5, 2.0, 7.0])
    rate_in, rate_out = 1.5, 0.3
    textbook = (np.exp(-rate_out * times) - np.exp(-rate_in * times)) * rate_in / 1.2
    assert _chain(times, rate_in, rate_out, 1.0, np.float64) == pytest.approx(textbook)


@pytest.mark.parametrize(("rate_in", "rate_out"), [(0.08, 5.0), (5.0, 0.08)])
def test_the_chain_overflows_neither_way_round_in_float32(rate_in, rate_out):
    # factoring out the faster rate would overflow one term and underflow the other
    out = _chain([24.0], rate_in, rate_out, 1.0, np.float32)
    exact = _chain([24.0], rate_in, rate_out, 1.0, np.float64)
    assert np.all(np.isfinite(out))
    assert out == pytest.approx(exact, rel=1e-4)


def test_the_chain_at_equal_rates_is_the_limit_not_zero():
    # the whole ratio has to take the limit, not only its denominator
    assert _chain([1.0], 1.0, 1.0, 1.0, np.float64) == pytest.approx(np.exp(-1.0))
