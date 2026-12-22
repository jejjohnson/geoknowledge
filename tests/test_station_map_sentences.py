"""The station map sentences of the toy model path: which method each selects, and what
the methods beside it lack."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "how_alike_are_nearby_stations": "empirical_variogram",
    "map_the_mean_daytime_high": "optimal_interpolation",
    "error_of_a_map_where_no_station_stands": "blocked_cross_validation",
    "yearly_rain_where_there_is_no_gauge": "gaussian_process_regression",
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize("name", BEST)
def test_the_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == (BEST[name],)


def test_distance_weights_are_not_the_best_linear_estimate(knowledge_base):
    sentence = knowledge_base["map_the_mean_daytime_high"]
    verdicts = clause_verdicts(knowledge_base, sentence, "map_mean_high")
    assert verdicts["inverse_distance_weighting"] == "wrong_answer"


@pytest.mark.parametrize(
    ("name", "clause", "declared"),
    [
        (
            "map_the_mean_daytime_high",
            "map_mean_high",
            "prior_covariance_declared",
        ),
        (
            "yearly_rain_where_there_is_no_gauge",
            "learn_yearly_rain_from_climate",
            "input_noise_negligible",
        ),
    ],
)
def test_the_kernel_methods_need_what_the_sentence_declares(
    knowledge_base, name, clause, declared
):
    sentence = copy.deepcopy(knowledge_base[name])
    del sentence["declares"][declared]
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts[BEST[name]] == "undetermined"


def test_a_random_holdout_does_not_answer_for_unseen_regions(knowledge_base):
    sentence = knowledge_base["error_of_a_map_where_no_station_stands"]
    clause = "score_mean_high_map_on_unseen_blocks"
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["random_holdout"] == "wrong_answer"


@pytest.mark.parametrize(
    ("name", "found"),
    [
        ("how_alike_are_nearby_stations", "skill 0.01 (against_likelihood)"),
        ("map_the_mean_daytime_high", "skill 0.54 (baseline)"),
        ("error_of_a_map_where_no_station_stands", "skill 0.05 (baseline)"),
        ("yearly_rain_where_there_is_no_gauge", "the 90% interval held 87%"),
    ],
)
def test_each_plan_shows_what_the_bench_found(knowledge_base, name, found):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    (line,) = selection.caveats(knowledge_base, sentence, (BEST[name],), bench)
    assert line.startswith("bench, spain_")
    assert found in line
