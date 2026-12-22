"""The sentence of the toy model path on one Argo float's salinity: which method it
selects, and what the methods beside it lack."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
NAME = "salinity_where_the_float_lost_its_sensor"
CLAUSE = "learn_salinity_from_temperature"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_the_sentence_joins_and_selects_its_plan(knowledge_base):
    sentence = knowledge_base[NAME]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert first_feasible(knowledge_base, sentence) == ("gaussian_process_regression",)


def test_the_process_needs_a_temperature_taken_as_exact(knowledge_base):
    sentence = copy.deepcopy(knowledge_base[NAME])
    del sentence["declares"]["input_noise_negligible"]
    verdicts = clause_verdicts(knowledge_base, sentence, CLAUSE)
    assert verdicts["gaussian_process_regression"] == "undetermined"


def test_least_squares_gives_no_interval_for_readings_that_are_alike(knowledge_base):
    # the readings of one profile share their errors, which nothing here denies
    verdicts = clause_verdicts(knowledge_base, knowledge_base[NAME], CLAUSE)
    assert verdicts["ordinary_least_squares"] == "undetermined"


@pytest.mark.parametrize(
    ("name", "strategy", "found"),
    [
        (
            "argo_profile_at_every_metre",
            "cubic_spline_interpolation",
            "0.23 (ten_levels)",
        ),
        (NAME, "gaussian_process_regression", "skill -0.96 (baseline)"),
    ],
)
def test_each_plan_shows_what_the_bench_found(knowledge_base, name, strategy, found):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    (line,) = selection.caveats(knowledge_base, sentence, (strategy,), bench)
    assert line.startswith("bench, argo_")
    assert found in line
