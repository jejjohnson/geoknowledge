"""The Atlas and the Syllabus: the knowledge base seen whole, and in a learning order.

The Atlas looks across (entries by layer and application, how many applications
reach each general strategy, how much of it the stack implements) and down (a
sentence into its clauses, the strategy chosen for each, and its steps down to the
primitives; a noun into its parts). The Syllabus puts the same graph in an order a
learner can follow: steps before the method built from them, principles before the
methods that need them and before the principles that build on them.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from geokb._src import selection
from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    Step,
    application,
    by_part,
    flatten,
    walk,
)
from geokb._src.reuse import reached


def across(knowledge_base: KnowledgeBase) -> dict[str, Any]:
    """The knowledge base across: what each layer and application holds, how many
    applications reach each general strategy, and the stack's coverage.

    Returns:
        ``layers`` (layer → part → count), ``applications`` (application → part →
        count, for the domain layer), ``reach`` (general strategy → the
        applications whose sentences reach it, an empty list for none), and
        ``coverage`` (``status`` and ``notation`` of the implementation links,
        each → count).

    Examples:
        >>> kb = {"n": {"id": "n", "part": "noun", "layer": "general"},
        ...       "l": {"id": "l", "part": "implementation", "layer": "implementation",
        ...             "strategy": "s", "status": "read", "notation": "jax"}}
        >>> found = across(kb)
        >>> found["layers"], found["coverage"]["status"]
        ({'general': {'noun': 1}, 'implementation': {'implementation': 1}}, {'read': 1})
    """
    layers: dict[str, Counter[str]] = {}
    applications: dict[str, Counter[str]] = {}
    for entry in knowledge_base.values():
        layers.setdefault(entry["layer"], Counter())[entry["part"]] += 1
        own = application(entry) if entry.get("_file") else None
        if entry["layer"] == "domain":
            applications.setdefault(own or "shared", Counter())[entry["part"]] += 1
    reach: dict[str, set[str]] = {
        s["id"]: set()
        for s in by_part(knowledge_base, "strategy")
        if s["layer"] == "general"
    }
    for sentence in by_part(knowledge_base, "sentence"):
        where = application(sentence) or "general"
        for name in reached(knowledge_base, sentence):
            if name in reach:
                reach[name].add(where)
    links = by_part(knowledge_base, "implementation")
    return {
        "layers": {layer: dict(parts) for layer, parts in layers.items()},
        "applications": {
            name: dict(parts) for name, parts in sorted(applications.items())
        },
        "reach": {name: sorted(found) for name, found in sorted(reach.items())},
        "coverage": {
            "status": dict(Counter(link.get("status", "not said") for link in links)),
            "notation": dict(Counter(link.get("notation") or "none" for link in links)),
        },
    }


def chosen_plan(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    bench: dict[str, Entry] | None = None,
) -> selection.Plan | None:
    """The plan selection chooses for a sentence: the first feasible one, if any."""
    _, plans = selection.select_sentence(knowledge_base, sentence, bench)
    feasible = [plan for plan in plans if plan.feasible]
    return feasible[0] if feasible else None


def _strategy_node(knowledge_base: KnowledgeBase, name: str, seen: tuple) -> dict:
    """A strategy with its steps below it, down to the primitives."""
    steps = [] if name in seen else knowledge_base.get(name, {}).get("steps", [])
    return {
        "id": name,
        "part": "strategy",
        "children": [
            _strategy_node(knowledge_base, step, (*seen, name)) for step in steps
        ],
    }


def grain(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    plan: selection.Plan | None,
) -> dict[str, Any]:
    """A sentence seen down: its clauses (phrases kept), the strategy the plan
    chose for each, and that strategy's steps down to the primitives.

    Args:
        knowledge_base: All entries.
        sentence: The sentence.
        plan: The plan chosen for it, or ``None``; without one the first accepted
            parse is drawn, its clauses with no strategy under them.

    Returns:
        A tree of nodes, each ``{"id", "part", "children"}``; a ``for each`` or
        ``group by`` phrase is a node of part ``phrase`` whose id says what it
        repeats over.

    Examples:
        >>> kb = {"a": {"id": "a", "part": "strategy", "steps": ["b"]},
        ...       "b": {"id": "b", "part": "strategy"}}
        >>> sentence = {"id": "s", "parses": [
        ...     {"id": "p", "status": "accepted",
        ...      "clauses": [{"for_each": "year", "count": "Y", "clauses": ["c"]}]}]}
        >>> plan = selection.Plan("p", ("a",), 0.0, 0.0, None, True, "")
        >>> tree = grain(kb, sentence, plan)
        >>> phrase = tree["children"][0]["children"][0]
        >>> phrase["id"], phrase["children"][0]["children"][0]["children"][0]["id"]
        ('for each year', 'b')
    """
    accepted = [p for p in sentence["parses"] if p.get("status") == "accepted"]
    parse = next((p for p in accepted if plan and p["id"] == plan.parse), None)
    parse = parse or (accepted[0] if accepted else None)
    if parse is None:
        return {"id": sentence["id"], "part": "sentence", "children": []}
    order = [name for name, _ in flatten(parse)]
    chosen = dict(zip(order, plan.strategies, strict=False)) if plan else {}

    def node(step: Step) -> dict[str, Any]:
        if step.clause is None:
            label = f"{(step.phrase or '').replace('_', ' ')} {step.over}"
            return {
                "id": label,
                "part": "phrase",
                "children": [node(inner) for inner in step.steps],
            }
        under = chosen.get(step.clause)
        children = [_strategy_node(knowledge_base, under, ())] if under else []
        return {"id": step.clause, "part": "clause", "children": children}

    return {
        "id": sentence["id"],
        "part": "sentence",
        "children": [
            {
                "id": parse["id"],
                "part": "parse",
                "children": [node(step) for step in walk(parse)],
            }
        ],
    }


def strategies_in(tree: dict[str, Any]) -> set[str]:
    """Every strategy a grain tree reaches.

    Examples:
        >>> strategies_in({"id": "s", "part": "sentence", "children": [
        ...     {"id": "a", "part": "strategy", "children": []}]})
        {'a'}
    """
    found = {tree["id"]} if tree["part"] == "strategy" else set()
    for child in tree["children"]:
        found |= strategies_in(child)
    return found


def parts_tree(knowledge_base: KnowledgeBase, noun: str, seen: tuple = ()) -> dict:
    """A noun seen down: its parts, and theirs, as a tree of ``{"id", "part",
    "role", "children"}``.

    Examples:
        >>> kb = {"est": {"id": "est", "part": "noun", "parts": {"mean": "f"}},
        ...       "f": {"id": "f", "part": "noun"}}
        >>> tree = parts_tree(kb, "est")
        >>> [(c["role"], c["id"]) for c in tree["children"]]
        [('mean', 'f')]
    """
    parts = {} if noun in seen else knowledge_base.get(noun, {}).get("parts", {})
    return {
        "id": noun,
        "part": "noun",
        "role": "",
        "children": [
            {**parts_tree(knowledge_base, name, (*seen, noun)), "role": role}
            for role, name in parts.items()
        ],
    }


def order_edges(
    knowledge_base: KnowledgeBase, members: set[str]
) -> set[tuple[str, str]]:
    """The edges a learning order must respect among some entries: ``(before,
    after)`` for a step and the strategy built from it, a principle and a strategy
    that requires it, and a principle and a principle that requires it."""
    edges = set()
    for name in members:
        entry = knowledge_base[name]
        for before in [*entry.get("steps", []), *entry.get("requires", [])]:
            if before in members and before != name:
                edges.add((before, name))
    return edges


def scope_members(knowledge_base: KnowledgeBase, scope: str | None) -> set[str]:
    """The entries a syllabus covers: a course's strategies (every strategy for no
    scope), the steps they are built from, and the principles they rest on."""
    strategies = by_part(knowledge_base, "strategy")
    members = {
        s["id"]
        for s in strategies
        if scope is None or any(c["name"] == scope for c in s.get("courses", []))
    }
    pending = list(members)
    while pending:
        entry = knowledge_base.get(pending.pop(), {})
        for name in [*entry.get("steps", []), *entry.get("requires", [])]:
            if name in knowledge_base and name not in members:
                members.add(name)
                pending.append(name)
    if scope is None:
        members |= {p["id"] for p in by_part(knowledge_base, "principle")}
    return members


def syllabus(
    knowledge_base: KnowledgeBase, scope: str | None = None
) -> list[list[str]]:
    """Entries in learning order, as layers of a topological sort.

    A step comes before the method built from it, and a principle before the
    methods and principles that require it; within a layer, entries are ordered by
    the earliest chapter of the course that teaches them, then by id.

    Args:
        knowledge_base: All entries.
        scope: A course's name, or ``None`` for every strategy and principle.

    Returns:
        Layers: every entry of a layer has all it needs in earlier layers.

    Raises:
        ValueError: If the order has a cycle.

    Examples:
        >>> kb = {
        ...     "p": {"id": "p", "part": "principle"},
        ...     "a": {"id": "a", "part": "strategy", "requires": ["p"],
        ...           "courses": [{"name": "c", "chapter": 2}]},
        ...     "b": {"id": "b", "part": "strategy", "steps": ["a"],
        ...           "courses": [{"name": "c", "chapter": 1}]},
        ... }
        >>> syllabus(kb, "c")
        [['p'], ['a'], ['b']]
    """
    members = scope_members(knowledge_base, scope)
    edges = order_edges(knowledge_base, members)
    needs = {name: {b for b, a in edges if a == name} for name in members}

    def chapter(name: str) -> tuple[int, str]:
        courses = knowledge_base[name].get("courses", [])
        found = [c["chapter"] for c in courses if scope is None or c["name"] == scope]
        return (min(found) if found else 10**6, name)

    layers: list[list[str]] = []
    done: set[str] = set()
    while len(done) < len(members):
        ready = [name for name in members - done if needs[name] <= done]
        if not ready:
            stuck = sorted(members - done)[:5]
            raise ValueError(f"the learning order has a cycle among {stuck}")
        layers.append(sorted(ready, key=chapter))
        done |= set(ready)
    return layers


def courses(knowledge_base: KnowledgeBase) -> list[str]:
    """The courses the strategies are taught in, by name."""
    return sorted(
        {
            c["name"]
            for s in by_part(knowledge_base, "strategy")
            for c in s.get("courses", [])
        }
    )
