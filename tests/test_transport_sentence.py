"""The Florida Current sentences: a daily record filled with an error for every day, and
followed to say what to expect in the days ahead."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
CLAUSE = "fill_transport_gaps"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_the_sentence_joins_and_selects_the_smoother(knowledge_base):
    sentence = knowledge_base["fill_florida_current_gaps"]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == ("kalman_smoother",)


def test_a_straight_line_states_no_error(knowledge_base):
    sentence = knowledge_base["fill_florida_current_gaps"]
    verdicts = clause_verdicts(knowledge_base, sentence, CLAUSE)
    assert verdicts["linear_interpolation"] == "wrong_answer"


def test_the_smoother_needs_its_covariance(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["fill_florida_current_gaps"])
    del sentence["declares"]["prior_covariance_declared"]
    verdicts = clause_verdicts(knowledge_base, sentence, CLAUSE)
    assert verdicts["kalman_smoother"] == "undetermined"


def test_the_days_ahead_come_from_an_average_that_forgets(knowledge_base):
    sentence = knowledge_base["florida_current_in_the_days_ahead"]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == ("exponential_smoothing",)
    # a filter that keeps the middle value does not weigh the readings by their age
    verdicts = clause_verdicts(knowledge_base, sentence, "follow_transport")
    assert verdicts["median_filter"] == "wrong_answer"


def test_the_days_ahead_show_what_the_bench_found(knowledge_base):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base["florida_current_in_the_days_ahead"]
    plan = ("exponential_smoothing",)
    (line,) = selection.caveats(knowledge_base, sentence, plan, bench)
    assert line.startswith("bench, florida_current_days_ahead_v1 (real truth rung)")
    assert "-0.23 (against_a_fading_departure)" in line
