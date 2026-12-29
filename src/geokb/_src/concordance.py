"""The concordance: every use of a word with its role, and what it is found with.

A strategy's page already lists the sentences that select it. The concordance gives
every word the same list, read from ``validate.uses`` (the role each use plays) and
from the parses of the literature, walked as trees so a ``for each`` or ``group by``
phrase keeps its shape.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from geokb._src.entries import Entry, KnowledgeBase, Step, by_part, walk
from geokb._src.validate import uses


#: what each role means, as a concordance line reads it
ROLES = {
    "verb": "verb of",
    "kind": "the kind of",
    "part": "part of",
    "requires": "required by",
    "step": "step of",
    "answers": "answered by",
    "requirement": "required of",
    "input": "input of",
    "output": "output of",
    "given": "given to",
    "binding": "bound by",
    "group_by": "grouped by in",
    "strategy": "implemented by",
    "clause": "clause of",
    "supplies": "supplied by",
    "sentence": "sentence of",
    "scale_of": "has the scale variant",
    "notation": "notation of",
    "contract": "contract of",
    "see_also": "seen also from",
    "replaced_by": "took over from",
    "disagrees_with": "disagreed with by",
    "declares": "declared by",
    "asks": "asked about by",
    "precondition": "needed by a precondition of",
    "has": "held by",
}

#: the kinds of collocation, as the Lexicon names them
KINDS = {
    "same_clause": "nouns in the same clause",
    "verbs": "verbs whose clauses take it",
    "takes": "nouns its clauses take, are given and give",
    "declared_with": "properties declared with it",
    "runs": "runs of clauses it is in",
}


def _extra_uses(entry: Entry) -> list[tuple[str, str]]:
    """Uses ``validate.uses`` leaves out because no rule checks them as references:
    the properties a mood's preconditions need, and those a noun holds."""
    found = [
        (key, "precondition")
        for mood in entry.get("satisfies", [])
        for key in mood.get("preconditions", {})
    ]
    if entry.get("part") == "noun":
        found += [(name, "has") for name in entry.get("properties", [])]
    return found


def accepted_parses(sentence: Entry) -> list[Entry]:
    """The parses of a sentence that are readings of it, not rejected misreadings.

    Examples:
        >>> sentence = {"parses": [{"clauses": ["a"]},
        ...                        {"status": "rejected", "clauses": ["b"]}]}
        >>> [parse["clauses"] for parse in accepted_parses(sentence)]
        [['a']]
    """
    return [p for p in sentence["parses"] if p.get("status") != "rejected"]


def _clause_ids(steps: tuple[Step, ...]) -> list[str]:
    """Every clause in a walked parse, phrases opened, in order."""
    found: list[str] = []
    for step in steps:
        found += [step.clause] if step.clause else _clause_ids(step.steps)
    return found


def clause_sentences(knowledge_base: KnowledgeBase) -> dict[str, list[str]]:
    """For each clause, the sentences whose readings use it, in id order.

    Examples:
        >>> kb = {"s": {"id": "s", "part": "sentence",
        ...             "parses": [{"clauses": [{"for_each": "x", "clauses": ["c"]}]}]}}
        >>> clause_sentences(kb)
        {'c': ['s']}
    """
    found: dict[str, list[str]] = {}
    for sentence in sorted(by_part(knowledge_base, "sentence"), key=lambda s: s["id"]):
        for parse in accepted_parses(sentence):
            for name in _clause_ids(walk(parse)):
                users = found.setdefault(name, [])
                if sentence["id"] not in users:
                    users.append(sentence["id"])
    return found


def concordance_index(
    knowledge_base: KnowledgeBase,
) -> dict[str, list[tuple[str, str, str]]]:
    """Every word's concordance lines at once: ``concordance`` for every id.

    A use inside a clause is shown in the sentences that read through that clause, as
    ``(sentence, clause, role)``; a clause no sentence uses, and every other use, is
    ``(entry, "", role)``.

    Examples:
        >>> kb = {
        ...     "s": {"id": "s", "part": "sentence", "parses": [{"clauses": ["c"]}],
        ...           "declares": {"p": "yes"}},
        ...     "c": {"id": "c", "part": "clause", "verb": "map", "input": "a",
        ...           "output": "b", "question": {"kind": "point_value"}},
        ... }
        >>> index = concordance_index(kb)
        >>> index["a"], index["p"]
        ([('s', 'c', 'input')], [('s', '', 'declares')])
    """
    in_sentences = clause_sentences(knowledge_base)
    lines: dict[str, list[tuple[str, str, str]]] = {}
    for entry in sorted(knowledge_base.values(), key=lambda e: e["id"]):
        # a figure shows a word, which attests nothing: the Gallery lists it instead
        if entry["part"] == "figure":
            continue
        read = (
            {c for p in accepted_parses(entry) for c in _clause_ids(walk(p))}
            if entry["part"] == "sentence"
            else set()
        )
        for name, role in [*uses(entry), *_extra_uses(entry)]:
            # a clause only a rejected reading uses is a misreading, not a use
            if role == "clause" and name not in read:
                continue
            if entry["part"] == "clause" and in_sentences.get(entry["id"]):
                found = [(s, entry["id"], role) for s in in_sentences[entry["id"]]]
            else:
                found = [(entry["id"], "", role)]
            known = lines.setdefault(name, [])
            known += [line for line in found if line not in known]
    return lines


def concordance(knowledge_base: KnowledgeBase, name: str) -> list[tuple[str, str, str]]:
    """Where a word is used, each line with the entry, the clause and the role.

    Args:
        knowledge_base: All entries.
        name: The id of a noun, verb, property or any other entry.

    Returns:
        Lines of ``(entry using it, clause or "", role)``; the roles are those of
        ``validate.uses`` and two more, ``precondition`` (a property a mood needs)
        and ``has`` (a property a noun holds). Empty for a word nothing uses.

    Examples:
        >>> kb = {"n": {"id": "n", "part": "noun", "parts": {"x": "m"},
        ...             "properties": ["grid"]}}
        >>> concordance(kb, "m"), concordance(kb, "grid"), concordance(kb, "n")
        ([('n', '', 'part')], [('n', '', 'has')], [])
    """
    return concordance_index(knowledge_base).get(name, [])


def _runs(steps: tuple[Step, ...]) -> list[tuple[str, ...]]:
    """Runs of two and three clauses that follow each other inside one phrase;
    a phrase ends a run, and its own clauses make runs of their own."""
    found: list[tuple[str, ...]] = []
    stretch: list[str] = []
    for step in [*steps, None]:
        if step is not None and step.clause:
            stretch.append(step.clause)
            continue
        for size in (2, 3):
            found += [
                tuple(stretch[i : i + size]) for i in range(len(stretch) - size + 1)
            ]
        stretch = []
        if step is not None:
            found += _runs(step.steps)
    return found


def runs(parse: Entry) -> list[tuple[str, ...]]:
    """Runs of two and three clauses in a parse, kept inside their phrase.

    Examples:
        >>> phrase = {"for_each": "year", "clauses": ["b", "c"]}
        >>> runs({"clauses": ["a", phrase, "d", "e"]})
        [('b', 'c'), ('d', 'e')]
    """
    return _runs(walk(parse))


def _counted(counter: Counter[str]) -> list[tuple[str, int]]:
    """A counter as (name, count) pairs, the most frequent first."""
    return sorted(counter.items(), key=lambda pair: (-pair[1], pair[0]))


def collocations_index(knowledge_base: KnowledgeBase) -> dict[str, dict[str, Any]]:
    """Every word's collocations at once: ``collocations`` for every id."""
    found: dict[str, dict[str, Counter[str]]] = {}

    def add(name: str, kind: str, other: str) -> None:
        found.setdefault(name, {}).setdefault(kind, Counter())[other] += 1

    for sentence in by_part(knowledge_base, "sentence"):
        declared = sorted(sentence.get("declares", {}))
        for name in declared:
            for other in declared:
                if other != name:
                    add(name, "declared_with", other)
        for parse in accepted_parses(sentence):
            steps = walk(parse)
            for name in _clause_ids(steps):
                clause = knowledge_base.get(name)
                if clause is None:
                    continue
                nouns = sorted(
                    {clause["input"], clause["output"], *clause.get("given", [])}
                )
                for noun in nouns:
                    add(noun, "verbs", clause["verb"])
                    for other in nouns:
                        if other != noun:
                            add(noun, "same_clause", other)
                for noun in nouns:
                    add(clause["verb"], "takes", noun)
            for run in _runs(steps):
                label = " → ".join(run)
                for name in dict.fromkeys(run):
                    add(name, "runs", label)
    return {
        name: {kind: _counted(counter) for kind, counter in kinds.items()}
        for name, kinds in found.items()
    }


def collocations(knowledge_base: KnowledgeBase, name: str) -> dict[str, Any]:
    """What a word is found with in the literature, by kind, with counts.

    Counted over the readings of every sentence (rejected parses left out): nouns in
    the same clause, the verbs whose clauses take a noun, the nouns a verb's clauses
    take and give, properties declared by the same sentence, and the runs of two or
    three clauses a clause is in, never across a ``for each`` or ``group by`` phrase.

    Args:
        knowledge_base: All entries.
        name: The id of a noun, verb, property or clause.

    Returns:
        Each kind of ``KINDS`` the word has, mapped to ``(other, count)`` pairs, the
        most frequent first; kinds with nothing in them are left out.

    Examples:
        >>> kb = {
        ...     "s": {"id": "s", "part": "sentence",
        ...           "parses": [{"clauses": ["c", "c"]}],
        ...           "declares": {"p": 1, "q": 2}},
        ...     "c": {"id": "c", "part": "clause", "verb": "map", "input": "a",
        ...           "output": "b", "question": {"kind": "point_value"}},
        ... }
        >>> collocations(kb, "a")
        {'verbs': [('map', 2)], 'same_clause': [('b', 2)]}
        >>> collocations(kb, "p"), collocations(kb, "c")
        ({'declared_with': [('q', 1)]}, {'runs': [('c → c', 1)]})
    """
    return collocations_index(knowledge_base).get(name, {})
