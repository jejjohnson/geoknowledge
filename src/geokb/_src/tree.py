"""The tree of systems and rules, as the Lexicon reads it: the place each entry is
filed under, and the places that can be read from each system and application."""

from __future__ import annotations

from typing import Any

from geokb._src.entries import (
    EVERYWHERE,
    Entry,
    KnowledgeBase,
    by_part,
    home,
    may_build_on,
    rule,
)


def place(knowledge_base: KnowledgeBase, entry: Entry) -> str:
    """Where an entry sits in the tree.

    A place is a kind of rule (``rule.physics``), a system (``earth``) or one of its
    applications (``earth/ocean``). The grammar and the platforms belong to no place,
    and an implementation sits where the strategy it implements does.

    Examples:
        >>> place({}, {"layer": "domain", "_file": "domain/earth/ocean/nouns.yaml"})
        'earth/ocean'
        >>> place({}, {"layer": "general", "_file": "general/physics/verbs.yaml"})
        'rule.physics'
        >>> place({}, {"layer": "core", "_file": "core/verbs.yaml"})
        ''
    """
    implemented = knowledge_base.get(entry.get("strategy", ""))
    if entry["layer"] == "implementation" and implemented:
        return place(knowledge_base, implemented)
    if entry["layer"] == "general":
        return rule(entry)
    return "/".join(name for name in home(entry) if name)


def readable(knowledge_base: KnowledgeBase, application: str) -> list[str]:
    """The places an application may build on, by the validator's own rule.

    Args:
        knowledge_base: All entries.
        application: The application's place, such as ``earth/ocean``.

    Returns:
        The places in id order: its own, its system, and the rules it obeys.
    """
    asking = {"layer": "domain", "_file": f"domain/{application}/sentences.yaml"}
    filed: dict[str, Entry] = {}
    for entry in knowledge_base.values():
        if entry["layer"] in ("general", "domain"):
            filed.setdefault(place(knowledge_base, entry), entry)
    return sorted(
        name
        for name, entry in filed.items()
        if may_build_on(knowledge_base, asking, entry)
    )


def tree(knowledge_base: KnowledgeBase) -> dict[str, Any]:
    """The tree as one record: the rules, the systems, and what each place reads.

    Returns:
        ``rules`` and ``systems`` in the order their files list them; ``everywhere``,
        the rules that hold with no application declaring them; and ``reads``,
        the places whose entries belong to a reader at each system or application. A
        system reads what any of its applications does.
    """
    systems: list[dict[str, Any]] = []
    reads: dict[str, list[str]] = {}
    for system in by_part(knowledge_base, "system"):
        name = system["id"].removeprefix("system.")
        applications = []
        for application, declared in system["applications"].items():
            own = f"{name}/{application}"
            reads[own] = readable(knowledge_base, own)
            applications.append(
                {
                    "place": own,
                    "within": declared.get("within"),
                    "obeys": list(declared["obeys"]),
                }
            )
        reads[name] = sorted(
            {seen for each in applications for seen in reads[each["place"]]}
        )
        systems.append(
            {"place": name, "summary": system["summary"], "applications": applications}
        )
    return {
        "rules": [
            {"id": kind["id"], "summary": kind["summary"]}
            for kind in knowledge_base.values()
            if kind["part"] == "rule"
        ],
        "everywhere": sorted(EVERYWHERE),
        "systems": systems,
        "reads": reads,
    }
