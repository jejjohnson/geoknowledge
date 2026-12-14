"""Near misses: readings stored on a sentence beside the parses, each dropping or
changing a field, each of which the check must keep asking about."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import check, entries, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _with_misses(knowledge_base):
    return [
        sentence
        for sentence in entries.by_part(knowledge_base, "sentence")
        if sentence.get("near_misses")
    ]


def test_the_intake_misses_are_on_their_sentences(knowledge_base):
    # Fourteen misses, from the eight intake cases, moved onto eight sentences.
    sentences = _with_misses(knowledge_base)
    assert len(sentences) == 8
    assert sum(len(sentence["near_misses"]) for sentence in sentences) == 14


def test_every_stored_near_miss_keeps_raising_its_question(knowledge_base):
    for sentence in _with_misses(knowledge_base):
        candidate = {k: v for k, v in sentence.items() if k != "_file"}
        for miss in sentence["near_misses"]:
            outcome = check.check(
                knowledge_base, check.apply_near_miss(candidate, miss)
            )
            asked = [[q.kind, q.subject] for q in outcome.questions if q.blocking]
            assert not outcome.passes, (sentence["id"], miss["why"])
            assert miss["asks"] in asked, (sentence["id"], miss["why"], asked)


def test_a_miss_that_removes_what_the_sentence_lacks_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["estimate_methane_flux"]
    sentence["near_misses"][1]["remove"] = ["given.no_such_noun"]
    problems = validate.validate(changed)
    assert any("removes 'given.no_such_noun'" in problem for problem in problems)


def test_a_miss_without_its_question_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    del changed["estimate_methane_flux"]["near_misses"][1]["asks"]
    problems = validate.validate(changed)
    assert any("must ask [kind, subject]" in problem for problem in problems)
