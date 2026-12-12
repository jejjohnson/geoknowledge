"""Intake cases: requests in loose words, from papers and from the sentences, each with
the reading that answers it and the near misses the check must ask about.

Each case in ``tests/intake/`` holds a request (ours, illustrative), where it came
from, the reading (a sentence of the knowledge base, changed by ``candidate``, or a
candidate of its own), and what the check must say: the reading passes, or it is a
gap whose unknown words are listed. Each near miss changes the reading and names the
question that must block it.
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import check, entries, lookup


REPOSITORY = Path(__file__).resolve().parent.parent
CASES = sorted((REPOSITORY / "tests" / "intake").glob("*.yaml"))
# How many entries a request's lookup is read to.
LOOKUP_LIMIT = 10


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def reading(knowledge_base, case: dict) -> dict:
    """The case's candidate: its sentence with the case's changes, or its own."""
    base = {}
    if case.get("reading"):
        sentence = knowledge_base[case["reading"]]
        base = {key: value for key, value in sentence.items() if key != "_file"}
    return {**copy.deepcopy(base), **copy.deepcopy(case.get("candidate", {}))}


def near_miss(candidate: dict, miss: dict) -> dict:
    """The candidate with the miss's dotted paths removed and its fields replaced."""
    changed = copy.deepcopy(candidate)
    for path in miss.get("remove", []):
        *parents, last = path.split(".")
        holder = changed
        for key in parents:
            holder = holder[key]
        del holder[last]
    changed.update(copy.deepcopy(miss.get("change", {})))
    return changed


def blocking(outcome) -> list[list[str]]:
    return [[q.kind, q.subject] for q in outcome.questions if q.blocking]


def test_there_are_cases_from_papers_and_from_sentences():
    kinds = {load(path)["source"]["kind"] for path in CASES}
    assert kinds == {"paper", "sentence"}


@pytest.mark.parametrize("path", CASES, ids=lambda path: path.stem)
def test_the_case_is_complete(path):
    case = load(path)
    assert case["id"] == path.stem
    assert case["illustrative"] is True
    assert case["request"].strip()
    assert case["expect"] in ("passes", "gap")
    assert case.get("reading") or case.get("candidate")


@pytest.mark.parametrize("path", CASES, ids=lambda path: path.stem)
def test_the_reading_gives_what_the_case_expects(knowledge_base, path):
    case = load(path)
    outcome = check.check(knowledge_base, reading(knowledge_base, case))
    if case["expect"] == "passes":
        assert outcome.passes, blocking(outcome)
    else:
        assert blocking(outcome) == case["asks"]


@pytest.mark.parametrize("path", CASES, ids=lambda path: path.stem)
def test_each_near_miss_is_asked_about(knowledge_base, path):
    case = load(path)
    candidate = reading(knowledge_base, case)
    for miss in case.get("near_misses", []):
        outcome = check.check(knowledge_base, near_miss(candidate, miss))
        assert not outcome.passes, miss["why"]
        assert miss["asks"] in blocking(outcome), (miss["why"], blocking(outcome))


@pytest.mark.parametrize("path", CASES, ids=lambda path: path.stem)
def test_the_request_s_own_words_find_the_reading(knowledge_base, path):
    # Lookup over sentences, clauses and strategies: the entries the case names are
    # among the first ten found from the loose words alone.
    case = load(path)
    parts = ("sentence", "clause", "strategy")
    hits = lookup.lookup(knowledge_base, case["request"], parts, LOOKUP_LIMIT)
    found = {hit.id for hit in hits}
    missing = set(case["lookup"]) - found
    assert not missing, (missing, [hit.id for hit in hits])
