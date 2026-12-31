"""Loading the knowledge base: every YAML file under ``kb/`` becomes entries keyed by
id."""

from __future__ import annotations

import copy
import dataclasses
import re
from pathlib import Path
from typing import Any

import yaml

from geokb._src.errors import EntryError


Entry = dict[str, Any]
KnowledgeBase = dict[str, Entry]

# libyaml's parser reads the entries several times faster; a PyYAML built without
# it has only the Python one.
_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

# A link sits above the systems it joins, so that it may name two of them, and below
# the implementation layer, which may name anything.
LAYERS = ("core", "general", "domain", "links", "implementation")
# The status of a strategy that a course teaches and no clause has bound.
SEED = "seed"
# A commit an entry points at, written in full so that it cannot move.
FULL_COMMIT = re.compile(r"[0-9a-f]{40}")


def load(root: Path) -> KnowledgeBase:
    """Read every entry under ``root`` into one mapping.

    A file holds either one entry or a list of entries.
    Each entry remembers the file it came from under the key ``_file``.

    Args:
        root: Directory that holds the YAML files, searched recursively.

    Returns:
        Entries keyed by their ``id``.

    Raises:
        EntryError: If an entry has no ``id`` or two entries share one.
    """
    knowledge_base: KnowledgeBase = {}
    for path in sorted(root.rglob("*.yaml")):
        document = yaml.load(path.read_text(encoding="utf-8"), Loader=_LOADER)
        entries = document if isinstance(document, list) else [document]
        for entry in entries:
            if "id" not in entry:
                raise EntryError(f"{path}: entry without an id")
            if entry["id"] in knowledge_base:
                raise EntryError(f"{path}: duplicate id {entry['id']!r}")
            entry["_file"] = str(path.relative_to(root))
            knowledge_base[entry["id"]] = entry
    _resolve_contracts(knowledge_base)
    return knowledge_base


def _resolve_contracts(knowledge_base: KnowledgeBase) -> None:
    """Give a strategy that names a contract that contract's inputs and outputs.

    The strategy keeps the name under ``named_contract``; every reader of
    ``contract`` then sees the same dict, whether it was written inline or named.

    Raises:
        EntryError: If a strategy names an entry that is not a contract.

    Examples:
        >>> kb = {"shared": {"id": "shared", "part": "contract",
        ...                  "inputs": {"x": {"dims": []}}, "outputs": {}},
        ...       "s": {"id": "s", "part": "strategy", "contract": "shared"}}
        >>> _resolve_contracts(kb)
        >>> kb["s"]["named_contract"], list(kb["s"]["contract"]["inputs"])
        ('shared', ['x'])
    """
    for entry in knowledge_base.values():
        name = entry.get("contract")
        if entry.get("part") != "strategy" or not isinstance(name, str):
            continue
        named = knowledge_base.get(name, {})
        if named.get("part") != "contract":
            raise EntryError(f"{entry['id']}: contract {name!r} is not a contract")
        entry["named_contract"] = name
        # a copy each, so a change to one strategy's contract leaves the others
        entry["contract"] = copy.deepcopy(
            {"inputs": named.get("inputs", {}), "outputs": named.get("outputs", {})}
        )


def by_part(knowledge_base: KnowledgeBase, part: str) -> list[Entry]:
    """Return the entries of one part of speech, in id order."""
    entries = [entry for entry in knowledge_base.values() if entry.get("part") == part]
    return sorted(entries, key=lambda entry: entry["id"])


# The phrases a parse may hold, each repeating its own clauses.
PHRASES = ("for_each", "group_by")


def flatten(parse: Entry) -> list[tuple[str, str | None]]:
    """List the clauses of a parse in order, each with the size symbol it repeats over.

    A parse item is a clause id, or a ``for_each`` phrase holding its own clauses:
    ``{for_each: satellite, count: S, clauses: [select_valid_tracks]}``.

    Returns:
        Pairs of clause id and repeat symbol; the symbol is ``None`` for a clause
        that runs once.

    Examples:
        >>> phrase = {"for_each": "satellite", "count": "S", "clauses": ["a"]}
        >>> flatten({"clauses": [phrase, "b"]})
        [('a', 'S'), ('b', None)]
    """
    flat: list[tuple[str, str | None]] = []
    for item in parse["clauses"]:
        if isinstance(item, str):
            flat.append((item, None))
        else:
            flat += [(name, item["count"]) for name in item["clauses"]]
    return flat


@dataclasses.dataclass(frozen=True)
class Step:
    """One item of a parse, as written: a clause, or a phrase holding steps of its own.

    Args:
        clause: The clause's id, or ``None`` for a phrase.
        phrase: ``for_each`` or ``group_by`` for a phrase, ``None`` for a clause.
        over: What a phrase repeats over (``satellite``, ``year``).
        count: The size symbol of that repeat.
        steps: The steps inside a phrase, in order.
    """

    clause: str | None = None
    phrase: str | None = None
    over: str | None = None
    count: str | None = None
    steps: tuple[Step, ...] = ()


def walk(parse: Entry) -> tuple[Step, ...]:
    """The steps of a parse as a tree: ``flatten`` drops its phrases, this keeps them.

    Examples:
        >>> phrase = {"group_by": "year", "count": "Y", "clauses": ["take_max"]}
        >>> steps = walk({"clauses": [phrase, "fit"]})
        >>> steps[0].phrase, steps[0].over, [s.clause for s in steps[0].steps]
        ('group_by', 'year', ['take_max'])
        >>> steps[1]
        Step(clause='fit', phrase=None, over=None, count=None, steps=())
    """
    found: list[Step] = []
    for item in parse["clauses"]:
        if isinstance(item, str):
            found.append(Step(clause=item))
            continue
        phrase = next(key for key in PHRASES if key in item)
        inner = walk({"clauses": item["clauses"]})
        found.append(Step(None, phrase, item[phrase], item.get("count"), inner))
    return tuple(found)


def application(entry: Entry) -> str | None:
    """The application a domain entry belongs to, read from the folder it is filed in.

    ``domain/<system>/<application>/…`` gives the application; an entry filed directly
    under ``domain/<system>/`` is shared by the system's applications, and an entry of
    another layer belongs to none.

    Examples:
        >>> application({"_file": "domain/earth/methane/nouns.yaml"})
        'methane'
        >>> application({"_file": "domain/earth/nouns.yaml"}) is None
        True
        >>> application({"_file": "general/verbs.yaml"}) is None
        True
    """
    return home(entry)[1]


def home(entry: Entry) -> tuple[str | None, str | None]:
    """The system and the application a domain entry is filed under.

    Examples:
        >>> home({"_file": "domain/earth/methane/nouns.yaml"})
        ('earth', 'methane')
        >>> home({"_file": "domain/earth/nouns.yaml"})
        ('earth', None)
        >>> home({"_file": "general/verbs.yaml"})
        (None, None)
    """
    folders = Path(entry.get("_file", "")).parts[:-1]
    if len(folders) < 2 or folders[0] != "domain":
        return None, None
    return folders[1], folders[2] if len(folders) > 2 else None


# What is filed in ``general/`` itself.
COMPUTATION = "rule.computation"
# The kinds of rule that hold for every system, and are never declared.
EVERYWHERE = frozenset({COMPUTATION, "rule.evidence"})


def rule(entry: Entry) -> str:
    """The kind of rule a universal entry is, read from its folder.

    ``general/<rule>/…`` gives the rule; what is filed in ``general/`` itself, or with
    the house notation, is computation.

    Examples:
        >>> rule({"_file": "general/physics/principles.yaml"})
        'rule.physics'
        >>> rule({"_file": "general/principles.yaml"})
        'rule.computation'
    """
    folders = Path(entry.get("_file", "")).parts[1:-1]
    if not folders or folders[0] == "symbols":
        return COMPUTATION
    return f"rule.{folders[0]}"


def obeys(knowledge_base: KnowledgeBase, entry: Entry) -> set[str]:
    """The kinds of rule a domain entry may build on: those its application declares in
    its system's ``system.yaml``, and what holds everywhere (:data:`EVERYWHERE`).

    An entry the whole system shares may build on what any of its applications obeys.

    Examples:
        >>> kb = {"system.earth": {"applications": {
        ...     "ocean": {"obeys": ["rule.physics"]},
        ...     "methane": {"obeys": ["rule.physics", "rule.chemistry"]}}}}
        >>> sorted(obeys(kb, {"_file": "domain/earth/ocean/nouns.yaml"}))
        ['rule.computation', 'rule.evidence', 'rule.physics']
        >>> len(obeys(kb, {"_file": "domain/earth/nouns.yaml"}))
        4
    """
    system, own = home(entry)
    applications = knowledge_base.get(f"system.{system}", {}).get("applications", {})
    declared = [applications.get(own, {})] if own else applications.values()
    return {*EVERYWHERE, *(name for each in declared for name in each.get("obeys", []))}


def may_build_on(knowledge_base: KnowledgeBase, entry: Entry, target: Entry) -> bool:
    """Whether one entry may build on another, by the four levels and the rules.

    From the most general, the levels are the grammar (``core``), what is universal
    (``general``), a system (``domain/<system>/``) and an application
    (``domain/<system>/<application>/``). An entry builds on its own level or one
    below it, and inside the domain only on its own system and its own application.
    A universal entry of a kind of rule (``general/physics/``) builds on that kind and
    on what holds everywhere, and only what obeys that kind builds on it.
    An implementation or a platform may point at any entry.

    Examples:
        >>> kb = {"system.earth": {"applications": {
        ...     "methane": {"obeys": ["rule.physics"]}}}}
        >>> def filed(layer, file):
        ...     return {"layer": layer, "_file": file}
        >>> methane = filed("domain", "domain/earth/methane/nouns.yaml")
        >>> earth = filed("domain", "domain/earth/nouns.yaml")
        >>> population = filed("domain", "domain/population/nouns.yaml")
        >>> general = filed("general", "general/nouns.yaml")
        >>> may_build_on(kb, methane, earth), may_build_on(kb, methane, general)
        (True, True)
        >>> may_build_on(kb, earth, methane), may_build_on(kb, general, earth)
        (False, False)
        >>> may_build_on(kb, population, earth)
        False
        >>> physics = filed("general", "general/physics/principles.yaml")
        >>> may_build_on(kb, methane, physics), may_build_on(kb, population, physics)
        (True, False)
    """
    if LAYERS.index(target["layer"]) > LAYERS.index(entry["layer"]):
        return False
    if target["layer"] == "general" and entry["layer"] == "general":
        return rule(target) in {*EVERYWHERE, rule(entry)}
    if entry["layer"] != "domain":
        return True
    if target["layer"] == "general":
        return rule(target) in obeys(knowledge_base, entry)
    if target["layer"] == "core":
        return True
    system, own = home(entry)
    target_system, target_application = home(target)
    return system == target_system and target_application in (None, own)


def core_verb(knowledge_base: KnowledgeBase, verb: str) -> str:
    """Return the core verb a verb narrows, or the verb itself if it is a core verb."""
    entry = knowledge_base[verb]
    while "is" in entry:
        entry = knowledge_base[entry["is"]]
    return entry["id"]


def verb_matches(knowledge_base: KnowledgeBase, asked: str, offered: str) -> bool:
    """Whether a strategy's verb can serve a clause's verb.

    Two narrower verbs match only when they are the same word: a method for
    ``retrieve`` is not offered for ``assimilate``, though both are Inversion.
    A verb stated at the core level matches every verb that narrows it.

    Args:
        asked: The clause's verb.
        offered: The strategy's verb.
    """
    if asked == offered:
        return True
    is_core = "is" not in knowledge_base[asked] or "is" not in knowledge_base[offered]
    same_core = core_verb(knowledge_base, asked) == core_verb(knowledge_base, offered)
    return is_core and same_core


def resolve_noun(knowledge_base: KnowledgeBase, reference: str) -> Entry:
    """Follow a noun reference, including a dotted part such as ``plume.mask``.

    Raises:
        EntryError: If the noun or the named part does not exist.
    """
    name, _, part = reference.partition(".")
    noun = knowledge_base.get(name)
    if noun is None or noun.get("part") != "noun":
        raise EntryError(f"unknown noun {reference!r}")
    if not part:
        return noun
    parts = noun.get("parts", {})
    if part not in parts:
        raise EntryError(f"noun {name!r} has no part {part!r}")
    return resolve_noun(knowledge_base, parts[part])


def noun_attribute(knowledge_base: KnowledgeBase, reference: str, key: str) -> Any:
    """Look up ``dims``, ``kind`` or a declared property along a noun's ``is`` chain.

    A compound noun (one with ``parts``) answers with the value of its ``main`` part.

    Returns:
        The first value found, or ``None`` when no noun in the chain states it.
    """
    noun = resolve_noun(knowledge_base, reference)
    while noun is not None:
        if key in noun:
            return noun[key]
        if key in noun.get("declares", {}):
            return noun["declares"][key]
        if "main" in noun:
            noun = knowledge_base.get(noun["parts"][noun["main"]])
        elif "is" in noun:
            noun = knowledge_base.get(noun["is"])
        else:
            noun = None
    return None


def statements(code: str) -> list[str]:
    """Split a line of code into its statements, one per line.

    A notation is stored as one line, with ``;`` between statements. A semicolon
    inside quotes or brackets, or after a ``#``, is part of a statement and is left
    alone.

    Examples:
        >>> statements("a = f(x); b = a.sum()")
        ['a = f(x)', 'b = a.sum()']
        >>> statements("s = 'a; b'; t = g([1; 2])")
        ["s = 'a; b'", 't = g([1; 2])']
        >>> statements("np.cumsum(values)")
        ['np.cumsum(values)']
        >>> statements("a = 1  # the sample's size; not a statement")
        ["a = 1  # the sample's size; not a statement"]
    """
    lines, current, depth, quote = [], "", 0, ""
    for position, character in enumerate(code):
        if character == "#" and not quote:
            # the rest of the line is a comment
            current += code[position:]
            break
        if quote:
            quote = "" if character == quote else quote
        elif character in "'\"":
            quote = character
        elif character in "([{":
            depth += 1
        elif character in ")]}":
            depth -= 1
        if character == ";" and not quote and depth == 0:
            lines.append(current.strip())
            current = ""
        else:
            current += character
    lines.append(current.strip())
    return [line for line in lines if line]
