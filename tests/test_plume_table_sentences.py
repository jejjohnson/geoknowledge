"""The sentences of the toy model path on the Permian plume tables: which method each
selects, and what the methods beside it lack."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"
BEST = {
    "which_plumes_are_the_same_leak": "density_clustering",
    "how_big_are_the_large_leaks": "maximum_likelihood",
    "will_the_leak_still_be_on": "logistic_regression",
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


def test_nearest_centres_do_not_link_plumes(knowledge_base):
    # k-means needs the number of sources, which is what is asked
    sentence = knowledge_base["which_plumes_are_the_same_leak"]
    verdicts = clause_verdicts(knowledge_base, sentence, "cluster_airborne_plumes")
    assert verdicts["k_means"] == "wrong_answer"


def test_l_moments_need_leaks_that_do_not_change(knowledge_base):
    # the L-moment fit joins only once somebody says the leaks are of one distribution
    sentence = copy.deepcopy(knowledge_base["how_big_are_the_large_leaks"])
    clause = "fit_large_leaks"
    before = clause_verdicts(knowledge_base, sentence, clause)
    assert before["l_moments_fit"] == "undetermined"
    sentence["declares"] = {"stationary": True}
    after = clause_verdicts(knowledge_base, sentence, clause)
    assert after["l_moments_fit"] != "undetermined"


def test_the_on_off_chain_needs_waits_that_start_at_a_sighting(knowledge_base):
    # equal bins of the wait, from minutes to weeks, are not known to be filled
    sentence = copy.deepcopy(knowledge_base["will_the_leak_still_be_on"])
    clause = "chance_seen_again_by_wait"
    before = clause_verdicts(knowledge_base, sentence, clause)
    assert before["two_state_markov_chain"] == "admitted"
    assert before["binned_detection_fraction"] == "undetermined"
    sentence["declares"] = {"waits_from_a_yes": False}
    after = clause_verdicts(knowledge_base, sentence, clause)
    assert after["two_state_markov_chain"] == "wrong_answer"
    assert after["logistic_regression"] == "admitted"


@pytest.mark.parametrize(
    ("name", "found"),
    [
        ("which_plumes_are_the_same_leak", "-2.54 (radius_of_a_satellite)"),
        ("how_big_are_the_large_leaks", "0.07 (against_a_light_tail)"),
    ],
)
def test_each_plan_shows_what_the_bench_found(knowledge_base, name, found):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base[name]
    lines = selection.caveats(knowledge_base, sentence, (BEST[name],), bench)
    assert any(line.startswith("bench, ") and found in line for line in lines)


def test_the_on_off_plan_shows_that_its_own_record_beats_it(knowledge_base):
    bench = evidence.load(ROOT.parent / "evidence")
    sentence = knowledge_base["will_the_leak_still_be_on"]
    plan = ("two_state_markov_chain",)
    lines = selection.caveats(knowledge_base, sentence, plan, bench)
    assert any("-0.03 (against_its_own_record)" in line for line in lines)
