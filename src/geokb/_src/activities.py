"""The four activities: what people ask of a system, read off the stored questions.

A sentence may name one activity, and an attribution says which of its three questions
is meant. The tag is optional, because more than half the stored questions are a step
inside a larger one, a check of our own tools, or a choice of what to do, and none of
those asks anything of the world. Nothing here guesses a tag: it counts what is there,
so a gap shows as a system that asks an activity nowhere.
"""

from __future__ import annotations

from geokb._src.entries import Entry, KnowledgeBase, by_part, home


# What an activity entry says.
FIELDS = ("summary", "like", "check_first", "scored_on")
# The three questions an attribution can be, from the evidence course.
KINDS = ("source", "event", "intervention")


def asked(knowledge_base: KnowledgeBase) -> dict[str, dict[str, list[str]]]:
    """Every activity, with the sentences that name it, grouped by system.

    An activity no sentence names comes back with no systems at all, which is how a
    gap is read: the base can answer that kind of question nowhere.

    Examples:
        >>> kb = {"activity.discovery": {"id": "activity.discovery",
        ...           "part": "activity"},
        ...       "activity.monitoring": {"id": "activity.monitoring",
        ...           "part": "activity"},
        ...       "q": {"id": "q", "part": "sentence", "activity": "discovery",
        ...             "_file": "domain/earth/methane/sentences/q.yaml"}}
        >>> asked(kb)["discovery"]
        {'earth': ['q']}
        >>> asked(kb)["monitoring"]
        {}
    """
    found: dict[str, dict[str, list[str]]] = {
        entry["id"].removeprefix("activity."): {}
        for entry in by_part(knowledge_base, "activity")
    }
    for sentence in by_part(knowledge_base, "sentence"):
        name = sentence.get("activity")
        if name is None:
            continue
        system, _ = home(sentence)
        found.setdefault(name, {}).setdefault(system or "", []).append(sentence["id"])
    return found


def attributions(knowledge_base: KnowledgeBase) -> dict[str, list[str]]:
    """The three kinds of attribution, each with the sentences that ask it.

    Examples:
        >>> kb = {"q": {"id": "q", "part": "sentence", "activity": "attribution",
        ...             "attribution": "event"}}
        >>> attributions(kb)["event"], attributions(kb)["source"]
        (['q'], [])
    """
    found: dict[str, list[str]] = {kind: [] for kind in KINDS}
    for sentence in by_part(knowledge_base, "sentence"):
        if sentence.get("activity") != "attribution":
            continue
        found.setdefault(sentence["attribution"], []).append(sentence["id"])
    return found


def untagged(knowledge_base: KnowledgeBase) -> list[Entry]:
    """The stored questions that name no activity, which is most of them."""
    return [
        sentence
        for sentence in by_part(knowledge_base, "sentence")
        if sentence.get("activity") is None
    ]
