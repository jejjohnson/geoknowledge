"""The station sentences of the toy model path: which method each selects, and what the
methods beside it lack."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, feasible_plans, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "intervals_around_next_day_temperature": ("split_conformal_interval",),
    "forecast_next_day_temperature": ("multilayer_perceptron_regression",),
    "fit_hottest_day_of_the_year": ("maximum_likelihood",),
    "chance_of_a_hot_year": (
        "empirical_quantile",
        "exceeds_reference",
        "runs_declustering",
        "maximum_likelihood",
        "gpd_poisson_return_period",
    ),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize("name", BEST)
def test_the_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == BEST[name]


def test_rain_has_two_plans_that_answer_it(knowledge_base):
    sentence = knowledge_base["chance_of_rain_tomorrow"]
    assert validate.check_parse(knowledge_base, sentence, sentence["parses"][0]) == []
    plans = feasible_plans(knowledge_base, sentence)
    assert set(plans) == {("binned_detection_fraction",), ("logistic_regression",)}


@pytest.mark.parametrize(
    ("name", "clause", "strategy"),
    [
        (
            "intervals_around_next_day_temperature",
            "interval_around_next_day",
            "split_conformal_interval",
        ),
        (
            "forecast_next_day_temperature",
            "learn_next_day_from_past_week",
            "multilayer_perceptron_regression",
        ),
    ],
)
def test_both_need_the_later_days_to_be_like_the_earlier(
    knowledge_base, name, clause, strategy
):
    sentence = copy.deepcopy(knowledge_base[name])
    del sentence["declares"]["exchangeable"]
    assert clause_verdicts(knowledge_base, sentence, clause)[strategy] == "undetermined"


def test_l_moments_have_no_place_for_the_warming(knowledge_base):
    sentence = knowledge_base["fit_hottest_day_of_the_year"]
    clause = "fit_hottest_day_against_warming"
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert verdicts["l_moments_fit"] == "wrong_answer"


def test_a_likelihood_fit_needs_enough_peaks_for_its_error(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["chance_of_a_hot_year"])
    sentence["declares"]["asymptotic_regime"] = False
    verdicts = clause_verdicts(knowledge_base, sentence, "fit_threshold_excesses")
    assert verdicts["maximum_likelihood"] == "wrong_answer"


def test_each_record_is_costed_at_its_own_days(knowledge_base):
    def seconds(name: str) -> float:
        judged = selection.select_clause(
            knowledge_base, knowledge_base[name], knowledge_base["mark_exceedances"]
        )
        (admitted,) = [v for v in judged if v.strategy == "exceeds_reference"]
        return admitted.time_seconds

    # 80 years of days against 40, for a step that reads each day once
    ratio = seconds("chance_of_a_hot_year") / seconds("estimate_heat_return_period")
    assert ratio == pytest.approx(29000 / 14610)


def test_a_run_of_one_step_shows_beside_the_whole_plan(knowledge_base):
    bench = evidence.load(ROOT.parent / "evidence")
    name = "chance_of_a_hot_year"
    (line,) = selection.caveats(knowledge_base, knowledge_base[name], BEST[name], bench)
    assert line.startswith(
        "bench, madrid_hot_years_v1 (real truth rung), testing runs_declustering: "
        "skill -0.30 (baseline)"
    )
    without = tuple(step for step in BEST[name] if step != "runs_declustering")
    assert selection.caveats(knowledge_base, knowledge_base[name], without, bench) == ()
