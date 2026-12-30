"""The ocean's chemistry and biology: what the sea takes up, how much more acid it has
become, and what a bloom fixes.

The constants are those of one well-sampled subtropical station, the Bermuda Atlantic
Time-series Study, at 23 degrees and a salinity of 36.6: the solubility from Weiss
(1974), the two carbonate constants from Lueker, Dickson and Keeling (2000), the
borate constant from Dickson (1990), the water constant from Millero, and the total
borate from the salinity. The answers are checked against what that station actually
measures, a pH near 8.11 and a pressure near 343 microatmospheres (Bates et al. 2012,
doi:10.5194/bg-9-2509-2012).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, validate
from tests.helpers import (
    first_feasible as _best,
)


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCES = (
    "how_much_carbon_dioxide_is_this_water_taking_up",
    "how_much_more_acid_has_this_water_become",
    "how_much_carbon_is_this_bloom_fixing",
)

# the constants of that water, at 23 degC and a salinity of 36.6
SOLUBILITY = 2.96390634e-02  # mol kg-1 atm-1
FIRST = 1.38345495e-06  # mol kg-1
SECOND = 1.04152764e-09  # mol kg-1
BORATE_CONSTANT = 2.44293814e-09  # mol kg-1
WATER_CONSTANT = 5.28117530e-14  # mol2 kg-2
BORATE = 4.34763641e-04  # mol kg-1, from the salinity

CARBON = 2050.0e-6  # mol kg-1
ALKALINITY = 2390.0e-6  # mol kg-1
AIR = 400.0e-6  # atm
DENSITY = 1025.0  # kg m-3
YEARLY_CARBON = 1.4e-6  # mol kg-1, what a year adds at this station


def _residual(acidity, carbon, alkalinity, borate=BORATE):
    """What the charge balance is out by at this acidity."""
    terms = acidity**2 + FIRST * acidity + FIRST * SECOND
    return (
        carbon * FIRST * acidity / terms
        + 2.0 * carbon * FIRST * SECOND / terms
        + borate * BORATE_CONSTANT / (BORATE_CONSTANT + acidity)
        + WATER_CONSTANT / acidity
        - acidity
        - alkalinity
    )


def _carbonate(carbon, alkalinity, steps=50, borate=BORATE):
    """The acidity and the pressure, as the strategy's own notation computes them."""
    carbon = np.asarray(carbon, dtype=float)
    alkalinity = np.asarray(alkalinity, dtype=float)
    low = np.full_like(carbon, 1.0e-12)
    high = np.full_like(carbon, 1.0e-2)
    bracketed = (
        _residual(low, carbon, alkalinity, borate)
        * _residual(high, carbon, alkalinity, borate)
        < 0.0
    )
    for _ in range(steps):
        middle = np.sqrt(low * high)
        above = _residual(middle, carbon, alkalinity, borate) > 0.0
        low = np.where(above, middle, low)
        high = np.where(above, high, middle)
    acidity = np.where(bracketed, np.sqrt(low * high), np.nan)
    terms = acidity**2 + FIRST * acidity + FIRST * SECOND
    return acidity, carbon * acidity**2 / (terms * SOLUBILITY)


def _repeated_guess(carbon, alkalinity, borate, steps):
    """The fixed point the solve does not use: the borate and water terms frozen at the
    acidity of the step before, and the quadratic the carbonate alone leaves."""
    carbon = np.asarray(carbon, dtype=float)
    alkalinity = np.asarray(alkalinity, dtype=float)
    acidity = np.full_like(carbon, 1.0e-8)
    for _ in range(steps):
        carbonate = (
            alkalinity
            - borate * BORATE_CONSTANT / (BORATE_CONSTANT + acidity)
            - WATER_CONSTANT / acidity
            + acidity
        )
        linear = FIRST * (carbonate - carbon)
        constant = FIRST * SECOND * (carbonate - 2.0 * carbon)
        acidity = (-linear + np.sqrt(linear**2 - 4.0 * carbonate * constant)) / (
            2.0 * carbonate
        )
    return acidity


def _carbonate_without_borate(carbon, alkalinity, steps=20):
    """The same arithmetic with the total alkalinity read as the carbonate's own."""
    carbon = np.asarray(carbon, dtype=float)
    carbonate = np.asarray(alkalinity, dtype=float)
    linear = FIRST * (carbonate - carbon)
    constant = FIRST * SECOND * (carbonate - 2.0 * carbon)
    acidity = (-linear + np.sqrt(linear**2 - 4.0 * carbonate * constant)) / (
        2.0 * carbonate
    )
    terms = acidity**2 + FIRST * acidity + FIRST * SECOND
    return acidity, carbon * acidity**2 / (terms * SOLUBILITY)


def _schmidt(temperature):
    temperature = np.asarray(temperature, dtype=float)
    return (
        2116.8
        - 136.25 * temperature
        + 4.7353 * temperature**2
        - 0.092307 * temperature**3
        + 0.0007555 * temperature**4
    )


def _transfer(wind, temperature):
    """The transfer velocity in metres a second."""
    wind = np.asarray(wind, dtype=float)
    return 0.251 * wind**2 / 3.6e5 * (_schmidt(temperature) / 660.0) ** -0.5


def _flux(wind, temperature, water, air):
    return _transfer(wind, temperature) * DENSITY * SOLUBILITY * (air - water)


def _best_rate(temperature):
    """The carbon a milligram of chlorophyll fixes in an hour at its best depth."""
    temperature = np.asarray(temperature, dtype=float)
    warmth = np.clip(temperature, -1.0, 28.5)
    rate = (
        1.2956
        + 2.749e-1 * warmth
        + 6.17e-2 * warmth**2
        - 2.05e-2 * warmth**3
        + 2.462e-3 * warmth**4
        - 1.348e-4 * warmth**5
        + 3.4132e-6 * warmth**6
        - 3.27e-8 * warmth**7
    )
    return np.where(temperature > 28.5, 4.0, np.where(temperature < -1.0, 1.13, rate))


def _production(chlorophyll, temperature, light, depth, daylength):
    light = np.asarray(light, dtype=float)
    return (
        0.66125
        * _best_rate(temperature)
        * (light / (light + 4.1))
        * np.asarray(depth, dtype=float)
        * np.asarray(chlorophyll, dtype=float)
        * np.asarray(daylength, dtype=float)
    )


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize("name", SENTENCES)
def test_every_parse_passes_the_join_check(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


def test_the_uptake_is_the_carbonate_step_then_the_flux(knowledge_base):
    sentence = knowledge_base["how_much_carbon_dioxide_is_this_water_taking_up"]
    assert _best(knowledge_base, sentence) == (
        "carbonate_system_from_alkalinity",
        "gas_transfer_with_the_wind",
    )


def test_the_acidity_is_the_same_method_asked_for_its_other_output(knowledge_base):
    sentence = knowledge_base["how_much_more_acid_has_this_water_become"]
    assert _best(knowledge_base, sentence) == (
        "carbonate_system_from_alkalinity",
        "elementwise_ratio",
    )
    speciation = knowledge_base["carbonate_system_from_alkalinity"]
    answered = {pair["requirement"] for pair in speciation["satisfies"]}
    assert answered == {"acidity_of_the_water", "partial_pressure_in_the_water"}


def test_the_bloom_is_one_step(knowledge_base):
    sentence = knowledge_base["how_much_carbon_is_this_bloom_fixing"]
    assert _best(knowledge_base, sentence) == ("depth_integrated_production",)
    assert sentence["parses"][0]["connective"] == "single"


def test_the_station_reads_as_the_station_measures():
    acidity, pressure = _carbonate([CARBON], [ALKALINITY])
    assert -np.log10(acidity[0]) == pytest.approx(8.107, abs=0.002)
    assert pressure[0] * 1e6 == pytest.approx(343.1, abs=0.5)


def test_reading_the_whole_alkalinity_as_the_carbonates_is_a_fifth_of_the_answer():
    with_borate, right = _carbonate([CARBON], [ALKALINITY])
    without, wrong = _carbonate_without_borate([CARBON], [ALKALINITY])
    assert -np.log10(without[0]) == pytest.approx(8.292, abs=0.002)
    assert wrong[0] * 1e6 == pytest.approx(211.4, abs=0.5)
    # the pressure is out by nearly two fifths, and the acidity by 0.18 of a pH unit
    assert wrong[0] / right[0] == pytest.approx(0.616, abs=0.005)
    assert -np.log10(without[0]) - -np.log10(with_borate[0]) == pytest.approx(
        0.185, abs=0.005
    )


def test_the_borate_holds_a_twentieth_of_the_alkalinity():
    acidity, _ = _carbonate([CARBON], [ALKALINITY])
    held = BORATE * BORATE_CONSTANT / (BORATE_CONSTANT + acidity[0])
    assert held * 1e6 == pytest.approx(103.5, abs=0.5)
    assert held / ALKALINITY == pytest.approx(0.0433, abs=0.001)


def test_the_halving_converges_and_a_short_bracket_is_not_enough():
    ten, _ = _carbonate([CARBON], [ALKALINITY], steps=10)
    twenty, _ = _carbonate([CARBON], [ALKALINITY], steps=20)
    fifty, _ = _carbonate([CARBON], [ALKALINITY], steps=50)
    # ten halvings of a ten-decade bracket leave a hundredth of a pH unit, which is the
    # constants' own uncertainty; fifty leave nothing that matters
    coarse = abs(-np.log10(ten[0]) - -np.log10(fifty[0]))
    assert coarse == pytest.approx(0.009, abs=0.01)
    assert abs(-np.log10(twenty[0]) - -np.log10(fifty[0])) < 1.0e-5
    # and the answer solves the balance it was written from
    assert abs(_residual(fifty[0], CARBON, ALKALINITY)) < 1.0e-17


def test_repeating_a_guess_instead_of_halving_oscillates_in_dilute_water():
    carbon, alkalinity = 1.0e-4, 1.5e-4
    swinging = [
        _repeated_guess([carbon], [alkalinity], 0.0, steps)[0] for steps in (19, 20, 21)
    ]
    # the fixed point swings between two values for ever, neither of them the answer
    assert -np.log10(swinging[0]) == pytest.approx(8.88, abs=0.01)
    assert -np.log10(swinging[1]) == pytest.approx(8.045, abs=0.002)
    assert -np.log10(swinging[2]) == pytest.approx(8.88, abs=0.01)
    # the halving answers the balance, half a pH unit away from either of them
    answer, _ = _carbonate([carbon], [alkalinity], borate=0.0)
    assert -np.log10(answer[0]) == pytest.approx(8.598, abs=0.002)
    assert abs(_residual(answer[0], carbon, alkalinity, 0.0)) < 1.0e-19


def test_a_year_of_carbon_lowers_the_ph_and_raises_the_pressure():
    before, pressure_before = _carbonate([CARBON], [ALKALINITY])
    after, pressure_after = _carbonate([CARBON + YEARLY_CARBON], [ALKALINITY])
    assert after[0] > before[0]
    assert pressure_after[0] > pressure_before[0]
    assert -np.log10(after[0]) - -np.log10(before[0]) == pytest.approx(
        -0.00218, abs=0.0002
    )
    assert (pressure_after[0] - pressure_before[0]) * 1e6 == pytest.approx(
        2.16, abs=0.05
    )


def test_the_pressure_runs_nine_times_ahead_of_the_carbon():
    _, pressure_before = _carbonate([CARBON], [ALKALINITY])
    _, pressure_after = _carbonate([CARBON + YEARLY_CARBON], [ALKALINITY])
    revelle = ((pressure_after - pressure_before) / pressure_before) / (
        YEARLY_CARBON / CARBON
    )
    assert revelle[0] == pytest.approx(9.21, abs=0.05)


def test_the_ratio_of_acidity_is_ten_to_the_change_in_ph():
    first, _ = _carbonate([CARBON], [ALKALINITY])
    later, _ = _carbonate([CARBON + 10.0 * YEARLY_CARBON], [ALKALINITY])
    change = -np.log10(later[0]) - -np.log10(first[0])
    assert later[0] / first[0] == pytest.approx(10.0**-change, rel=1.0e-12)
    # a tenth of a pH unit is a factor of 1.26, which is what the ratio reports
    assert pytest.approx(1.259, abs=0.001) == 10.0**0.1


def test_the_schmidt_number_is_what_the_660_normalises():
    assert _schmidt(23.0) == pytest.approx(576.3, abs=0.5)
    # the coefficient is quoted at Schmidt 660, which this polynomial reaches a shade
    # above twenty degrees, so twenty itself is 668 and the correction is not quite one
    assert _schmidt(20.0) == pytest.approx(668.3, abs=0.5)
    assert _schmidt(20.25) == pytest.approx(660.0, abs=1.0)
    assert _transfer(10.0, 20.0) * 3.6e5 == pytest.approx(24.94, abs=0.02)


def test_the_transfer_velocity_is_the_published_range():
    for wind, expected in ((5.0, 6.715), (7.0, 13.161), (10.0, 26.860)):
        assert _transfer(wind, 23.0) * 3.6e5 == pytest.approx(expected, abs=0.01)


def test_doubling_the_wind_quadruples_the_transfer():
    assert _transfer(10.0, 23.0) / _transfer(5.0, 23.0) == pytest.approx(4.0, rel=1e-12)


def test_the_square_of_the_mean_wind_understates_the_transfer():
    winds = np.array([2.0, 4.0, 6.0, 12.0])
    mean_of_squares = (winds**2).mean()
    square_of_mean = winds.mean() ** 2
    assert square_of_mean < mean_of_squares
    assert 1.0 - square_of_mean / mean_of_squares == pytest.approx(0.28, abs=0.005)


def test_the_flux_is_positive_into_the_sea_and_turns_with_the_difference():
    _, water = _carbonate([CARBON], [ALKALINITY])
    into = _flux(7.0, 23.0, water[0], AIR)
    out = _flux(7.0, 23.0, AIR, water[0])
    assert into > 0.0
    assert out == pytest.approx(-into, rel=1.0e-12)
    # 7 m/s and 57 microatmospheres of difference is 5.5 mmol a square metre a day
    assert into * 86400.0 * 1e3 == pytest.approx(5.47, abs=0.05)


def test_the_flux_in_a_year_of_carbon_rather_than_a_second_of_moles():
    _, water = _carbonate([CARBON], [ALKALINITY])
    daily = _flux(5.0, 23.0, water[0], AIR) * 86400.0
    yearly_grams = daily * 365.0 * 12.011
    assert yearly_grams == pytest.approx(12.23, abs=0.05)


def test_warmer_water_transfers_faster_at_the_same_wind():
    assert _schmidt(28.0) < _schmidt(14.0)
    assert _transfer(7.0, 28.0) > _transfer(7.0, 14.0)


def test_the_warmest_water_is_not_the_most_productive():
    grid = np.linspace(-1.0, 28.5, 2000)
    peak = grid[np.argmax(_best_rate(grid))]
    assert peak == pytest.approx(19.7, abs=0.2)
    assert _best_rate(28.0) < _best_rate(14.0)
    assert _best_rate(23.0) < _best_rate(20.0)


def _bare_polynomial(temperature):
    """The fitted polynomial with no limits, which is only valid inside its range."""
    t = np.asarray(temperature, dtype=float)
    return (
        1.2956
        + 2.749e-1 * t
        + 6.17e-2 * t**2
        - 2.05e-2 * t**3
        + 2.462e-3 * t**4
        - 1.348e-4 * t**5
        + 3.4132e-6 * t**6
        - 3.27e-8 * t**7
    )


def test_the_rate_is_flat_outside_the_range_it_was_fitted_in():
    assert _best_rate(30.0) == pytest.approx(4.0)
    assert _best_rate(40.0) == pytest.approx(4.0)
    assert _best_rate(-5.0) == pytest.approx(1.13)
    # and the polynomial it is held at does not agree outside that range: at 30 degrees
    # it is a fifth low, and by 35 it has gone negative
    assert _bare_polynomial(30.0) == pytest.approx(3.2264, abs=0.001)
    assert _bare_polynomial(30.0) / _best_rate(30.0) == pytest.approx(0.807, abs=0.002)
    assert _bare_polynomial(35.0) < 0.0


def test_the_written_equation_carries_the_limits_the_code_applies(knowledge_base):
    # a reader implementing the printed equation must get the code's answer, so the
    # notation states the two held branches rather than the polynomial alone
    lines = " ".join(knowledge_base["depth_integrated_production"]["notations"]["tex"])
    assert "1.13" in lines
    assert "4.0" in lines
    assert lines.count("28.5") == 2


def test_the_station_and_the_bloom_are_the_published_scale():
    station = _production([0.1], [23.0], [45.0], [100.0], [13.0])
    bloom = _production([1.2], [14.0], [45.0], [35.0], [13.0])
    assert station[0] == pytest.approx(482.3, abs=1.0)
    assert bloom[0] == pytest.approx(1760.3, abs=2.0)


def test_production_is_linear_in_the_chlorophyll_and_the_lit_depth():
    one = _production([0.5], [18.0], [40.0], [60.0], [12.0])
    twice_the_chlorophyll = _production([1.0], [18.0], [40.0], [60.0], [12.0])
    twice_the_depth = _production([0.5], [18.0], [40.0], [120.0], [12.0])
    assert twice_the_chlorophyll[0] == pytest.approx(2.0 * one[0], rel=1e-12)
    assert twice_the_depth[0] == pytest.approx(2.0 * one[0], rel=1e-12)


def test_the_light_term_saturates_in_the_bright_and_bites_in_the_dark():
    bright = _production([0.5], [18.0], [45.0], [60.0], [12.0])
    brighter = _production([0.5], [18.0], [90.0], [60.0], [12.0])
    dim = _production([0.5], [18.0], [2.0], [60.0], [12.0])
    dimmer = _production([0.5], [18.0], [1.0], [60.0], [12.0])
    # twice the light in the bright adds four per cent; halving it in the dark takes
    # away two fifths, because the light term is far from saturated there
    assert brighter[0] / bright[0] == pytest.approx(1.043, abs=0.005)
    assert dimmer[0] / dim[0] == pytest.approx(0.598, abs=0.005)


def test_the_wind_the_month_supplies_is_the_one_whose_square_is_the_mean():
    # the noun is the root of the mean of the squares, because the strategy squares
    # what it is given: hand it the mean of the squares and the transfer is squared
    # twice over
    winds = np.array([2.0, 4.0, 6.0, 12.0])
    root_mean_square = np.sqrt((winds**2).mean())
    assert root_mean_square**2 == pytest.approx((winds**2).mean(), rel=1e-12)
    assert root_mean_square > winds.mean()
    squared_twice = _transfer((winds**2).mean(), 23.0)
    assert squared_twice / _transfer(root_mean_square, 23.0) == pytest.approx(
        50.0, rel=0.01
    )


def test_water_far_too_alkaline_for_its_carbon_is_basic_rather_than_unanswerable():
    # the carbonate alone could not balance this much alkalinity, but the water's own
    # hydroxide can: the balance has a root, and it is a basic one
    acidity, pressure = _carbonate([CARBON], [4500.0e-6])
    assert np.isfinite(acidity[0])
    assert -np.log10(acidity[0]) == pytest.approx(9.748, abs=0.002)
    assert pressure[0] * 1e6 == pytest.approx(1.31, abs=0.05)


def test_water_the_bracket_does_not_hold_gets_no_answer():
    # an alkalinity no acidity between pH 2 and pH 12 can balance is answered with
    # nothing, rather than with whichever end of the bracket the halving ran into
    acidity, pressure = _carbonate([CARBON], [-1.0])
    assert np.isnan(acidity[0])
    assert np.isnan(pressure[0])
