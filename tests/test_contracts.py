"""Named contracts: shared inputs and outputs written once, read through the name."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import entries, thesaurus, validate
from geokb._src.errors import EntryError


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _named(knowledge_base: entries.KnowledgeBase) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for strategy in entries.by_part(knowledge_base, "strategy"):
        if strategy.get("named_contract"):
            found.setdefault(strategy["named_contract"], []).append(strategy["id"])
    return found


def test_every_named_contract_is_shared(knowledge_base):
    named = _named(knowledge_base)
    contracts = [entry["id"] for entry in entries.by_part(knowledge_base, "contract")]
    assert sorted(named) == sorted(contracts)
    assert all(len(strategies) >= 2 for strategies in named.values())
    # 38 contracts for 86 strategies when they were first named (#40); the flux
    # contract went inline when the mass-enhancement method stopped reading the wind
    # direction (#88)
    assert len(contracts) >= 37


def test_a_strategy_reads_its_named_contract(knowledge_base):
    period = knowledge_base["gev_return_period"]
    assert period["named_contract"] == "return_period_with_a_covariate"
    assert period["contract"] == knowledge_base["gpd_poisson_return_period"]["contract"]
    assert set(period["contract"]["inputs"]) == {"parameters", "level", "covariate"}


def test_strategies_with_one_named_contract_are_not_told_apart_by_it(knowledge_base):
    found = thesaurus.thesaurus(knowledge_base)
    for strategies in _named(knowledge_base).values():
        for strategy in strategies:
            relations = {
                neighbour.other: neighbour.relation
                for neighbour in found.get(strategy, [])
            }
            for other in strategies:
                assert relations.get(other) != "contract", (strategy, other)


def test_a_name_that_is_not_a_contract_is_refused(tmp_path):
    (tmp_path / "s.yaml").write_text(
        yaml.safe_dump([{"id": "s", "part": "strategy", "contract": "nowhere"}])
    )
    with pytest.raises(EntryError, match="'nowhere' is not a contract"):
        entries.load(tmp_path)


def test_a_contract_one_strategy_names_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["exact_distinct_count"]["named_contract"] = None
    problems = validate.validate(changed)
    assert (
        "distinct_count_of_values: a contract is named only when two strategies "
        "share it"
    ) in problems
    assert (
        "distinct_count_of_values: exact_distinct_count write it inline; name it"
    ) in problems


def test_two_strategies_with_the_same_inline_contract_are_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["epidemic_ensemble_forecast"]["named_contract"] = None
    changed["linear_inverse_model"]["named_contract"] = None
    changed["persistence_forecast"]["named_contract"] = None
    del changed["forecast_from_history"]
    problems = validate.validate(changed)
    assert (
        "epidemic_ensemble_forecast, linear_inverse_model, persistence_forecast: "
        "share a contract; name it once"
    ) in problems


def test_a_comma_in_an_unquoted_flow_mapping_is_refused(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["geometry"]["lines and polygons"] = None
    problems = validate.validate(changed)
    assert "geometry: 'lines and polygons' is a stray key: quote the text" in problems
