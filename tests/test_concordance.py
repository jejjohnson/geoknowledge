"""The concordance and collocations, checked against the entries and the parses."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import pytest
import yaml

from geokb._src import concordance, entries
from geokb._src.entries import walk


KB = Path(__file__).resolve().parents[1] / "kb"
UNATTESTED = Path(__file__).with_name("unattested_words.yaml")


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(KB)


@pytest.fixture(scope="module")
def index(knowledge_base):
    return concordance.concordance_index(knowledge_base)


def test_only_the_listed_words_are_unused(knowledge_base, index):
    words = [
        entry["id"]
        for part in ("noun", "verb", "property")
        for entry in entries.by_part(knowledge_base, part)
    ]
    unused = sorted(name for name in words if not index.get(name))
    listed = yaml.safe_load(UNATTESTED.read_text(encoding="utf-8"))["unattested"]
    assert unused == sorted(listed)


def test_every_declared_property_has_a_declares_line(knowledge_base, index):
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for key in sentence.get("declares", {}):
            assert (sentence["id"], "", "declares") in index[key]


def test_a_clause_use_is_shown_in_the_sentences_that_read_through_it(
    knowledge_base, index
):
    readers = concordance.clause_sentences(knowledge_base)
    for name, sentences in readers.items():
        clause = knowledge_base[name]
        lines = index[clause["input"]]
        for sentence in sentences:
            assert (sentence, name, "input") in lines


def _levels(steps):
    """The clause ids of each step list in a walked parse, one list per level."""
    found = [[step.clause for step in steps if step.clause]]
    for step in steps:
        if not step.clause:
            found += _levels(step.steps)
    return found


def test_runs_never_cross_a_phrase(knowledge_base):
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for parse in concordance.accepted_parses(sentence):
            steps = walk(parse)
            # a run is consecutive inside one step list with no phrase between
            stretches = []
            for level_steps in [steps, *[s.steps for s in _phrases(steps)]]:
                stretch = []
                for step in [*level_steps, None]:
                    if step is not None and step.clause:
                        stretch.append(step.clause)
                    else:
                        stretches.append(stretch)
                        stretch = []
            for run in concordance.runs(parse):
                assert any(
                    list(run) == stretch[i : i + len(run)]
                    for stretch in stretches
                    for i in range(len(stretch))
                ), (sentence["id"], run)


def _phrases(steps):
    """Every phrase in a walked parse, nested ones included."""
    found = []
    for step in steps:
        if not step.clause:
            found += [step, *_phrases(step.steps)]
    return found


def test_a_noun_is_counted_once_per_clause_it_is_in(knowledge_base):
    collocations = concordance.collocations_index(knowledge_base)
    occurrences: Counter[str] = Counter()
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for parse in concordance.accepted_parses(sentence):
            for level in _levels(walk(parse)):
                for name in level:
                    clause = knowledge_base[name]
                    nouns = {
                        clause["input"],
                        clause["output"],
                        *clause.get("given", []),
                    }
                    occurrences.update(nouns)
    for noun, count in occurrences.items():
        assert sum(n for _, n in collocations[noun]["verbs"]) == count


def test_a_verb_takes_every_noun_of_its_clauses(knowledge_base):
    collocations = concordance.collocations_index(knowledge_base)
    clause = knowledge_base["keep_scenes_over_site"]
    taken = dict(collocations[clause["verb"]]["takes"])
    for noun in (clause["input"], clause["output"], *clause.get("given", [])):
        assert noun in taken


def test_rejected_readings_are_left_out():
    kb = {
        "s": {
            "id": "s",
            "part": "sentence",
            "parses": [
                {"clauses": ["c"]},
                {"status": "rejected", "clauses": ["d"]},
            ],
        },
        "c": {
            "id": "c",
            "part": "clause",
            "verb": "v",
            "input": "a",
            "output": "b",
            "question": {"kind": "k"},
        },
        "d": {
            "id": "d",
            "part": "clause",
            "verb": "v",
            "input": "x",
            "output": "y",
            "question": {"kind": "k"},
        },
    }
    assert concordance.concordance(kb, "x") == [("d", "", "input")]
    assert concordance.collocations(kb, "x") == {}
    # the sentence uses c, and only a rejected reading uses d
    assert concordance.concordance(kb, "c") == [("s", "", "clause")]
    assert concordance.concordance(kb, "d") == []


def test_a_rejected_reading_is_not_a_use(knowledge_base, index):
    rejected = [
        (sentence["id"], name)
        for sentence in entries.by_part(knowledge_base, "sentence")
        for parse in sentence["parses"]
        if parse.get("status") == "rejected"
        for name in entries.flatten(parse)
    ]
    assert rejected
    readers = concordance.clause_sentences(knowledge_base)
    for sentence, (name, _) in rejected:
        if sentence not in readers.get(name, []):
            assert (sentence, "", "clause") not in index.get(name, [])
