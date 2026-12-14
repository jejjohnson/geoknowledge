"""The Usage Guide: how each method misleads or fails, from what the entries say.

Nothing here is authored. Six sections are gathered per strategy from four kinds of
entry: what its name hides, how the code that implements it differs, the misreadings
of the sentences it could serve, why selection did not admit it, the caveats on the
plans that use it, and the principles whose absence would show.
"""

from __future__ import annotations

import dataclasses
from typing import Any

from geokb._src import selection
from geokb._src.entries import Entry, KnowledgeBase, by_part, flatten


#: what each kind of cause means, as a "why not" heading reads it
CAUSES = {
    "mood": "gives another answer than the one asked",
    "precondition": "a declared fact rules it out",
    "undeclared": "a fact it needs was not declared",
    "binding": "the clause does not bind it",
    "budget": "over a budget on its own",
    "other": "other",
}


@dataclasses.dataclass(frozen=True)
class Usage:
    """How one strategy misleads or fails.

    Args:
        strategy: The strategy's id.
        hides: What the name hides, from the strategy's ``hides``.
        differs: ``(implementation link, how its code differs)`` for each link that
            says so.
        misreadings: ``(sentence, which reading, why)`` for the rejected parses and
            near misses of the sentences whose clauses judged the strategy.
        why_not: Each cause of a verdict other than ``admitted``, as ``(kind,
            subject)``, mapped to the clauses that gave it, in order.
        caveats: Measured costs used beyond the sizes timed, and what the bench
            found for plans that use the strategy, one line each.
        at_risk: ``(principle, what going wrong looks like)`` for each principle
            the strategy requires and each one those require.
    """

    strategy: str
    hides: str = ""
    differs: tuple[tuple[str, str], ...] = ()
    misreadings: tuple[tuple[str, str, str], ...] = ()
    why_not: dict[tuple[str, str], tuple[str, ...]] = dataclasses.field(
        default_factory=dict
    )
    caveats: tuple[str, ...] = ()
    at_risk: tuple[tuple[str, str], ...] = ()

    def as_record(self) -> dict[str, Any]:
        """The six sections as plain lists, for the Lexicon's JSON."""
        return {
            "hides": self.hides,
            "differs": [list(pair) for pair in self.differs],
            "misreadings": [list(line) for line in self.misreadings],
            "why_not": [
                [kind, subject, list(clauses)]
                for (kind, subject), clauses in self.why_not.items()
            ],
            "caveats": list(self.caveats),
            "at_risk": [list(pair) for pair in self.at_risk],
        }


def _one_line(text: Any) -> str:
    """Text folded onto one line, as the YAML's folded blocks read."""
    return " ".join(str(text).split())


def misreadings(sentence: Entry) -> list[tuple[str, str, str]]:
    """A sentence's wrong readings: its rejected parses and its near misses.

    Examples:
        >>> sentence = {"id": "s", "parses": [
        ...     {"id": "p", "status": "rejected", "reason": "asks for a flux"}],
        ...     "near_misses": [{"why": "no curve given"}]}
        >>> for line in misreadings(sentence):
        ...     print(line)
        ('s', 'rejected parse p', 'asks for a flux')
        ('s', 'near miss', 'no curve given')
    """
    found = [
        (sentence["id"], f"rejected parse {parse['id']}", _one_line(parse["reason"]))
        for parse in sentence["parses"]
        if parse.get("status") == "rejected"
    ]
    found += [
        (sentence["id"], "near miss", _one_line(miss["why"]))
        for miss in sentence.get("near_misses", [])
    ]
    return found


def at_risk(knowledge_base: KnowledgeBase, strategy: Entry) -> list[tuple[str, str]]:
    """The principles a strategy requires, and those they require, with what going
    wrong looks like from outside (``reveals``).

    Examples:
        >>> kb = {"p": {"id": "p", "part": "principle", "reveals": ["bias"],
        ...             "requires": ["q"]},
        ...       "q": {"id": "q", "part": "principle", "reveals": ["drift", "noise"]}}
        >>> at_risk(kb, {"requires": ["p"]})
        [('p', 'bias'), ('q', 'drift'), ('q', 'noise')]
    """
    found: list[tuple[str, str]] = []
    seen: set[str] = set()
    todo = list(strategy.get("requires", []))
    while todo:
        name = todo.pop(0)
        principle = knowledge_base.get(name)
        if name in seen or principle is None or principle["part"] != "principle":
            continue
        seen.add(name)
        found += [(name, line) for line in principle.get("reveals", [])]
        todo += principle.get("requires", [])
    return found


def usage_index(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None = None
) -> dict[str, Usage]:
    """The Usage Guide of every strategy, from one pass of selection per sentence.

    Args:
        knowledge_base: All entries.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        A ``Usage`` per strategy id, every strategy included.
    """
    bench = bench or {}
    why_not: dict[str, dict[tuple[str, str], list[str]]] = {}
    read: dict[str, list[tuple[str, str, str]]] = {}
    caveats: dict[str, list[str]] = {}
    for sentence in sorted(by_part(knowledge_base, "sentence"), key=lambda s: s["id"]):
        verdicts, plans = selection.select_sentence(knowledge_base, sentence, bench)
        wrong = misreadings(sentence)
        for parse in sentence["parses"]:
            if parse["id"] not in verdicts:
                continue
            for clause, _ in flatten(parse):
                for verdict in verdicts[parse["id"]][clause]:
                    name = verdict.strategy
                    # a misreading is a lesson for the methods that could serve the
                    # clause: those that give the answer asked and are bound to it
                    if verdict.verdict not in ("wrong_answer", "unbound"):
                        known = read.setdefault(name, [])
                        known += [line for line in wrong if line not in known]
                    if verdict.verdict == "admitted":
                        continue
                    cause = verdict.cause or ("other", verdict.reason)
                    clauses = why_not.setdefault(name, {}).setdefault(cause, [])
                    if clause not in clauses:
                        clauses.append(clause)
        for plan in plans:
            for line in plan.caveats:
                for name in plan.strategies:
                    found = caveats.setdefault(name, [])
                    text = f"{sentence['id']}: {line}"
                    if text not in found:
                        found.append(text)
        for parse in sentence["parses"]:
            if parse["id"] not in verdicts:
                continue
            for clause_id, _ in flatten(parse):
                clause = knowledge_base[clause_id]
                for name in clause.get("bindings", {}):
                    found = caveats.setdefault(name, [])
                    for line in selection.extrapolated(
                        knowledge_base, sentence, clause, name, bench
                    ):
                        text = f"{sentence['id']}, {clause_id}: {line}"
                        if text not in found:
                            found.append(text)
    differs: dict[str, list[tuple[str, str]]] = {}
    for link in by_part(knowledge_base, "implementation"):
        if link.get("differs"):
            text = _one_line(link["differs"])
            differs.setdefault(link["strategy"], []).append((link["id"], text))
    found_usage = {}
    for strategy in by_part(knowledge_base, "strategy"):
        name = strategy["id"]
        found_usage[name] = Usage(
            strategy=name,
            hides=_one_line(strategy.get("hides", "")),
            differs=tuple(sorted(differs.get(name, []))),
            misreadings=tuple(read.get(name, [])),
            why_not={
                cause: tuple(clauses)
                for cause, clauses in sorted(
                    why_not.get(name, {}).items(), key=lambda kv: (-len(kv[1]), kv[0])
                )
            },
            caveats=tuple(caveats.get(name, [])),
            at_risk=tuple(at_risk(knowledge_base, strategy)),
        )
    return found_usage


def usage(
    knowledge_base: KnowledgeBase, strategy: str, bench: dict[str, Entry] | None = None
) -> Usage:
    """How one strategy misleads or fails, in six sections.

    Args:
        knowledge_base: All entries.
        strategy: The strategy's id.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        The strategy's ``Usage``; it runs selection over every sentence, so for many
        strategies call ``usage_index`` once instead.

    Examples:
        >>> kb = {
        ...     "s": {"id": "s", "part": "strategy", "verb": "v", "hides": "a guess",
        ...           "requires": ["p"]},
        ...     "p": {"id": "p", "part": "principle", "reveals": ["bias"]},
        ...     "l": {"id": "l", "part": "implementation", "strategy": "s",
        ...           "differs": "rounds early"},
        ... }
        >>> found = usage(kb, "s")
        >>> found.hides, found.differs, found.at_risk
        ('a guess', (('l', 'rounds early'),), (('p', 'bias'),))
    """
    return usage_index(knowledge_base, bench)[strategy]
