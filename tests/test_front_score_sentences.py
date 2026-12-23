"""The sentences of the scoring pilot (docs/method_loop/scoring_pilot.md): where a front
is, how sharp it is, and whether a win is luck."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import feasible_plans


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "gulf_stream_front_in_its_place": ("front_displacement",),
    "gulf_stream_front_kept_sharp": ("sharpness_ratio",),
    "is_this_win_real": ("gain_beyond_spread",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize("name", PLANS)
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert feasible_plans(knowledge_base, sentence) == [PLANS[name]]


@pytest.mark.parametrize("name", PLANS)
def test_each_plan_shows_what_the_pilot_found(knowledge_base, name):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    (line,) = selection.caveats(knowledge_base, sentence, PLANS[name], bench)
    assert line.startswith("bench, ")
    assert "as expected" not in line


def test_squared_error_warns_of_blur_and_is_still_accepted(knowledge_base):
    # The warning is advice: no score is refused because of the question it is asked.
    assert "double_penalty" in knowledge_base["mse_skill_score"]["requires"]
    sentence = knowledge_base["forecast_sea_level_anomaly"]
    plans = feasible_plans(knowledge_base, sentence)
    assert ("linear_inverse_model", "mse_skill_score") in plans
