"""The three sentences of the epidemic, the first application outside geoscience.

Each joins, selects the method its paper used, and leaves out the rival the paper rules
out.
"""

from __future__ import annotations

import copy
import math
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
    # a growth of a fifth a day, and a delay of 40 lags spread by five days
    growth, spread, lags = 0.2, 5, 40
    bound = _largest_shift_error(growth, spread, lags)
    assert shift.accuracy == pytest.approx(bound, rel=1e-4)


def _largest_shift_error(growth: float, spread: float, lags: int) -> float:
    # the two-lag delay, −s²/D and D days from its mean, and half a day of rounding
    late = spread**2 / (lags**2 + spread**2)
    worst = (1 - late) * math.exp(-growth * spread**2 / lags)
    worst += late * math.exp(growth * lags)
    return math.exp(growth / 2) * worst - 1


@pytest.mark.parametrize(
    "delay", [{0: 0.01, 20: 0.99}, {0: 0.99, 20: 0.01}, {4: 0.5, 5: 0.5}]
)
@pytest.mark.parametrize("growth", [0.2, -0.2])
def test_the_error_of_a_shift_is_never_above_the_bound(delay, growth):
    mean = sum(lag * share for lag, share in delay.items())
    spread = math.sqrt(sum(p * (lag - mean) ** 2 for lag, p in delay.items()))
    count = sum(p * math.exp(growth * (round(mean) - lag)) for lag, p in delay.items())
    assert abs(count - 1) <= _largest_shift_error(abs(growth), spread, 21)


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
