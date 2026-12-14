"""The Thesaurus: each method's neighbours, how they are alike, what tells them apart.

Two strategies are rivals when they share a mood: the same verb, question kind and
requirement. What separates rivals is what selection reads: a precondition a sentence
can declare, or a contract a clause can bind. Rivals that differ in neither are
unseparated, and only their costs can choose between them; that list only shrinks.
"""

from __future__ import annotations

import dataclasses
from itertools import combinations

from geokb._src.entries import Entry, KnowledgeBase, by_part


#: the relations, in the order a strategy's neighbours are listed
RELATIONS = {
    "minimal_pair": "a minimal pair: one precondition tells them apart",
    "preconditions": "told apart by several preconditions",
    "contract": "told apart by what goes in or comes out",
    "unseparated": "unseparated: only cost can choose",
    "scale": "the same method at another scale",
    "near_rival": "a near rival: the same question, another requirement",
    "alias": "shares a name",
    "shares_principles": "the same verb, resting on the same principles",
}


@dataclasses.dataclass(frozen=True)
class Neighbour:
    """Another strategy like this one, how, and what tells them apart.

    Args:
        other: The other strategy's id.
        relation: One of ``RELATIONS``.
        differs_on: The properties, contract names or requirements that differ;
            for ``shares_principles`` the principles they share; empty when nothing
            differs.
    """

    other: str
    relation: str
    differs_on: tuple[str, ...] = ()


def _moods(strategy: Entry) -> list[tuple[tuple[str, str, str], dict]]:
    """A strategy's moods, each keyed by its verb, question kind and requirement."""
    return [
        ((strategy["verb"], mood["question"], mood.get("requirement", "")), mood)
        for mood in strategy.get("satisfies", [])
    ]


def _contract(strategy: Entry) -> dict[str, dict[str, tuple[str, ...]]]:
    """The names and dims of what goes in and comes out, the part a clause binds."""
    contract = strategy.get("contract") or {}
    return {
        side: {
            name: tuple(spec.get("dims", []))
            for name, spec in (contract.get(side) or {}).items()
        }
        for side in ("inputs", "outputs")
    }


def _contract_differs(first: Entry, second: Entry) -> tuple[str, ...]:
    """The input and output names whose presence or dims differ between two."""
    one, two = _contract(first), _contract(second)
    found = []
    for side in ("inputs", "outputs"):
        for name in sorted(set(one[side]) | set(two[side])):
            if one[side].get(name) != two[side].get(name):
                found.append(f"{side[:-1]} {name}")
    return tuple(found)


def _precondition_differs(first: dict, second: dict) -> tuple[str, ...]:
    """The properties two moods' preconditions disagree on, one missing included."""
    one, two = first.get("preconditions", {}), second.get("preconditions", {})
    return tuple(
        sorted(key for key in set(one) | set(two) if one.get(key) != two.get(key))
    )


def _scale_pairs(knowledge_base: KnowledgeBase) -> set[frozenset[str]]:
    """Pairs that are one method at two scales (``scale_of``)."""
    return {
        frozenset((s["id"], s["scale_of"]))
        for s in by_part(knowledge_base, "strategy")
        if s.get("scale_of")
    }


def thesaurus(knowledge_base: KnowledgeBase) -> dict[str, list[Neighbour]]:
    """Every strategy's neighbours at once: ``neighbours`` for every id.

    Rivals that share several moods are judged by the closest: a mood where the
    preconditions agree makes them told apart by contract or unseparated; else the
    fewest differing preconditions decide between a minimal pair and several.
    """
    strategies = {s["id"]: s for s in by_part(knowledge_base, "strategy")}
    scales = _scale_pairs(knowledge_base)
    found: dict[str, dict[str, Neighbour]] = {name: {} for name in strategies}

    def add(
        first: str,
        second: str,
        relation: str,
        differs: tuple[str, ...],
        back: tuple[str, ...] | None = None,
    ) -> None:
        # back is what differs seen from the second, when it is not the same
        order = list(RELATIONS)
        for one, two, seen in ((first, second, differs), (second, first, back)):
            old = found[one].get(two)
            if old is None or order.index(relation) < order.index(old.relation):
                found[one][two] = Neighbour(
                    two, relation, differs if seen is None else seen
                )

    # --- rivals: a shared mood ---
    by_key: dict[tuple[str, str, str], list[tuple[str, dict]]] = {}
    for name, strategy in strategies.items():
        for key, mood in _moods(strategy):
            by_key.setdefault(key, []).append((name, mood))
    closest: dict[frozenset[str], tuple[str, ...]] = {}
    for group in by_key.values():
        for (first, one), (second, two) in combinations(group, 2):
            if first == second:
                continue
            pair = frozenset((first, second))
            differs = _precondition_differs(one, two)
            if pair not in closest or len(differs) < len(closest[pair]):
                closest[pair] = differs
    for pair, differs in closest.items():
        first, second = sorted(pair)
        if pair in scales:
            add(first, second, "scale", ())
        elif len(differs) == 1:
            add(first, second, "minimal_pair", differs)
        elif differs:
            add(first, second, "preconditions", differs)
        else:
            contract = _contract_differs(strategies[first], strategies[second])
            add(first, second, "contract" if contract else "unseparated", contract)

    # --- near rivals: the same verb and question, another requirement ---
    by_question: dict[tuple[str, str], dict[str, set[str]]] = {}
    for name, strategy in strategies.items():
        for (verb, question, requirement), _ in _moods(strategy):
            by_question.setdefault((verb, question), {}).setdefault(name, set()).add(
                requirement
            )
    for members in by_question.values():
        for first, second in combinations(sorted(members), 2):
            if members[first] & members[second]:
                continue
            # each side sees the other's requirements
            theirs = tuple(sorted(members[second]))
            ours = tuple(sorted(members[first]))
            add(first, second, "near_rival", theirs, ours)

    # --- the rest: scale, a shared name, the same principles under the same verb ---
    for pair in scales:
        first, second = sorted(pair)
        if first in strategies and second in strategies:
            add(first, second, "scale", ())
    names: dict[str, set[str]] = {}
    for name, strategy in strategies.items():
        for alias in [name, *strategy.get("aliases", [])]:
            names.setdefault(alias.lower().replace(" ", "_"), set()).add(name)
    for alias, holders in names.items():
        for first, second in combinations(sorted(holders), 2):
            add(first, second, "alias", (alias,))
    same_principles: dict[tuple[str, tuple[str, ...]], list[str]] = {}
    for name, strategy in strategies.items():
        held = tuple(sorted(strategy.get("requires", [])))
        if held:
            same_principles.setdefault((strategy["verb"], held), []).append(name)
    for (_, held), members in same_principles.items():
        for first, second in combinations(sorted(members), 2):
            add(first, second, "shares_principles", held)

    order = list(RELATIONS)
    return {
        name: sorted(
            neighbours.values(), key=lambda n: (order.index(n.relation), n.other)
        )
        for name, neighbours in found.items()
    }


def neighbours(knowledge_base: KnowledgeBase, strategy: str) -> list[Neighbour]:
    """Every neighbour of a strategy, strongest relation first, then by id.

    Args:
        knowledge_base: All entries.
        strategy: The strategy's id.

    Returns:
        One ``Neighbour`` per other strategy, with the closest relation they have.

    Examples:
        >>> mood = {"question": "count", "requirement": "exact"}
        >>> kb = {
        ...     "a": {"id": "a", "part": "strategy", "verb": "v",
        ...           "satisfies": [{**mood, "preconditions": {"sorted": True}}]},
        ...     "b": {"id": "b", "part": "strategy", "verb": "v",
        ...           "satisfies": [mood]},
        ...     "c": {"id": "c", "part": "strategy", "verb": "v",
        ...           "satisfies": [{"question": "count", "requirement": "rough"}]},
        ... }
        >>> for found in neighbours(kb, "a"):
        ...     print(found)
        Neighbour(other='b', relation='minimal_pair', differs_on=('sorted',))
        Neighbour(other='c', relation='near_rival', differs_on=('rough',))
    """
    return thesaurus(knowledge_base).get(strategy, [])


def unseparated(knowledge_base: KnowledgeBase) -> list[tuple[str, str]]:
    """Pairs of rivals with the same preconditions and the same contract.

    A pair that is one method at two scales (``scale_of``) is not counted: the
    scale tells it apart.

    Examples:
        >>> mood = {"question": "count", "requirement": "exact"}
        >>> kb = {
        ...     "a": {"id": "a", "part": "strategy", "verb": "v", "satisfies": [mood]},
        ...     "b": {"id": "b", "part": "strategy", "verb": "v", "satisfies": [mood]},
        ...     "c": {"id": "c", "part": "strategy", "verb": "v", "satisfies": [mood],
        ...           "scale_of": "a"},
        ... }
        >>> unseparated(kb)
        [('a', 'b'), ('b', 'c')]
    """
    found = thesaurus(knowledge_base)
    return sorted(
        (name, neighbour.other)
        for name, neighbours_ in found.items()
        for neighbour in neighbours_
        if neighbour.relation == "unseparated" and name < neighbour.other
    )
