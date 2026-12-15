"""The Field Guide: per verb, a key from what a reader knows to the methods that fit.

The key asks the questions selection asks, in the order it judges: the kind of
answer, what the answer must be, then each fact a remaining method's preconditions
read. A leaf holds the methods selection would admit once a clause binds them, the
methods that would still wait on a fact answered "not known", and for each method
what its contract needs that its rivals' do not and what it costs.
"""

from __future__ import annotations

import dataclasses
from typing import Any

from geokb._src import selection
from geokb._src.entries import Entry, KnowledgeBase, by_part


#: the answer a reader gives when they do not know a fact
NOT_KNOWN = "not known"
#: what each branch asks, in the words the Lexicon shows
ASKS = {
    "answer_kind": "What kind of answer?",
    "requirement": "What must the answer be?",
    "property": "What do you know about your data?",
}


@dataclasses.dataclass(frozen=True)
class Leaf:
    """The methods left at the end of a path of the key.

    Args:
        admitted: Methods selection admits once the clause binds them and their
            own conditions hold.
        waiting: Methods that wait on a fact the path answered "not known".
        conditions: For an admitted method, the facts only it reads, which the
            key does not branch on, with what it needs of each.
    """

    admitted: tuple[str, ...]
    waiting: tuple[str, ...] = ()
    conditions: tuple[tuple[str, tuple[tuple[str, Any], ...]], ...] = ()


@dataclasses.dataclass(frozen=True)
class Branch:
    """One question of the key, and where each answer leads.

    Args:
        asks: ``answer_kind``, ``requirement`` or ``property``.
        subject: What is asked about: the verb, the question kind or the property.
        answers: Each answer and the branch or leaf it leads to.
        values: For a fact, the value each answer declares ("unknown" for "not
            known"), as a sentence would declare it.
    """

    asks: str
    subject: str
    answers: dict[str, Branch | Leaf]
    values: dict[str, Any] = dataclasses.field(default_factory=dict)


def _judged_mood(strategy: Entry, kind: str, requirement: str) -> Entry | None:
    """The mood selection judges for a question, or ``None`` when it gives another."""
    clause = {"question": {"kind": kind, "requirement": requirement}}
    moods = selection.answering_moods(strategy, clause)
    return moods[0] if moods else None


def _answers_for(required: list[Any]) -> list[tuple[str, Any]]:
    """The answers a property's question offers, each with a value to declare.

    Values a mood needs are offered as they are; a minimum is offered as itself
    and, below the lowest minimum, as a value that meets none.

    Examples:
        >>> _answers_for([True])
        [('True', True), ('False', False)]
        >>> _answers_for(["gaussian", "poisson"])
        [('gaussian', 'gaussian'), ('poisson', 'poisson'), ('something else', '…')]
        >>> _answers_for([{"min": 10}, {"min": 3}])
        [('at least 3', 3), ('at least 10', 10), ('less than 3', 2)]
    """
    minimums = sorted({value["min"] for value in required if isinstance(value, dict)})
    if minimums:
        offered = [(f"at least {low:g}", low) for low in minimums]
        # one below the lowest minimum meets none of them
        below = minimums[0] - 1
        return [*offered, (f"less than {minimums[0]:g}", below)]
    values = sorted({value for value in required}, key=str)
    if all(isinstance(value, bool) for value in values):
        return [(str(value), value) for value in (True, False)]
    return [*((str(value), value) for value in values), ("something else", "…")]


def _verdict(mood: Entry, declared: dict[str, Any]) -> str:
    """Selection's verdict on a mood's facts: ``admitted``, ``waiting`` or ``out``.

    Read from ``selection.first_failed_fact``, so the key judges facts in the
    mood's order exactly as selection does.

    Examples:
        >>> mood = {"preconditions": {"a": True, "b": True}}
        >>> _verdict(mood, {"a": "unknown", "b": False})
        'waiting'
        >>> _verdict(mood, {"a": False}), _verdict(mood, {"a": True, "b": True})
        ('out', 'admitted')
    """
    failed = selection.first_failed_fact(mood, declared)
    if failed is None:
        return "admitted"
    return "waiting" if failed[0] == "undeclared" else "out"


def _split(alive: list[tuple[Entry, Entry]], declared: dict[str, Any]) -> str | None:
    """The shared fact that splits the methods still in play most evenly, or ``None``.

    Only a fact two or more methods in play read is asked: a fact only one reads
    is shown as that method's condition in the leaf, so the key does not multiply
    out over facts that tell nothing apart. The most even split goes first; ties go
    to the name.
    """
    readers: dict[str, int] = {}
    for _, mood in alive:
        for fact in mood.get("preconditions", {}):
            if fact not in declared:
                readers[fact] = readers.get(fact, 0) + 1
    shared = {fact: count for fact, count in readers.items() if count > 1}
    if not shared:
        return None
    total = len(alive)
    return min(shared, key=lambda fact: (abs(2 * shared[fact] - total), fact))


def _in_play(mood: Entry, declared: dict[str, Any]) -> bool:
    """Whether nothing declared so far rules a mood out or leaves it waiting."""
    for fact, required in mood.get("preconditions", {}).items():
        if fact not in declared:
            continue
        if declared[fact] == "unknown" or not selection.holds(required, declared[fact]):
            return False
    return True


def _key_of_facts(
    moods: list[tuple[Entry, Entry]], declared: dict[str, Any]
) -> Branch | Leaf:
    """Ask the shared facts the moods still in play read, until none is left."""
    alive = [(strategy, mood) for strategy, mood in moods if _in_play(mood, declared)]
    fact = _split(alive, declared)
    if fact is None:
        conditions = tuple(
            (
                strategy["id"],
                tuple(
                    (name, required)
                    for name, required in mood.get("preconditions", {}).items()
                    if name not in declared
                ),
            )
            for strategy, mood in sorted(alive, key=lambda pair: pair[0]["id"])
        )
        dead = [(s, m) for s, m in moods if not _in_play(m, declared)]
        waiting = tuple(
            sorted(s["id"] for s, m in dead if _verdict(m, declared) == "waiting")
        )
        return Leaf(
            tuple(name for name, _ in conditions),
            waiting,
            tuple((name, facts) for name, facts in conditions if facts),
        )
    required = [
        mood["preconditions"][fact]
        for _, mood in alive
        if fact in mood.get("preconditions", {})
    ]
    # a fact nobody declares leaves every method that reads it waiting
    values = {**dict(_answers_for(required)), NOT_KNOWN: "unknown"}
    answers = {
        label: _key_of_facts(moods, {**declared, fact: value})
        for label, value in values.items()
    }
    return Branch("property", fact, answers, values)


def key(knowledge_base: KnowledgeBase, verb: str) -> Branch:
    """The key for one verb: answer kind, then requirement, then the facts.

    Algorithm:
        1. Branch on the question kinds the verb's methods answer.
        2. Under each, branch on the requirements of that kind they satisfy.
        3. Keep the methods whose judged mood answers the pair, then ask the fact
           two or more of them read that splits them most evenly, once per value
           a mood needs, a value that meets none, and "not known". A fact only one
           method reads becomes that method's condition in the leaf.

    Args:
        knowledge_base: All entries.
        verb: The verb a clause would have.

    Returns:
        The root branch, which asks the kind of answer.

    Examples:
        >>> def method(name, **facts):
        ...     mood = {"question": "q", "requirement": "r", "preconditions": facts}
        ...     return {"id": name, "part": "strategy", "verb": "v",
        ...             "satisfies": [mood]}
        >>> kb = {"v": {"id": "v", "part": "verb"},
        ...       "a": method("a", sorted=True), "b": method("b", sorted=False),
        ...       "c": method("c", noise="gaussian")}
        >>> facts = key(kb, "v").answers["q"].answers["r"]
        >>> facts.subject, facts.answers["True"].admitted
        ('sorted', ('a', 'c'))
        >>> facts.answers["True"].conditions
        (('c', (('noise', 'gaussian'),)),)
        >>> facts.answers["not known"].waiting
        ('a', 'b')
    """
    methods = selection.candidates(knowledge_base, verb)
    kinds: dict[str, set[str]] = {}
    for strategy in methods:
        for mood in strategy["satisfies"]:
            kinds.setdefault(mood["question"], set()).add(mood["requirement"])
    by_kind: dict[str, Branch | Leaf] = {}
    for kind in sorted(kinds):
        by_requirement: dict[str, Branch | Leaf] = {}
        for requirement in sorted(kinds[kind]):
            remaining = []
            for strategy in methods:
                mood = _judged_mood(strategy, kind, requirement)
                if mood is not None:
                    remaining.append((strategy, mood))
            by_requirement[requirement] = _key_of_facts(remaining, {})
        by_kind[kind] = Branch("requirement", kind, by_requirement)
    return Branch("answer_kind", verb, by_kind)


def paths(node: Branch | Leaf) -> list[tuple[list[tuple[str, str, str]], Leaf]]:
    """Every path of a key to its leaf, as (asks, subject, answer) steps.

    Examples:
        >>> tree = Branch("answer_kind", "v", {"q": Leaf(("a",))})
        >>> [(steps, leaf.admitted) for steps, leaf in paths(tree)]
        [([('answer_kind', 'v', 'q')], ('a',))]
    """
    if isinstance(node, Leaf):
        return [([], node)]
    found = []
    for answer, below in node.answers.items():
        for steps, leaf in paths(below):
            found.append(([(node.asks, node.subject, answer), *steps], leaf))
    return found


def apart(knowledge_base: KnowledgeBase, admitted: tuple[str, ...]) -> dict[str, Any]:
    """What tells the methods of a leaf apart once the facts are asked.

    For each method: the inputs its contract needs that every other method of
    the leaf lacks (step 4 of the design, what you have), and its declared time,
    sensitivity and approximation with their basis (step 5, how big and how good).

    Examples:
        >>> kb = {"a": {"id": "a", "contract": {"inputs": {"x": {}, "prior": {}}},
        ...             "costs": {"time": {"expr": "n**3", "basis": "derived"}}},
        ...       "b": {"id": "b", "contract": {"inputs": {"x": {}}},
        ...             "costs": {"time": {"expr": "n", "basis": "illustrative"}}}}
        >>> apart(kb, ("a", "b"))["a"]
        {'needs': ['prior'], 'costs': {'time': ['n**3', 'derived']}}
    """
    found: dict[str, Any] = {}
    for name in admitted:
        strategy = knowledge_base[name]
        own = set(strategy.get("contract", {}).get("inputs", {}))
        others = [
            set(knowledge_base[other].get("contract", {}).get("inputs", {}))
            for other in admitted
            if other != name
        ]
        needs = sorted(own - set().union(*others)) if others else []
        declared = {
            criterion: [cost["expr"], cost.get("basis", "")]
            for criterion in ("time", "sensitivity", "approximation")
            if (cost := strategy.get("costs", {}).get(criterion))
        }
        found[name] = {"needs": needs, "costs": declared}
    return found


def as_record(knowledge_base: KnowledgeBase, node: Branch | Leaf) -> dict[str, Any]:
    """A key as plain data for the Lexicon page."""
    if isinstance(node, Leaf):
        return {
            "admitted": list(node.admitted),
            "waiting": list(node.waiting),
            "conditions": {
                name: [[fact, str(required)] for fact, required in facts]
                for name, facts in node.conditions
            },
            "apart": apart(knowledge_base, node.admitted)
            if len(node.admitted) > 1
            else {},
        }
    return {
        "asks": node.asks,
        "subject": node.subject,
        "answers": {
            answer: as_record(knowledge_base, below)
            for answer, below in node.answers.items()
        },
        "values": {answer: str(value) for answer, value in node.values.items()},
    }


def field_guide(knowledge_base: KnowledgeBase) -> dict[str, dict[str, Any]]:
    """The key of every verb some method answers for, as plain data."""
    return {
        verb["id"]: as_record(knowledge_base, key(knowledge_base, verb["id"]))
        for verb in by_part(knowledge_base, "verb")
        if selection.candidates(knowledge_base, verb["id"])
    }
