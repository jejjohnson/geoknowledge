"""Intake: from a request's words to the entries it points at, by a fixed rule."""

from __future__ import annotations

import random
from pathlib import Path

import pytest

from geokb._src import entries, lookup, selection


REPOSITORY = Path(__file__).resolve().parent.parent
# Clause recall of lookup at 10, measured on 12 Dec 2026 over the 130 sentences (159 of
# 182 clauses). It is a floor: a change to lookup may raise it, never lower it.
CLAUSE_RECALL_FLOOR = 159 / 182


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
