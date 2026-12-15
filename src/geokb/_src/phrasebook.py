"""The Phrasebook: patterns bigger than a method and smaller than a sentence.

How a clause fits a method to its nouns repeats across applications: a point method
lifted over draws becomes an interval, a method applied per group of a key, a method
lifted over cells, members or patches, a contract's dims filled in. These binding
idioms are read from the clauses' bindings, and the ``for each`` and ``group by``
phrases of the parses beside them. Chain idioms are runs of verbs that recur in the
literature with clauses of their own: the shape a stored phrase (#42) would take,
listed so its second use is seen when it comes.
"""

from __future__ import annotations

import dataclasses
from typing import Any

from geokb._src.concordance import accepted_parses, runs
from geokb._src.entries import KnowledgeBase, Step, application, by_part, walk
from geokb._src.selection import DRAW


#: what each pattern means, in the order the Phrasebook lists them
PATTERNS = {
    "lifted_over_draw": "a point method applied to every draw, which answers with an "
    "interval",
    "grouped_by": "a method applied to each group of a key, its result scattered back",
    "lifted_over": "a method lifted over a dim it does not know, applied to each slice",
    "dims_filled": "a contract's dim symbols filled in with the clause's dims",
    "for_each_phrase": "a run of clauses repeated for each item of a sentence",
    "group_by_phrase": "a run of clauses repeated for each group of a sentence",
    "chain": "a run of verbs that recurs across sentences, each time with clauses of "
    "its own: the shape a phrase would take",
}


@dataclasses.dataclass(frozen=True)
class Idiom:
    """One pattern, with the places that use it.

    Args:
        pattern: One of ``PATTERNS``.
        over: What it lifts, groups or repeats over (``cell``, ``calendar_day``,
            ``satellite``); the verbs of a chain, joined by " then "; empty for
            ``dims_filled``.
        uses: ``(clause, strategy)`` for a binding idiom, ``(sentence, parse)`` for
            a phrase, ``(sentence, "clause, clause")`` for a chain.
        applications: The applications the uses belong to.
        changes_mood: Whether the pattern changes the answer's mood, as lifting a
            point method over ``draw`` turns a best estimate into an interval.
    """

    pattern: str
    over: str
    uses: tuple[tuple[str, str], ...]
    applications: tuple[str, ...]
    changes_mood: bool = False


def binding_pattern(binding: dict) -> tuple[str, str] | None:
    """The one idiom a binding is filed under, with what it is over, or ``None``.

    A binding may lift and group at once; it is filed under the first that holds of
    lifted over ``draw``, grouped, lifted over another dim, and dims filled in.

    Examples:
        >>> binding_pattern({"lifted_over": ["draw"], "dims": {"n": "obs"}})
        ('lifted_over_draw', 'draw')
        >>> binding_pattern({"grouped": {"by": "days.month", "as": "month"},
        ...                  "lifted_over": ["cell"]})
        ('grouped_by', 'month')
        >>> binding_pattern({"dims": {"n": "obs"}}), binding_pattern({})
        (('dims_filled', ''), None)
    """
    lifted = binding.get("lifted_over", [])
    if DRAW in lifted:
        return ("lifted_over_draw", DRAW)
    if binding.get("grouped"):
        grouped = binding["grouped"]
        return ("grouped_by", grouped.get("as") or grouped.get("by", ""))
    if lifted:
        return ("lifted_over", lifted[0])
    if binding.get("dims"):
        return ("dims_filled", "")
    return None


def _phrases(steps: tuple[Step, ...]) -> list[Step]:
    """Every phrase of a walked parse, nested ones included."""
    found: list[Step] = []
    for step in steps:
        if step.clause is None:
            found += [step, *_phrases(step.steps)]
    return found


def idioms(knowledge_base: KnowledgeBase) -> list[Idiom]:
    """Every binding idiom and phrase of the knowledge base, with its uses.

    Returns:
        One ``Idiom`` per pattern and what it is over, in the order of ``PATTERNS``,
        then by how many uses, most first.

    Examples:
        >>> kb = {
        ...     "c": {"id": "c", "part": "clause", "_file": "domain/geo/methane/c.yaml",
        ...           "bindings": {"m": {"lifted_over": ["draw"]}}},
        ...     "s": {"id": "s", "part": "sentence", "_file": "domain/geo/ocean/s.yaml",
        ...           "parses": [{"id": "p", "status": "accepted", "clauses": [
        ...               {"for_each": "year", "count": "Y", "clauses": ["c"]}]}]},
        ... }
        >>> for idiom in idioms(kb):
        ...     print(idiom.pattern, idiom.over, idiom.uses, idiom.changes_mood)
        lifted_over_draw draw (('c', 'm'),) True
        for_each_phrase year (('s', 'p'),) False
    """
    found: dict[tuple[str, str], dict[str, Any]] = {}
    for clause in sorted(by_part(knowledge_base, "clause"), key=lambda c: c["id"]):
        for strategy, binding in clause.get("bindings", {}).items():
            key = binding_pattern(binding)
            if key is None:
                continue
            record = found.setdefault(key, {"uses": [], "applications": set()})
            record["uses"].append((clause["id"], strategy))
            record["applications"].add(application(clause) or "general")
    for sentence in sorted(by_part(knowledge_base, "sentence"), key=lambda s: s["id"]):
        for parse in accepted_parses(sentence):
            for phrase in _phrases(walk(parse)):
                key = (f"{phrase.phrase}_phrase", str(phrase.over))
                record = found.setdefault(key, {"uses": [], "applications": set()})
                if (sentence["id"], parse["id"]) not in record["uses"]:
                    record["uses"].append((sentence["id"], parse["id"]))
                record["applications"].add(application(sentence) or "general")
    order = list(PATTERNS)
    keys = sorted(
        found, key=lambda k: (order.index(k[0]), -len(found[k]["uses"]), k[1])
    )
    return [
        Idiom(
            pattern=pattern,
            over=over,
            uses=tuple(found[(pattern, over)]["uses"]),
            applications=tuple(sorted(found[(pattern, over)]["applications"])),
            changes_mood=pattern == "lifted_over_draw",
        )
        for pattern, over in keys
    ]


def chain_idioms(knowledge_base: KnowledgeBase) -> list[Idiom]:
    """Runs of verbs that recur in two or more sentences, each with its clauses.

    A run is two or three clauses that follow each other inside one phrase of an
    accepted reading (the Concordance's runs). A run is left out when a longer
    run holding it recurs in the same sentences.

    Examples:
        >>> kb = {name: {"id": name, "part": "clause", "verb": verb}
        ...       for name, verb in [("a", "fit"), ("b", "read"), ("c", "fit"),
        ...                          ("d", "read")]}
        >>> kb["s"] = {"id": "s", "part": "sentence", "_file": "domain/g/x/s.yaml",
        ...            "parses": [{"id": "p", "clauses": ["a", "b"]}]}
        >>> kb["t"] = {"id": "t", "part": "sentence", "_file": "domain/g/y/t.yaml",
        ...            "parses": [{"id": "q", "clauses": ["c", "d"]}]}
        >>> [(i.over, i.uses, i.applications) for i in chain_idioms(kb)]
        [('fit then read', (('s', 'a, b'), ('t', 'c, d')), ('x', 'y'))]
    """
    found: dict[tuple[str, ...], dict[tuple[str, str], str]] = {}
    for sentence in sorted(by_part(knowledge_base, "sentence"), key=lambda s: s["id"]):
        for parse in accepted_parses(sentence):
            for run in runs(parse):
                verbs = tuple(knowledge_base[clause]["verb"] for clause in run)
                use = (sentence["id"], ", ".join(run))
                found.setdefault(verbs, {})[use] = application(sentence) or "general"
    recurring = {
        verbs: uses
        for verbs, uses in found.items()
        if len({sentence for sentence, _ in uses}) > 1
    }

    def sentences(verbs: tuple[str, ...]) -> set[str]:
        return {sentence for sentence, _ in recurring[verbs]}

    kept = [
        verbs
        for verbs in recurring
        if not any(
            len(longer) > len(verbs)
            and any(longer[i : i + len(verbs)] == verbs for i in range(len(longer)))
            and sentences(longer) == sentences(verbs)
            for longer in recurring
        )
    ]
    kept.sort(key=lambda verbs: (-len(recurring[verbs]), verbs))
    return [
        Idiom(
            pattern="chain",
            over=" then ".join(verbs),
            uses=tuple(sorted(recurring[verbs])),
            applications=tuple(sorted(set(recurring[verbs].values()))),
        )
        for verbs in kept
    ]


def binding_idioms(knowledge_base: KnowledgeBase) -> list[Idiom]:
    """The idioms read from the clauses' bindings, phrases left out."""
    return [i for i in idioms(knowledge_base) if not i.pattern.endswith("_phrase")]
