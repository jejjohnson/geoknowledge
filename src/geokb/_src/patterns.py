"""The shared patterns: a behaviour that comes back in different systems.

A pattern is maths, so it belongs to the general layer and holds wherever its
conditions do. It says its shape, the one number that decides what the shape does, and
the models it was seen in, each by the process word and the flow of that model. Two
systems have to have been seen using it, which is what keeps a pattern a finding rather
than a guess, and nothing may build on a pattern: it suggests what to expect, and the
law a model actually leans on is named in that model.
"""

from __future__ import annotations

from geokb._src.entries import Entry, KnowledgeBase, application, by_part, home


# Every pattern says these.
FIELDS = ("summary", "shape", "decides", "like", "holds_if", "fails_if", "seen_in")
# What each sighting says: whose model it is, and which process of it.
SIGHTING = ("application", "strategy", "process", "flow", "as")
# What the deciding number says, either side of it.
RANGES = ("number", "below", "around", "above")
# A pattern is a suggestion, so no entry may lean on one.
LEANING = ("requires", "steps", "law", "laws")


def sightings(knowledge_base: KnowledgeBase, pattern: Entry) -> dict[str, list[str]]:
    """The systems a pattern was seen in, each with the applications it was seen in.

    Examples:
        >>> kb = {"m": {"id": "m", "part": "strategy",
        ...     "_file": "domain/body/drug/strategies.yaml"}}
        >>> pattern = {"seen_in": [{"application": "drug", "strategy": "m"}]}
        >>> sightings(kb, pattern)
        {'body': ['drug']}
        >>> sightings(kb, {"seen_in": []})
        {}
    """
    seen: dict[str, list[str]] = {}
    for sighting in pattern.get("seen_in", []):
        strategy = knowledge_base.get(sighting.get("strategy", ""))
        if strategy is None:
            continue
        system = home(strategy)[0]
        if system is None:
            continue
        seen.setdefault(system, []).append(sighting.get("application", ""))
    return seen


def check(knowledge_base: KnowledgeBase, pattern: Entry) -> list[str]:
    """Check one pattern: it was seen in two systems, in the models it names.

    Every sighting names a strategy of the application it claims, and that strategy's
    model has a process with the pattern's process word and flow. Whether the shape is
    really the same in both is for a person to judge.

    Returns:
        One line per problem found, as ``validate`` gives.

    Examples:
        >>> model = {"processes": [{"process": "decay", "flow": "clearance"}]}
        >>> kb = {"m": {"id": "m", "part": "strategy", "model": model,
        ...     "_file": "domain/body/drug/strategies.yaml"}}
        >>> pattern = {"id": "p", "seen_in": [
        ...     {"application": "drug", "strategy": "m", "process": "decay",
        ...      "flow": "clearance"}]}
        >>> check(kb, pattern)[-1]
        'p: seen in one system, body; a pattern needs two'
    """
    problems = []
    for field in FIELDS:
        if field not in pattern:
            problems.append(f"{pattern['id']}: a pattern says {field!r}")
    problems += _check_decides(pattern)
    for sighting in pattern.get("seen_in", []):
        problems += _check_sighting(knowledge_base, pattern, sighting)
    seen = sightings(knowledge_base, pattern)
    if len(seen) == 1:
        where = ", ".join(sorted(seen))
        problems.append(
            f"{pattern['id']}: seen in one system, {where}; a pattern needs two"
        )
    elif not seen:
        problems.append(f"{pattern['id']}: seen in no system; a pattern needs two")
    return problems


def _check_decides(pattern: Entry) -> list[str]:
    """The deciding number says what happens below it, around it and above it."""
    decides = pattern.get("decides")
    if decides is None:
        return [f"{pattern['id']}: a pattern says the number that decides what it does"]
    missing = [key for key in RANGES if key not in decides]
    if missing:
        return [f"{pattern['id']}: its number does not say {', '.join(missing)}"]
    return []


def _check_sighting(
    knowledge_base: KnowledgeBase, pattern: Entry, sighting: Entry
) -> list[str]:
    """One sighting: a strategy of that application, with that process in its model."""
    missing = [key for key in SIGHTING if key not in sighting]
    if missing:
        return [f"{pattern['id']}: a sighting does not say {', '.join(missing)}"]
    name = sighting["strategy"]
    strategy = knowledge_base.get(name)
    if strategy is None or strategy.get("part") != "strategy":
        return [f"{pattern['id']}: {name} is not a strategy"]
    if application(strategy) != sighting["application"]:
        return [
            f"{pattern['id']}: {name} is not a strategy of {sighting['application']}"
        ]
    processes = (strategy.get("model") or {}).get("processes") or []
    wanted = (sighting["process"], sighting["flow"])
    if wanted not in [(p.get("process"), p.get("flow")) for p in processes]:
        return [
            f"{pattern['id']}: {name} has no {sighting['process']} of "
            f"{sighting['flow']} in its model"
        ]
    return []


def check_nothing_builds_on_a_pattern(knowledge_base: KnowledgeBase) -> list[str]:
    """No entry leans on a pattern, so deleting one leaves every model whole.

    A pattern says what to expect, not what is true of a system; the law a model leans
    on is named in that model. This is what keeps a pattern a reading of the base
    rather than part of it.

    Returns:
        One line per entry that names a pattern where it leans on something.

    Examples:
        >>> kb = {"p": {"id": "p", "part": "pattern"},
        ...     "m": {"id": "m", "part": "strategy", "requires": ["p"]}}
        >>> check_nothing_builds_on_a_pattern(kb)
        ['m: requires the pattern p; a pattern is a suggestion, not a law']
        >>> check_nothing_builds_on_a_pattern({"p": {"id": "p", "part": "pattern"}})
        []
    """
    names = {pattern["id"] for pattern in by_part(knowledge_base, "pattern")}
    problems = []
    for entry in knowledge_base.values():
        if entry.get("part") == "pattern":
            continue
        for field in LEANING:
            value = entry.get(field)
            leaned = [value] if isinstance(value, str) else list(value or [])
            for name in names.intersection(leaned):
                problems.append(
                    f"{entry['id']}: {field} the pattern {name}; "
                    "a pattern is a suggestion, not a law"
                )
    return problems
