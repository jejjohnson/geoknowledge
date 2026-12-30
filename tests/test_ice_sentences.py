"""The ice's three questions, their entries, and the numbers behind them.

Each test runs the maths of an entry as its notations write it, on one patch of ground
read against the measurements of the northern Alaskan coastal plain (Romanovsky and
Osterkamp 1995), so a wrong exponent or a wrong denominator fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, practice
from tests.helpers import clause_verdicts, first_crossing


ROOT = Path(__file__).resolve().parent.parent / "kb"

SENTENCES = (
    "how_deep_did_the_ground_thaw_this_summer",
    "when_will_the_thaw_reach_the_water_main",
    "how_deep_must_the_piles_go",
)

# Deadhorse, northern Alaska: the ground surface averages 6.2 degrees below freezing and
# swings 13.5 either side of it, and the thaw reaches between 0.42 and 0.69 m
# (Romanovsky and Osterkamp 1995, table of mean annual ground surface temperatures,
# amplitudes and active layer thicknesses).
MEAN = -6.2
SWING = 13.5
MEASURED_THAW = (0.42, 0.69)
YEAR = 365.25 * 86400.0
DIFFUSIVITY = 1.0e-6  # m2/s, wet silt, frozen
CONDUCTIVITY = 1.0  # W/(m K), the thawed layer
WATER = 0.35  # the volume of the ground that is water
FUSION = 3.34e8  # J/m3 of water
MELTING_HEAT = WATER * FUSION


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT)


def _surface_year(mean: float = MEAN, swing: float = SWING):
    """A year of daily surface temperatures, warmest in late July."""
    day = np.arange(366.0)
    return day, mean + swing * np.cos(2.0 * np.pi * (day - 200.0) / 365.25)


def _front(temperatures, freezing=0.0, step=86400.0):
    """``thaw_depth_from_the_summers_warmth`` as its numpy notation writes it."""
    warmth = np.cumsum(np.maximum(temperatures - freezing, 0.0) * step)
    return np.sqrt(2.0 * CONDUCTIVITY * warmth / MELTING_HEAT)


def _margin(depths, swing=SWING, mean=MEAN, freezing=0.0):
    """``yearly_wave_in_the_ground`` as its numpy notation writes it."""
    omega = 2.0 * np.pi / YEAR
    damping = np.sqrt(2.0 * DIFFUSIVITY / omega)
    return freezing - mean - swing * np.exp(-depths / damping)


# ------------------------------------------------------------------ the application


def test_the_ice_is_an_application_of_the_earth_with_three_questions(knowledge_base):
    earth = knowledge_base["system.earth"]
    assert earth["applications"]["ice"]["obeys"] == ["rule.physics"]
    assert earth["applications"]["ice"]["within"] == "ice"
    assert knowledge_base["card.ice"]["part"] == "card"
    for name in SENTENCES:
        assert knowledge_base[name]["part"] == "sentence"
        assert entries.home(knowledge_base[name]) == ("earth", "ice")


def test_the_two_methods_it_owns_are_filed_under_it(knowledge_base):
    mine = ["thaw_depth_from_the_summers_warmth", "yearly_wave_in_the_ground"]
    for name in mine:
        assert entries.home(knowledge_base[name]) == ("earth", "ice")
    # and what both questions lean on is general, reached and not copied
    assert entries.home(knowledge_base["first_crossing_of_a_level"]) == (None, None)


def test_every_question_has_exactly_one_plan(knowledge_base):
    for name in SENTENCES:
        sentence = knowledge_base[name]
        for parse in sentence["parses"]:
            for clause in parse["clauses"]:
                verdicts = clause_verdicts(knowledge_base, sentence, clause)
                chosen = [s for s, v in verdicts.items() if v == "admitted"]
                assert len(chosen) == 1, (name, clause, chosen)


# ------------------------------------------------------------------- the thaw front


def test_the_front_goes_as_the_square_root_of_the_warmth():
    _, temperatures = _surface_year()
    depth = _front(temperatures)
    # four times the warmth is twice the depth, whatever the warmth
    warmth = np.cumsum(np.maximum(temperatures, 0.0) * 86400.0)
    hot = np.sqrt(2.0 * CONDUCTIVITY * (4.0 * warmth) / MELTING_HEAT)
    deep = depth > 0.0
    assert np.allclose(hot[deep] / depth[deep], 2.0)


def test_the_front_does_not_move_while_the_surface_is_below_freezing():
    _, temperatures = _surface_year()
    depth = _front(temperatures)
    winter = temperatures < 0.0
    # the index only grows on days above freezing, so the front stands still in winter
    assert np.all(np.diff(depth)[winter[1:]] == 0.0)
    assert depth[0] == 0.0


def test_the_front_is_deeper_than_the_ground_really_thaws():
    """The one number this entry gets wrong, and says it gets wrong.

    Every joule melts ice and none of it warms the ground it passes through, so the
    front is put deeper than the probes find it. On this surface record the formula
    says about a metre where the networks measure between 0.42 and 0.69 m.
    """
    _, temperatures = _surface_year()
    season = _front(temperatures)[-1]
    assert season == pytest.approx(0.95, abs=0.03)
    assert season > MEASURED_THAW[1]
    # not wildly so: within a factor of two of the deepest measured
    assert season < 2.0 * MEASURED_THAW[1]


def test_a_warmer_summer_deepens_the_thaw_by_its_square_root():
    """Thirty years of warming adds a fifth to the thaw, not a half.

    The Arctic has warmed about 0.7 degrees a decade since 1979 (Rantanen et al. 2022,
    nearly four times the global rate). Three decades of that is 2.1 degrees on the
    surface mean, and the front goes as the square root of the warmth, so it deepens by
    much less than the warming does.
    """
    _, now = _surface_year()
    _, later = _surface_year(mean=MEAN + 2.1)
    before, after = _front(now)[-1], _front(later)[-1]
    assert after > before
    assert after / before == pytest.approx(1.21, abs=0.02)
    # the warmth itself grew by half as much again as the depth did
    index_now = np.sum(np.maximum(now, 0.0))
    index_later = np.sum(np.maximum(later, 0.0))
    assert index_later / index_now == pytest.approx((after / before) ** 2, rel=1e-6)


# -------------------------------------------------------------------- the yearly wave


def test_the_swing_shrinks_by_a_factor_e_every_damping_depth():
    omega = 2.0 * np.pi / YEAR
    damping = np.sqrt(2.0 * DIFFUSIVITY / omega)
    assert damping == pytest.approx(3.17, abs=0.02)
    depths = np.array([0.0, damping, 2.0 * damping])
    reach = -(_margin(depths) + MEAN)  # how far above the mean the warmest day is
    assert reach[1] / reach[0] == pytest.approx(np.exp(-1.0))
    assert reach[2] / reach[0] == pytest.approx(np.exp(-2.0))


def test_the_margin_crosses_freezing_once_and_rises_with_depth():
    depths = np.arange(0.0, 20.0, 0.1)
    margin = _margin(depths)
    assert margin[0] < 0.0  # the surface thaws
    assert margin[-1] > 0.0  # twenty metres down it never does
    assert np.all(np.diff(margin) > 0.0)
    assert len(np.flatnonzero(np.diff(np.sign(margin)))) == 1


def test_the_wave_says_the_piles_must_reach_two_and_a_half_metres():
    depths = np.arange(0.0, 20.0, 0.1)
    crossing = first_crossing(depths, _margin(depths), 0.0)
    assert crossing == pytest.approx(2.47, abs=0.05)
    # which is the same as the closed form, d ln(A / |T_mean|)
    omega = 2.0 * np.pi / YEAR
    damping = np.sqrt(2.0 * DIFFUSIVITY / omega)
    assert crossing == pytest.approx(damping * np.log(SWING / abs(MEAN)), abs=0.05)


def test_salty_pore_water_moves_the_crossing_deeper(knowledge_base):
    """The margin crosses zero, whatever temperature freezing is.

    The margin is already the freezing point minus the warmest day, so the depth where
    the ground stops thawing is where that difference is nothing at all. Binding the
    crossing to the freezing point instead would answer the depth where the warmest day
    is twice as far below freezing as it should be, which is the right answer only while
    freezing is zero.
    """
    depths = np.arange(0.0, 20.0, 0.1)
    # pore water salty enough to melt at one degree below zero
    salty = _margin(depths, freezing=-1.0)
    at_zero = first_crossing(depths, salty, 0.0)
    assert at_zero == pytest.approx(3.02, abs=0.05)
    # deeper than fresh water's 2.47 m, because the ground has to get colder to hold
    assert at_zero > first_crossing(depths, _margin(depths), 0.0)
    # and the clause asks for the crossing of no margin at all, not of freezing
    clause = knowledge_base["depth_the_thawing_stops_at"]
    level = clause["bindings"]["first_crossing_of_a_level"]["inputs"]["level"]
    assert level == "no_margin_at_all"
    assert knowledge_base[level]["declares"]["units"] == "degC"


def test_the_wave_puts_the_thaw_deeper_than_the_front_does():
    """Why the ice needed two methods and not one.

    The same ground, the same year: the wave, which lets the heat warm the ground it
    passes through, reaches two and a half metres, while the front, which spends that
    heat melting ice, reaches one. The measured thaw is shallower than both. Melting is
    what the deeper of the two forgets, and it is the whole difference.
    """
    depths = np.arange(0.0, 20.0, 0.1)
    by_the_wave = first_crossing(depths, _margin(depths), 0.0)
    _, temperatures = _surface_year()
    by_the_front = _front(temperatures)[-1]
    assert by_the_wave > 2.0 * by_the_front
    assert by_the_front > MEASURED_THAW[1]
    assert by_the_wave / MEASURED_THAW[1] > 3.0


# ---------------------------------------------------------------- the water main


def test_the_day_the_thaw_reaches_the_main_is_in_high_summer():
    day, temperatures = _surface_year()
    depth = _front(temperatures)
    crossing = first_crossing(day, depth, 0.6)
    assert crossing is not None
    # between the longest day and the end of August
    assert 170.0 < crossing < 245.0


def test_a_main_below_the_season_is_never_reached():
    day, temperatures = _surface_year()
    depth = _front(temperatures)
    assert first_crossing(day, depth, 2.0) is None


def test_the_deeper_the_main_the_later_the_thaw_reaches_it():
    day, temperatures = _surface_year()
    depth = _front(temperatures)
    days = [first_crossing(day, depth, level) for level in (0.3, 0.5, 0.7, 0.9)]
    assert all(each is not None for each in days)
    assert days == sorted(days)


# ------------------------------------------------------------- its practice problems


def test_the_problems_of_the_ice_moved_into_its_folder():
    problems = practice.load(ROOT)
    mine = [p for p in problems if entries.home(p) == ("earth", "ice")]
    assert len(mine) == 3
    # a problem inside an application's folder says where it is by being there
    assert all("within" not in p for p in mine)
    # the problem the piles question was written from names it
    piles = next(p for p in mine if p["id"] == "permafrost_ground_temperature")
    assert piles["leads_to"] == ["how_deep_must_the_piles_go"]
    # the other two are the glacier's, which no stored question answers yet
    assert {p["id"] for p in mine if "leads_to" not in p} == {
        "glaciology_glacier_flow",
        "glaciology_ice_sheet_profile",
    }
