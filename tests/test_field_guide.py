"""The Field Guide, checked against selection on every path of every verb's key."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from geokb._src import entries, field_guide, selection


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.fixture(scope="module")
def keys(knowledge_base):
    return {
        verb["id"]: field_guide.key(knowledge_base, verb["id"])
        for verb in entries.by_part(knowledge_base, "verb")
        if field_guide.candidates(knowledge_base, verb["id"])
    }


def _walk(root: field_guide.Branch, steps) -> tuple[str, str, dict[str, Any]]:
    """The question and the facts a path declares, read off the key."""
    kind, requirement = steps[0][2], steps[1][2]
    node = root.answers[kind].answers[requirement]
    declared: dict[str, Any] = {}
    for asks, subject, answer in steps[2:]:
        assert asks == "property"
        assert isinstance(node, field_guide.Branch)
        declared[subject] = node.values[answer]
        node = node.answers[answer]
    return kind, requirement, declared


def test_every_leaf_is_what_selection_admits(knowledge_base, keys):
    # a clause with no bindings: selection's "unbound" is a method that passed the
    # answer and every fact, so it is what the leaf admits
    for verb, root in keys.items():
        for steps, leaf in field_guide.paths(root):
            kind, requirement, declared = _walk(root, steps)
            clause = {
                "id": "key",
                "verb": verb,
                "question": {"kind": kind, "requirement": requirement},
            }
            sentence = {
                "id": "key",
                "platform": "workstation_16gb",
                "declares": declared,
                "sizes": {},
            }
            judged = selection.select_clause(knowledge_base, sentence, clause)
            found = {verdict.strategy: verdict.verdict for verdict in judged}
            admitted = sorted(s for s, v in found.items() if v == "unbound")
            waiting = sorted(s for s, v in found.items() if v == "undetermined")
            assert admitted == list(leaf.admitted), (verb, steps)
            assert waiting == list(leaf.waiting), (verb, steps)


def test_every_method_of_a_verb_is_reachable(knowledge_base, keys):
    for verb, root in keys.items():
        reached = {
            name for _, leaf in field_guide.paths(root) for name in leaf.admitted
        }
        expected = {
            strategy["id"] for strategy in field_guide.candidates(knowledge_base, verb)
        }
        assert reached == expected, verb


def test_a_minimal_pair_is_split_by_its_fact(keys):
    # Cohen's kappa needs chance agreement to matter; percent agreement does not
    facts = keys["estimate_statistics"].answers["distribution"]
    branch = facts.answers["agreement_beyond_chance"]
    assert isinstance(branch, field_guide.Branch)
    assert branch.subject == "chance_agreement_negligible"
    leaves = {
        answer: below.admitted
        for answer, below in branch.answers.items()
        if isinstance(below, field_guide.Leaf)
    }
    assert {"cohens_kappa", "percent_agreement"} == {
        name for admitted in leaves.values() for name in admitted
    }


def test_a_leaf_of_rivals_says_what_tells_them_apart(knowledge_base, keys):
    facts = keys["detect"].answers["boolean"].answers["false_alarm_rate_at_most"]
    leaves = [leaf for _, leaf in field_guide.paths(facts)]
    rivals = next(
        leaf
        for leaf in leaves
        if {"connected_excess_test", "peak_exceedance_test"} <= set(leaf.admitted)
    )
    told = field_guide.apart(knowledge_base, rivals.admitted)
    # read from the bench (F6, #41)
    assert told["connected_excess_test"]["costs"]["sensitivity"][0] == "50"
    assert told["peak_exceedance_test"]["costs"]["sensitivity"][0] == "60"
