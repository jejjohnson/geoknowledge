"""The three questions of a person in training, the body's second application.

Each joins and selects its method, the trend is bound from the general layer rather
than written again, and the two methods of its own behave as their entries say: the
day-by-day step is the same sum as the closed form, the lasting gain outlives the
tiredness, and the week the search returns is the hardest that keeps the fatigue limit.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries
from tests.helpers import first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "is_this_person_getting_stronger": "residual_block_bootstrap",
    "how_they_will_do_on_race_day": "fitness_fatigue_model",
    "how_much_training_this_week": "hardest_week_within_the_fatigue_limit",
}
# A trained athlete's shape, from the fits the entry's sources report: a 42-day fitness
# and a 7-day fatigue, the tiredness twice the gain, and 250 W before this season. The
# gains are per unit of load, so a steady 60 a day sits about 60 W above the baseline.
PARAMETERS = (250.0, 0.025, 0.05, 42.0, 7.0)
# a season of steady training, the week being planned, and the taper to race day
SEASON = [60.0] * 120


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _stores(loads, parameters=PARAMETERS):
    """The two stores after the season, stepped a day at a time as the entry says."""
    _, gain, cost, slow_days, fast_days = parameters
    fitness = fatigue = 0.0
    for load in loads:
        fitness = fitness * math.exp(-1.0 / slow_days) + gain * load
        fatigue = fatigue * math.exp(-1.0 / fast_days) + cost * load
    return fitness, fatigue


def _model(loads, parameters=PARAMETERS):
    """The power and the fatigue the model gives after a season of loads."""
    fitness, fatigue = _stores(loads, parameters)
    return parameters[0] + fitness - fatigue, fatigue


def _closed_form(loads, parameters=PARAMETERS):
    """The same two stores as the sum over the sessions the entry's maths writes."""
    _, gain, cost, slow_days, fast_days = parameters
    last = len(loads) - 1
    fitness = sum(
        load * math.exp(-(last - t) / slow_days) for t, load in enumerate(loads)
    )
    fatigue = sum(
        load * math.exp(-(last - t) / fast_days) for t, load in enumerate(loads)
    )
    return gain * fitness, cost * fatigue


def _plan(done, share, *, week_days=7, days_to_race=11):
    """The season done, a week at a share of its hardest day, then the taper."""
    return list(done) + [share * max(done)] * week_days + [0.0] * days_to_race


def _hardest_week(done, limit, *, week_days=7, days_to_race=11, halvings=30):
    """The entry's search: halve the share, keeping the lower end within the limit."""
    low, high = 0.0, 1.0
    for _ in range(halvings):
        middle = 0.5 * (low + high)
        plan = _plan(done, middle, week_days=week_days, days_to_race=days_to_race)
        _, fatigue = _model(plan)
        low, high = (middle, high) if fatigue <= limit else (low, middle)
    return low


@pytest.mark.parametrize(("name", "strategy"), CHOSEN.items())
def test_each_question_joins_and_selects_its_method(knowledge_base, name, strategy):
    sentence = knowledge_base[name]
    assert sentence["part"] == "sentence"
    assert first_feasible(knowledge_base, sentence) == (strategy,)


def test_the_trend_is_bound_from_the_general_layer(knowledge_base):
    # The rise is a straight line with an interval, which the ocean already fits this
    # way; only the model and the search over it are this application's own.
    clause = knowledge_base["fit_the_power_trend"]
    for name in clause["bindings"]:
        assert knowledge_base[name]["layer"] == "general"
    for name in ("fitness_fatigue_model", "hardest_week_within_the_fatigue_limit"):
        assert entries.application(knowledge_base[name]) == "exercise"


def test_exercise_obeys_biology_and_behaviour_but_not_chemistry(knowledge_base):
    obeys = knowledge_base["system.body"]["applications"]["exercise"]["obeys"]
    assert obeys == ["rule.physics", "rule.biology", "rule.behaviour"]
    # so the drug's first-order rate is out of reach, and the fading is a biology law
    assert knowledge_base["fitness_fatigue_model"]["requires"] == [
        "trained_gains_fade_when_unused",
        "units_bookkeeping",
    ]


def test_the_card_says_a_test_reads_both_stores_and_neither_alone(knowledge_base):
    card = knowledge_base["card.exercise"]
    assert card["observation"]["time_trial"]["of"] == ["fitness", "fatigue"]
    # the one lever is the week's load, and it is asked in the question that chooses it
    assert card["decision"]["week_load"]["asked_in"] == ["how_much_training_this_week"]
    assert card["observation"]["time_trial"]["about_people"] == "named"


def test_the_last_session_counts_unfaded_in_both_stores(knowledge_base):
    # the convention the entry's maths states and the code keeps: the power is the power
    # on the day of the last session, so that session has not faded at all. Writing the
    # sum with e^-(n - t) instead would fade it by one day and disagree with the step.
    _, gain, cost, _, _ = PARAMETERS
    fitness, fatigue = _stores([100.0])
    assert fitness == pytest.approx(gain * 100.0)
    assert fatigue == pytest.approx(cost * 100.0)
    maths = knowledge_base["fitness_fatigue_model"]["math"]
    assert "e^{-(n-1-i)/\u03c4_1}" in maths
    for line in knowledge_base["fitness_fatigue_model"]["notations"]["tex"][1:]:
        assert "\\rPar{n} - 1 - t" in line


def test_the_day_by_day_step_is_the_sum_over_the_sessions():
    loads = [0.0, 50.0, 0.0, 80.0, 30.0, 0.0, 0.0, 120.0]
    stepped = _stores(loads)
    summed = _closed_form(loads)
    assert np.allclose(stepped, summed)


def test_one_session_leaves_more_tiredness_than_gain_on_the_day():
    power, fatigue = _model([100.0])
    gain = power - PARAMETERS[0] + fatigue
    # k2 > k1, so the day after a hard session the power is below the baseline
    assert fatigue > gain
    assert power < PARAMETERS[0]


def test_the_tiredness_fades_first_so_rest_raises_the_power():
    session = [100.0]
    after = [_model(session + [0.0] * rest)[0] for rest in (0, 3, 7, 14, 21)]
    assert after == sorted(after)
    # a fortnight later the gain is still there and the tiredness nearly gone
    assert after[-2] > PARAMETERS[0]


def test_the_power_falls_again_once_the_gain_has_faded():
    long_rest = _model([100.0] + [0.0] * 365)[0]
    assert long_rest == pytest.approx(PARAMETERS[0], abs=1e-2)


def test_the_fatigue_on_race_day_rises_with_the_week_s_load():
    done = SEASON
    fatigues = [_model(_plan(done, share))[1] for share in (0.0, 0.25, 0.5, 0.75, 1.0)]
    # the one crossing the search relies on: the fatigue never falls as the week
    # gets harder
    assert fatigues == sorted(fatigues)


@pytest.mark.parametrize("asked", [0.2, 0.5, 0.8])
def test_the_hardest_week_keeps_the_limit_and_sits_at_the_crossing(asked):
    done = SEASON
    # a limit the model itself says a known week leaves, so the crossing is in [0, 1]
    limit = _model(_plan(done, asked))[1]
    share = _hardest_week(done, limit)
    assert share == pytest.approx(asked, abs=1e-6)
    kept = _model(_plan(done, share))[1]
    assert kept <= limit
    # and a week a thousandth harder is over it, so the answer is the crossing
    over = _model(_plan(done, share + 1e-3))[1]
    assert over > limit


def test_a_limit_the_hardest_week_already_keeps_answers_that_week():
    done = SEASON
    generous = _model(_plan(done, 1.0))[1] + 1.0
    assert _hardest_week(done, generous) == pytest.approx(1.0, abs=1e-6)


def test_halving_fewer_times_stays_inside_the_limit():
    done = SEASON
    limit = _model(_plan(done, 0.5))[1]
    short = _hardest_week(done, limit, halvings=6)
    full = _hardest_week(done, limit)
    assert short <= full
    assert _model(_plan(done, short))[1] <= limit
