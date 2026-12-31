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
        if selection.candidates(knowledge_base, verb["id"])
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
    # answer and every fact, so it is what the leaf admits once each admitted
    # method's own conditions are declared as it needs them
    for verb, root in keys.items():
        for steps, leaf in field_guide.paths(root):
            kind, requirement, declared = _walk(root, steps)
            clause = {
                "id": "key",
                # the key lists the methods of every field, and an implementation
                # is the one entry that may point at them all
                "layer": "implementation",
                "verb": verb,
                "question": {"kind": kind, "requirement": requirement},
            }

            def judged(declares, clause=clause):
                sentence = {
                    "id": "key",
                    "platform": "workstation_16gb",
                    "declares": declares,
                    "sizes": {},
                }
                found = selection.select_clause(knowledge_base, sentence, clause)
                return {verdict.strategy: verdict.verdict for verdict in found}

            met = dict(declared)
            for _, facts in leaf.conditions:
                for fact, required in facts:
                    met[fact] = (
                        required["min"] if isinstance(required, dict) else required
                    )
            found = judged(met)
            admitted = sorted(s for s, v in found.items() if v == "unbound")
            assert admitted == list(leaf.admitted), (verb, steps)
            # with only the path's facts, a method waiting on "not known" waits
            alone = judged(declared)
            for name in leaf.waiting:
                assert alone[name] == "undetermined", (verb, steps, name)
            # and a method with conditions waits until they are declared
            for name, _ in leaf.conditions:
                assert alone[name] == "undetermined", (verb, steps, name)


def test_every_method_of_a_verb_is_reachable(knowledge_base, keys):
    for verb, root in keys.items():
        reached = {
            name for _, leaf in field_guide.paths(root) for name in leaf.admitted
        }
        expected = {
            strategy["id"] for strategy in selection.candidates(knowledge_base, verb)
        }
        assert reached == expected, verb


def test_a_fact_only_one_method_reads_is_its_condition(keys):
    # percent agreement alone needs chance agreement to be negligible: the key
    # does not branch on it, and the leaf says what percent agreement needs
    facts = keys["estimate_statistics"].answers["distribution"]
    leaf = facts.answers["agreement_beyond_chance"]
    assert isinstance(leaf, field_guide.Leaf)
    assert leaf.admitted == ("cohens_kappa", "percent_agreement")
    assert leaf.conditions == (
        ("percent_agreement", (("chance_agreement_negligible", True),)),
    )


def test_a_shared_fact_is_asked(keys):
    # the plume tests and the learned classifier all read the noise model
    facts = keys["detect"].answers["boolean"].answers["false_alarm_rate_at_most"]
    assert isinstance(facts, field_guide.Branch)
    assert facts.asks == "property"


def test_no_key_multiplies_out(keys):
    # a core verb covers many narrower ones; branching on shared facts only
    # keeps its key small enough to read (444 paths on 15 December)
    assert sum(len(field_guide.paths(root)) for root in keys.values()) < 2000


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
