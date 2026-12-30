"""The water in the ground: its three questions, their entries, and the numbers.

Each test runs the maths of an entry as its notations write it, on one hill read against
Yang's pumping test (2008, example 15.2: twenty litres a second, the water standing 18.0
m
deep ten metres away and 19.5 m deep a hundred metres away) and his limestone spring
(§15.1: ten kilometres, fifty metres lower, a tenth of the rock gaps), so a logarithm
the
wrong way up or a porosity in the wrong place fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, practice


ROOT = Path(__file__).resolve().parent.parent / "kb"

SENTENCES = (
    "how_old_is_the_water_from_this_spring",
    "how_far_will_the_water_table_fall_if_we_pump_this_much",
    "how_much_of_the_river_came_from_the_volcano",
)

# The pumping test: Q in m3 s-1, the two boreholes in metres, and the saturated
# thickness
# at each of them once the funnel has settled.
PUMPED = 0.020
RADII = np.array([10.0, 100.0])
THICKNESSES = np.array([18.0, 19.5])

# The spring: ten kilometres of rock, fifty metres of fall, a tenth of it gaps.
# LIMESTONE
# is the conductivity Yang gives for the limestone hill, which this ground is not.
POROSITY = 0.1
DISTANCE = 1.0e4
DROP = 50.0
LIMESTONE = 1.0e-6
YEAR = 365.25 * 86400.0

# The funnel: the test saw no drawdown a kilometre out, which is where the table is left
# at the height the aquifer holds on its own.
OUTER_RADIUS = 1000.0
VILLAGE = np.array([150.0, 300.0, 500.0, 800.0])

# The river: three tracers (silica, chloride and sodium, in mg L-1) in three waters
# (meltwater, geothermal spring water, rain), and the shares they were mixed in.
SOURCES = np.array([[2.0, 60.0, 1.0], [1.5, 25.0, 0.5], [0.3, 8.0, 0.1]])
SHARES = np.array([0.55, 0.25, 0.20])


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT)


def _conductivity(pumped=PUMPED, radii=RADII, thicknesses=THICKNESSES):
    """``conductivity_from_a_pumping_test`` as its numpy notation writes it."""
    return (
        pumped
        * np.log(radii[-1] / radii[0])
        / (np.pi * (thicknesses[-1] ** 2 - thicknesses[0] ** 2))
    )


def _age(conductivity, porosity=POROSITY, distance=DISTANCE, drop=DROP):
    """``travel_time_through_the_pores`` as its numpy notation writes it."""
    return porosity * distance**2 / (conductivity * drop)


def _outer_thickness(conductivity):
    """The thickness at the edge of the funnel, read back off the test's far
    borehole."""
    return np.sqrt(
        THICKNESSES[-1] ** 2
        + PUMPED * np.log(OUTER_RADIUS / RADII[-1]) / (np.pi * conductivity)
    )


def _cone(pumped, radii, conductivity, outer_thickness=None):
    """``steady_cone_around_a_well`` as its numpy notation writes it."""
    if outer_thickness is None:
        outer_thickness = _outer_thickness(conductivity)
    return np.sqrt(
        outer_thickness**2
        - pumped * np.log(OUTER_RADIUS / radii) / (np.pi * conductivity)
    )


def _unmix(river, sources=SOURCES):
    """``end_member_mixing`` as its numpy notation writes it."""
    others = np.linalg.lstsq(
        sources[:, :-1] - sources[:, -1:],
        np.asarray(river, dtype=float) - sources[:, -1],
        rcond=None,
    )[0]
    return np.append(others, 1.0 - others.sum())


# ------------------------------------------------------------------ the application


def test_the_water_in_the_ground_is_an_application_within_the_land(knowledge_base):
    """Where it sits, and why it is not called the land.

    Two applications of the Earth are already within the land, extremes and floods, so
    the part of the Earth and the application are not the same thing: this one is the
    water under it, and it obeys chemistry as well as physics because one of its three
    questions is answered with tracers.
    """
    earth = knowledge_base["system.earth"]
    assert earth["applications"]["groundwater"]["within"] == "land"
    assert earth["applications"]["groundwater"]["obeys"] == [
        "rule.physics",
        "rule.chemistry",
    ]
    assert {
        name for name, each in earth["applications"].items() if each["within"] == "land"
    } == {"extremes", "floods", "groundwater"}
    assert knowledge_base["card.groundwater"]["part"] == "card"
    for name in SENTENCES:
        assert knowledge_base[name]["part"] == "sentence"
        assert entries.home(knowledge_base[name]) == ("earth", "groundwater")


def test_the_unmixing_is_universal_and_the_other_three_are_the_aquifers(knowledge_base):
    """Where each of the four methods is filed, and why.

    Unmixing a mixture from tracers that survive it is true of any mixture, so it sits
    in the general layer under chemistry, where a bar's drinks could reach it. The two
    Darcy methods and the cone carry an aquifer's own geometry, so they sit under the
    application.
    """
    mixing = knowledge_base["end_member_mixing"]
    assert entries.home(mixing) == (None, None)
    assert entries.rule(mixing) == "rule.chemistry"
    for name in (
        "conductivity_from_a_pumping_test",
        "travel_time_through_the_pores",
        "steady_cone_around_a_well",
    ):
        assert entries.home(knowledge_base[name]) == ("earth", "groundwater")


def test_the_card_names_the_pumping_lever_the_drawdown_question_asks(knowledge_base):
    lever = knowledge_base["card.groundwater"]["decision"]["how_much_to_pump"]
    assert lever["touches"] == "rates"
    assert lever["which"] == ["water_pumped_out"]
    assert lever["asked_in"] == [SENTENCES[1]]


def test_the_cone_runs_the_pumping_and_leaves_the_other_three_flows_out(knowledge_base):
    model = knowledge_base["steady_cone_around_a_well"]["model"]
    assert model["card"] == "card.groundwater"
    assert model["architecture"]["time"] == "steady"
    assert [p["flow"] for p in model["processes"]] == ["water_pumped_out"]
    card = knowledge_base["card.groundwater"]
    assert set(model["leaves_out"]) | {"water_pumped_out"} == set(card["rates"])
    # a steady model has no step to doubt, and this one says so
    assert [u["sits_in"] for u in model["uncertainty"]] == ["nowhere"]


def test_the_problems_of_the_water_in_the_ground_moved_into_its_folder():
    problems = practice.load(ROOT)
    mine = [p for p in problems if entries.home(p) == ("earth", "groundwater")]
    assert len(mine) == 4
    # a problem inside an application's folder says where it is by being there
    assert all("within" not in p for p in mine)
    leads = {p["id"]: p.get("leads_to", []) for p in mine}
    assert leads["what_a_pumped_well_says_about_the_ground"] == [SENTENCES[0]]
    assert leads["how_old_is_your_mineral_water"] == [SENTENCES[0]]
    assert leads["iceland_unmixing_a_glacial_river"] == [SENTENCES[2]]
    # the capillary rise has no question yet, and says nothing it does not have
    assert leads["how_far_up_can_soil_drink"] == []


# ------------------------------------------------------------- how easily it passes
# water


def test_the_pumping_test_says_sand_and_not_clay():
    """Yang's own question: is it sand or clay?

    Twenty litres a second with a metre and a half of difference between the two
    boreholes gives 2.6e-4 m s-1, which is twenty-two metres a day: clean sand. Clay
    passes water ten thousand to a million times more slowly, so the answer is not
    close.
    """
    conductivity = _conductivity()
    assert conductivity == pytest.approx(2.606e-4, rel=1e-3)
    assert conductivity * 86400.0 == pytest.approx(22.5, abs=0.1)
    assert conductivity > 1e-5


def test_a_funnel_the_wrong_way_up_gives_a_negative_conductivity():
    """The sign the formula turns on.

    The water stands higher the further from the well, so the two boreholes have to be
    read in the same order: radii and thicknesses together. Pair the near radius with
    the
    far thickness and the answer comes out negative, which is the mistake failing loudly
    rather than quietly.
    """
    swapped = _conductivity(radii=RADII[::-1])
    assert swapped == pytest.approx(-_conductivity())
    assert swapped < 0.0


def test_the_mean_thickness_is_the_same_formula_and_one_boreholes_is_not():
    """Why h² − h² and not h − h, and when the difference does not matter.

    The flow crosses a cylinder whose area grows with the thickness as well as the
    radius, which is where the square comes from. A confined aquifer's formula, which
    multiplies the difference of the thicknesses by a thickness, is the same answer to
    the last digit when that thickness is the mean of the two, because (h1 + h2)(h2 -
    h1)
    is h2² - h1². Reach for one borehole's thickness instead and the answer is over by a
    twenty-fourth, which is the error a confined formula makes on an unconfined aquifer.
    """

    def _confined(thickness):
        return (
            PUMPED
            * np.log(RADII[-1] / RADII[0])
            / (2.0 * np.pi * thickness * (THICKNESSES[-1] - THICKNESSES[0]))
        )

    assert _confined(THICKNESSES.mean()) == pytest.approx(_conductivity(), rel=1e-12)
    assert _confined(THICKNESSES[0]) / _conductivity() == pytest.approx(
        1.042, abs=0.001
    )


# ------------------------------------------------------------------- how old the water
# is


def test_the_limestone_spring_is_six_thousand_years_old():
    """Yang's own numbers, and the answer the label claims.

    Ten kilometres of limestone with fifty metres of fall and a conductivity of
    1e-6 m s-1 lets water seep 5e-9 m s-1 through the rock, which is 5e-8 m s-1 through
    the tenth of it that is gaps, so the journey takes 2e11 seconds: six thousand three
    hundred years. Centuries is what the label says, and the label is modest.
    """
    age = _age(LIMESTONE)
    assert age == pytest.approx(2.0e11, rel=1e-3)
    assert age / YEAR == pytest.approx(6338.0, abs=5.0)


def test_forgetting_the_gaps_makes_the_water_ten_times_older():
    """Yang's second question, and the direction of the mistake.

    The seepage is per square metre of rock, and the water moves only in the gaps, so
    its own speed is ten times the seepage when a tenth of the rock is gaps. Take the
    seepage for the speed and the water comes out ten times older, sixty-three thousand
    years rather than six thousand: the mistake makes it older, not younger.
    """
    assert _age(LIMESTONE, porosity=1.0) / _age(LIMESTONE) == pytest.approx(10.0)
    assert _age(LIMESTONE, porosity=1.0) / YEAR == pytest.approx(63376.0, abs=50.0)


def test_the_chain_ages_the_water_of_the_ground_the_test_measured():
    """The two clauses of the sentence, in order, on one site.

    The age follows the conductivity, and the conductivity has to be measured: on the
    ground this pumping test was run on, the same ten kilometres and fifty metres give
    twenty-four years, not six thousand. The two answers differ by the ratio of the two
    conductivities and nothing else, which is why the question measures rather than
    looks up.
    """
    measured = _conductivity()
    age = _age(measured)
    assert age / YEAR == pytest.approx(24.3, abs=0.2)
    assert _age(LIMESTONE) / age == pytest.approx(measured / LIMESTONE)


# ------------------------------------------------------------- where the table would
# stand


def test_the_cone_reproduces_the_boreholes_it_was_measured_from():
    """The first thing a forward model must do: give back what it was fitted to.

    With the conductivity from the test and the thickness read off at a kilometre, the
    cone puts the water back at 18.00 m ten metres out and 19.50 m a hundred metres out,
    to the centimetre.
    """
    conductivity = _conductivity()
    assert _cone(PUMPED, RADII, conductivity) == pytest.approx(THICKNESSES, abs=1e-6)
    assert _outer_thickness(conductivity) == pytest.approx(20.89, abs=0.01)


def test_doubling_the_rate_costs_the_nearest_village_well_a_metre():
    """The lever, in the number a licence turns on.

    At twenty litres a second the village's four wells stand in 19.75 to 20.76 m of
    water. Double the rate and the nearest falls to 18.54 m, a metre and a fifth, while
    the furthest barely moves: the funnel steepens inwards, so what is taken is paid for
    by whoever is closest.
    """
    conductivity = _conductivity()
    now = _cone(PUMPED, VILLAGE, conductivity)
    doubled = _cone(2.0 * PUMPED, VILLAGE, conductivity)
    assert now == pytest.approx([19.75, 20.18, 20.48, 20.76], abs=0.01)
    assert doubled == pytest.approx([18.54, 19.43, 20.07, 20.63], abs=0.01)
    assert (now - doubled)[0] == pytest.approx(1.21, abs=0.01)
    assert (now - doubled)[-1] < 0.15


def test_the_cone_says_which_rate_empties_the_well():
    """What the model is for, beyond the drawdown it was asked for.

    The squared thickness falls as the rate, so there is a rate at which the water at a
    given ring reaches nothing: pi K h_R² / ln(R / r), which is seventy-eight litres a
    second at the ten-metre ring. At sixty the water there is already down to ten metres
    from eighteen, and the square root is the warning: the last litres cost the most.
    """
    conductivity = _conductivity()
    outer = _outer_thickness(conductivity)
    empties = np.pi * conductivity * outer**2 / np.log(OUTER_RADIUS / RADII[0])
    assert empties * 1000.0 == pytest.approx(77.6, abs=0.5)
    at_the_well = [
        float(_cone(rate, RADII[:1], conductivity)[0]) for rate in (0.02, 0.04, 0.06)
    ]
    assert at_the_well == pytest.approx([18.0, 14.54, 9.95], abs=0.01)
    with np.errstate(invalid="ignore"):
        assert np.isnan(_cone(1.1 * empties, RADII[:1], conductivity)[0])


# --------------------------------------------------------------- what the river is made
# of


def test_the_three_waters_are_recovered_from_the_three_tracers():
    """The mixture put together and taken apart again.

    Mix the three waters in shares of 0.55, 0.25 and 0.20 and the river carries 16.30,
    7.18 and 2.19 mg L-1 of the three tracers. The shares come back to four decimals,
    and they add to one because the row of ones says so.
    """
    river = SOURCES @ SHARES
    assert river == pytest.approx([16.30, 7.175, 2.185], abs=0.01)
    shares = _unmix(river)
    assert shares == pytest.approx(SHARES, abs=1e-4)
    assert shares.sum() == pytest.approx(1.0)


def test_a_water_left_out_shows_up_as_a_share_outside_nought_and_one():
    """The check the method's own answer gives you.

    Add a fourth water the table does not have, with its own chemistry, and the solve
    does not fail: it puts out shares of -0.49, 0.31 and 1.18. Nothing but the range
    says the sources are wrong, which is why the first thing to read is whether every
    share lies between nought and one.
    """
    fourth = np.array([30.0, 10.0, 3.0])
    river = SOURCES @ np.array([0.4, 0.2, 0.2]) + 0.2 * fourth
    shares = _unmix(river)
    # the shares add to one by construction, so nothing but the range says anything is
    # wrong
    assert shares.sum() == pytest.approx(1.0, abs=1e-12)
    assert shares.min() < 0.0
    assert shares.max() > 1.0
    assert shares == pytest.approx([-0.488, 0.313, 1.174], abs=0.002)


def test_two_waters_that_look_alike_cannot_be_told_apart():
    """What the hides says, as a number.

    Three waters with chemistry of their own give a table whose condition number is 180.
    Make the rain look like the meltwater, within two per cent, and it is 8,600: the
    same
    tracers now answer the pair's total far better than either of them, so a share that
    swings between samples is the table talking, not the river.
    """
    alike = SOURCES.copy()
    alike[:, 2] = SOURCES[:, 0] * 1.02
    against = SOURCES[:, :-1] - SOURCES[:, -1:]
    assert np.linalg.cond(against) == pytest.approx(119.0, abs=5.0)
    assert np.linalg.cond(alike[:, :-1] - alike[:, -1:]) > 4000.0
    # and the nonsense it lets through on the river it was mixed from
    assert _unmix(SOURCES @ SHARES, sources=alike).max() > 5.0


# ------------------------------------------------------- what the review found, in
# tests


def test_the_shares_add_to_one_whatever_the_tracers_say_and_in_any_unit():
    """Why the last source takes what the others leave, rather than a row of ones.

    Appending a row of ones to the table only asks the solve to prefer shares that add
    to
    one, weighed against the tracers in whatever units they came in. On two sources
    whose
    tracers cannot be reconciled, that row gives shares of 0.636 each, adding to 1.27,
    and
    reading the same concentrations in units a thousand times smaller gives 0.5 each
    instead: the answer moves with the unit. Taking the last source as the reference and
    giving it whatever the others leave settles both at once.
    """
    sources = np.array([[1.0, 2.0], [2.0, 1.0]])
    mixture = np.array([2.0, 2.0])
    rows = np.vstack([sources, np.ones(2)])
    wished = np.linalg.lstsq(rows, np.append(mixture, 1.0), rcond=None)[0]
    assert wished.sum() == pytest.approx(1.273, abs=0.001)

    shares = _unmix(mixture, sources=sources)
    assert shares == pytest.approx([0.5, 0.5])
    assert shares.sum() == pytest.approx(1.0, abs=1e-12)
    assert _unmix(mixture / 1000.0, sources=sources / 1000.0) == pytest.approx(shares)


def test_the_rate_asked_about_is_a_noun_of_its_own(knowledge_base):
    """Why the forecast needs a second rate, and what happens to it without one.

    The conductivity is inferred from the rate the test was run at, and it is
    proportional
    to it, so the cone's Q / K does not depend on that rate at all: ask the forecast at
    twice the test's rate by changing the one number and nothing moves. The rate a
    licence
    would allow is therefore a noun of its own, given beside the test's, and the clause
    binds the cone to that one.
    """
    # the cone fed a conductivity measured at the same rate: the rate cancels
    at_the_test = _cone(PUMPED, VILLAGE, _conductivity())
    doubled = _conductivity(pumped=2.0 * PUMPED)
    outer = np.sqrt(
        THICKNESSES[-1] ** 2
        + 2.0 * PUMPED * np.log(OUTER_RADIUS / RADII[-1]) / (np.pi * doubled)
    )
    assert _cone(2.0 * PUMPED, VILLAGE, doubled, outer) == pytest.approx(at_the_test)

    first = knowledge_base["how_easily_the_ground_passes_water_here"]["bindings"]
    forecast = knowledge_base["where_the_table_would_stand_while_pumping"]["bindings"]
    assert (
        first["conductivity_from_a_pumping_test"]["inputs"]["pumped"]
        == "water_taken_by_the_pump"
    )
    assert (
        forecast["steady_cone_around_a_well"]["inputs"]["pumped"]
        == "water_the_pump_would_take"
    )
    given = knowledge_base[SENTENCES[1]]["given"]
    assert {"water_taken_by_the_pump", "water_the_pump_would_take"} <= set(given)
