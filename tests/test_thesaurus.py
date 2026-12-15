"""The Thesaurus, checked against the moods, the contracts and the filed rival pairs."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import entries, thesaurus
from tests.helpers import clause_verdicts


ROOT = Path(__file__).resolve().parents[1]
RIVALS = Path(__file__).with_name("unseparated_rivals.yaml")
UNGROUNDED = Path(__file__).with_name("ungrounded_claims.yaml")


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def filed():
    return yaml.safe_load(RIVALS.read_text(encoding="utf-8"))


def test_every_unseparated_pair_is_filed_and_every_filed_pair_is_unseparated(
    knowledge_base, filed
):
    found = {tuple(pair) for pair in thesaurus.unseparated(knowledge_base)}
    listed = [
        tuple(sorted(pair)) for pair in filed["trade_offs"] + filed["to_separate"]
    ]
    assert len(listed) == len(set(listed))
    assert found == set(listed)


def test_a_trade_off_rests_on_grounded_claims_or_known_ones(knowledge_base, filed):
    known = set(yaml.safe_load(UNGROUNDED.read_text())["ungrounded"])
    for pair in filed["trade_offs"]:
        for name in pair:
            costs = knowledge_base[name]["costs"]
            assert costs, name
            for criterion, cost in costs.items():
                basis = cost.get("basis", "not said")
                if basis in ("illustrative", "not said"):
                    assert f"{name}.{criterion}" in known, (name, criterion)


def test_one_method_at_two_scales_is_a_scale_neighbour(knowledge_base):
    found = {n.other: n for n in thesaurus.neighbours(knowledge_base, "sample_mean")}
    assert found["distributed_mean"].relation == "scale"
    pairs = thesaurus.unseparated(knowledge_base)
    assert ("distributed_mean", "sample_mean") not in pairs


def test_a_minimal_pair_names_the_precondition(knowledge_base):
    found = {n.other: n for n in thesaurus.neighbours(knowledge_base, "cohens_kappa")}
    pair = found["percent_agreement"]
    assert pair.relation == "minimal_pair"
    assert pair.differs_on == ("chance_agreement_negligible",)


def test_neighbours_are_symmetric(knowledge_base):
    found = thesaurus.thesaurus(knowledge_base)
    for name, neighbours in found.items():
        for neighbour in neighbours:
            back = {n.other: n.relation for n in found[neighbour.other]}
            assert back[name] == neighbour.relation, (name, neighbour.other)


def test_rivals_share_a_mood_and_near_rivals_do_not(knowledge_base):
    strategies = {s["id"]: s for s in entries.by_part(knowledge_base, "strategy")}

    def keys(name):
        return {
            (strategies[name]["verb"], m["question"], m.get("requirement", ""))
            for m in strategies[name].get("satisfies", [])
        }

    rival = {"minimal_pair", "preconditions", "contract", "unseparated"}
    for name, neighbours in thesaurus.thesaurus(knowledge_base).items():
        for neighbour in neighbours:
            shared = keys(name) & keys(neighbour.other)
            if neighbour.relation in rival:
                assert shared, (name, neighbour.other)
            if neighbour.relation == "near_rival":
                assert not shared, (name, neighbour.other)


@pytest.mark.parametrize(
    ("sentence", "clause", "budget", "kept", "dropped"),
    [
        (
            "detect_methane_plume",
            "detect_plume",
            {"smallest_detectable": 55},
            "connected_excess_test",
            "peak_exceedance_test",
        ),
        (
            "fit_many_stations_together",
            "fit_hierarchical_gev",
            {"approximation": 0},
            "posterior_sampling",
            "variational_inference",
        ),
    ],
)
def test_a_quality_budget_separates_a_trade_off(
    knowledge_base, sentence, clause, budget, kept, dropped
):
    # without the budget both are admitted; with it, only one is
    found = clause_verdicts(knowledge_base, knowledge_base[sentence], clause)
    assert found[kept] == found[dropped] == "admitted"
    budgeted = copy.deepcopy(knowledge_base[sentence])
    budgeted["budgets"] = {**budgeted.get("budgets", {}), **budget}
    found = clause_verdicts(knowledge_base, budgeted, clause)
    assert found[kept] == "admitted"
    assert found[dropped] == "infeasible"
