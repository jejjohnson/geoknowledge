"""Intake: from a request's words to the entries it points at, by a fixed rule."""

from __future__ import annotations

import copy
import random
from pathlib import Path

import pytest

from geokb._src import check, entries, lookup, selection
from tests.helpers import asked


REPOSITORY = Path(__file__).resolve().parent.parent
# Clause recall of lookup at 10, measured on 12 Dec 2026 over the 132 sentences (164 of
# 184 clauses, with stems and filler words dropped; 159 of 182 before). It is a floor: a
# change to lookup may raise it, never lower it.
CLAUSE_RECALL_FLOOR = 164 / 184


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def plans_of(knowledge_base):
    sentences = entries.by_part(knowledge_base, "sentence")
    return {
        sentence["id"]: [
            (plan.parse, plan.strategies, plan.feasible)
            for plan in selection.select_sentence(knowledge_base, sentence)[1]
        ]
        for sentence in sentences
    }


def test_the_order_entries_load_in_changes_no_plan(knowledge_base):
    # Three shuffles of the loading order; each must give every sentence the same
    # plans in the same order, ties included.
    expected = plans_of(knowledge_base)
    for seed in range(3):
        shuffled = list(knowledge_base.items())
        random.Random(seed).shuffle(shuffled)
        assert plans_of(dict(shuffled)) == expected


def test_lookup_gives_the_same_hits_every_time(knowledge_base):
    request = "how much methane is leaking from the plume and is it getting worse"
    first = lookup.lookup(knowledge_base, request)
    assert first
    assert lookup.lookup(knowledge_base, request) == first
    keys = [(-hit.score, hit.id) for hit in first]
    assert keys == sorted(keys)


def test_a_named_word_outweighs_a_described_one():
    knowledge_base = {
        "kriging": {"id": "kriging", "part": "strategy", "summary": "a map"},
        "mapping": {"id": "mapping", "part": "strategy", "summary": "kriging"},
        "other": {"id": "other", "part": "strategy", "summary": "nothing"},
    }
    hits = lookup.lookup(knowledge_base, "kriging")
    assert [hit.id for hit in hits] == ["kriging", "mapping"]
    assert hits[0].score == pytest.approx(2 * hits[1].score)


def test_a_part_restricts_the_search(knowledge_base):
    hits = lookup.lookup(knowledge_base, "methane plume flux", ("clause",))
    assert hits
    assert {hit.part for hit in hits} == {"clause"}


def test_lookup_finds_its_sentences_clauses_at_least_as_well_as_before(
    knowledge_base,
):
    recall = lookup.clause_recall(knowledge_base, limit=10)
    assert recall >= CLAUSE_RECALL_FLOOR


# --- checking a candidate ---


@pytest.fixture(scope="module")
def flux(knowledge_base) -> dict:
    """The methane flux sentence, as an agent would write it outside kb/."""
    found = {c["id"]: c for c in check.candidates(knowledge_base)}
    return found["estimate_methane_flux"]


def test_every_sentence_of_the_knowledge_base_passes_as_a_candidate(knowledge_base):
    for candidate in check.candidates(knowledge_base):
        outcome = check.check(knowledge_base, candidate)
        assert outcome.passes, (candidate["id"], asked(outcome))


def test_the_same_candidate_gives_the_same_questions_and_plans(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    del candidate["declares"]["linear_regime"]
    first = check.check(knowledge_base, candidate)
    assert check.check(knowledge_base, copy.deepcopy(candidate)) == first


def test_a_missing_field_is_asked_for_and_stops_the_check(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    del candidate["platform"]
    outcome = check.check(knowledge_base, candidate)
    assert asked(outcome) == [("missing", "platform")]
    assert outcome.plans == ()


def test_an_unknown_clause_is_offered_the_closest_ones(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    candidate["parses"][0]["clauses"][0] = "retrieve_methane_column"
    outcome = check.check(knowledge_base, candidate)
    assert asked(outcome) == [("unknown", "retrieve_methane_column")]
    assert "`retrieve_column`" in outcome.questions[0].text


def test_a_replaced_clause_is_refused_and_its_successor_named(knowledge_base, flux):
    replaced = {**knowledge_base["retrieve_column"], "replaced_by": "newer_retrieval"}
    newer = {**knowledge_base["retrieve_column"], "id": "newer_retrieval"}
    trial = {
        **knowledge_base,
        "retrieve_column": replaced,
        "newer_retrieval": newer,
    }
    outcome = check.check(trial, flux)
    assert outcome.plans == ()
    said = [question.text for question in outcome.questions]
    assert any("retrieve_column, replaced by newer_retrieval" in text for text in said)


def test_a_broken_join_names_the_clause_that_would_join_it(knowledge_base, flux):
    # The design doc's first parse of the flux sentence: no unit conversion.
    candidate = copy.deepcopy(flux)
    candidate["parses"] = [
        {"id": "guess", "clauses": ["retrieve_column", "mask_plume", "quantify_flux"]}
    ]
    outcome = check.check(knowledge_base, candidate)
    assert asked(outcome) == [("join", "mask_plume")]
    assert "`convert_column_units` would join them" in outcome.questions[0].text


def test_a_given_the_request_lacks_is_asked_for(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    del candidate["given"]["wind_estimate"]
    outcome = check.check(knowledge_base, candidate)
    assert asked(outcome) == [("given", "wind_estimate")]


def test_a_needed_fact_set_aside_is_asked_about(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    candidate["residue"] = [*candidate["residue"], "wind_speed"]
    outcome = check.check(knowledge_base, candidate)
    assert asked(outcome) == [("dropped", "wind_speed")]


def test_a_last_clause_that_answers_another_question_is_asked_about(
    knowledge_base, flux
):
    candidate = copy.deepcopy(flux)
    candidate["question"] = {**candidate["question"], "kind": "boolean"}
    outcome = check.check(knowledge_base, candidate)
    assert ("answer", "quantify_flux") in asked(outcome)


def test_an_undeclared_fact_a_method_needs_is_asked_about(knowledge_base, flux):
    # Without linear_regime no retrieval is admitted, so the question blocks.
    candidate = copy.deepcopy(flux)
    del candidate["declares"]["linear_regime"]
    outcome = check.check(knowledge_base, candidate)
    assert ("property", "linear_regime") in asked(outcome)
    assert not outcome.passes


def test_a_budget_no_method_meets_is_asked_about(knowledge_base, flux):
    candidate = copy.deepcopy(flux)
    candidate["budgets"] = {**candidate["budgets"], "time_seconds": 1e-6}
    outcome = check.check(knowledge_base, candidate)
    assert ("budget", "retrieve_column") in asked(outcome)


def test_what_the_parse_set_aside_is_a_note_not_a_block(knowledge_base, flux):
    outcome = check.check(knowledge_base, flux)
    assert outcome.passes
    assert ("residue", "surface_type") in asked(outcome, blocking=False)


@pytest.mark.parametrize(
    ("sentence", "fact"),
    [
        ("invert_basin_emissions", "wind_direction_known"),
        ("estimate_sea_level_trend", "input_noise_negligible"),
    ],
)
def test_a_fact_only_an_unbound_method_waits_on_is_not_asked(
    knowledge_base, sentence, fact
):
    # The clause cannot bind the method, so no answer could make it chosen (#82).
    outcome = check.check(knowledge_base, knowledge_base[sentence])
    asked_about = asked(outcome) + asked(outcome, blocking=False)
    assert ("property", fact) not in asked_about
