"""Shells, sinking carbon, rice, a marsh and a spreading funnel: five questions that the
ocean, methane and the groundwater had left open, and the six methods under them.

Every number is computed by the array form stored in the entry, chained through the
clauses as they bind it, so a noun fed to the wrong input fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
import scipy

from geokb._src import entries, validate
from tests.helpers import feasible_plans, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"

DAY = 86400.0

#: Each question, and the methods its first feasible plan runs.
PLANS = {
    "can_this_water_still_build_shells": (
        "carbonate_system_from_alkalinity",
        "mineral_saturation_state",
    ),
    "how_much_of_this_bloom_sinks_for_good": (
        "depth_integrated_production",
        "carbon_sinking_out_of_the_lit_column",
        "sinking_carbon_left_at_a_depth",
    ),
    "how_much_methane_do_these_paddies_give_off": ("methane_from_flooded_rice_fields",),
    "how_much_methane_does_this_marsh_give_off": ("methane_from_a_wetland",),
    "when_will_the_village_wells_feel_the_pump": (
        "conductivity_from_a_pumping_test",
        "spreading_cone_around_a_well",
    ),
}

#: The Bermuda station's water at 23 degrees and a salinity of 36.6: the constants of
#: tests/test_ocean_chemistry_sentences.py, calcium from the salinity, and aragonite's
#: solubility product from Mucci (1983).
STATION = {
    "carbon_dissolved_in_the_water": np.array([2050.0e-6]),
    "alkalinity_of_the_water": np.array([2390.0e-6]),
    "borate_in_the_water": np.array([4.34763641e-04]),
    "solubility_of_carbon_in_this_water": 2.96390634e-02,
    "first_carbonate_constant": 1.38345495e-06,
    "second_carbonate_constant": 1.04152764e-09,
    "borate_constant_of_this_water": 2.44293814e-09,
    "water_constant_of_this_water": 5.28117530e-14,
    "calcium_in_the_water": 0.01028 * 36.6 / 35.0,
    "solubility_product_of_aragonite": 6.912e-07,
}

BLOOM = {
    "chlorophyll_at_the_surface": np.array([0.1, 2.0]),
    "temperature_of_the_lit_water": np.array([23.0, 8.0]),
    "light_falling_on_the_sea": np.array([40.0, 40.0]),
    "depth_the_light_reaches": np.array([100.0, 30.0]),
    "hours_of_daylight": np.array([12.0, 15.0]),
    "depth_that_counts_as_for_good": 1000.0,
    "how_fast_the_rain_of_carbon_thins": 0.858,
}

#: One hectare for a hundred days, kept flooded and then drained several times, with
#: nothing ploughed in and then with five tonnes of fresh straw.
PADDIES = {
    "size_of_each_paddy": np.ones(4),
    "days_the_rice_stands": np.full(4, 100.0),
    "what_the_water_does_to_it": np.array([1.0, 0.55, 1.0, 0.55]),
    "what_the_months_before_did": np.ones(4),
    "straw_and_manure_ploughed_in": np.array(
        [[0.0, 0.0], [0.0, 0.0], [5.0, 0.0], [5.0, 0.0]]
    ),
    "gas_from_a_plain_flooded_paddy": 1.19,
    "what_each_is_worth_in_straw": np.array([1.0, 0.19]),
}

MARSH = {
    "share_of_the_ground_under_water": np.array([0.3, 0.3, 0.0]),
    "carbon_the_soil_breathes_out": np.array([2000.0, 2000.0, 2000.0]),
    "warmth_of_the_ground": np.array([15.0, 25.0, 25.0]),
    "share_of_that_carbon_leaving_as_methane": 0.02,
    "how_much_ten_degrees_does": 2.0,
}

#: The pumping test of Yang (2008), example 15.2, in sand that gives up a fifth of its
#: volume, with the pump then run at the rate of the test.
VILLAGE = {
    "water_taken_by_the_pump": 0.02,
    "water_the_pump_would_take": 0.02,
    "distances_from_the_well": np.array([10.0, 100.0]),
    "water_standing_in_the_boreholes": np.array([18.0, 19.5]),
    "water_standing_at_that_radius": 20.89,
    "water_the_ground_gives_up": 0.2,
    "distances_of_the_village_wells": np.array([150.0, 300.0]),
    "times_since_the_pump_started": np.array([1.0, 7.5, 30.0]) * DAY,
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.fixture(scope="module")
def answer(knowledge_base):
    """Every noun a plan makes from its givens, by the stored array forms."""

    def _answer(name, given):
        sentence = knowledge_base[name]
        assert set(given) == set(sentence["given"])
        known = dict(given)
        for clause_id, strategy in zip(
            sentence["parses"][0]["clauses"], PLANS[name], strict=True
        ):
            bound = knowledge_base[clause_id]["bindings"][strategy]
            method = knowledge_base[strategy]
            names = {"np": np, "scipy": scipy, **(method.get("settings") or {})}
            names |= {slot: known[noun] for slot, noun in bound["inputs"].items()}
            forms = method["notations"]
            exec(forms.get("numpy") or forms["scipy"], names)
            known |= {noun: names[slot] for slot, noun in bound["outputs"].items()}
        return known

    return _answer


# --- the entries are there and each question has a plan -------------------------------


@pytest.mark.parametrize("name", PLANS)
def test_every_parse_passes_the_join_check(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


@pytest.mark.parametrize("name", PLANS)
def test_each_question_reaches_its_methods(knowledge_base, name):
    assert feasible_plans(knowledge_base, knowledge_base[name])
    assert first_feasible(knowledge_base, knowledge_base[name]) == PLANS[name]


def test_a_beaker_a_field_and_a_marsh_are_general(knowledge_base):
    for name, folder in (
        ("mineral_saturation_state", "general/chemistry/"),
        ("methane_from_flooded_rice_fields", "general/biology/"),
        ("methane_from_a_wetland", "general/biology/"),
        ("carbon_sinking_out_of_the_lit_column", "domain/earth/ocean/"),
        ("sinking_carbon_left_at_a_depth", "domain/earth/ocean/"),
        ("spreading_cone_around_a_well", "domain/earth/groundwater/"),
    ):
        assert knowledge_base[name]["_file"].startswith(folder)


# --- shells --------------------------------------------------------------------------


def test_warm_surface_water_stands_well_over_the_line(answer):
    known = answer("can_this_water_still_build_shells", STATION)
    assert known["how_far_from_dissolving_a_shell"][0] == pytest.approx(3.73, abs=0.01)


def test_more_carbon_at_the_same_alkalinity_brings_the_line_nearer(answer):
    more = {**STATION, "carbon_dissolved_in_the_water": np.array([2050e-6, 2300e-6])}
    more |= {
        noun: np.full(2, STATION[noun][0])
        for noun in ("alkalinity_of_the_water", "borate_in_the_water")
    }
    now, later = answer("can_this_water_still_build_shells", more)[
        "how_far_from_dissolving_a_shell"
    ]
    assert later < 0.5 * now


# --- sinking carbon ------------------------------------------------------------------


def test_a_cold_bloom_lets_go_of_far_more_than_warm_clear_water(answer):
    known = answer("how_much_of_this_bloom_sinks_for_good", BLOOM)
    share = known["carbon_sinking_out_of_the_light"] / known["carbon_the_column_fixes"]
    assert share == pytest.approx([0.12, 0.42], abs=0.02)


def test_a_twentieth_of_what_the_bloom_fixes_reaches_a_kilometre_at_most(answer):
    known = answer("how_much_of_this_bloom_sinks_for_good", BLOOM)
    kept = known["carbon_put_away_for_good"] / known["carbon_the_column_fixes"]
    assert np.all((kept > 0.01) & (kept < 0.05))
    # from a hundred metres to a thousand, by hand: ten to the power of -0.858
    left = known["carbon_put_away_for_good"] / known["carbon_sinking_out_of_the_light"]
    assert left[0] == pytest.approx(0.1387, abs=1e-4)


def test_the_share_that_sinks_is_held_inside_its_range(answer):
    """Hot thin water and a freezing dense bloom leave the line; bare water gives 0."""
    ends = {
        **BLOOM,
        "chlorophyll_at_the_surface": np.array([0.001, 500.0, 0.0]),
        "temperature_of_the_lit_water": np.array([30.0, -1.5, 20.0]),
        "light_falling_on_the_sea": np.full(3, 40.0),
        "depth_the_light_reaches": np.array([150.0, 1.0, 100.0]),
        "hours_of_daylight": np.full(3, 24.0),
    }
    known = answer("how_much_of_this_bloom_sinks_for_good", ends)
    sinks, fixed = (
        known["carbon_sinking_out_of_the_light"],
        known["carbon_the_column_fixes"],
    )
    assert sinks[:2] / fixed[:2] == pytest.approx([0.04, 0.72])
    assert sinks[2] == 0.0


# --- rice ----------------------------------------------------------------------------


def test_water_and_straw_pull_a_paddy_opposite_ways(answer):
    gas = answer("how_much_methane_do_these_paddies_give_off", PADDIES)[
        "gas_each_paddy_gives_off"
    ]
    # six to the power of 0.59 is 2.88: five tonnes of straw nearly treble the gas
    assert gas == pytest.approx([119.0, 65.5, 342.5, 188.4], abs=0.1)


# --- a marsh -------------------------------------------------------------------------


def test_ten_degrees_double_a_marsh_and_dry_ground_gives_nothing(answer):
    gas = answer("how_much_methane_does_this_marsh_give_off", MARSH)[
        "gas_the_marsh_gives_off"
    ]
    assert gas[0] == pytest.approx(0.02 * 0.3 * 2000.0 * 2.0**1.5)
    assert gas[1] == pytest.approx(2.0 * gas[0])
    assert gas[2] == 0.0


# --- the spreading funnel ------------------------------------------------------------


def test_after_a_month_the_nearest_well_has_half_its_fall_to_come(answer):
    fall = answer("when_will_the_village_wells_feel_the_pump", VILLAGE)[
        "fall_at_the_village_wells"
    ]
    assert fall.shape == (2, 3)
    assert fall[0] == pytest.approx([0.008, 0.252, 0.594], abs=1e-3)
    # the settled funnel, with its edge at a kilometre
    settled = 20.89 - np.sqrt(20.89**2 - 0.02 * np.log(1000 / 150) / (np.pi * 2.606e-4))
    assert fall[0, 2] / settled == pytest.approx(0.52, abs=0.01)


def test_a_well_twice_as_far_feels_the_pump_four_times_as_late(answer):
    fall = answer("when_will_the_village_wells_feel_the_pump", VILLAGE)[
        "fall_at_the_village_wells"
    ]
    assert fall[1, 2] == pytest.approx(fall[0, 1])


def test_pumping_twice_as_hard_doubles_the_fall(answer):
    """The test's own rate sets the ground, and only the rate asked about the fall."""
    once = answer("when_will_the_village_wells_feel_the_pump", VILLAGE)
    twice = answer(
        "when_will_the_village_wells_feel_the_pump",
        {**VILLAGE, "water_the_pump_would_take": 0.04},
    )
    assert twice["fall_at_the_village_wells"] == pytest.approx(
        2.0 * once["fall_at_the_village_wells"]
    )


def test_late_enough_the_fall_is_a_straight_line_in_the_logarithm_of_time(answer):
    """Cooper and Jacob (1946): each tenfold of time adds ln(10) Q / (4 pi T)."""
    late = {
        **VILLAGE,
        "times_since_the_pump_started": np.array([1e3, 1e4]) * DAY,
    }
    known = answer("when_will_the_village_wells_feel_the_pump", late)
    first, second = known["fall_at_the_village_wells"][0]
    passes = known["how_easily_the_ground_passes_water"] * 20.89
    assert second - first == pytest.approx(
        np.log(10.0) * 0.02 / (4.0 * np.pi * passes), rel=2e-3
    )
