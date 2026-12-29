"""The Rosetta Stone: every method in every notation, its nouns typed in each.

One meaning has many forms. A strategy's ``notations`` keys name a notation or one of
its libraries, its implementation links name the notation their code is in, and a
``checked`` record says which two forms were run against each other and how closely
they agreed. A method at another scale (``scale_of``) sits in the same row.
"""

from __future__ import annotations

from typing import Any

from geokb._src.entries import Entry, KnowledgeBase, by_part, noun_attribute
from geokb._src.errors import EntryError
from geokb._src.validate import notation_of


def core_kind(knowledge_base: KnowledgeBase, noun: str) -> str | None:
    """The core noun kind a noun is: a core noun itself, else its ``kind`` as the
    validator reads it (``entries.noun_attribute``: along ``is``, a compound noun's
    main part, and a dotted reference such as ``plume.mask``).

    Examples:
        >>> kb = {
        ...     "grid_field": {"id": "grid_field", "part": "noun", "layer": "core"},
        ...     "sla": {"id": "sla", "part": "noun", "layer": "general",
        ...             "kind": "grid_field"},
        ...     "estimate": {"id": "estimate", "part": "noun", "layer": "general",
        ...                  "parts": {"mean": "sla"}, "main": "mean"},
        ... }
        >>> core_kind(kb, "estimate"), core_kind(kb, "grid_field")
        ('grid_field', 'grid_field')
        >>> core_kind(kb, "nowhere") is None
        True
    """
    if knowledge_base.get(noun, {}).get("layer") == "core":
        return noun
    try:
        return noun_attribute(knowledge_base, noun, "kind")
    except EntryError:
        return None


def _variants(knowledge_base: KnowledgeBase, strategy: str) -> list[str]:
    """A strategy and the strategies that are it at another scale, in id order."""
    linked = {strategy}
    for entry in by_part(knowledge_base, "strategy"):
        if entry.get("scale_of") == strategy:
            linked.add(entry["id"])
        if entry["id"] == strategy and entry.get("scale_of"):
            linked.add(entry["scale_of"])
    return sorted(linked)


def _head(knowledge_base: KnowledgeBase, strategy: Entry) -> str:
    """The strategy a row is filed under: the one its scale variants point at."""
    return strategy.get("scale_of") or strategy["id"]


def written_in(knowledge_base: KnowledgeBase, strategy: str) -> dict[str, list[str]]:
    """The notations one strategy is written in, each with where the form comes from:
    ``form`` for a key of its ``notations``, ``code`` for a linked function.

    Examples:
        >>> kb = {
        ...     "numpy": {"id": "numpy", "part": "notation", "libraries": ["scipy"]},
        ...     "jax": {"id": "jax", "part": "notation", "libraries": []},
        ...     "s": {"id": "s", "part": "strategy", "notations": {"scipy": "f(x)"}},
        ...     "l": {"id": "l", "part": "implementation", "strategy": "s",
        ...           "notation": "jax"},
        ... }
        >>> written_in(kb, "s")
        {'jax': ['code'], 'numpy': ['form']}
    """
    named = notation_of(knowledge_base)
    found: dict[str, list[str]] = {}
    for key in knowledge_base[strategy].get("notations", {}):
        found.setdefault(named.get(key, key), []).append("form")
    for link in by_part(knowledge_base, "implementation"):
        if link["strategy"] == strategy and link.get("notation"):
            sources = found.setdefault(link["notation"], [])
            if "code" not in sources:
                sources.append("code")
    return {
        name: sorted(set(sources), reverse=True)
        for name, sources in sorted(found.items())
    }


def grid(knowledge_base: KnowledgeBase) -> dict[str, dict[str, list[str]]]:
    """Every strategy against every notation, grouped by its verb.

    A strategy at another scale (``scale_of``) is folded into the row of the one it
    points at, so an in-memory method and its distributed form share a row.

    Returns:
        Verb, then strategy, then the notations its row is written in (by a form or
        by linked code), sorted.

    Examples:
        >>> kb = {
        ...     "numpy": {"id": "numpy", "part": "notation"},
        ...     "dask": {"id": "dask", "part": "notation"},
        ...     "a": {"id": "a", "part": "strategy", "verb": "v",
        ...           "notations": {"numpy": "x.mean()"}},
        ...     "b": {"id": "b", "part": "strategy", "verb": "v", "scale_of": "a",
        ...           "notations": {"dask": "x.mean().compute()"}},
        ... }
        >>> grid(kb)
        {'v': {'a': ['dask', 'numpy']}}
    """
    found: dict[str, dict[str, set[str]]] = {}
    for strategy in sorted(by_part(knowledge_base, "strategy"), key=lambda s: s["id"]):
        head = knowledge_base[_head(knowledge_base, strategy)]
        row = found.setdefault(head["verb"], {}).setdefault(head["id"], set())
        row |= set(written_in(knowledge_base, strategy["id"]))
    return {
        verb: {name: sorted(cells) for name, cells in sorted(rows.items())}
        for verb, rows in sorted(found.items())
    }


def _typed(knowledge_base: KnowledgeBase, strategy: str) -> dict[str, str]:
    """The core noun kinds a strategy's clauses take and give, from the clauses that
    bind it."""
    kinds: dict[str, str] = {}
    for clause in by_part(knowledge_base, "clause"):
        if strategy not in clause.get("bindings", {}):
            continue
        for noun in (clause["input"], clause["output"], *clause.get("given", [])):
            kind = core_kind(knowledge_base, noun)
            if kind is not None:
                kinds.setdefault(noun, kind)
    return dict(sorted(kinds.items()))


def row(knowledge_base: KnowledgeBase, strategy: str) -> dict[str, Any]:
    """One strategy written in each notation side by side.

    Args:
        knowledge_base: All entries.
        strategy: The strategy's id.

    Returns:
        ``scales``: the strategy and its scale variants, each with the scales it
        lives at; ``nouns``: the nouns its clauses take and give, each with its core
        kind; and ``notations``: per notation, the ``forms`` written under its keys
        (label → the strategy and the key that hold the text), the ``code`` that
        implements it there (link ids), how each noun is ``typed`` there (from the
        notation's glossary), and the ``checked`` records that name it.

    Examples:
        >>> kb = {
        ...     "set": {"id": "set", "part": "noun", "layer": "core"},
        ...     "rows": {"id": "rows", "part": "noun", "layer": "general",
        ...              "kind": "set"},
        ...     "numpy": {"id": "numpy", "part": "notation",
        ...               "glossary": {"set": "a DataFrame"}},
        ...     "s": {"id": "s", "part": "strategy", "notations": {"numpy": "df.x"}},
        ...     "c": {"id": "c", "part": "clause", "input": "rows", "output": "rows",
        ...           "bindings": {"s": {}}},
        ... }
        >>> found = row(kb, "s")
        >>> found["nouns"], found["notations"]["numpy"]["typed"]
        ({'rows': 'set'}, {'rows': 'a DataFrame'})
    """
    named = notation_of(knowledge_base)
    variants = _variants(knowledge_base, strategy)
    notations: dict[str, dict[str, Any]] = {}

    def cell(name: str) -> dict[str, Any]:
        return notations.setdefault(
            name, {"forms": {}, "code": [], "typed": {}, "checked": []}
        )

    for name in variants:
        entry = knowledge_base[name]
        for key in entry.get("notations", {}):
            label = key if name == strategy else f"{key} ({name})"
            cell(named.get(key, key))["forms"][label] = [name, key]
        for record in entry.get("checked", []):
            for side in (record["notation"], record["against"]):
                cell(side)["checked"].append({"strategy": name, **record})
    for link in by_part(knowledge_base, "implementation"):
        if link["strategy"] in variants and link.get("notation"):
            cell(link["notation"])["code"].append(link["id"])
    nouns = {}
    for name in variants:
        nouns.update(_typed(knowledge_base, name))
    for name, found in notations.items():
        glossary = knowledge_base.get(name, {}).get("glossary", {})
        found["typed"] = {
            noun: glossary[kind] for noun, kind in nouns.items() if kind in glossary
        }
    return {
        "scales": [
            {"strategy": name, "scales": knowledge_base[name].get("scales", [])}
            for name in variants
        ],
        "nouns": nouns,
        "notations": dict(sorted(notations.items())),
    }
