"""Unseparated rivals: the pairs nothing a sentence states tells apart, and what might.

Two strategies are unseparated rivals when they answer the same question with the same
requirement, the same preconditions and the same contract (the Thesaurus's
``unseparated``), and no quality a sentence can budget (sensitivity, approximation, and
accuracy through the sentence's tolerance) is declared differently on them. For each
pair the view offers what could separate it: properties that separate other rivals of
the same verb and question kind, words of the two entries that name a property or a
criterion, and, when neither finds one, the fields in which the entries differ, for a
person to name the property.
"""

from __future__ import annotations

import dataclasses
import re
from typing import Any

from geokb._src import selection
from geokb._src.costs import DATA_DEPENDENT
from geokb._src.entries import Entry, KnowledgeBase, by_part
from geokb._src.thesaurus import thesaurus, unseparated


#: the groups of criteria that judge a step's quality, which a sentence can budget
QUALITY_GROUPS = ("quality", "guarantees")
#: the fields of a strategy read for words and compared for a name
TEXT_FIELDS = ("summary", "hides", "math")


@dataclasses.dataclass(frozen=True)
class Rivals:
    """A pair nothing a sentence states tells apart, and what might.

    Args:
        first: One strategy's id.
        second: The other's.
        shares: The verb, question kind, requirement and contract they share.
        costs_differ: The criteria whose declared expressions differ.
        similar: Properties and criteria that separate other rivals of the same
            verb and question kind.
        own_words: Properties and criteria named in the two entries' own text.
        to_name: When neither finds one, the fields in which the entries differ.
    """

    first: str
    second: str
    shares: dict[str, str]
    costs_differ: tuple[str, ...]
    similar: tuple[str, ...]
    own_words: tuple[str, ...]
    to_name: dict[str, Any]


def quality_criteria(knowledge_base: KnowledgeBase) -> list[str]:
    """The criteria a sentence budgets that judge a step's quality, not a resource.

    Examples:
        >>> kb = {"sensitivity": {"id": "sensitivity", "part": "criterion",
        ...                       "group": "quality", "budget": {"from": "sentence"}},
        ...       "storage": {"id": "storage", "part": "criterion",
        ...                   "group": "resources", "budget": {"from": "sentence"}}}
        >>> quality_criteria(kb)
        ['sensitivity']
    """
    return [
        criterion["id"]
        for criterion in selection.budgeted(knowledge_base)
        if criterion.get("group") in QUALITY_GROUPS
    ]


def _expr(strategy: Entry, criterion: str) -> str | None:
    """A strategy's declared expression for a criterion, or ``None``."""
    cost = strategy.get("costs", {}).get(criterion)
    return None if cost is None else str(cost.get("expr"))


def tolerance_separates(first: Entry, second: Entry) -> bool:
    """Whether a sentence's accuracy budget can tell two strategies apart.

    Selection checks a declared accuracy against the sentence's
    ``relative_tolerance`` on its own, outside ``budgeted``; two accuracies that
    are both declared as numbers or expressions, and differ, are separated by it.

    Examples:
        >>> a = {"costs": {"accuracy": {"expr": "0.0082"}}}
        >>> b = {"costs": {"accuracy": {"expr": "0.0"}}}
        >>> c = {"costs": {"accuracy": {"expr": "data_dependent"}}}
        >>> tolerance_separates(a, b), tolerance_separates(a, c)
        (True, False)
    """
    one, two = _expr(first, "accuracy"), _expr(second, "accuracy")
    declared = DATA_DEPENDENT not in (one, two) and None not in (one, two)
    return declared and one != two


def costs_differ(first: Entry, second: Entry) -> tuple[str, ...]:
    """The criteria whose declared expressions differ between two strategies.

    Examples:
        >>> a = {"costs": {"time": {"expr": "n"}, "memory": {"expr": "n"}}}
        >>> b = {"costs": {"time": {"expr": "n**2"}, "memory": {"expr": "n"}}}
        >>> costs_differ(a, b)
        ('time',)
    """
    criteria = sorted(set(first.get("costs", {})) | set(second.get("costs", {})))
    return tuple(c for c in criteria if _expr(first, c) != _expr(second, c))


def _shared_mood(first: Entry, second: Entry) -> tuple[str, str] | None:
    """A question kind and requirement both answer with the same preconditions."""
    for mood in first.get("satisfies", []):
        for other in second.get("satisfies", []):
            same = (mood["question"], mood["requirement"]) == (
                other["question"],
                other["requirement"],
            )
            if same and mood.get("preconditions", {}) == other.get("preconditions", {}):
                return mood["question"], mood["requirement"]
    return None


def from_similar_pairs(
    knowledge_base: KnowledgeBase,
    first: str,
    second: str,
    neighbours: dict[str, list[Any]],
) -> tuple[str, ...]:
    """Properties and quality criteria that separate other rivals like this pair.

    Rivals of the same verb and question kind that a precondition tells apart
    (the Thesaurus's minimal pairs and several preconditions) offer the properties
    they differ on; strategies of that verb and kind that declare a quality a
    sentence can budget offer that criterion.

    Examples:
        >>> from geokb._src.thesaurus import Neighbour
        >>> kb = {"a": {"id": "a", "part": "strategy", "verb": "v",
        ...             "satisfies": [{"question": "q", "requirement": "r"}]},
        ...       "b": {"id": "b", "part": "strategy", "verb": "v",
        ...             "satisfies": [{"question": "q", "requirement": "r"}]},
        ...       "c": {"id": "c", "part": "strategy", "verb": "v",
        ...             "satisfies": [{"question": "q", "requirement": "s",
        ...                            "preconditions": {"sorted": True}}]},
        ...       "d": {"id": "d", "part": "strategy", "verb": "v",
        ...             "satisfies": [{"question": "q", "requirement": "s"}]}}
        >>> found = {"c": [Neighbour("d", "minimal_pair", ("sorted",))]}
        >>> from_similar_pairs(kb, "a", "b", found)
        ('sorted',)
    """
    pair = knowledge_base[first]
    kinds = {mood["question"] for mood in pair.get("satisfies", [])}
    alike = [
        strategy
        for strategy in by_part(knowledge_base, "strategy")
        if strategy["verb"] == pair["verb"]
        and kinds & {mood["question"] for mood in strategy.get("satisfies", [])}
    ]
    offered: set[str] = set()
    for strategy in alike:
        for neighbour in neighbours.get(strategy["id"], []):
            told = neighbour.relation in ("minimal_pair", "preconditions")
            if told and {strategy["id"], neighbour.other} != {first, second}:
                offered.update(neighbour.differs_on)
    for criterion in quality_criteria(knowledge_base):
        if any(criterion in strategy.get("costs", {}) for strategy in alike):
            offered.add(criterion)
    return tuple(sorted(offered))


def _words(name: str) -> str:
    """An id or an alias as the words a text would use for it."""
    return name.replace("_", " ").lower()


def from_own_words(
    knowledge_base: KnowledgeBase, first: str, second: str
) -> tuple[str, ...]:
    """Properties and quality criteria the two entries name in their own text.

    The text is each entry's summary, ``hides`` and ``math``.

    Examples:
        >>> kb = {"a": {"id": "a", "hides": "Needs a spectral gap to cut at."},
        ...       "b": {"id": "b", "summary": "A penalty."},
        ...       "spectral_gap": {"id": "spectral_gap", "part": "property"},
        ...       "noise": {"id": "noise", "part": "property"}}
        >>> from_own_words(kb, "a", "b")
        ('spectral_gap',)
    """
    text = " ".join(
        str(knowledge_base[name].get(field, ""))
        for name in (first, second)
        for field in TEXT_FIELDS
    ).lower()
    found = []
    for entry in knowledge_base.values():
        # a resource (time, memory) already tells rivals apart by its budget
        quality = entry.get("group") in QUALITY_GROUPS
        if entry.get("part") != "property" and not (
            entry.get("part") == "criterion" and quality
        ):
            continue
        names = [entry["id"], *entry.get("aliases", [])]
        if any(re.search(rf"\b{re.escape(_words(name))}\b", text) for name in names):
            found.append(entry["id"])
    return tuple(sorted(found))


def to_name(first: Entry, second: Entry) -> dict[str, Any]:
    """The fields in which two entries differ, for a person to name the property.

    Examples:
        >>> a = {"hides": "x", "math": "y = A x", "guarantees": {"exact": True},
        ...      "costs": {"time": {"expr": "n"}}}
        >>> b = {"hides": "z", "math": "y = A x", "guarantees": {"exact": False},
        ...      "costs": {"time": {"expr": "n"}}}
        >>> sorted(to_name(a, b))
        ['guarantees', 'hides']
    """
    found: dict[str, Any] = {}
    for field in ("hides", "math"):
        if first.get(field) != second.get(field):
            found[field] = [first.get(field, ""), second.get(field, "")]
    one, two = first.get("guarantees", {}), second.get("guarantees", {})
    differ = sorted(k for k in set(one) | set(two) if one.get(k) != two.get(k))
    if differ:
        found["guarantees"] = {k: [one.get(k), two.get(k)] for k in differ}
    costs = costs_differ(first, second)
    if costs:
        found["costs"] = {c: [_expr(first, c), _expr(second, c)] for c in costs}
    return found


def unseparated_rivals(knowledge_base: KnowledgeBase) -> list[Rivals]:
    """Every pair nothing a sentence states tells apart, with what might.

    Algorithm:
        1. Start from the Thesaurus's unseparated pairs: the same mood, the same
           preconditions, the same contract.
        2. Drop a pair whose declared qualities a sentence can budget differ
           (sensitivity, approximation), or whose declared accuracies differ
           (the sentence's tolerance): a budget already tells it apart.
        3. Offer properties from similar pairs and from the entries' own words;
           when neither offers one, list the fields in which the entries differ.

    Returns:
        The pairs, by their first id.
    """
    qualities = quality_criteria(knowledge_base)
    neighbours = thesaurus(knowledge_base)
    found = []
    for first, second in unseparated(knowledge_base):
        one, two = knowledge_base[first], knowledge_base[second]
        if any(_expr(one, q) != _expr(two, q) for q in qualities):
            continue
        if tolerance_separates(one, two):
            continue
        mood = _shared_mood(one, two) or ("", "")
        shares = {
            "verb": one["verb"],
            "question": mood[0],
            "requirement": mood[1],
            "contract": one.get("named_contract") or "the same inputs and outputs",
        }
        similar = from_similar_pairs(knowledge_base, first, second, neighbours)
        own = from_own_words(knowledge_base, first, second)
        found.append(
            Rivals(
                first,
                second,
                shares,
                costs_differ(one, two),
                similar,
                own,
                {} if similar or own else to_name(one, two),
            )
        )
    return found


def as_records(found: list[Rivals]) -> list[dict[str, Any]]:
    """The pairs as plain data for the Lexicon page."""
    return [dataclasses.asdict(pair) for pair in found]
