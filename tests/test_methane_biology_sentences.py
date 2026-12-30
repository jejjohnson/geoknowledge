"""The methane sentences of biology and behaviour: a city tip, a county's dairy herds,
and how fast the operators we write to stop their leaks.

The arithmetic is the campaign's own: a tip that takes a million tonnes a year is well
above what a satellite sees, a large dairy's animals are an order of magnitude below it,
and the share of notices answered by a deadline is nearly three times smaller than the
mean of the waits that ended says, because the leaks still running are the slow ones.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, validate
from tests.helpers import feasible_plans, first_feasible as _best


ROOT = Path(__file__).resolve().parent.parent / "kb"

#: Gas a tonne of municipal waste holds, from a potential of 100 m3 per Mg at the
#: density of methane, 0.6682 kg/m3 at 20 degC [kg CH4 / kg waste].
GAS_PER_KILOGRAM = 100.0 * 0.6682 / 1000.0

#: Energy a kilogram of methane carries [MJ/kg].
ENERGY_PER_KILOGRAM = 55.65

SENTENCES = (
    "how_much_methane_should_this_tip_be_making",
    "how_much_methane_does_this_herd_give_off",
    "how_fast_do_the_operators_we_told_stop_their_leaks",
)


def escaping(placed, ages, rate, gas_per_unit, share_eaten):
    """Methane leaving a tip whose loads rot at a first-order rate [kg/yr]."""
    made = np.sum(
        rate * gas_per_unit * np.asarray(placed) * np.exp(-rate * np.asarray(ages))
    )
    return (1.0 - share_eaten) * made


def herd_gas(animals, energy_eaten, share_lost, energy_per_mass):
    """Methane a herd gives off, from what it eats [kg/d]."""
    return np.asarray(animals) * np.asarray(energy_eaten) * share_lost / energy_per_mass


def share_stopped(waits, still_running, deadline):
    """Share of notified leaks stopped by a deadline, from a censored record."""
    waits = np.asarray(waits, dtype=float)
    still = np.asarray(still_running, dtype=float)
    total = np.sum(waits)
    rate = np.where(
        total > 0.0, np.sum(1.0 - still) / np.where(total > 0.0, total, 1.0), np.nan
    )
    return 1.0 - np.exp(-rate * deadline)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.fixture
def tip():
    """A tip that took a million tonnes a year for twenty years."""
    return {
        "placed": np.full(20, 1.0e9),
        "ages": np.arange(0.5, 20.5, 1.0),
        "rate": 0.05,
        "gas_per_unit": GAS_PER_KILOGRAM,
        "share_eaten": 0.1,
    }


@pytest.fixture
def notices():
    """Forty notices: twenty-three answered, seventeen still leaking."""
    stopped = [
        3,
        5,
        7,
        9,
        11,
        12,
        14,
        15,
        17,
        18,
        20,
        21,
        23,
        25,
        27,
        29,
        31,
        34,
        37,
        41,
        46,
        52,
        60,
    ]
    running = [40, 45, 48, 52, 55, 58, 60, 63, 66, 70, 73, 77, 80, 84, 88, 92, 96]
    waits = stopped + running
    still = [0.0] * len(stopped) + [1.0] * len(running)
    return np.array(waits, dtype=float), np.array(still)


# --- the entries are there and each question has a plan -------------------------------


@pytest.mark.parametrize("name", SENTENCES)
def test_each_sentence_is_in_the_knowledge_base(knowledge_base, name):
    sentence = knowledge_base[name]
    assert sentence["part"] == "sentence"
    assert sentence["_file"].startswith("domain/earth/methane/sentences/")


@pytest.mark.parametrize("name", SENTENCES)
def test_every_parse_passes_the_join_check(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


@pytest.mark.parametrize("name", SENTENCES)
def test_each_sentence_has_a_feasible_plan(knowledge_base, name):
    assert feasible_plans(knowledge_base, knowledge_base[name])


@pytest.mark.parametrize(
    ("name", "strategy"),
    [
        (
            "how_much_methane_should_this_tip_be_making",
            "first_order_decay_of_a_buried_stock",
        ),
        ("how_much_methane_does_this_herd_give_off", "methane_from_what_a_herd_eats"),
        (
            "how_fast_do_the_operators_we_told_stop_their_leaks",
            "exponential_wait_from_censored_records",
        ),
    ],
)
def test_each_question_reaches_its_method(knowledge_base, name, strategy):
    assert _best(knowledge_base, knowledge_base[name]) == (strategy,)


def test_methane_now_obeys_biology_and_behaviour(knowledge_base):
    system = knowledge_base["system.earth"]
    rules = system["applications"]["methane"]["obeys"]
    assert "rule.biology" in rules
    assert "rule.behaviour" in rules


def test_the_three_methods_are_general(knowledge_base):
    # the tip and the herd are biology anywhere, and a censored wait is evidence
    # anywhere: swap the waste for a compost heap, the cows for goats, the leaks for
    # unpaid invoices and each still holds.
    for name, folder in (
        ("first_order_decay_of_a_buried_stock", "general/biology/"),
        ("methane_from_what_a_herd_eats", "general/biology/"),
        ("exponential_wait_from_censored_records", "general/evidence/"),
    ):
        assert knowledge_base[name]["_file"].startswith(folder)


def test_the_repair_question_leans_on_the_behaviour_law(knowledge_base):
    sentence = knowledge_base["how_fast_do_the_operators_we_told_stop_their_leaks"]
    assert sentence["requires"] == ["people_react_to_what_they_see"]


# --- the tip -------------------------------------------------------------------------


def test_a_tonne_of_waste_holds_about_sixty_seven_kilograms_of_gas():
    assert pytest.approx(66.82, abs=0.01) == GAS_PER_KILOGRAM * 1000.0


def test_the_tip_is_well_above_what_a_satellite_sees(tip):
    per_year = escaping(**tip)
    assert per_year == pytest.approx(3.80e7, rel=0.01)
    # tonnes an hour, which is the unit the surveys report
    assert per_year / 8766.0 / 1000.0 == pytest.approx(4.34, rel=0.01)


def test_the_cover_takes_a_tenth_off(tip):
    with_cover = escaping(**tip)
    without = escaping(**{**tip, "share_eaten": 0.0})
    assert with_cover / without == pytest.approx(0.9)
    assert without / 8766.0 / 1000.0 == pytest.approx(4.82, rel=0.01)


@pytest.mark.parametrize(
    ("rate", "per_hour"), [(0.02, 2.26), (0.04, 3.78), (0.05, 4.34), (0.07, 5.17)]
)
def test_the_fitted_rate_moves_the_answer_by_a_factor_of_two(tip, rate, per_hour):
    # the rate is the least certain number in the method, and over the range the
    # inventories use it more than doubles the answer
    tonnes = escaping(**{**tip, "rate": rate}) / 8766.0 / 1000.0
    assert tonnes == pytest.approx(per_hour, rel=0.01)


def test_when_the_waste_went_in_matters_as_much_as_how_much(tip):
    twenty = 20.0e9
    rate, share = tip["rate"], tip["share_eaten"]
    old = escaping([twenty], [20.0], rate, GAS_PER_KILOGRAM, share) / 8766.0 / 1000.0
    fresh = escaping([twenty], [0.0], rate, GAS_PER_KILOGRAM, share) / 8766.0 / 1000.0
    assert old == pytest.approx(2.52, rel=0.01)
    assert fresh == pytest.approx(6.86, rel=0.01)
    assert fresh / old == pytest.approx(2.72, rel=0.01)


def test_half_the_gas_of_a_load_is_gone_in_fourteen_years(tip):
    assert np.log(2.0) / tip["rate"] == pytest.approx(13.86, abs=0.01)


# --- the herd ------------------------------------------------------------------------


def test_a_dairy_cow_gives_off_about_a_hundred_and_thirty_kilograms_a_year():
    per_day = herd_gas([1], [300.0], 0.065, ENERGY_PER_KILOGRAM)
    assert float(per_day[0]) * 365.0 == pytest.approx(127.9, rel=0.01)


def test_a_large_dairy_sits_an_order_of_magnitude_below_the_tip(tip):
    per_day = float(herd_gas([10_000], [300.0], 0.065, ENERGY_PER_KILOGRAM)[0])
    herd_per_hour = per_day / 24.0 / 1000.0
    tip_per_hour = escaping(**tip) / 8766.0 / 1000.0
    assert herd_per_hour == pytest.approx(0.146, rel=0.01)
    assert tip_per_hour / herd_per_hour == pytest.approx(29.7, rel=0.02)


@pytest.mark.parametrize(
    ("energy", "share", "per_year"),
    [(300.0, 0.065, 127.9), (200.0, 0.065, 85.3), (250.0, 0.036, 59.0)],
)
def test_feed_and_share_both_move_the_answer(energy, share, per_year):
    # grain-fed animals eat more and lose less: the two pull against each other
    daily = float(herd_gas([1], [energy], share, ENERGY_PER_KILOGRAM)[0])
    assert daily * 365.0 == pytest.approx(per_year, rel=0.01)


def test_each_herd_keeps_its_own_answer():
    gas = herd_gas([100, 500, 2_000], [300.0, 280.0, 310.0], 0.065, ENERGY_PER_KILOGRAM)
    assert gas.shape == (3,)
    assert gas[2] > gas[1] > gas[0]


# --- the notices ---------------------------------------------------------------------


def test_the_censored_fit_answers_about_a_third_by_thirty_days(notices):
    waits, still = notices
    assert float(share_stopped(waits, still, 30.0)) == pytest.approx(0.333, abs=0.002)


@pytest.mark.parametrize(
    ("deadline", "share"), [(7.0, 0.090), (30.0, 0.333), (90.0, 0.703)]
)
def test_the_share_rises_with_the_deadline(notices, deadline, share):
    waits, still = notices
    assert float(share_stopped(waits, still, deadline)) == pytest.approx(
        share, abs=0.002
    )


def test_the_mean_of_the_waits_that_ended_is_nearly_three_times_too_short(notices):
    waits, still = notices
    ended = waits[still == 0.0]
    honest = np.sum(waits) / np.sum(1.0 - still)
    assert float(np.mean(ended)) == pytest.approx(24.2, abs=0.1)
    assert float(honest) == pytest.approx(74.1, abs=0.1)
    assert float(honest / np.mean(ended)) == pytest.approx(3.06, abs=0.02)


def test_dropping_the_ones_still_leaking_overclaims_by_half(notices):
    waits, still = notices
    ended = waits[still == 0.0]
    naive = 1.0 - np.exp(-30.0 / np.mean(ended))
    assert float(naive) == pytest.approx(0.710, abs=0.002)
    assert float(naive) > 2.0 * float(share_stopped(waits, still, 30.0))


def test_a_record_with_no_waiting_at_all_answers_nothing():
    assert np.isnan(float(share_stopped([0.0, 0.0], [0.0, 0.0], 30.0)))
