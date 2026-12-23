"""The height and temperature box sentences of the toy model path: which method each
selects, and what the rival beside it lacks."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "temperature_carried_for_three_days": "semi_lagrangian_advection",
    "height_with_the_help_of_temperature": "eof_reconstruction",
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


def test_an_explicit_step_does_not_answer_six_hours_at_a_time(knowledge_base):
    sentence = knowledge_base["temperature_carried_for_three_days"]
    verdicts = clause_verdicts(knowledge_base, sentence, "carry_sst_three_days")
    assert verdicts["runge_kutta_step"] == "wrong_answer"


@pytest.mark.parametrize(
    ("name", "method", "scenario", "found"),
    [
        (
            "derive_geostrophic_currents",
            "f_plane_geostrophy",
            "currents_seen_by_buoys_v1",
            "-0.43 (height_of_ten_days_before)",
        ),
        (
            "temperature_carried_for_three_days",
            "semi_lagrangian_advection",
            "temperature_carried_three_days_v1",
            "0.06 (a_share_of_the_move)",
        ),
        (
            "height_with_the_help_of_temperature",
            "eof_reconstruction",
            "height_helped_by_temperature_v1",
            "-0.87 (against_a_line_in_time)",
        ),
    ],
)
def test_the_sentence_shows_what_the_bench_found(
    knowledge_base, name, method, scenario, found
):
    bench = evidence.load(ROOT.parent / "evidence")
    lines = selection.caveats(knowledge_base, knowledge_base[name], (method,), bench)
    (line,) = [line for line in lines if scenario in line]
    assert line.startswith(f"bench, {scenario} (real truth rung)")
    assert found in line
