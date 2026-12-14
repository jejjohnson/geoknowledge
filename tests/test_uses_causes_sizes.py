"""Uses with their roles and parses as trees (F3), a cause on every verdict (F4), and
every cost symbol sized (F11), from the browsing-views design."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
CAUSES = {"mood", "precondition", "undeclared", "binding", "budget"}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.fixture(scope="module")
def verdicts(knowledge_base):
    judged = []
    for sentence in entries.by_part(knowledge_base, "sentence"):
        by_parse, _ = selection.select_sentence(knowledge_base, sentence)
        for clauses in by_parse.values():
            for clause_verdicts in clauses.values():
                judged += clause_verdicts
    return judged


def test_every_role_is_a_known_one(knowledge_base):
    roles = {
        role for entry in knowledge_base.values() for _, role in validate.uses(entry)
    }
    assert roles <= set(validate.ROLES)


def test_a_sentence_s_declared_properties_are_among_its_uses(knowledge_base):
    for sentence in entries.by_part(knowledge_base, "sentence"):
        declared = {
            name for name, role in validate.uses(sentence) if role == "declares"
        }
        assert declared == set(sentence.get("declares", {})), sentence["id"]


def test_references_are_the_uses_but_declarations_and_asks(knowledge_base):
    for entry in knowledge_base.values():
        kept = [
            name
            for name, role in validate.uses(entry)
            if role not in ("declares", "asks")
        ]
        assert validate.references(entry) == kept


def test_properties_reached_from_the_literature(knowledge_base):
    # Through declarations, a property is used by a sentence; most are.
    declared = {
        name
        for sentence in entries.by_part(knowledge_base, "sentence")
        for name, role in validate.uses(sentence)
        if role == "declares"
    }
    properties = {entry["id"] for entry in entries.by_part(knowledge_base, "property")}
    assert declared <= properties
    assert len(declared) >= 30


def test_walk_keeps_phrases_and_agrees_with_flatten(knowledge_base):
    phrases = 0
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for parse in sentence["parses"]:
            steps = entries.walk(parse)
            order = []
            for step in steps:
                if step.phrase is None:
                    order.append((step.clause, None))
                else:
                    phrases += 1
                    order += [(inner.clause, step.count) for inner in step.steps]
            assert order == entries.flatten(parse), (sentence["id"], parse["id"])
    assert phrases > 0


def test_every_verdict_that_is_not_admitted_has_a_cause(verdicts):
    for verdict in verdicts:
        if verdict.verdict == "admitted":
            assert verdict.cause is None
            continue
        assert verdict.cause is not None, verdict
        assert verdict.cause[0] in CAUSES, verdict


def test_causes_match_their_verdicts(verdicts):
    kinds = {
        "wrong_answer": {"mood", "precondition"},
        "undetermined": {"undeclared"},
        "unbound": {"binding"},
        "infeasible": {"budget"},
    }
    for verdict in verdicts:
        if verdict.verdict == "admitted":
            continue
        assert verdict.cause[0] in kinds[verdict.verdict], verdict
        if verdict.verdict == "undetermined":
            assert verdict.cause == ("undeclared", verdict.undeclared)


def test_a_cost_symbol_without_a_size_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    binding = changed["score_ssh_ensemble"]["bindings"][
        "continuous_ranked_probability_score"
    ]
    binding.pop("sizes", None)
    problems = validate.validate(changed)
    expected = (
        "score_an_ssh_ensemble_forecast: score_ssh_ensemble/"
        "continuous_ranked_probability_score: its time cost needs k, which has no size"
    )
    assert expected in problems
