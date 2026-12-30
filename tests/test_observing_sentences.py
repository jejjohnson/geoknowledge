"""The three questions of a satellite watching the sea, observing's first application.

Each joins and selects its method, two of the three are bound from the general layer
rather than written again, and the card's requirements, predictions and margins are the
numbers the entries' own formulas give.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from geokb._src import cards, entries, validate
from tests.helpers import first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "how_noisy_a_pixel_is_over_the_sea": "linear_error_propagation",
    "how_wide_the_pixels_of_one_sweep_are": "whiskbroom_sweep_model",
    "how_wide_the_mirror_may_sweep": "widest_scan_within_the_pixel_limit",
}
# the orbit the card is written for, and the mean radius the entry defaults to
HEIGHT_M = 705_000.0
EARTH_RADIUS_M = 6_371_008.7714
# the first radiation constant 2hc² (W m⁻² sr⁻¹ cm⁴) and the second hc/k (cm K)
C1, C2 = 1.1910429723971884e-8, 1.4387768775039337
# the widest sweep the entry's bisection starts from, sixty degrees
LARGEST_ANGLE_RAD = math.radians(60.0)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _growth(scan_angle, *, earth_radius_m=EARTH_RADIUS_M, height_m=HEIGHT_M):
    """The entry's formula for the across-track growth, in NumPy."""
    k = (earth_radius_m + height_m) / earth_radius_m
    slant = np.sqrt(1.0 - (k * np.sin(scan_angle)) ** 2)
    return (k + 1.0) / (k * np.cos(scan_angle) + slant) / slant


def _widest(limit, *, largest_angle_rad=LARGEST_ANGLE_RAD, halvings=40):
    """The entry's bisection: the widest angle whose growth is within the limit."""
    low, high = 0.0, largest_angle_rad
    for _ in range(halvings):
        middle = 0.5 * (low + high)
        low, high = (middle, high) if _growth(middle) <= limit else (low, middle)
    return low


def _planck_slope(wavenumber: float, temperature: float) -> float:
    """∂B/∂T of the Planck radiance per wavenumber: the slope the noise rides."""
    exponent = C2 * wavenumber / temperature
    growth = math.exp(exponent)
    return (
        C1
        * wavenumber**3
        * growth
        * (C2 * wavenumber / temperature**2)
        / (growth - 1.0) ** 2
    )


@pytest.mark.parametrize(("name", "strategy"), CHOSEN.items())
def test_each_question_joins_and_selects_its_method(knowledge_base, name, strategy):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == (strategy,)


def test_the_growth_and_the_noise_are_bound_from_the_general_layer(knowledge_base):
    # the growth of a pixel and the carrying of a quoted noise hold for any instrument
    homes = {
        name: entries.home(knowledge_base[name])
        for strategy in CHOSEN.values()
        for name in [strategy, *knowledge_base[strategy].get("steps", [])]
    }
    own = ("observing", "satellite")
    assert {name for name, home in homes.items() if home == own} == {
        "whiskbroom_sweep_model",
        "widest_scan_within_the_pixel_limit",
    }
    assert all(
        knowledge_base[name]["layer"] == "general"
        for name, home in homes.items()
        if home != own
    )


def test_every_requirement_names_a_question_of_this_application(knowledge_base):
    card = knowledge_base["card.satellite"]
    assert cards.check(knowledge_base, card) == []
    asked = {
        name for said in card["requirements"].values() for name in said["asked_in"]
    }
    assert asked == {
        "how_wide_the_pixels_of_one_sweep_are",
        "how_noisy_a_pixel_is_over_the_sea",
    }


def test_a_requirement_whose_margin_is_not_the_difference_is_caught(knowledge_base):
    card = knowledge_base["card.satellite"]
    said = {**card["requirements"]["pixel_noise"], "margin": 0.2}
    assert cards._check_requirement("card.satellite", "pixel_noise", said) == [
        "card.satellite: pixel_noise leaves 0.2 K spare, and 0.3 less 0.109 is 0.191"
    ]


def test_a_natural_system_s_card_needs_no_requirements(knowledge_base):
    # only a system we build has a specification: the drug's card has none and passes
    assert "requirements" not in knowledge_base["card.drug"]
    assert cards.check(knowledge_base, knowledge_base["card.drug"]) == []


def test_the_pixel_the_card_predicts_is_the_one_the_formula_gives(knowledge_base):
    target = knowledge_base["card.satellite"]["requirements"]["ground_sample"]
    # the card's design sweeps forty degrees either side of straight down
    nadir_sample_m = 1000.0
    predicted = nadir_sample_m * _growth(math.radians(40.0))
    assert predicted == pytest.approx(target["predicted"], abs=0.5)
    assert target["at_most"] - predicted == pytest.approx(target["margin"], abs=0.5)


def test_the_noise_the_card_predicts_is_the_planck_slope_ratio(knowledge_base):
    target = knowledge_base["card.satellite"]["requirements"]["pixel_noise"]
    # 10.9 microns is 917 cm⁻¹; the figure is quoted at 300 K and the sea is at 290 K
    ratio = _planck_slope(917.0, 300.0) / _planck_slope(917.0, 290.0)
    quoted_k = 0.1
    assert quoted_k * ratio == pytest.approx(target["predicted"], abs=0.0005)
    # the sentence says the quoted figure understates the noise by a tenth of itself
    assert ratio == pytest.approx(1.1, abs=0.02)


def test_the_growth_is_one_straight_down_and_rises_with_the_angle():
    angles = np.radians(np.linspace(0.0, 60.0, 601))
    growth = _growth(angles)
    assert growth[0] == pytest.approx(1.0)
    assert np.all(np.diff(growth) > 0.0)


def test_the_growth_matches_the_published_value_at_the_edge_of_a_modis_scan():
    # MODIS scans 55 degrees from 705 km, where its pixels are about 4.8 times wider
    assert _growth(math.radians(55.0)) == pytest.approx(4.83, abs=0.01)


def test_a_flat_earth_understates_the_growth():
    # the sentence's first alternative: about a seventh too small by forty degrees
    angle = math.radians(40.0)
    flat = 1.0 / math.cos(angle) ** 2
    assert _growth(angle) / flat == pytest.approx(1.14, abs=0.01)


def test_the_growth_runs_away_at_the_limb():
    # r(θ) falls to zero where the ray grazes the Earth, at arcsin(1/k)
    k = (EARTH_RADIUS_M + HEIGHT_M) / EARTH_RADIUS_M
    limb = math.asin(1.0 / k)
    assert _growth(limb - 1e-4) > 100.0
    # past it there is no ground to see, and the formula has no answer
    with np.errstate(invalid="ignore"):
        assert np.isnan(_growth(limb + 1e-4))


@pytest.mark.parametrize("limit", [1.2, 1.5, 2.0, 3.0])
def test_the_widest_sweep_is_within_the_limit_and_at_the_crossing(limit):
    angle = _widest(limit)
    # the answer is the lower end of the bracket, so it never exceeds the limit
    assert _growth(angle) <= limit
    # and the crossing is within one part in a million of a degree beyond it
    assert _growth(angle + math.radians(1e-6)) > limit


def test_the_widest_sweep_for_the_card_s_own_limit_is_forty_degrees():
    # twice the nadir pixel, which the card's forty-degree design keeps inside
    assert math.degrees(_widest(2.0)) == pytest.approx(40.72, abs=0.01)
    assert _growth(math.radians(40.0)) < 2.0


def test_halving_fewer_times_leaves_the_answer_short_but_never_over():
    rough = _widest(2.0, halvings=10)
    fine = _widest(2.0, halvings=40)
    assert rough <= fine
    assert fine - rough < LARGEST_ANGLE_RAD / 2**10
    assert _growth(rough) <= 2.0
