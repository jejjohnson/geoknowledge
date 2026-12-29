"""The links between systems: what watches what, what crosses between them, and who
acts on which.

A system never builds on another system. A link sits outside both, names their two
cards, and says what one of them gives of the other. Delete a link and both systems
still work, because no card, law or method may name one.
"""

from __future__ import annotations

from pathlib import Path

from geokb._src.entries import Entry, KnowledgeBase, by_part


# What each kind of link says, and the fields only that kind has.
KINDS = {
    "observes": ("of", "sees", "misses", "sample", "delay", "noise"),
    "exchanges_with": ("crosses", "units", "positive"),
    "acts_on": ("lever", "changes"),
}
# Every link says these, whatever its kind.
FIELDS = ("kind", "from", "to", "summary")
# A measured field of an `observes` link: a number and the units it is in.
MEASURED = ("sample", "delay", "noise")


def card_of(knowledge_base: KnowledgeBase, end: str) -> Entry | None:
    """The card at one end of a link, named ``<system>/<application>``.

    Examples:
        >>> kb = {"card.satellite": {"id": "card.satellite", "part": "card",
        ...     "_file": "domain/observing/satellite/card.yaml"}}
        >>> card_of(kb, "observing/satellite")["id"]
        'card.satellite'
        >>> card_of(kb, "observing/sounder") is None
        True
    """
    for card in by_part(knowledge_base, "card"):
        folders = Path(card.get("_file", "")).parts[:-1]
        if len(folders) > 2 and "/".join(folders[1:3]) == end:
            return card
    return None


def check(knowledge_base: KnowledgeBase, link: Entry) -> list[str]:
    """Check one link: both ends have a card, and what it says is of those cards.

    An ``observes`` link names states of the watched card and gives the noise in their
    units; an ``exchanges_with`` link names the same quantity on both sides; an
    ``acts_on`` link names a lever of the one who acts and a rate or a state of the
    other. Whether the link is a fair picture of the pair is for a person to judge.

    Returns:
        One line per problem found, as ``validate`` gives.

    Examples:
        >>> kb = {"card.watcher": {"id": "card.watcher", "part": "card",
        ...         "_file": "domain/observing/watcher/card.yaml",
        ...         "state": {}, "rates": {}, "decision": {}},
        ...     "card.sea": {"id": "card.sea", "part": "card",
        ...         "_file": "domain/earth/sea/card.yaml",
        ...         "state": {"warmth": {"what": "its heat", "units": "degC"}},
        ...         "rates": {}, "decision": {}}}
        >>> link = {"id": "link.watcher_watches_sea", "kind": "observes",
        ...     "from": "observing/watcher", "to": "earth/sea", "summary": "it looks",
        ...     "of": ["warmth"], "sees": "the top of it", "misses": "the deep",
        ...     "sample": {"size": 1000.0, "units": "m"},
        ...     "delay": {"size": 10800.0, "units": "s"},
        ...     "noise": {"size": 0.3, "units": "degC"}}
        >>> check(kb, link)
        []
        >>> check(kb, {**link, "of": ["saltiness"]})
        ['link.watcher_watches_sea: card.sea follows no saltiness']
        >>> check(kb, {**link, "noise": {"size": 0.3, "units": "K"}})
        ['link.watcher_watches_sea: the noise is in K and warmth in degC']
    """
    name = link["id"]
    problems = [
        f"{name}: a link says its {field}" for field in FIELDS if field not in link
    ]
    if problems:
        return problems
    if link["kind"] not in KINDS:
        return [f"{name}: unknown kind of link {link['kind']!r}"]
    ends = {}
    for side in ("from", "to"):
        card = card_of(knowledge_base, link[side])
        if card is None:
            problems.append(f"{name}: no card at {link[side]}")
        ends[side] = card
    if problems:
        return problems
    for field in KINDS[link["kind"]]:
        if field not in link:
            problems.append(f"{name}: an {link['kind']} link says its {field}")
    if problems:
        return problems
    for field in MEASURED:
        said = link.get(field)
        if isinstance(said, dict) and not _is_number(said.get("size")):
            problems.append(f"{name}: the {field} needs a number")
    problems += _check_kind(link, ends["from"], ends["to"])
    return problems


def _check_kind(link: Entry, watcher: Entry, watched: Entry) -> list[str]:
    """What only this kind of link can be checked for."""
    name = link["id"]
    problems = []
    if link["kind"] == "observes":
        for followed in link["of"]:
            if followed not in watched["state"]:
                problems.append(f"{name}: {watched['id']} follows no {followed}")
        if not problems and len(link["of"]) == 1:
            units = watched["state"][link["of"][0]]["units"]
            noise = link["noise"]["units"]
            if noise != units:
                problems.append(
                    f"{name}: the noise is in {noise} and {link['of'][0]} in {units}"
                )
    elif link["kind"] == "exchanges_with":
        for card in (watcher, watched):
            crosses = link["crosses"]
            if crosses not in card["state"] and not any(
                link["crosses"] in rate.get("changes", [])
                for rate in card["rates"].values()
            ):
                problems.append(
                    f"{name}: {card['id']} neither holds nor changes {link['crosses']}"
                )
    else:
        if link["lever"] not in watcher["decision"]:
            problems.append(f"{name}: {watcher['id']} has no lever {link['lever']}")
        if (
            link["changes"] not in watched["state"]
            and link["changes"] not in watched["rates"]
        ):
            problems.append(
                f"{name}: {watched['id']} has no {link['changes']} to change"
            )
    return problems


def check_nothing_names_a_link(knowledge_base: KnowledgeBase) -> list[str]:
    """No card, law or method names a link, so deleting one leaves both systems whole.

    Examples:
        >>> kb = {"link.a_watches_b": {"id": "link.a_watches_b", "part": "link"},
        ...     "card.a": {"id": "card.a", "part": "card",
        ...         "summary": "it reads link.a_watches_b"}}
        >>> check_nothing_names_a_link(kb)
        ['card.a: names link.a_watches_b; no card, law or method may name a link']
    """
    links = {link["id"] for link in by_part(knowledge_base, "link")}
    problems = []
    for entry in knowledge_base.values():
        if entry.get("part") == "link":
            continue
        said = _said(entry)
        for link in sorted(links):
            if link in said:
                problems.append(
                    f"{entry['id']}: names {link}; "
                    "no card, law or method may name a link"
                )
    return problems


def reaches(knowledge_base: KnowledgeBase, link: Entry) -> tuple[set[str], set[str]]:
    """What the watched card's rates carry to what the link sees, and what they do not.

    The cheap half of the observability check, from the words alone: start at what the
    link sees and follow the rates of the watched card, two of its states being joined
    when one rate changes both. A state with no path to anything seen is hidden, and no
    method can find it from this data. A path is no promise: whether the data can really
    tell two states apart needs the model run, which happens in the bench, not here.

    Returns:
        The states a path reaches, the ones it does not.

    Examples:
        >>> kb = {"card.sea": {"id": "card.sea", "part": "card",
        ...     "_file": "domain/earth/sea/card.yaml",
        ...     "state": {"warmth": {}, "salt": {}, "deep_warmth": {}},
        ...     "rates": {"carried": {"changes": ["warmth", "salt"]}}}}
        >>> link = {"id": "link.l", "kind": "observes", "from": "observing/w",
        ...     "to": "earth/sea", "of": ["warmth"]}
        >>> seen, hidden = reaches(kb, link)
        >>> sorted(seen), sorted(hidden)
        (['salt', 'warmth'], ['deep_warmth'])
    """
    watched = card_of(knowledge_base, link["to"])
    if watched is None or link["kind"] != "observes":
        return set(), set()
    seen = set(link["of"])
    growing = True
    while growing:
        growing = False
        for rate in watched["rates"].values():
            changes = set(rate.get("changes", []))
            if changes & seen and not changes <= seen:
                seen |= changes
                growing = True
    return seen, set(watched["state"]) - seen


def _said(entry: Entry) -> str:
    """Everything an entry says, as one string, so that a name can be looked for in it.

    Examples:
        >>> _said({"id": "a", "of": ["b", {"c": 1}]})
        'id a of b c 1'
    """

    def walk(value: object) -> list[str]:
        if isinstance(value, dict):
            return [
                word for item in value.items() for part in item for word in walk(part)
            ]
        if isinstance(value, (list, tuple)):
            return [word for item in value for word in walk(item)]
        return [str(value)]

    return " ".join(
        walk({key: value for key, value in entry.items() if key != "_file"})
    )


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)
