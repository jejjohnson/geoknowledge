"""The sentences whose methods the Gallery's figures show: rain, a cloudy pass."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, selection


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def _judge(knowledge_base, sentence, clause):
    verdicts, plans = selection.select_sentence(
        knowledge_base, knowledge_base[sentence]
    )
    judged = {
        verdict.strategy: verdict.verdict
        for clauses in verdicts.values()
        for verdict in clauses.get(clause, [])
    }
    return judged, [plan for plan in plans if plan.feasible]


def test_wet_or_dry_stations_need_an_approximate_posterior(knowledge_base):
    judged, plans = _judge(
        knowledge_base, "chance_of_rain_between_the_stations", "map_the_odds_of_rain"
    )
    admitted = {name for name, verdict in judged.items() if verdict == "admitted"}
    assert admitted == {"laplace_latent_field", "expectation_propagation"}
    # both answer; Laplace's method costs fewer passes over the stations
    assert "laplace_latent_field" in plans[0].strategies


def test_a_whole_cloudy_pass_is_too_large_for_a_dense_covariance(knowledge_base):
    judged, plans = _judge(
        knowledge_base, "fill_the_clouds_of_one_pass", "fill_one_pass_under_clouds"
    )
    assert judged["sparse_precision_mapping"] == "admitted"
    assert judged["optimal_interpolation"] == "infeasible"
    assert {name for plan in plans for name in plan.strategies} == {
        "sparse_precision_mapping"
    }
