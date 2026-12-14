"""The sentences read from the deep-learning best practices for oceanography
(Alvera-Azcárate et al. 2026): scores of a learned reconstruction and of an ensemble,
and the physics derived from a column and a flow."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "score_heatwave_days_of_a_reconstruction": ("equitable_threat_score",),
    "sst_patterns_of_a_reconstruction": ("structural_similarity_index",),
    "spread_of_an_ssh_ensemble": ("spread_skill_ratio",),
    "ranks_of_an_ssh_ensemble": ("rank_histogram",),
    "stratification_under_a_float": ("buoyancy_frequency_squared",),
    "mixed_layer_under_a_float": ("mixed_layer_depth_density_threshold",),
    "stretching_across_the_gulf_stream": ("finite_time_lyapunov_exponent",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _feasible(knowledge_base, sentence) -> list[tuple[str, ...]]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return [plan.strategies for plan in plans if plan.feasible]


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert _feasible(knowledge_base, sentence)[0] == PLANS[name]


def test_a_threat_score_without_chance_is_kept_for_rare_events(knowledge_base):
    # Heatwave days are common by construction, so CSI is refused; were they rare, it is
    # admitted beside ETS.
    sentence = copy.deepcopy(knowledge_base["score_heatwave_days_of_a_reconstruction"])
    assert ("critical_success_index",) not in _feasible(knowledge_base, sentence)
    sentence["declares"]["chance_agreement_negligible"] = True
    assert ("critical_success_index",) in _feasible(knowledge_base, sentence)


def test_a_column_without_salinity_falls_back_on_temperature(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["mixed_layer_under_a_float"])
    sentence["declares"]["salinity_measured"] = False
    plans = _feasible(knowledge_base, sentence)
    assert plans == [("mixed_layer_depth_temperature_threshold",)]


def test_every_new_principle_is_required_by_a_strategy(knowledge_base):
    required = {
        principle
        for entry in knowledge_base.values()
        if entry.get("part") == "strategy"
        for principle in entry.get("requires", [])
    }
    new = {
        "double_penalty",
        "regression_to_the_mean",
        "assimilated_data_not_independent",
        "train_inference_shift",
        "representativeness_error",
        "under_dispersion",
        "training_variability",
        "coupled_hyperparameters",
        "differencing_amplifies_noise",
    }
    assert new <= required
