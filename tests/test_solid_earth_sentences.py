"""The solid Earth's three questions, their entries, and the numbers behind them.

Each test runs the maths of an entry as its notations write it, on a body small enough
to work out by hand, so a wrong exponent or a wrong denominator fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, practice
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"

SENTENCES = (
    "how_much_magma_is_under_the_field",
    "when_will_it_be_ready_to_erupt_again",
    "whether_to_empty_the_town",
)


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT)


def test_the_solid_earth_is_an_application_of_the_earth_with_three_questions(
    knowledge_base,
):
    earth = knowledge_base["system.earth"]
    assert earth["applications"]["solid_earth"]["obeys"] == [
        "rule.physics",
        "rule.chemistry",
    ]
    assert knowledge_base["card.solid_earth"]["part"] == "card"
    for name in SENTENCES:
        assert knowledge_base[name]["part"] == "sentence"
        assert entries.home(knowledge_base[name]) == ("earth", "solid_earth")


def test_the_three_questions_are_the_state_the_forecast_and_the_choice(knowledge_base):
    # the pattern every application enters with: say where it stands, say where it is
    # going, choose what to do. Only the first two are asked of the world, so only they
    # carry an activity; the third is asked of us.
    kinds = [knowledge_base[name]["question"]["kind"] for name in SENTENCES]
    assert kinds == ["point_value", "element_set", "plan"]
    activities = [knowledge_base[name].get("activity") for name in SENTENCES]
    assert activities == ["monitoring", "monitoring", None]


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("how_much_magma_is_under_the_field", ("magma_volume_from_uplift",)),
        (
            "when_will_it_be_ready_to_erupt_again",
            ("magma_refill_at_a_steady_rate", "first_crossing_of_a_level"),
        ),
        ("whether_to_empty_the_town", ("expected_loss_decision",)),
    ],
)
def test_every_question_is_answered_by_the_methods_its_clauses_bind(
    knowledge_base, name, expected
):
    assert first_feasible(knowledge_base, knowledge_base[name]) == expected


@pytest.mark.parametrize(
    ("clause", "strategy"),
    [
        ("volume_from_the_uplift", "magma_volume_from_uplift"),
        ("refill_from_here", "magma_refill_at_a_steady_rate"),
        ("day_it_reaches_the_eruption_level", "first_crossing_of_a_level"),
        ("decide_whether_the_town_stays_empty", "expected_loss_decision"),
    ],
)
def test_only_one_method_is_admitted_for_each_clause(knowledge_base, clause, strategy):
    sentence = next(
        knowledge_base[name]
        for name in SENTENCES
        if clause
        in {c for parse in knowledge_base[name]["parses"] for c in parse["clauses"]}
    )
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert [s for s, verdict in verdicts.items() if verdict == "admitted"] == [strategy]


def test_the_crossing_and_the_decision_are_reached_untouched(knowledge_base):
    # the two general methods this application reaches: the crossing the kitchen wrote
    # for a roast, and the decision the ocean wrote for a cable. Neither is the Earth's.
    for name in ("first_crossing_of_a_level", "expected_loss_decision"):
        assert entries.home(knowledge_base[name]) == (None, None)


# ------------------------------------------------------------- the volume from the rise


def rise_per_cubic_metre(offsets, depth, poisson_ratio=0.25):
    """The kernel of `magma_volume_from_uplift`, as its notations write it."""
    radius = np.hypot(offsets[:, 0], offsets[:, 1])
    return (1.0 - poisson_ratio) * depth / (np.pi * (radius**2 + depth**2) ** 1.5)


def volume_from_uplift(offsets, depth, uplift, poisson_ratio=0.25):
    kernel = rise_per_cubic_metre(offsets, depth, poisson_ratio)
    return float(kernel @ uplift / (kernel @ kernel))


def test_the_rise_above_the_body_follows_the_published_scale():
    # a source at 4 km, the depth the Svartsengi fits fix: ten million cubic metres lift
    # the station over it by about 15 cm, which is the scale seen between the eruptions
    centre = np.zeros((1, 2))
    assert rise_per_cubic_metre(centre, 4_000.0)[0] == pytest.approx(1.49e-8, rel=0.02)
    assert rise_per_cubic_metre(centre, 4_000.0)[0] * 10e6 == pytest.approx(
        0.15, abs=0.01
    )


def test_the_volume_comes_back_from_the_rises_it_made():
    offsets = np.array(
        [[0.0, 0.0], [3_000.0, 0.0], [0.0, -5_000.0], [8_000.0, 6_000.0]]
    )
    depth, truth = 4_000.0, 9.4e6
    uplift = rise_per_cubic_metre(offsets, depth) * truth
    assert volume_from_uplift(offsets, depth, uplift) == pytest.approx(truth, rel=1e-9)


def test_a_station_far_away_barely_moves_and_barely_counts():
    near = rise_per_cubic_metre(np.zeros((1, 2)), 4_000.0)[0]
    far = rise_per_cubic_metre(np.array([[40_000.0, 0.0]]), 4_000.0)[0]
    assert far < near / 500


def test_a_body_taken_as_shallower_than_it_is_reads_as_less_magma():
    # the trade the sentence refuses to fit: a shallow source lifts its own station
    # more, so taking the body at half its depth returns about a quarter of the magma
    offsets = np.array([[0.0, 0.0], [2_000.0, 0.0], [0.0, 4_000.0], [6_000.0, 3_000.0]])
    uplift = rise_per_cubic_metre(offsets, 4_000.0) * 10e6
    assert volume_from_uplift(offsets, 2_000.0, uplift) == pytest.approx(
        2.84e6, rel=0.01
    )


def test_stations_near_the_centre_cannot_tell_the_wrong_depth_from_the_right_one():
    # why the published fits fix the depth: on a tight network the two depths make
    # almost the same shape, so a quarter of the volume fits the rises to a few per cent
    offsets = np.array([[0.0, 0.0], [400.0, 0.0], [0.0, -500.0], [300.0, 300.0]])
    uplift = rise_per_cubic_metre(offsets, 4_000.0) * 10e6
    volume = volume_from_uplift(offsets, 2_000.0, uplift)
    misfit = rise_per_cubic_metre(offsets, 2_000.0) * volume - uplift
    assert volume < 0.3 * 10e6
    assert np.max(np.abs(misfit)) < 0.05 * np.max(uplift)


def test_one_station_over_the_body_fixes_the_trade_at_the_depth_squared():
    # the direction of the trade, which the entry now states: the rise over the body is
    # the volume over the depth squared, so the same rise read at half the depth is a
    # quarter of the magma. A deeper body needs more magma, not less.
    over_it = np.zeros((1, 2))
    uplift = rise_per_cubic_metre(over_it, 4_000.0) * 10e6
    assert volume_from_uplift(over_it, 2_000.0, uplift) == pytest.approx(
        2.5e6, rel=1e-9
    )
    assert volume_from_uplift(over_it, 8_000.0, uplift) == pytest.approx(40e6, rel=1e-9)


def test_the_rise_is_smooth_at_a_station_standing_right_over_the_body():
    # why the code notations keep the squared distance and take no square root: the
    # derivative of the rise is finite at the centre, and a sqrt would answer NaN there
    over_it = np.zeros((1, 2))
    step = 1e-3
    east = np.array([[step, 0.0]])
    west = np.array([[-step, 0.0]])
    slope = (
        rise_per_cubic_metre(east, 4_000.0)[0] - rise_per_cubic_metre(west, 4_000.0)[0]
    ) / (2 * step)
    assert np.isfinite(slope)
    assert slope == pytest.approx(0.0, abs=1e-20)
    # the form the entry avoids: the distance's own derivative is 0 / 0 at the centre
    with np.errstate(invalid="ignore"):
        assert np.isnan(over_it[0, 0] / np.hypot(*over_it[0]))


# ------------------------------------------------------- the refill and the day it ends


def magma_ahead(collected, rate, times, now=0.0):
    """`magma_refill_at_a_steady_rate`: one store, one inflow, nothing out."""
    return collected + rate * (np.asarray(times) - now)


def first_crossing(values, level, times):
    """`first_crossing_of_a_level`, as the kitchen wrote it: the interpolated day."""
    above = np.flatnonzero(values >= level)
    if above.size == 0:
        return float("nan")
    k = int(above[0])
    if k == 0:
        return float(times[0])
    span = values[k] - values[k - 1]
    share = (level - values[k - 1]) / span
    return float(times[k - 1] + share * (times[k] - times[k - 1]))


def test_the_day_it_reaches_the_level_is_the_volume_left_over_the_rate():
    day = 86_400.0
    times = np.arange(0.0, 90.0) * day
    # 5 cubic metres a second is about 0.43 million a day: 3 to 10 million is 16 days
    ahead = magma_ahead(3e6, 5.0, times)
    reached = first_crossing(ahead, 10e6, times) / day
    assert reached == pytest.approx((10e6 - 3e6) / (5.0 * day), rel=1e-9)
    assert reached == pytest.approx(16.2, abs=0.1)


def test_a_body_already_over_the_level_is_ready_today_not_never():
    day = 86_400.0
    times = np.arange(0.0, 10.0) * day
    assert first_crossing(magma_ahead(12e6, 5.0, times), 10e6, times) == 0.0


def test_a_rate_too_slow_to_reach_it_in_the_window_answers_nothing():
    day = 86_400.0
    times = np.arange(0.0, 30.0) * day
    assert np.isnan(first_crossing(magma_ahead(3e6, 0.5, times), 22e6, times))


def test_halving_the_rate_doubles_the_wait():
    day = 86_400.0
    times = np.arange(0.0, 200.0) * day
    fast = first_crossing(magma_ahead(3e6, 8.0, times), 11e6, times)
    slow = first_crossing(magma_ahead(3e6, 4.0, times), 11e6, times)
    assert slow == pytest.approx(2 * fast, rel=1e-6)


# ------------------------------------------------------------------ emptying the town


def keep_empty(chance, cost_loss_ratio):
    """`expected_loss_decision` on two actions: the town is kept empty when the chance
    of a dike that day is above what a day out of it costs as a share of the loss."""
    stay = np.asarray(chance) * 1.0
    leave = np.full_like(stay, cost_loss_ratio)
    return leave < stay


def test_the_town_is_emptied_above_the_cost_loss_ratio_and_not_below():
    chance = np.array([0.01, 0.05, 0.2, 0.6])
    assert list(keep_empty(chance, 0.1)) == [False, False, True, True]


def test_a_cheap_day_out_of_the_town_empties_it_sooner():
    chance = np.array([0.02, 0.2])
    assert list(keep_empty(chance, 0.01)) == [True, True]
    assert list(keep_empty(chance, 0.5)) == [False, False]


def test_a_coin_flip_threshold_means_a_day_out_costs_half_the_loss():
    # the rival the sentence names and refuses: keep it empty above one half. The town
    # is emptied when C < p L, so the threshold is C / L; a half means a day out of the
    # town costs half of what a dike arriving with people in it costs, which no town is
    # near
    chance = np.array([0.49, 0.51])
    assert list(keep_empty(chance, 0.5)) == [False, True]
    # at a realistic tenth, that rival leaves the town full on four days in ten
    assert list(keep_empty(np.array([0.2, 0.4]), 0.1)) == [True, True]
    assert list(keep_empty(np.array([0.2, 0.4]), 0.5)) == [False, False]


# --------------------------------------------------------------- its practice problems


def test_the_problems_of_the_solid_earth_moved_into_its_folder():
    problems = practice.load(ROOT)
    mine = [p for p in problems if entries.home(p) == ("earth", "solid_earth")]
    assert len(mine) == 59
    # a problem inside an application's folder says where it is by being there
    assert all("within" not in p for p in mine)
    # and the Earth's shared folder keeps only the parts that have no application yet
    shared = {p.get("within") for p in problems if entries.home(p) == ("earth", None)}
    # what is left there: the parts with no application yet, and the three problems
    # about the whole planet, which belong to no part of it
    assert shared == {None, "atmosphere", "climate", "ice", "land"}
