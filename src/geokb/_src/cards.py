"""The card of an application: what is followed, what drives it, what is seen of it and
what can be decided, whatever model later describes it."""

from __future__ import annotations

from pathlib import Path

from geokb._src.entries import Entry, KnowledgeBase, by_part, home


FIELDS = (
    "summary",
    "state",
    "balance",
    "rates",
    "observation",
    "boundary",
    "decision",
    "scale",
)
# What a lever acts on, and the step of the ladder of ``decision_action`` it is.
TOUCHES = {
    "nothing": "loss_only",
    "observation": "observation",
    "rates": "parameters",
    "state": "transition",
}
# Whether what a flow changes speeds the flow up or slows it down.
LOOPS = ("reinforcing", "balancing")
# What the owner of the data lets us do with it, the freest first.
MAY_USE = ("open", "with_credit", "link_only", "unknown")
# Whether the data is about people: not at all, as counts, or one person at a time.
ABOUT_PEOPLE = ("nobody", "counted", "named")


def check(knowledge_base: KnowledgeBase, card: Entry) -> list[str]:
    """Check that a card has every field and that its parts name each other.

    Every state has units, every rate changes a state, every observation is of one, and
    every lever has a goal and touches something the card names. Every stored question
    of the application that asks for a plan uses one of its levers. Every observation
    says whether its data may be used and whether it is about people, and every lever
    says who a wrong choice could hurt.

    Whether the card is a fair picture of the application, and whether a harm is
    acceptable, is for a person to judge.

    Returns:
        One line per problem found, as ``validate`` gives.

    Examples:
        >>> box = {"id": "card.box", "_file": "domain/kitchen/box/card.yaml",
        ...     "summary": "A box that cools.",
        ...     "state": {"heat": {"what": "heat in the box", "units": "J"}},
        ...     "balance": "change = in - out",
        ...     "rates": {"lost": {"what": "to the room", "changes": ["heat"],
        ...                        "loop": "balancing"}},
        ...     "observation": {"probe": {"what": "a thermometer", "of": ["heat"],
        ...         "may_use": "unknown", "about_people": "nobody"}},
        ...     "boundary": "the room", "decision": {},
        ...     "scale": {"size": ["1 cm", "1 m"], "time": ["1 min", "1 day"]}}
        >>> check({}, box)
        []
        >>> opening = {"what": "open the lid", "touches": "rates", "which": ["won"],
        ...            "goal": "cold by noon", "harm": "whoever eats it warm"}
        >>> check({}, {**box, "decision": {"open": opening}})
        ["card.box: open touches 'won', which is not among its rates"]
    """
    name = card["id"]
    system, own = home(card)
    if own is None or Path(card["_file"]).name != "card.yaml" or name != f"card.{own}":
        return [f"{name}: a card is card.<application>, in that folder's card.yaml"]
    missing = [
        key
        for key in FIELDS
        # an application may have nothing to decide, and says so with an empty mapping
        if not card.get(key) and not (key == "decision" and card.get(key) == {})
    ]
    if missing:
        return [f"{name}: no {', '.join(missing)}"]

    found = []
    for state, said in card["state"].items():
        found += _lacks(name, state, said, ("what", "units"))
    for rate, said in card["rates"].items():
        found += _lacks(name, rate, said, ("what", "changes"))
        found += _strays(name, rate, "changes", said.get("changes", []), card, "state")
        if said.get("loop", LOOPS[0]) not in LOOPS:
            found.append(f"{name}: {rate} has an unknown loop {said['loop']!r}")
    for seen, said in card["observation"].items():
        found += _lacks(name, seen, said, ("what", "of"))
        found += _strays(name, seen, "sees", said.get("of", []), card, "state")
        found += _check_allowed(name, seen, said)
    for lever, said in card["decision"].items():
        found += _check_lever(card, lever, said)
    for key in ("size", "time"):
        ends = card["scale"].get(key)
        if not isinstance(ends, list) or len(ends) != 2:
            found.append(f"{name}: scale gives no smallest and largest {key}")

    asked = {s for said in card["decision"].values() for s in said.get("asked_in", [])}
    found += [
        f"{name}: {sentence['id']} asks what to do, and no lever is asked_in it"
        for sentence in by_part(knowledge_base, "sentence")
        if home(sentence) == (system, own)
        and sentence["question"]["kind"] == "plan"
        and sentence["id"] not in asked
    ]
    return found


def may_keep(said: Entry) -> bool:
    """Whether a copy of the data of one observation may be kept in a public place.

    Its owner must allow it, and it must not single out a person, whatever the owner
    allows.

    Examples:
        >>> may_keep({"may_use": "with_credit", "about_people": "counted"})
        True
        >>> may_keep({"may_use": "open", "about_people": "named"})
        False
        >>> may_keep({"may_use": "unknown", "about_people": "nobody"})
        False
    """
    allowed = said["may_use"] in ("open", "with_credit")
    return allowed and said["about_people"] != "named"


def _check_allowed(name: str, seen: str, said: Entry) -> list[str]:
    """An observation says whether its data may be used, whether it is about people,
    and, once its terms are known, where they are written."""
    found = _lacks(name, seen, said, ("may_use", "about_people"))
    for key, words in (("may_use", MAY_USE), ("about_people", ABOUT_PEOPLE)):
        if said.get(key) and said[key] not in words:
            found.append(f"{name}: {seen} has an unknown {key} {said[key]!r}")
    known = said.get("may_use") in MAY_USE[:-1]
    if known and "https://" not in str(said.get("terms")):
        found.append(f"{name}: {seen} does not link its terms")
    return found


def _check_lever(card: Entry, lever: str, said: Entry) -> list[str]:
    """A lever has a goal, and what it touches is named on the card."""
    name = card["id"]
    found = _lacks(name, lever, said, ("what", "touches", "goal", "harm"))
    touched = said.get("touches")
    if touched is not None and touched not in TOUCHES:
        return [*found, f"{name}: {lever} touches {touched!r}, not one of the four"]
    if touched is None or touched == "nothing":
        return found
    found += _lacks(name, lever, said, ("which",))
    return found + _strays(name, lever, "touches", said.get("which", []), card, touched)


def _lacks(card: str, part: str, said: Entry, keys: tuple[str, ...]) -> list[str]:
    """The keys one part of a card leaves out."""
    return [f"{card}: {part} does not say {key!r}" for key in keys if not said.get(key)]


def _strays(
    card: str, part: str, does: str, names: list[str], entry: Entry, field: str
) -> list[str]:
    """The names one part of a card uses that its field does not hold."""
    return [
        f"{card}: {part} {does} {name!r}, which is not among its {field}"
        for name in names
        if name not in entry[field]
    ]
