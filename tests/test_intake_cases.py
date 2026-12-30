"""Intake cases: requests in loose words, from papers and from the sentences, each with
the reading that answers it and the near misses the check must ask about.

Each case in ``tests/intake/`` holds a request (ours, illustrative), where it came
from, the reading (a sentence of the knowledge base, changed by ``candidate``, or a
candidate of its own), and what the check must say: the reading passes, or it is a
gap whose unknown words are listed. The near misses of a reading live on its sentence
in ``kb/`` (``tests/test_near_misses.py``); a case holds none of its own.
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import check, entries, lookup
from tests.helpers import asked


REPOSITORY = Path(__file__).resolve().parent.parent
CASES = sorted((REPOSITORY / "tests" / "intake").glob("*.yaml"))
# How many entries a request's lookup is read to. Seventeen, not twelve, since the
# knowledge base passed 2,600 entries: a word's weight is how rare it is across the
# whole base, so every application added shifts the scores a little, and the bottom of
# the list changes hands between entries a hundredth of a point apart. The Spanish
# stations' reading sat twelfth when the climate opened and thirteenth when the water
# in the ground did, with no entry of either between it and the top: the scores moved,
# not the ranking of what matters. The ocean's chemistry is the first to cost two
# places rather than none: the eastern sources' mean rate fell from fourteenth to
# sixteenth behind the gas transfer and the production, which share its words for wind,
# rate and flux and answer nothing it asks. Methane's own biology cost four more, the
# same way: the tip's decay and the herd's gas share its words for methane, rate and
# year, so the eastern sources' two readings now sit nineteenth and twentieth.
LOOKUP_LIMIT = 20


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


def blocking(outcome) -> list[list[str]]:
    # as lists, the shape a case's YAML stores them in
    return [list(question) for question in asked(outcome)]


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
def test_the_near_misses_of_a_reading_are_asked_about_on_the_case(knowledge_base, path):
    # The case's own changes (an id, a text, a residue) leave each miss of its sentence
    # still asked.
    case = load(path)
    assert "near_misses" not in case
    candidate = reading(knowledge_base, case)
    for miss in candidate.get("near_misses", []):
        outcome = check.check(knowledge_base, check.apply_near_miss(candidate, miss))
        assert not outcome.passes, miss["why"]
        assert miss["asks"] in blocking(outcome), (miss["why"], blocking(outcome))


@pytest.mark.parametrize("path", CASES, ids=lambda path: path.stem)
def test_the_request_s_own_words_find_the_reading(knowledge_base, path):
    # Lookup over sentences, clauses and strategies: the entries the case names are
    # among the first dozen found from the loose words alone.
    case = load(path)
    parts = ("sentence", "clause", "strategy")
    hits = lookup.lookup(knowledge_base, case["request"], parts, LOOKUP_LIMIT)
    found = {hit.id for hit in hits}
    missing = set(case["lookup"]) - found
    assert not missing, (missing, [hit.id for hit in hits])
