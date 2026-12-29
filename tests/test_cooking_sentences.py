"""The three questions of a cook, the kitchen's first application.

Each joins and selects its method, the first crossing is bound from the general layer
rather than written again, and the three methods behave as their entries say: the series
starts at the food's own temperature, the centre rises towards the oven and never past
it, a hotter oven is done sooner and browner, and the setting the search returns is the
hottest that keeps the browning limit. The last test is the one the plan asked for: the
chemistry law of the drug is reached here untouched, through its own general entry.
"""

from __future__ import annotations

import math
from pathlib import Path

import pytest

from geokb._src import entries
from tests.helpers import first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "what_is_the_temperature_at_the_centre": ("conduction_to_the_centre",),
    # when it is done asks for the centre over the cook first, then the crossing in it
    "when_will_it_be_done": ("conduction_to_the_centre", "first_crossing_of_a_level"),
    "which_oven_setting_avoids_a_burnt_crust": (
        "hottest_oven_within_the_browning_limit",
    ),
}
# A joint of meat out of the fridge: a radius of 5 cm, the spreading rate of lean meat,
# 5 degC inside, in an oven at 180 degC, with the safe centre at 63 degC (USDA FSIS).
RADIUS = 0.05
SPREAD = 1.3e-7
START = 278.15
OVEN = 453.15
SAFE = 336.15
MODES = 5
MINUTES = 480
GAS_CONSTANT = 8.314462618
PREFACTOR = 1.0
ACTIVATION_ENERGY = 50000.0


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _centre(
    times, oven=OVEN, *, radius=RADIUS, spread=SPREAD, start=START, modes=MODES
):
    """The centre at each time, as the series of the entry's maths writes it."""
    out = []
    for time in times:
        fourier = spread * time / radius**2
        share = 2.0 * sum(
            (-1.0) ** (n + 1) * math.exp(-(n**2) * math.pi**2 * fourier)
            for n in range(1, modes + 1)
        )
        # the entry's guard: the share of the way still to go is held in [0, 1]
        out.append(oven + (start - oven) * min(max(share, 0.0), 1.0))
    return out


def _minutes():
    """The clock the oven search reads the centre on: a value a minute, in seconds."""
    return [m * 60.0 for m in range(MINUTES + 1)]


def _first_crossing(times, values, level):
    """The general entry: the straight line between the sample below and the one at."""
    for index in range(1, len(values)):
        if values[index] >= level:
            before, after = values[index - 1], values[index]
            if after == before:
                return times[index]
            share = (level - before) / (after - before)
            return times[index - 1] + share * (times[index] - times[index - 1])
    return None


def _rate(temperature):
    """The Arrhenius rate constant of the general chemistry entry."""
    return PREFACTOR * math.exp(-ACTIVATION_ENERGY / (GAS_CONSTANT * temperature))


def _done_and_browning(oven):
    """How long the centre takes at this setting, and how brown the crust is by then."""
    times = _minutes()
    done = _first_crossing(times, _centre(times, oven), SAFE)
    if done is None:
        return None, math.inf
    return done, _rate(oven) * done


def _hottest_oven(limit, *, coolest=373.15, hottest=523.15, halvings=30):
    """The entry's search: halve the range, keeping the lower end within the limit."""
    low, high = coolest, hottest
    for _ in range(halvings):
        middle = 0.5 * (low + high)
        if _done_and_browning(middle)[1] <= limit:
            low = middle
        else:
            high = middle
    return low


@pytest.mark.parametrize(("name", "chosen"), CHOSEN.items())
def test_each_question_joins_and_selects_its_method(knowledge_base, name, chosen):
    sentence = knowledge_base[name]
    assert sentence["part"] == "sentence"
    assert first_feasible(knowledge_base, sentence) == chosen


def test_the_first_crossing_is_bound_from_the_general_layer(knowledge_base):
    # when it is done is the first time a series passes a level, which says nothing
    # about food; only the heat model and the search over it are the kitchen's own
    clause = knowledge_base["first_minute_it_is_safe"]
    for name in clause["bindings"]:
        assert knowledge_base[name]["layer"] == "general"
    for name in ("conduction_to_the_centre", "hottest_oven_within_the_browning_limit"):
        assert entries.application(knowledge_base[name]) == "cooking"


def test_the_chemistry_law_of_the_drug_is_reached_here_untouched(knowledge_base):
    # the point of the kitchen: a method written for one application is used by another
    # through the general layer, with nothing added to it
    rate = knowledge_base["arrhenius_rate"]
    assert rate["layer"] == "general"
    assert "status" not in rate
    search = knowledge_base["hottest_oven_within_the_browning_limit"]
    assert "arrhenius_rate" in search["steps"]
    assert "first_crossing_of_a_level" in search["steps"]


def test_cooking_obeys_physics_and_chemistry(knowledge_base):
    obeys = knowledge_base["system.kitchen"]["applications"]["cooking"]["obeys"]
    assert obeys == ["rule.physics", "rule.chemistry"]
    assert knowledge_base["conduction_to_the_centre"]["requires"] == [
        "heat_flows_down_a_temperature_gradient",
        "units_bookkeeping",
    ]


def test_the_card_asks_the_oven_setting_in_the_question_that_chooses_it(knowledge_base):
    card = knowledge_base["card.cooking"]
    assert card["observation"]["probe_thermometer"]["of"] == ["centre_temperature"]
    decision = card["decision"]["oven_setting"]
    assert decision["asked_in"] == ["which_oven_setting_avoids_a_burnt_crust"]
    assert decision["which"] == ["heat_enters_at_the_surface", "browning"]


@pytest.mark.parametrize("modes", [1, 5, 9])
def test_the_series_starts_at_the_food_s_own_temperature(modes):
    # the truncated sum reads 2 at t = 0 for an odd number of modes and 0 for an even
    # one, which is why the entry holds the share in [0, 1]
    assert _centre([0.0], modes=modes)[0] == pytest.approx(START, abs=1e-9)


def test_the_centre_rises_towards_the_oven_and_never_past_it():
    centre = _centre([m * 60.0 for m in (10, 30, 60, 120, 240, 480)])
    assert centre == sorted(centre)
    assert max(centre) < OVEN
    # after eight hours a 5 cm radius is within a degree of the oven
    assert centre[-1] == pytest.approx(OVEN, abs=1.0)


def test_a_hotter_oven_is_done_sooner():
    times = [_done_and_browning(oven)[0] for oven in (393.15, 423.15, 453.15, 513.15)]
    assert times == sorted(times, reverse=True)
    # the fridge-cold joint takes about three quarters of an hour at 120 degC
    assert times[0] / 60.0 == pytest.approx(44.8, abs=0.5)


def test_a_hotter_oven_is_browner_so_the_search_has_one_crossing():
    ovens = (393.15, 423.15, 453.15, 513.15)
    browning = [_done_and_browning(oven)[1] for oven in ovens]
    assert browning == sorted(browning)


def test_a_setting_whose_centre_never_gets_there_is_out_of_range():
    # an oven cooler than the safe temperature never cooks the centre, whatever the wait
    done, browning = _done_and_browning(SAFE - 10.0)
    assert done is None
    assert browning == math.inf


@pytest.mark.parametrize("asked", [403.15, 443.15, 483.15])
def test_the_chosen_setting_meets_the_limit_and_one_hotter_does_not(asked):
    # a limit the model itself says a known setting meets, so the crossing is in range
    limit = _done_and_browning(asked)[1]
    setting = _hottest_oven(limit)
    assert setting == pytest.approx(asked, abs=1e-3)
    assert _done_and_browning(setting)[1] <= limit
    assert _done_and_browning(setting + 1.0)[1] > limit


def test_a_limit_the_hottest_setting_already_meets_answers_that_setting():
    generous = _done_and_browning(523.15)[1] + 1.0
    assert _hottest_oven(generous) == pytest.approx(523.15, abs=1e-3)


def test_halving_fewer_times_stays_inside_the_limit():
    limit = _done_and_browning(443.15)[1]
    short = _hottest_oven(limit, halvings=6)
    assert short <= _hottest_oven(limit)
    assert _done_and_browning(short)[1] <= limit


def test_one_mode_is_short_early_and_the_five_kept_are_enough_from_half_an_hour():
    early, late = 1800.0, 7200.0
    assert _centre([early], modes=1)[0] == pytest.approx(314.2, abs=0.1)
    # eight kelvin short half an hour in, and the same answer two hours in
    assert _centre([early], modes=9)[0] - _centre([early], modes=1)[0] > 8.0
    assert _centre([late], modes=1)[0] == pytest.approx(
        _centre([late], modes=9)[0], abs=1e-3
    )
    # the five the entry keeps are the nine's answer from half an hour on
    assert _centre([early], modes=5)[0] == pytest.approx(
        _centre([early], modes=9)[0], abs=1e-6
    )
