"""The three sentences of the epidemic, the first application outside geoscience.

Each joins, selects the method its paper used, and leaves out the rival the paper rules
out.
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate
from tests.helpers import clause_verdicts, feasible_plans, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "when_were_the_dead_of_1918_infected": "richardson_lucy_deconvolution",
    "how_many_ill_next_week": "epidemic_ensemble_forecast",
    "stay_home_so_the_beds_suffice": "suppression_at_the_limit",
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize(("name", "strategy"), CHOSEN.items())
def test_each_sentence_joins_and_selects_the_method_of_its_paper(
    knowledge_base, name, strategy
):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == (strategy,)


def test_moving_the_deaths_back_misses_the_error_asked_for(knowledge_base):
    sentence = knowledge_base["when_were_the_dead_of_1918_infected"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    shift = next(p for p in plans if p.strategies == ("mean_delay_shift",))
    assert not shift.feasible
    # e^(r² s² / 2 + r / 2) − 1 for a growth r of 0.2 a day and a delay spread s of 5 days
    assert shift.accuracy == pytest.approx(0.8221, abs=1e-3)


def test_with_no_error_asked_for_the_shift_is_enough(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["when_were_the_dead_of_1918_infected"])
    del sentence["budgets"]["relative_tolerance"]
    assert first_feasible(knowledge_base, sentence) == ("mean_delay_shift",)


@pytest.mark.parametrize(
    "name", ["how_many_ill_next_week", "stay_home_so_the_beds_suffice"]
)
def test_without_a_model_of_the_epidemic_there_is_no_plan(knowledge_base, name):
    sentence = copy.deepcopy(knowledge_base[name])
    sentence["declares"]["forward_model_available"] = False
    assert feasible_plans(knowledge_base, sentence) == []


def test_a_forecast_fitted_to_the_record_is_left_unbound(knowledge_base):
    sentence = knowledge_base["how_many_ill_next_week"]
    verdicts = clause_verdicts(knowledge_base, sentence, "forecast_the_ill_next_week")
    assert verdicts["linear_inverse_model"] == "unbound"


def test_what_the_epidemic_stands_on_is_general_or_its_own(knowledge_base):
    # nothing of the population reads the Earth, and the rest is general
    homes = {
        name: entries.home(knowledge_base[name])
        for strategy in CHOSEN.values()
        for name in [strategy, *knowledge_base[strategy].get("steps", [])]
    }
    own = ("population", "epidemic")
    epidemic = {name for name, home in homes.items() if home == own}
    assert epidemic == {
        "epidemic_ensemble_forecast",
        "suppression_at_the_limit",
        "susceptible_infected_recovered_model",
    }
    assert all(
        knowledge_base[name]["layer"] == "general" for name in homes.keys() - epidemic
    )
