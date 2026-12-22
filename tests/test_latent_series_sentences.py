"""Four ocean sentences on a function that is not seen directly, each with a method from
the papers of Särkkä's group beside the rival it was tested against in geobench."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CHOSEN = {
    "truth_run_of_a_chaotic_model": "runge_kutta_step",
    "hidden_bloom_from_cell_counts": "hamiltonian_path_sampler",
    "smooth_a_fast_thermistor": "kalman_smoother",
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _plans(knowledge_base: entries.KnowledgeBase, name: str) -> dict[str, bool]:
    _, plans = selection.select_sentence(knowledge_base, knowledge_base[name])
    return {plan.strategies[0]: plan.feasible for plan in plans}


@pytest.mark.parametrize("name", [*CHOSEN, "features_of_a_repeated_track"])
def test_every_sentence_joins(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


@pytest.mark.parametrize(("name", "strategy"), CHOSEN.items())
def test_the_rival_that_won_the_bench_is_chosen(knowledge_base, name, strategy):
    assert first_feasible(knowledge_base, knowledge_base[name]) == (strategy,)


def test_bayesian_quadrature_misses_the_error_the_other_features_meet(knowledge_base):
    assert _plans(knowledge_base, "features_of_a_repeated_track") == {
        "hilbert_space_features": True,
        "midpoint_fourier_features": True,
        "bayesian_fourier_features": False,
    }


def test_a_looser_error_lets_bayesian_quadrature_in(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["features_of_a_repeated_track"])
    sentence["budgets"]["relative_tolerance"] = 0.05
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert all(plan.feasible for plan in plans)


def test_solving_every_step_at_once_needs_trajectories_that_converge(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["truth_run_of_a_chaotic_model"])
    clause = "step_convection_model"
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["parallel_newton_integration"] == "wrong_answer"
    sentence["declares"]["nearby_trajectories_converge"] = True
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["parallel_newton_integration"] == "admitted"


def test_the_slower_sampler_stays_a_choice(knowledge_base):
    assert _plans(knowledge_base, "hidden_bloom_from_cell_counts") == {
        "hamiltonian_path_sampler": True,
        "auxiliary_kalman_sampler": True,
    }


def test_a_sparse_record_is_not_one_signal(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["smooth_a_fast_thermistor"])
    clause = "estimate_thermistor_temperature"
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["continuous_time_smoother"] == "admitted"
    sentence["declares"]["near_continuous_record"] = False
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["continuous_time_smoother"] == "wrong_answer"
    assert verdicts["kalman_smoother"] == "admitted"
