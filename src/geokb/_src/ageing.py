"""How an entry ages: when its sources were last read, what result would make us drop
it, what took over from it, and which entry says otherwise. Any entry may have these
fields."""

from __future__ import annotations

from datetime import date

from geokb._src.entries import Entry, KnowledgeBase


# The roles that mention an entry without building on it, so a replaced one keeps them.
MENTIONS = (
    "strategy",
    "scale_of",
    "see_also",
    "illustrates",
    "asks",
    "replaced_by",
    "disagrees_with",
)


def day(name: str, key: str, value: object) -> tuple[date | None, list[str]]:
    """A day written in quotes, or what is wrong with it.

    Examples:
        >>> day("x", "from", "1972-01-01")
        (datetime.date(1972, 1, 1), [])
        >>> day("x", "from", 1972)
        (None, ["x: from is not a day in quotes, as '1972-01-01'"])
    """
    try:
        return date.fromisoformat(value), []
    except (TypeError, ValueError):
        return None, [f"{name}: {key} is not a day in quotes, as '1972-01-01'"]


def check(
    knowledge_base: KnowledgeBase, entry: Entry, uses: list[tuple[str, str]]
) -> list[str]:
    """The fields that say how an entry ages, and no use of an entry that was replaced.

    Args:
        knowledge_base: Every entry.
        entry: The entry to check.
        uses: What the entry uses, each with its role (``validate.uses``).
    """
    name = entry["id"]
    found = []
    if "looked_up" in entry:
        found += day(name, "looked_up", entry["looked_up"])[1]
        if not entry.get("sources"):
            found.append(f"{name}: was looked up, but names no source")
    if "retire_if" in entry and not str(entry["retire_if"] or "").strip():
        found.append(f"{name}: retire_if says no result that would retire it")
    if "replaced_by" in entry:
        found += _check_replaced(knowledge_base, entry)
    for other, why in (entry.get("disagrees_with") or {}).items():
        if other == name:
            found.append(f"{name}: disagrees with itself")
        if not str(why or "").strip():
            found.append(f"{name}: does not say where it and {other} each hold")
    if "replaced_by" not in entry:
        found += [
            f"{name}: uses {other}, replaced by {knowledge_base[other]['replaced_by']}"
            for other, role in dict.fromkeys(uses)
            if role not in MENTIONS and "replaced_by" in knowledge_base.get(other, {})
        ]
    return found


def _check_replaced(knowledge_base: KnowledgeBase, entry: Entry) -> list[str]:
    """What replaced an entry is of the same part, and has not been replaced itself."""
    name, other = entry["id"], entry["replaced_by"]
    if not other:
        return [f"{name}: replaced_by names no entry"]
    target = knowledge_base.get(other)
    if target is None:
        return []  # reported with every other unknown reference
    found = []
    if target.get("part") != entry.get("part"):
        found.append(f"{name}: is replaced by {other}, which is a {target['part']}")
    if "replaced_by" in target:
        found.append(f"{name}: is replaced by {other}, which was replaced too")
    return found


def disagreements(knowledge_base: KnowledgeBase, name: str) -> dict[str, str]:
    """The entries that say otherwise than one entry, each with where the two hold,
    whichever of the two says so.

    Examples:
        >>> kb = {"a": {"id": "a", "disagrees_with": {"b": "a holds at sea"}},
        ...       "b": {"id": "b"}}
        >>> disagreements(kb, "b")
        {'a': 'a holds at sea'}
    """
    told = {
        other["id"]: other["disagrees_with"][name]
        for other in knowledge_base.values()
        if name in (other.get("disagrees_with") or {})
    }
    return told | (knowledge_base[name].get("disagrees_with") or {})


def oldest_first(knowledge_base: KnowledgeBase) -> list[tuple[str, str]]:
    """The day each entry was looked up and its id, the longest ago first.

    Examples:
        >>> oldest_first({"a": {"id": "a", "looked_up": "2026-12-29"}, "b": {"id": "b"},
        ...               "c": {"id": "c", "looked_up": "2025-01-31"}})
        [('2025-01-31', 'c'), ('2026-12-29', 'a')]
    """
    return sorted(
        (entry["looked_up"], entry["id"])
        for entry in knowledge_base.values()
        if "looked_up" in entry
    )
