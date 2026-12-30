"""The climate's three questions, their entries, and the numbers behind them.

Each test runs the maths of an entry as its notations write it, on one planet read
against the measured budget (Trenberth, Fasullo and Kiehl 2009), the fitted carbon
forcing (Myhre et al. 1998) and a feedback of 1.3 W m-2 per degree, so a wrong power
or a wrong denominator fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, practice
from tests.helpers import clause_verdicts, first_crossing


ROOT = Path(__file__).resolve().parent.parent / "kb"

SENTENCES = (
    "how_warm_would_the_planet_be_without_its_air",
    "how_much_warming_is_still_in_the_pipeline",
    "how_much_more_carbon_before_one_and_a_half_degrees",
)

# The planet as the budget measures it: 1361 W m-2 arriving, 29 % of it reflected, and a
# surface near 288 K (Trenberth, Fasullo and Kiehl 2009; Kopp and Lean 2011 for the
# solar constant).
SUNLIGHT = 1361.0
REFLECTED = 0.29
SIGMA = 5.670374419e-8
SURFACE = 288.0

# The carbon and the heat: 280 ppm before industry, 420 in the 2020s, 5.35 W m-2 per
# natural logarithm of the ratio, 1.3 W m-2 per degree of feedback, and a surface layer
# that takes 4e8 J to warm a square metre by a degree (about 100 m of sea water).
BEFORE = 280.0
NOW = 420.0
COEFFICIENT = 5.35
FEEDBACK = 1.3
CAPACITY = 4.0e8
YEAR = 365.25 * 86400.0
WARMING_NOW = 1.2
LEVEL = 1.5


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT)


def _bare(
    irradiance: float = SUNLIGHT, reflected: float = REFLECTED, ratio: float = 4.0
):
    """``radiative_equilibrium_temperature`` as its numpy notation writes it."""
    return (irradiance * (1.0 - reflected) / (ratio * SIGMA)) ** 0.25


def _forcing(concentration, reference: float = BEFORE):
    """``forcing_from_carbon_dioxide`` as its numpy notation writes it."""
    return COEFFICIENT * np.log(np.asarray(concentration, dtype=float) / reference)


def _box(
    forcing,
    start: float = WARMING_NOW,
    feedback: float = FEEDBACK,
    capacity: float = CAPACITY,
):
    """``one_box_energy_balance`` as its numpy notation writes it."""
    warming = np.empty_like(forcing)
    warming[0] = start
    for t in range(1, forcing.size):
        warming[t] = (
            warming[t - 1]
            + (forcing[t - 1] - feedback * warming[t - 1]) * YEAR / capacity
        )
    return warming


def _rising(years: int = 81, rate: float = 2.4):
    """A path that holds today's carbon and adds 2.4 ppm a year, the recent rate."""
    return NOW + rate * np.arange(float(years))


# ------------------------------------------------------------------ the application


def test_the_climate_is_an_application_of_the_earth_with_three_questions(
    knowledge_base,
):
    earth = knowledge_base["system.earth"]
    assert earth["applications"]["climate"]["obeys"] == ["rule.physics"]
    assert earth["applications"]["climate"]["within"] == "climate"
    assert knowledge_base["card.climate"]["part"] == "card"
    for name in SENTENCES:
        assert knowledge_base[name]["part"] == "sentence"
        assert entries.home(knowledge_base[name]) == ("earth", "climate")


def test_the_bare_planet_is_universal_and_the_other_two_are_the_earths(knowledge_base):
    """Where each of the three methods is filed, and why.

    A body in balance with the light it takes in is true of any body, so it sits in
    the general layer under physics. The carbon's logarithm is a fit to the Earth's
    own air and the box is the Earth's own ocean, so both sit under the application.
    """
    bare = knowledge_base["radiative_equilibrium_temperature"]
    assert entries.home(bare) == (None, None)
    assert entries.rule(bare) == "rule.physics"
    for name in ("forcing_from_carbon_dioxide", "one_box_energy_balance"):
        assert entries.home(knowledge_base[name]) == ("earth", "climate")
    # and the crossing the budget question ends on is general, reached and not copied
    assert entries.home(knowledge_base["first_crossing_of_a_level"]) == (None, None)


def test_every_question_has_exactly_one_plan(knowledge_base):
    for name in SENTENCES:
        sentence = knowledge_base[name]
        for parse in sentence["parses"]:
            for clause in parse["clauses"]:
                verdicts = clause_verdicts(knowledge_base, sentence, clause)
                chosen = [s for s, v in verdicts.items() if v == "admitted"]
                assert len(chosen) == 1, (name, clause, chosen)


def test_the_card_names_the_carbon_lever_the_budget_question_asks(knowledge_base):
    lever = knowledge_base["card.climate"]["decision"]["how_much_more_carbon_to_put_in"]
    assert lever["touches"] == "state"
    assert lever["which"] == ["carbon_in_the_air"]
    assert lever["asked_in"] == ["how_much_more_carbon_before_one_and_a_half_degrees"]


def test_the_problems_of_the_climate_moved_into_its_folder():
    problems = practice.load(ROOT)
    mine = [p for p in problems if entries.home(p) == ("earth", "climate")]
    assert len(mine) == 8
    # a problem inside an application's folder says where it is by being there
    assert all("within" not in p for p in mine)
    leads = {p["id"]: p.get("leads_to", []) for p in mine}
    assert leads["the_missing_33_degrees"] == [SENTENCES[0]]
    assert leads["climate_warming_in_the_pipeline"] == [SENTENCES[1]]


# ------------------------------------------------------------- the planet with no air


def test_the_bare_planet_is_thirty_three_degrees_colder_than_the_real_one():
    """The core problem of the maths course, as a number.

    A planet taking in this much sunlight and glowing as a black body settles near
    255 K. The surface is near 288 K. The gap is what the air does.
    """
    assert _bare() == pytest.approx(255.5, abs=0.2)
    assert SURFACE - _bare() == pytest.approx(33.0, abs=0.5)


def test_sixteen_times_the_absorbed_sunlight_is_twice_the_temperature():
    # the fourth root, which is why a planet twice as far from its star is only
    # 1.19 times colder rather than twice
    assert _bare(irradiance=16.0 * SUNLIGHT) == pytest.approx(2.0 * _bare(), rel=1e-12)
    assert _bare(irradiance=SUNLIGHT / 4.0) / _bare() == pytest.approx(
        0.5**0.5, rel=1e-12
    )


def test_the_four_is_the_sphere_against_the_disc():
    """What the area ratio does, and what it costs to forget it.

    The sunlight arrives on the disc the planet turns to the Sun and leaves from the
    whole sphere, four times the area. Drop the four and the answer is the
    temperature of a flat plate facing the Sun, 41 % warmer in kelvin.
    """
    flat = _bare(ratio=1.0)
    assert flat / _bare() == pytest.approx(4.0**0.25, rel=1e-12)
    assert flat == pytest.approx(361.3, abs=0.5)


def test_a_planet_that_reflects_nothing_is_warmer():
    assert _bare(reflected=0.0) > _bare()
    assert _bare(reflected=0.0) == pytest.approx(
        _bare() / (1.0 - REFLECTED) ** 0.25, rel=1e-12
    )


# ------------------------------------------------------- the heat the carbon holds back


def test_a_doubling_holds_back_the_same_heat_wherever_it_starts():
    """What the logarithm means: equal ratios, equal heat.

    Going from 280 to 560 ppm holds back the same 3.7 W m-2 as going from 560 to
    1120. It is why the carbon budget is a budget at all.
    """
    doubling = COEFFICIENT * np.log(2.0)
    assert doubling == pytest.approx(3.71, abs=0.01)
    assert _forcing(560.0) - _forcing(280.0) == pytest.approx(doubling, rel=1e-12)
    assert _forcing(1120.0) - _forcing(560.0) == pytest.approx(doubling, rel=1e-12)


def test_todays_carbon_holds_back_about_two_watts():
    assert _forcing(NOW) == pytest.approx(2.17, abs=0.01)
    # and the air before industry holds back nothing, by construction
    assert _forcing(BEFORE) == 0.0


# ----------------------------------------------------------------------- the warming


def test_the_warming_settles_where_the_forcing_balances_the_feedback():
    path = _box(np.full(500, _forcing(NOW)))
    assert path[-1] == pytest.approx(_forcing(NOW) / FEEDBACK, abs=1e-3)
    assert path[-1] == pytest.approx(1.67, abs=0.01)


def test_the_store_fills_in_the_time_the_capacity_over_the_feedback_gives():
    """Where the delay comes from: C / lambda, about ten years for this box.

    After that long the warming has come about two thirds of the way to where it is
    going. The continuous solution is 1 - 1/e of the way, 0.632; stepping a year at a
    time overshoots that slightly.
    """
    settling = CAPACITY / FEEDBACK / YEAR
    assert settling == pytest.approx(9.75, abs=0.05)
    path = _box(np.full(500, _forcing(NOW)))
    done = (path[round(settling)] - WARMING_NOW) / (path[-1] - WARMING_NOW)
    assert done == pytest.approx(0.66, abs=0.01)


def test_the_pipeline_is_the_gap_between_now_and_where_it_settles():
    """The question's answer: about half a degree already owed.

    The carbon in the air today holds back 2.17 W m-2, which balances at 1.67 degrees.
    About 1.2 has arrived, so about 0.47 is in the ocean's queue.
    """
    path = _box(np.full(300, _forcing(NOW)))
    assert path[-1] - WARMING_NOW == pytest.approx(0.47, abs=0.01)
    # two thirds of it in the first decade, because the store fills in about ten years
    assert path[10] - WARMING_NOW == pytest.approx(0.31, abs=0.02)


def test_a_larger_capacity_delays_the_warming_without_changing_where_it_stops():
    """Which of the two numbers does what.

    The feedback decides where the warming stops; the capacity decides only how long
    it takes to get there. Doubling the capacity leaves the end alone.
    """
    forcing = np.full(800, _forcing(NOW))
    quick = _box(forcing)
    slow = _box(forcing, capacity=2.0 * CAPACITY)
    assert slow[-1] == pytest.approx(quick[-1], abs=1e-3)
    assert slow[20] < quick[20]


# ------------------------------------------------------------------- the carbon budget


def test_the_budget_is_read_in_carbon_and_not_in_years():
    """The fourth reuse of the crossing, in a third coordinate.

    The kitchen's roast and the magma under Reykjanes cross in time, the piles cross
    in depth, and this one crosses in carbon: the positions handed to the crossing are
    the concentrations, so what comes back is a concentration.
    """
    carbon = _rising()
    warming = _box(_forcing(carbon))
    at = first_crossing(carbon, warming, LEVEL)
    assert at == pytest.approx(437.0, abs=1.0)
    assert at - NOW == pytest.approx(17.0, abs=1.0)


def test_the_level_is_passed_on_the_path_before_it_is_passed_in_the_end():
    """Why the question asks the path and not the balance.

    The carbon already in the air balances at 1.67 degrees, which is past one and a
    half: a budget read against where the warming stops ran out before it was written.
    What is left is a budget against the path, and the delay is the whole of it.
    """
    assert _forcing(NOW) / FEEDBACK > LEVEL
    carbon = _rising()
    warming = _box(_forcing(carbon))
    assert warming[0] < LEVEL
    assert first_crossing(carbon, warming, LEVEL) > NOW


def test_a_weaker_feedback_leaves_a_smaller_budget():
    """The one number the answer turns on.

    A planet that radiates less heat for each degree it warms warms further for the
    same carbon, so the level arrives sooner and less may be put in. At 1.0 W m-2 per
    degree instead of 1.3 the budget falls from about 17 ppm to about 10, which is less
    than the feedback alone would say: a weaker feedback also makes the store take
    longer to fill, and the delay gives part of the budget back.
    """
    carbon = _rising()
    wide = first_crossing(carbon, _box(_forcing(carbon), feedback=FEEDBACK), LEVEL)
    narrow = first_crossing(carbon, _box(_forcing(carbon), feedback=1.0), LEVEL)
    assert narrow < wide
    assert narrow - NOW == pytest.approx(10.2, abs=1.0)


def test_the_crossing_answers_nothing_when_the_level_is_never_reached():
    # a path that takes the carbon back down to 380 ppm settles at 1.26 degrees, so it
    # never passes one and a half and the crossing says so rather than guessing
    taken_back = np.full(81, 380.0)
    warming = _box(_forcing(taken_back))
    assert warming[-1] == pytest.approx(_forcing(380.0) / FEEDBACK, abs=0.01)
    assert warming[-1] < LEVEL
    assert first_crossing(taken_back, warming, LEVEL) is None


def test_the_box_declares_the_stability_limit_the_step_needs(knowledge_base):
    """What a long step does to an explicit update.

    The update is forward Euler, so it diverges once the feedback times the step
    exceeds twice the capacity: at a year's step with a capacity of 1e7 J m-2 per
    degree, a constant forcing gives 1.2, 3.12, -2.84 and 15.66 degrees. Nothing in the
    contract rules those numbers out, so the method declares the precondition
    ``step_within_stability_limit`` and only a question that declares it in turn may
    use it. At the capacity the questions actually use, lambda dt / C is 0.10, well
    inside the limit.
    """
    box = knowledge_base["one_box_energy_balance"]
    satisfies = next(s for s in box["satisfies"] if s["requirement"] == "state_at_lead")
    assert satisfies["preconditions"] == {"step_within_stability_limit": True}
    for name in (
        "how_much_warming_is_still_in_the_pipeline",
        "how_much_more_carbon_before_one_and_a_half_degrees",
    ):
        assert knowledge_base[name]["declares"]["step_within_stability_limit"] is True
    assert pytest.approx(0.103, abs=0.001) == FEEDBACK * YEAR / CAPACITY
    flat = np.full(4, _forcing(BEFORE * 2.0))
    runaway = _box(flat, capacity=1.0e7)
    assert abs(runaway[-1]) > 10.0
    assert np.sign(runaway[2]) != np.sign(runaway[3])


def test_the_box_does_not_claim_to_solve_its_own_equation_exactly(knowledge_base):
    """Why its declared error is ``data_dependent`` and not zero.

    A year at a time is not the continuous balance. After ten years at a constant 420
    ppm the step gives 1.50983 degrees where C dT/dt = F - lambda T gives 1.50060, an
    overshoot of three per cent of the rise. The size of that error depends on
    lambda dt / C, which the entry cannot read off the number of steps, so it declares
    the error as something to be measured rather than nothing.
    """
    assert knowledge_base["one_box_energy_balance"]["costs"]["accuracy"] == {
        "expr": "data_dependent",
        "basis": "data_dependent",
    }
    flat = np.full(11, _forcing(NOW))
    stepped = _box(flat)[-1]
    settles = _forcing(NOW) / FEEDBACK
    exact = settles + (WARMING_NOW - settles) * np.exp(-FEEDBACK * 10 * YEAR / CAPACITY)
    assert stepped == pytest.approx(1.50983, abs=1e-5)
    assert exact == pytest.approx(1.50060, abs=1e-5)
    assert (stepped - exact) / (exact - WARMING_NOW) == pytest.approx(0.031, abs=0.002)
