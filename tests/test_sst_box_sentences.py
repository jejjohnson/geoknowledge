"""The temperature box sentences of the toy model path: which method each selects, and
what the rival beside it lacks."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "fill_a_cloudy_season_in_the_gulf_stream": "eof_reconstruction",
    "forecast_gulf_stream_temperature": "linear_inverse_model",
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


def test_a_line_in_time_is_not_the_best_estimate_under_a_cloud(knowledge_base):
    sentence = knowledge_base["fill_a_cloudy_season_in_the_gulf_stream"]
    verdicts = clause_verdicts(knowledge_base, sentence, "reconstruct_under_clouds")
    assert verdicts["linear_interpolation"] == "wrong_answer"


@pytest.mark.parametrize(
    ("name", "found"),
    [
        ("fill_a_cloudy_season_in_the_gulf_stream", "skill -1.21 (baseline)"),
        ("forecast_gulf_stream_temperature", "-0.10 (against_a_fading_departure)"),
    ],
)
def test_each_plan_shows_that_it_lost_on_the_bench(knowledge_base, name, found):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    (line,) = selection.caveats(knowledge_base, sentence, (BEST[name],), bench)
    assert line.startswith("bench, gulf_stream_")
    assert found in line
