"""The four levels hold: grammar, universal, system, application. Applications share
words through the levels below them, and reuse can be counted."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, reuse, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_every_domain_entry_is_filed_under_an_application_or_shared(knowledge_base):
    filed = {
        entries.application(entry)
        for entry in knowledge_base.values()
        if entry["layer"] == "domain"
    }
    assert filed == {
        "catalogue",
        "cooking",
        "prices_and_jobs",
        "drug",
        "epidemic",
        "exercise",
        "extremes",
        "floods",
        "geoapps",
        "climate",
        "groundwater",
        "ice",
        "methane",
        "ocean",
        "satellite",
        "solid_earth",
        None,
    }


def test_one_application_may_not_build_on_another(knowledge_base):
    # A methane clause that takes the ocean's noun as its input.
    changed = copy.deepcopy(knowledge_base)
    changed["map_xch4"]["given"] = ["sla_field"]
    problems = validate.validate(changed)
    assert "map_xch4 (earth/methane) builds on sla_field (earth/ocean)" in problems


# A noun of a second system, filed as its shared nouns and as an application's.
POPULATION = {"id": "ward", "layer": "domain", "part": "noun"}
SHARED = "domain/population/nouns.yaml"
EPIDEMIC = "domain/population/epidemic/nouns.yaml"


def problems_with(knowledge_base, file, **fields):
    changed = {**knowledge_base, "ward": {**POPULATION, "_file": file, **fields}}
    # the rest of the knowledge base has no problem, so only the new noun is checked
    return validate._check_home(changed["ward"]) + validate._check_references(
        changed, changed["ward"]
    )


@pytest.mark.parametrize("file", [SHARED, EPIDEMIC])
def test_a_system_builds_on_the_core_and_the_general_layer(knowledge_base, file):
    assert problems_with(knowledge_base, file, **{"is": "scalar_grid_field"}) == []


@pytest.mark.parametrize("file", [SHARED, EPIDEMIC])
def test_one_system_may_not_build_on_another(knowledge_base, file):
    # regional_grid is shared by the applications of the Earth, not by every system.
    problems = problems_with(knowledge_base, file, **{"is": "regional_grid"})
    assert len(problems) == 1
    assert problems[0].endswith("builds on regional_grid (earth)")


def test_a_system_may_not_build_on_one_of_its_applications(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["regional_grid"]["parts"] = {"height": "sla_field"}
    problems = validate.validate(changed)
    assert "regional_grid (earth) builds on sla_field (earth/ocean)" in problems


def test_two_systems_with_an_application_of_one_name_stay_apart(knowledge_base):
    problems = problems_with(
        knowledge_base, "domain/population/ocean/nouns.yaml", **{"is": "sla_field"}
    )
    assert problems == [
        "ward (population/ocean) builds on sla_field (earth/ocean)",
    ]


def test_a_binding_may_not_reach_into_another_application(knowledge_base):
    # The noun is named only inside a binding, not among the clause's own nouns.
    changed = copy.deepcopy(knowledge_base)
    binding = next(iter(changed["map_xch4"]["bindings"].values()))
    argument = next(iter(binding["inputs"]))
    binding["inputs"][argument] = "along_track_sla.values"
    problems = validate._check_references(changed, changed["map_xch4"])
    assert problems == [
        "map_xch4 (earth/methane) builds on along_track_sla (earth/ocean)"
    ]


def test_a_symbol_may_link_across_but_not_down(knowledge_base):
    across = {"id": "s", "part": "symbol", "see_also": ["sym.plume_length"]}
    other = {**across, "layer": "domain", "_file": "domain/population/symbols.yaml"}
    assert validate._check_references(knowledge_base, other) == []
    general = {**across, "layer": "general", "_file": "general/symbols/x.yaml"}
    assert len(validate._check_references(knowledge_base, general)) == 1


@pytest.mark.parametrize(
    ("file", "problem"),
    [
        ("general/nouns.yaml", "ward: layer domain is filed under general/"),
        ("population/nouns.yaml", "ward: layer domain is filed under population/"),
        ("domain/nouns.yaml", "ward: a domain entry is filed under a system"),
    ],
)
def test_an_entry_is_filed_under_its_own_layer(knowledge_base, file, problem):
    assert problems_with(knowledge_base, file) == [problem]


def test_an_unknown_layer_is_reported_not_raised(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["map_xch4"]["layer"] = "plugin"
    del changed["sla_field"]["layer"]
    problems = validate.validate(changed)
    assert "map_xch4: unknown layer 'plugin'" in problems
    assert "sla_field: unknown layer None" in problems


def test_a_clause_is_offered_only_the_methods_it_may_build_on(knowledge_base):
    # The same clause, asked in another system, is not offered the Earth's methods.
    sentence = knowledge_base["derive_geostrophic_currents"]
    clause = knowledge_base["derive_currents_from_sla"]
    here = selection.select_clause(knowledge_base, sentence, clause)
    moved = {**clause, "_file": "domain/population/epidemic/clauses.yaml"}
    there = selection.select_clause(knowledge_base, sentence, moved)
    lost = {v.strategy for v in here} - {v.strategy for v in there}
    assert lost == {
        "f_plane_geostrophy",
        "blended_beta_plane_geostrophy",
        "buoyancy_frequency_squared",
    }


def test_an_application_is_offered_only_the_rules_it_obeys(knowledge_base):
    # The Earth's methane and its ocean both obey chemistry, and methane also obeys
    # behaviour, because the campaign asks what the operators it writes to do; the ocean
    # says nothing of how people behave, and the Earth's extremes obey physics alone.
    changed = copy.deepcopy(knowledge_base)
    changed["map_xch4"]["requires"] = ["keeling_plot", "people_react_to_what_they_see"]
    changed["derive_currents_from_sla"]["requires"] = [
        "keeling_plot",
        "people_react_to_what_they_see",
    ]
    changed["estimate_heat_threshold"]["requires"] = ["keeling_plot"]
    found = [
        problem
        for name in ("map_xch4", "derive_currents_from_sla", "estimate_heat_threshold")
        for problem in validate._check_references(changed, changed[name])
    ]
    assert found == [
        "derive_currents_from_sla (earth/ocean) builds on "
        "people_react_to_what_they_see (general/behaviour)",
        "estimate_heat_threshold (earth/extremes) builds on keeling_plot "
        "(general/chemistry)",
    ]


def test_selection_leaves_out_the_methods_of_a_rule_not_obeyed(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["estimate_methane_flux"]
    clause = changed["map_xch4"]
    offered = {v.strategy for v in selection.select_clause(changed, sentence, clause)}
    name = min(n for n in offered if changed[n]["layer"] == "general")
    # methane now obeys biology, so the rule has to be one it does not obey: the made
    # rule, whose methods the ocean's catalogues reach and the atmosphere's do not.
    changed[name]["_file"] = "general/made/strategies.yaml"
    left = {v.strategy for v in selection.select_clause(changed, sentence, clause)}
    assert offered - left == {name}


def test_computation_builds_on_no_law(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["one_box_model"]["requires"] = ["dynamical_balance"]
    assert validate._check_references(changed, changed["one_box_model"]) == [
        "one_box_model (general) builds on dynamical_balance (general/physics)"
    ]


def test_a_system_lists_its_applications_and_their_rules(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    listed = changed["system.earth"]["applications"]
    del listed["ocean"]
    listed["glaciers"] = {"obeys": ["rule.physics"]}
    listed["floods"] = {}
    changed["one_box_model"]["_file"] = "general/magic/strategies.yaml"
    assert validate._check_systems(changed) == [
        "one_box_model: 'rule.magic' is not a kind of rule",
        "system.earth: glaciers has a folder or a line here, and not both",
        "system.earth: ocean has a folder or a line here, and not both",
        "system.earth: floods does not say which rules it obeys",
    ]


def test_what_holds_everywhere_is_not_declared(knowledge_base):
    kinds = entries.by_part(knowledge_base, "rule")
    everywhere = {k["id"] for k in kinds if k["family"] in ("formal", "reasoning")}
    assert everywhere == entries.EVERYWHERE
    changed = copy.deepcopy(knowledge_base)
    listed = changed["system.earth"]["applications"]
    listed["floods"]["obeys"].append("rule.evidence")
    assert validate._check_systems(changed) == [
        "system.earth: floods declares rule.evidence, which holds everywhere"
    ]


def test_a_made_rule_has_a_maker_a_place_and_dates(knowledge_base):
    leap_seconds = copy.deepcopy(knowledge_base["leap_seconds_are_announced"])
    assert validate._check_made(leap_seconds) == []
    assert validate._check_made(knowledge_base["detection_limit"]) == []
    # filed with an application, a made rule is known by its fields
    leap_seconds["_file"] = "domain/earth/ocean/principles.yaml"
    del leap_seconds["made_by"]
    leap_seconds["from"] = "last year"
    assert validate._check_made(leap_seconds) == [
        "leap_seconds_are_announced: a made rule states made_by",
        "leap_seconds_are_announced: from is not a day in quotes, as '1972-01-01'",
    ]


def test_only_what_obeys_made_rules_uses_the_leap_seconds(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    obeys = changed["system.earth"]["applications"]["ocean"]["obeys"]
    assert validate._check_references(changed, changed["utc_to_tai"]) == []
    obeys.remove("rule.made")
    assert validate._check_references(changed, changed["utc_to_tai"]) == [
        "utc_to_tai (earth/ocean) builds on time_scale_conversion (general/made)"
    ]


def test_what_holds_only_on_the_earth_is_not_universal(knowledge_base):
    # The test of a universal method: swap the ocean for a bar, is it still true? These
    # need the Earth's shape, its rotation, its sun, or a convention of its sea. Both
    # geostrophies carry the Earth's rate of rotation and its radius as constants, and
    # the mixed layer is a threshold the ocean's literature agreed on.
    for name in (
        "geoid_height_correction",
        "geodesic_distance",
        "solar_position",
        "f_plane_geostrophy",
        "blended_beta_plane_geostrophy",
        "mixed_layer_depth_density_threshold",
    ):
        assert entries.home(knowledge_base[name]) == ("earth", None)


def test_the_two_methods_filed_under_the_earth_too_low_are_physics(knowledge_base):
    # The same test the other way round: a parcel of dry air brought to a reference
    # pressure, and a fluid that resists being stirred, are true of any gas and any
    # stratified fluid, so both are filed under physics and not under the Earth.
    oven = knowledge_base["centre_over_the_cook"]
    epidemic = knowledge_base["forecast_the_ill_next_week"]
    for name in ("potential_temperature", "buoyancy_frequency_squared"):
        method = knowledge_base[name]
        assert entries.rule(method) == "rule.physics"
        # The kitchen obeys physics, so cooking reaches them; the epidemic obeys
        # biology and behaviour alone, so moving them opened nothing there.
        assert entries.may_build_on(knowledge_base, oven, method)
        assert not entries.may_build_on(knowledge_base, epidemic, method)


def test_the_column_map_selects_what_the_sea_level_map_selects(knowledge_base):
    # Same question of another field: the same general method is the one feasible plan.
    plans = {}
    for name in ("map_methane_column", "map_sea_surface_height"):
        _, found = selection.select_sentence(knowledge_base, knowledge_base[name])
        feasible = [plan for plan in found if plan.feasible]
        plans[name] = feasible[0].strategies
    assert plans["map_methane_column"] == plans["map_sea_surface_height"]
    assert plans["map_methane_column"][-1] == "local_optimal_interpolation"


def test_the_column_map_added_no_strategy(knowledge_base):
    # Every general strategy it reaches was already reached by the ocean sentence.
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    row = rows["map_methane_column"]
    assert row.general_strategies > 0
    assert row.shared_strategies == row.general_strategies
    # What it brought is its own nouns and clauses, all filed under methane; the
    # basin inversion now reuses the soundings and their selection.
    assert row.only_here < row.own
    inversion = reuse.reached(knowledge_base, knowledge_base["invert_basin_emissions"])
    assert {"select_valid_soundings", "xch4_soundings"} <= inversion


def test_the_earlier_methane_sentences_share_little_with_other_applications(
    knowledge_base,
):
    # Two shared steps at first: the observation operator, inside the iterative
    # retrieval (ocean), and the connected components, which the heatwave sentence
    # joins with. The balancing batch (11 Dec 2026) put more of their methods to work
    # elsewhere: the sample covariance on an ocean ensemble, and the threshold mask
    # with its background threshold, dilation and learned rival on floods. The flood
    # mask now marks each cell on its own (review of geostack#441), so the plume mask,
    # its background threshold and its dilation are methane's alone again.
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    assert rows["estimate_methane_flux"].shared_strategies == 4
    assert rows["detect_methane_plume"].shared_strategies == 3
