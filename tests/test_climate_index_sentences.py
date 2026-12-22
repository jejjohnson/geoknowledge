"""The climate index sentences of the toy model path: which method each selects."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "forecast_climate_indices_together": "linear_inverse_model",
    "how_much_el_nino_warms_the_globe": "ordinary_least_squares",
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


def test_a_curve_through_the_months_does_not_give_the_response(knowledge_base):
    sentence = knowledge_base["how_much_el_nino_warms_the_globe"]
    verdicts = clause_verdicts(knowledge_base, sentence, "fit_warming_and_el_nino")
    assert verdicts["gaussian_process_regression"] == "wrong_answer"


@pytest.mark.parametrize(
    ("name", "found"),
    [
        ("forecast_climate_indices_together", "-0.15 (against_a_fading_departure)"),
        ("how_much_el_nino_warms_the_globe", "the 90% interval held 86%"),
    ],
)
def test_each_plan_shows_what_the_bench_found(knowledge_base, name, found):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    (line,) = selection.caveats(knowledge_base, sentence, (BEST[name],), bench)
    assert line.startswith("bench, ")
    assert found in line
