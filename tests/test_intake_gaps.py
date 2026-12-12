"""The two intake gaps, filled from the papers that attest them: how much a set of
variables share (Laparra et al., 2020) and a backscattering profile learned from the
surface and the physics (Sauzède et al., 2016, 2020)."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "shared_information_at_a_mooring": ("rbig_total_correlation",),
    "particle_backscatter_profiles_from_floats": ("multilayer_perceptron_regression",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


def _first_feasible(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return next(plan.strategies for plan in plans if plan.feasible)


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert _first_feasible(knowledge_base, sentence) == PLANS[name]


def test_a_joint_histogram_of_twenty_variables_does_not_fit(knowledge_base):
    # B^D = 10^20 cells: over the budget and over any workstation's memory.
    verdicts = _verdicts(
        knowledge_base,
        knowledge_base["shared_information_at_a_mooring"],
        "estimate_shared_information",
    )
    assert verdicts["histogram_total_correlation"] == "infeasible"
    assert verdicts["rbig_total_correlation"] == "admitted"


def test_the_gaussian_estimate_waits_on_whether_the_data_are_gaussian(knowledge_base):
    sentence = knowledge_base["shared_information_at_a_mooring"]
    clause = "estimate_shared_information"
    verdicts = _verdicts(knowledge_base, sentence, clause)
    assert verdicts["gaussian_total_correlation"] == "undetermined"
    # Declared jointly Gaussian, the closed form is admitted and is the cheaper plan.
    gaussian = copy.deepcopy(sentence)
    gaussian["declares"] = {"jointly_gaussian": True}
    assert _first_feasible(knowledge_base, gaussian) == ("gaussian_total_correlation",)
    # Declared not Gaussian, it gives the wrong answer.
    other = copy.deepcopy(sentence)
    other["declares"] = {"jointly_gaussian": False}
    assert _verdicts(knowledge_base, other, clause)["gaussian_total_correlation"] == (
        "wrong_answer"
    )


def test_a_network_holds_only_where_new_floats_are_like_the_trained_ones(
    knowledge_base,
):
    stored = knowledge_base["particle_backscatter_profiles_from_floats"]
    sentence = copy.deepcopy(stored)
    sentence["declares"] = {}
    verdicts = _verdicts(knowledge_base, sentence, "learn_profile_from_surface")
    assert verdicts["multilayer_perceptron_regression"] == "undetermined"
