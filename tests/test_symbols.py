"""Symbols and roles: a strategy's maths, contract and code say the same thing."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, symbols, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# The first strategies written with symbols, roles and code in JAX and Rust or in
# DuckDB and Polars.
SYMBOLISED = (
    "budget_residual",
    "matched_filter",
    "ime_flux",
    "gev_return_period",
    "gpd_poisson_return_period",
    "group_by_aggregate",
)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _problems(knowledge_base: entries.KnowledgeBase, name: str, change) -> list[str]:
    changed = copy.deepcopy(knowledge_base)
    change(changed[name])
    return symbols.check(changed, changed[name])


@pytest.mark.parametrize("name", SYMBOLISED)
def test_the_symbolised_strategies_agree(knowledge_base, name):
    assert symbols.is_symbolised(knowledge_base[name])
    assert symbols.check(knowledge_base, knowledge_base[name]) == []


def test_the_validator_runs_the_symbol_checks(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["budget_residual"]["contract"]["inputs"]["terms"]["role"] = "output"
    problems = validate.validate(changed)
    assert "budget_residual: terms: role must be one of" in " ".join(problems)


def test_a_colour_must_match_the_declared_role(knowledge_base):
    def recolour(strategy):
        tex = strategy["notations"]["tex"]
        tex[0] = tex[0].replace(r"\rOut{r}", r"\rEst{r}")

    problems = _problems(knowledge_base, "budget_residual", recolour)
    assert "budget_residual: colours r as estimated, declared as output" in problems
    assert "budget_residual: residual is coloured in no equation" in problems


def test_a_coloured_symbol_must_be_declared(knowledge_base):
    def colour_one_more(strategy):
        strategy["notations"]["tex"].append(r"\rPar{\beta} = 1")

    problems = _problems(knowledge_base, "budget_residual", colour_one_more)
    assert "budget_residual: colours \\beta as parameter, declared nowhere" in problems


def test_a_where_entry_must_be_used(knowledge_base):
    def declare_unused(strategy):
        strategy["where"].append({"symbol": r"\lambda", "means": "unused"})

    problems = _problems(knowledge_base, "budget_residual", declare_unused)
    assert "budget_residual: \\lambda is in no equation" in problems


def test_an_unsymbolised_strategy_colours_nothing(knowledge_base):
    def forget_symbols(strategy):
        for argument in symbols.arguments(strategy).values():
            argument.pop("symbol", None)

    problems = _problems(knowledge_base, "budget_residual", forget_symbols)
    assert problems == [
        "budget_residual: its equations colour symbols its contract does not name"
    ]


def test_dims_come_from_the_vocabulary_or_the_sizes(knowledge_base):
    def unknown_dims(strategy):
        strategy["contract"]["inputs"]["samples"]["dims"] = ["scene", "channel"]
        strategy["contract"]["outputs"]["amount"]["dims"] = ["{scene}"]

    problems = _problems(knowledge_base, "matched_filter", unknown_dims)
    assert "matched_filter: samples: dim 'scene' is not in the vocabulary" in problems
    assert "matched_filter: amount: give {scene} a size symbol in sizes" in problems


def test_every_dim_has_a_size_symbol(knowledge_base):
    dims = entries.by_part(knowledge_base, "dim")
    names = {dim["id"][4:] for dim in dims}
    assert {"cell", "obs", "channel"} <= names
    # an image or a point set is the carrier's to say, not a dim's
    assert "pixel" not in names
    assert all(dim.get("size") for dim in dims)


def test_the_jax_signature_types_the_contract(knowledge_base):
    def retype(strategy):
        code = strategy["notations"]["jax"]
        strategy["notations"]["jax"] = code.replace(
            'samples: Float[Array, "obs channel"]', 'samples: Float[Array, "obs"]'
        )

    problems = _problems(knowledge_base, "matched_filter", retype)
    assert problems == [
        'matched_filter: jax types samples Float[Array, "obs"], '
        'not Float[Array, "obs channel"]'
    ]


def test_a_carrier_is_typed_by_its_own_dims(knowledge_base):
    flux = knowledge_base["ime_flux"]
    column = flux["contract"]["inputs"]["column_mass"]
    assert symbols.annotation(knowledge_base, column) == 'GeoArray["y x"]'
    assert 'column_mass: GeoArray["y x"]' in flux["notations"]["jax"]


def test_the_rust_form_takes_the_inputs_in_order(knowledge_base):
    def swap(strategy):
        code = strategy["notations"]["rust"]
        strategy["notations"]["rust"] = code.replace(
            "(storage_change: f64, terms: ArrayView1<f64>)",
            "(terms: ArrayView1<f64>, storage_change: f64)",
        )

    problems = _problems(knowledge_base, "budget_residual", swap)
    assert problems == [
        "budget_residual: its rust form takes ['terms', 'storage_change'], "
        "not ['storage_change', 'terms']"
    ]


def test_a_table_method_names_every_column(knowledge_base):
    grouped = knowledge_base["group_by_aggregate"]
    assert symbols.table_annotation(grouped, "rows") == (
        'Table["element", key: Any, values: Float64]'
    )

    def drop_alias(strategy):
        code = strategy["notations"]["polars"]
        strategy["notations"]["polars"] = code.replace('.alias("reduced")', "")

    problems = _problems(knowledge_base, "group_by_aggregate", drop_alias)
    assert problems == ["group_by_aggregate: its polars form names no reduced"]


def test_the_lexicon_colours_each_role(knowledge_base):
    page = (Path(symbols.__file__).parent / "lexicon.html").read_text()
    # a single # would be read by KaTeX as the macro's argument
    for macro in symbols.ROLE_MACROS.values():
        assert f'"\\\\{macro}": "\\\\textcolor{{##' in page


def test_a_meaning_is_written_in_words(knowledge_base):
    def tex_meaning(strategy):
        strategy["where"][0]["means"] = r"the region \mathcal{R}"

    problems = _problems(knowledge_base, "budget_residual", tex_meaning)
    assert "budget_residual: say what \\mathcal{R} means in words, not TeX" in problems


def test_each_carrier_maps_the_maths_dims_to_its_own_axes(knowledge_base):
    maps = {
        carrier["id"][8:]: carrier["maps"]
        for carrier in entries.by_part(knowledge_base, "carrier")
    }
    # observed pixels sit on the grid in a GeoArray and in sensor geometry in a GeoSwath
    assert maps["geoarray"]["obs"] == "y x" and maps["geoswath"]["obs"] == "row col"
    assert maps["geopoints"]["obs"] == "obs" and maps["cfield"]["cell"] == "y x"
    for carrier in entries.by_part(knowledge_base, "carrier"):
        assert symbols.check_carrier(knowledge_base, carrier) == []


def test_a_missing_form_says_why(knowledge_base):
    segmentation = knowledge_base["learned_segmentation"]
    assert "rust" not in segmentation["notations"]
    assert "trained network" in segmentation["absent"]["rust"]

    def no_reason(strategy):
        strategy["absent"]["rust"] = ""

    problems = _problems(knowledge_base, "learned_segmentation", no_reason)
    assert problems == ["learned_segmentation: say why there is no rust form"]


def test_settings_follow_the_inputs(knowledge_base):
    # band_ratio_index takes its two channels as settings, after the samples
    ratio = knowledge_base["band_ratio_index"]
    assert symbols.rust_arguments(ratio["notations"]["rust"]) == [
        "samples",
        "absorbing",
        "reference",
    ]
    assert symbols.check(knowledge_base, ratio) == []


def test_an_input_and_an_output_may_share_a_name(knowledge_base):
    scale = knowledge_base["scale_by_constant"]
    roles = [row["role"] for row in symbols.describe(knowledge_base, scale)["rows"]]
    assert roles[:2] == ["input", "parameter"] and "output" in roles


def test_a_family_of_symbols_is_declared_once(knowledge_base):
    mixture = knowledge_base["split_based_mixture"]
    families = {entry["symbol"] for entry in mixture["where"] if entry.get("index")}
    assert {"\\mu_k", "\\mu_{t,k}"} <= families
    assert symbols.check(knowledge_base, mixture) == []

    def no_family(strategy):
        for entry in strategy["where"]:
            entry.pop("index", None)

    problems = _problems(knowledge_base, "split_based_mixture", no_family)
    assert "split_based_mixture: colours \\mu_{t,1} as estimated, declared nowhere" in (
        problems
    )


def test_an_argument_element_may_stand_for_a_family(knowledge_base):
    adjoint = knowledge_base["adjoint_gradient"]
    assert adjoint["contract"]["inputs"]["trajectory"]["index"] == ["t"]
    assert symbols.check(knowledge_base, adjoint) == []

    def no_index(strategy):
        strategy["contract"]["inputs"]["trajectory"].pop("index")

    problems = _problems(knowledge_base, "adjoint_gradient", no_index)
    missing = "adjoint_gradient: colours \\vect{x}_0 as input, declared nowhere"
    assert missing in problems


def test_an_element_of_several_axes_is_variadic(knowledge_base):
    components = knowledge_base["connected_components"]
    above = components["contract"]["inputs"]["above"]
    assert symbols.annotation(knowledge_base, above) == 'Bool[Array, "*element"]'
    assert symbols.check(knowledge_base, components) == []

    def many_on_a_fixed_dim(strategy):
        strategy["contract"]["inputs"]["above"]["dims"] = ["cell"]

    problems = _problems(knowledge_base, "connected_components", many_on_a_fixed_dim)
    assert (
        "connected_components: above: many applies only to a dim the clause binds"
        in problems
    )


def test_a_complex_output_is_typed_as_complex(knowledge_base):
    transform = knowledge_base["fast_fourier_transform"]
    coefficients = transform["contract"]["outputs"]["coefficients"]
    assert symbols.annotation(knowledge_base, coefficients) == (
        'Complex[Array, "frequency"]'
    )
    assert symbols.check(knowledge_base, transform) == []
