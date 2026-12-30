"""Checking the knowledge base: references, layers, bindings and the joins of every
parse."""

from __future__ import annotations

import ast
import dataclasses
import itertools
import json
import re
from pathlib import Path
from typing import Any

from geokb._src import (
    ageing,
    cards,
    costs,
    figures,
    house_notation,
    links as links_,
    models,
    patterns as patterns_,
    symbols,
)
from geokb._src.entries import (
    COMPUTATION,
    EVERYWHERE,
    FULL_COMMIT,
    LAYERS,
    SEED,
    Entry,
    KnowledgeBase,
    by_part,
    flatten,
    home,
    may_build_on,
    noun_attribute,
    resolve_noun,
    rule,
    verb_matches,
)
from geokb._src.errors import KnowledgeBaseError


PARTS = (
    "verb",
    "question",
    "criterion",
    "noun",
    "property",
    "connective",
    "principle",
    "strategy",
    "clause",
    "sentence",
    "platform",
    "notation",
    "scenario",
    "implementation",
    "requirement",
    "contract",
    "dim",
    "carrier",
    "symbol",
    "level",
    "figure",
    "rule",
    "system",
    "card",
    "activity",
    "link",
    "link_kind",
    "pattern",
)
RUNGS = ("primitive", "algorithm", "model", "step", "recipe")
# The courses a strategy can say it is taught in, by the name of their page.
COURSES = (
    "algorithms",
    "chemistry_biology",
    "data_structures",
    "databases",
    "decisions",
    "engineering",
    "evidence",
    "geo_apps",
    "geospatial",
    "maths",
    "modelling",
    "numerical_methods",
    "operators",
    "orchestration",
    "physical_engineering",
    "physics",
    "scientific_ml",
    "visualisation",
)
# Where one word can live: one entry serves every scale it names.
SCALES = ("in_memory", "at_rest", "distributed")
# The four stacks of the mathematical modelling lens, and the tiers each has: what
# is assumed before anything runs, the solve that runs every time, and what stands in
# for it.
STACKS = ("model", "inference", "evaluation", "decision")
TIERS = ("spec", "execute", "replace")


def validate(knowledge_base: KnowledgeBase) -> list[str]:
    """Check every entry and every stored parse.

    Algorithm:
        1. Every entry has a known layer and part.
        2. Every entry is filed under its own layer, and every reference points at an
           existing entry it may build on: one of its own level or a more general
           one, never one of another system or application, and never one of a kind of
           rule its application does not obey (``entries.may_build_on``).
           Every system has its own entry, which lists its applications.
           Every made rule says who made it, where it holds and since when.
           Every card has all its fields, and its parts name each other
           (``cards.check``).
           Every link has a card at both ends and says what that kind of link says of
           them, and no card, law or method names a link (``links.check``).
           No entry builds on one that was replaced (``ageing.check``).
        3. Every strategy names a core verb, core answers, known concepts and evaluable
           costs.
        4. Every binding matches its strategy's contract in names, dims and units.
        5. Every accepted parse passes the join check, and every rejected parse still
           fails it; every near miss names its question and removes only what the
           sentence has.
        6. A strategy marked as a seed names the course that teaches it, and is not
           bound by any clause; one marked as another's scale (``scale_of``) is the
           same method at other scales; principles require principles, with no cycle.
        7. Every budget a sentence states is a criterion's, and every criterion a
           sentence may budget says what a step that declares no cost on it counts.
        8. A strategy whose contract names its symbols colours them by role in its
           equations, and its code agrees with its contract (``symbols.check``).
        9. A symbol of the house notation keeps its closed lists and the forms
           ``style-math`` forbids (``house_notation.check``).
        10. Every level names a stack, a tier and a ladder of distinct steps, and every
            place a strategy sits names a level and, when it gives one, a step of that
            level's ladder (``places``).
        11. A figure has a caption for every level, known data and methods, and a
            source at a full commit (``figures.check``).

    Returns:
        One line per problem found. An empty list means the knowledge base is
        consistent.
    """
    problems: list[str] = []
    for entry in knowledge_base.values():
        problems += _check_fields(entry)
        problems += _check_home(entry)
        problems += _check_references(knowledge_base, entry)
        problems += ageing.check(knowledge_base, entry, uses(entry))
    problems += _check_systems(knowledge_base)
    for principle in by_part(knowledge_base, "principle"):
        problems += _check_made(principle)
    for card in by_part(knowledge_base, "card"):
        problems += cards.check(knowledge_base, card)
    for link in by_part(knowledge_base, "link"):
        problems += links_.check(knowledge_base, link)
    problems += links_.check_nothing_names_a_link(knowledge_base)
    for pattern in by_part(knowledge_base, "pattern"):
        problems += patterns_.check(knowledge_base, pattern)
    problems += patterns_.check_nothing_builds_on_a_pattern(knowledge_base)
    for strategy in by_part(knowledge_base, "strategy"):
        problems += _check_strategy(knowledge_base, strategy)
        problems += _check_scale_of(knowledge_base, strategy)
        problems += symbols.check(knowledge_base, strategy)
    problems += _check_contracts(knowledge_base)
    problems += _check_requirements(knowledge_base)
    problems += _check_principle_order(knowledge_base)
    problems += _check_notations(knowledge_base)
    for symbol in by_part(knowledge_base, "symbol"):
        problems += house_notation.check(knowledge_base, symbol)
    for level in by_part(knowledge_base, "level"):
        problems += _check_level(level)
    for figure in by_part(knowledge_base, "figure"):
        problems += figures.check(knowledge_base, figure)
    for carrier in by_part(knowledge_base, "carrier"):
        problems += symbols.check_carrier(knowledge_base, carrier)
    for link in by_part(knowledge_base, "implementation"):
        problems += _check_implementation(knowledge_base, link)
    for clause in by_part(knowledge_base, "clause"):
        problems += _check_bindings(knowledge_base, clause)
    for sentence in by_part(knowledge_base, "sentence"):
        problems += _check_sentence(knowledge_base, sentence)
    for criterion in by_part(knowledge_base, "criterion"):
        from_sentence = criterion.get("budget", {}).get("from") == "sentence"
        selected = criterion["id"] in ("time", "accuracy")
        silent = criterion.get("undeclared") not in ("zero", "time")
        if from_sentence and not selected and silent:
            problems.append(
                f"{criterion['id']}: say whether a step that declares no cost "
                "on it counts zero or its own time (undeclared)"
            )
    used = bound_strategies(knowledge_base)
    for strategy in by_part(knowledge_base, "strategy"):
        if strategy.get("status") == SEED and strategy["id"] in used:
            problems.append(
                f"{strategy['id']}: a clause uses it, so it is no longer a seed"
            )
    return problems


def bound_strategies(knowledge_base: KnowledgeBase) -> set[str]:
    """Ids of the strategies a clause binds, with the steps they stand for.

    Examples:
        >>> clause = {"id": "c", "part": "clause", "bindings": {"a": {}}}
        >>> method = {"id": "a", "part": "strategy", "steps": ["b"]}
        >>> step = {"id": "b", "part": "strategy"}
        >>> sorted(bound_strategies({"c": clause, "a": method, "b": step}))
        ['a', 'b']
    """
    pending = [
        name
        for clause in by_part(knowledge_base, "clause")
        for name in clause.get("bindings", {})
    ]
    used: set[str] = set()
    while pending:
        name = pending.pop()
        if name in used:
            continue
        used.add(name)
        pending += knowledge_base.get(name, {}).get("steps", [])
    return used


@dataclasses.dataclass(frozen=True)
class ParseFinding:
    """One way a parse fails to fit its sentence.

    Args:
        kind: ``dropped`` (the question needs a fact the parse set aside), ``join``
            (a clause's output is not the next one's input), ``keeps`` (a clause
            between grid fields loses the frame or grid), ``given`` (a clause is
            given a noun the sentence does not supply) or ``answer`` (the last clause
            answers another question).
        subject: What it is about: the facts, the clause or the noun.
        message: One line a reader can act on.
        previous: For a ``join``, the clause before the one that does not join.
    """

    kind: str
    subject: str
    message: str
    previous: str | None = None


def check_parse(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """Check that the clauses of one parse fit together and answer the sentence.

    Returns:
        One line per problem found: the messages of ``parse_findings``.
    """
    findings = parse_findings(knowledge_base, sentence, parse)
    return [finding.message for finding in findings]


def parse_findings(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[ParseFinding]:
    """Check that the clauses of one parse fit together and answer the sentence.

    Algorithm:
        1. Residue check: the sentence's answer needs no fact the parse dropped.
        2. Join check: each clause's output noun is the next clause's input noun.
        3. A clause between two grid fields keeps the frame and the grid; one that
           regrids keeps the frame.
        4. Every ``given`` noun is supplied by the sentence.
        5. The last clause is asked for the sentence's answer.

    Returns:
        One finding per problem, in the order of the algorithm.
    """
    findings: list[ParseFinding] = []
    where = f"{sentence['id']}/{parse['id']}"
    question = sentence["question"]
    dropped = set(question.get("needs", [])) & set(sentence.get("residue", []))
    if dropped:
        message = f"{where}: the question needs dropped facts {sorted(dropped)}"
        findings.append(ParseFinding("dropped", ", ".join(sorted(dropped)), message))
    clauses = [knowledge_base[name] for name, _ in flatten(parse)]
    for clause, following in itertools.pairwise(clauses):
        if clause["output"] != following["input"]:
            output_units = noun_attribute(knowledge_base, clause["output"], "units")
            input_units = noun_attribute(knowledge_base, following["input"], "units")
            message = (
                f"{where}: {clause['id']} outputs {clause['output']} ({output_units}) "
                f"but {following['id']} takes {following['input']} ({input_units})"
            )
            finding = ParseFinding("join", following["id"], message, clause["id"])
            findings.append(finding)
    for clause in clauses:
        input_kind = noun_attribute(knowledge_base, clause["input"], "kind")
        output_kind = noun_attribute(knowledge_base, clause["output"], "kind")
        both_grids = input_kind == output_kind == "grid_field"
        # Putting a field on another grid is what regridding is for: it keeps the frame.
        kept = {"frame"} if clause["verb"] == "regrid" else {"frame", "grid"}
        keeps = kept <= set(clause.get("preserves", []))
        if both_grids and not keeps:
            missing = " and ".join(sorted(kept))
            message = f"{where}: {clause['id']} does not keep the {missing}"
            findings.append(ParseFinding("keeps", clause["id"], message))
        for noun in clause.get("given", []):
            if noun not in sentence.get("given", {}):
                message = f"{where}: {clause['id']} is given {noun}, not supplied"
                findings.append(ParseFinding("given", noun, message))
    last = clauses[-1]["question"]
    asked = (question["kind"], question["requirement"])
    if (last["kind"], last["requirement"]) != asked:
        message = f"{where}: the last clause does not answer the sentence"
        findings.append(ParseFinding("answer", clauses[-1]["id"], message))
    return findings


def _stray_keys(value: Any) -> list[str]:
    """Keys a comma made in an unquoted flow mapping: words with spaces and no value.

    Examples:
        >>> import yaml
        >>> _stray_keys(yaml.safe_load("{means: the sources, each positive}"))
        ['each positive']
        >>> _stray_keys(yaml.safe_load('{means: "the sources, each positive"}'))
        []
    """
    if isinstance(value, dict):
        found = [k for k, v in value.items() if v is None and " " in str(k)]
        return found + [key for v in value.values() for key in _stray_keys(v)]
    if isinstance(value, list):
        return [key for item in value for key in _stray_keys(item)]
    return []


def _check_fields(entry: Entry) -> list[str]:
    problems = []
    for key in _stray_keys(entry):
        problems.append(f"{entry['id']}: {key!r} is a stray key: quote the text")
    if entry.get("layer") not in LAYERS:
        problems.append(f"{entry['id']}: unknown layer {entry.get('layer')!r}")
    if entry.get("part") not in PARTS:
        problems.append(f"{entry['id']}: unknown part {entry.get('part')!r}")
    if "rung" in entry and entry["rung"] not in RUNGS:
        problems.append(f"{entry['id']}: unknown rung {entry['rung']!r}")
    return problems


# The roles in which an entry can use another; ``references`` is every use but the
# last two, which name properties a sentence states or a near miss asks about.
ROLES = (
    "verb",
    "kind",
    "part",
    "requires",
    "step",
    "answers",
    "requirement",
    "input",
    "output",
    "given",
    "binding",
    "group_by",
    "strategy",
    "clause",
    "supplies",
    "sentence",
    "scale_of",
    "notation",
    "contract",
    "see_also",
    "illustrates",
    "obeys",
    "asked_in",
    "answers_card",
    "law",
    "replaced_by",
    "disagrees_with",
    "activity",
    "declares",
    "asks",
)
# Uses that point across the tree without building on what they point at.
LINKS = ("see_also", "replaced_by", "disagrees_with")
_NOT_REFERENCES = ("declares", "asks")


def uses(entry: Entry) -> list[tuple[str, str]]:
    """Every entry one entry uses, each with the role it plays there.

    Returns:
        Pairs of id and role, in the order of ``ROLES`` within each kind of entry:
        ``verb`` (the verb of a clause or a strategy, or the one a verb narrows),
        ``kind`` (``is`` or ``kind`` of a noun), ``part`` (a part of a compound noun),
        ``requires``, ``step``, ``answers`` (the question kind of a mood or a clause),
        ``requirement`` (of a mood, a clause or a sentence), ``input``, ``output`` and
        ``given`` of a clause, ``binding`` (a strategy a clause binds), ``group_by``,
        ``strategy`` (of an implementation link), ``clause`` (of a sentence's parse),
        ``supplies`` (a noun a sentence gives), ``sentence`` (of a scenario),
        ``scale_of``, ``notation`` (the one an implementation link's code is in),
        ``contract`` (the named contract of a strategy), ``see_also`` (the symbols a
        symbol of the house notation points to), ``illustrates`` (a method or a problem
        a figure shows), ``obeys`` (a kind of rule an application of a system
        obeys), ``asked_in`` (a sentence that uses a lever of a card),
        ``answers_card`` (the card a model answers), ``law`` (of a process of a model),
        ``replaced_by`` and ``disagrees_with`` (of any entry, see ``ageing``),
        ``activity`` (what a sentence is asked for),
        ``declares`` (a property a sentence states) and ``asks`` (an entry a near miss
        asks about).

    Examples:
        >>> clause = {"part": "clause", "verb": "map", "input": "a", "output": "b",
        ...           "question": {"kind": "point_value"}, "given": ["g"]}
        >>> [role for _, role in uses(clause)]
        ['verb', 'input', 'output', 'answers', 'given']
        >>> sentence = {"part": "sentence", "parses": [{"clauses": ["c"]}],
        ...             "given": {"g": {}}, "declares": {"noise": "gaussian"}}
        >>> uses(sentence)
        [('c', 'clause'), ('g', 'supplies'), ('noise', 'declares')]
    """
    # names may be None while gathering (an entry without ``is``); they are dropped
    found: list[tuple[Any, str]] = []
    found.append((entry.get("verb"), "verb"))
    if entry.get("part") == "link":
        found.append((f"link_kind.{entry.get('kind')}", "kind"))
    else:
        found += [(entry.get("is"), "kind"), (entry.get("kind"), "kind")]
    found += [(name, "part") for name in entry.get("parts", {}).values()]
    found += [(name, "requires") for name in entry.get("requires", [])]
    found += [(name, "step") for name in entry.get("steps", [])]
    found += [(mood["question"], "answers") for mood in entry.get("satisfies", [])]
    found += [
        (mood.get("requirement"), "requirement") for mood in entry.get("satisfies", [])
    ]
    if entry.get("part") == "clause":
        found += [(entry["input"], "input"), (entry["output"], "output")]
        found.append((entry["question"]["kind"], "answers"))
        found.append((entry["question"].get("requirement"), "requirement"))
        found += [(name, "given") for name in entry.get("given", [])]
        found += [(name, "binding") for name in entry.get("bindings", {})]
        grouped = [b.get("grouped", {}) for b in entry.get("bindings", {}).values()]
        found += [
            (group["by"].partition(".")[0], "group_by")
            for group in grouped
            if "by" in group
        ]
    if entry.get("part") == "implementation":
        found.append((entry["strategy"], "strategy"))
        found.append((entry.get("notation"), "notation"))
    if entry.get("part") == "sentence":
        found.append((entry.get("question", {}).get("requirement"), "requirement"))
        if "activity" in entry:
            found.append((f"activity.{entry['activity']}", "activity"))
        found += [
            (name, "clause") for parse in entry["parses"] for name, _ in flatten(parse)
        ]
        found += [(name, "supplies") for name in entry.get("given", {})]
        found += [(name, "declares") for name in entry.get("declares", {})]
        found += [
            (miss["asks"][1], "asks")
            for miss in entry.get("near_misses", [])
            if isinstance(miss.get("asks"), list) and len(miss["asks"]) == 2
        ]
    if entry.get("part") == "scenario":
        found.append((entry["sentence"], "sentence"))
    found.append((entry.get("scale_of"), "scale_of"))
    found.append((entry.get("named_contract"), "contract"))
    found.append((entry.get("replaced_by"), "replaced_by"))
    found += [(name, "disagrees_with") for name in entry.get("disagrees_with") or {}]
    if entry.get("part") == "symbol":
        found += [(name, "see_also") for name in entry.get("see_also", [])]
    if entry.get("part") == "figure":
        shown = [*entry.get("methods", []), *entry.get("about", [])]
        found += [(name, "illustrates") for name in shown]
    if entry.get("part") == "system":
        found += [
            (name, "obeys")
            for declared in entry.get("applications", {}).values()
            for name in declared.get("obeys", [])
        ]
    if "model" in entry:
        found.append((entry["model"].get("card"), "answers_card"))
        found += [(p.get("law"), "law") for p in entry["model"].get("processes", [])]
    if entry.get("part") == "card":
        found += [
            (name, "asked_in")
            for lever in (entry.get("decision") or {}).values()
            for name in lever.get("asked_in", [])
        ]
    return [(name, role) for name, role in found if name is not None]


def references(entry: Entry) -> list[str]:
    """Ids of the entries one entry points at: its ``uses`` but the properties a
    sentence states and what its near misses ask about, which the sentence rules
    check on their own."""
    return [name for name, role in uses(entry) if role not in _NOT_REFERENCES]


# The layer of the entries in each folder of the knowledge base; the platforms are
# part of how a method is run.
_FOLDER_LAYERS = {**{layer: layer for layer in LAYERS}, "platforms": "implementation"}


def _check_home(entry: Entry) -> list[str]:
    """An entry's layer is the one of the folder it is filed in, and a domain entry
    is filed under a system, so that the levels can be read from the folders."""
    folders = Path(entry.get("_file", "")).parts[:-1]
    if not folders or entry.get("layer") not in LAYERS:
        return []  # an unknown layer is a problem of _check_fields
    if _FOLDER_LAYERS.get(folders[0]) != entry["layer"]:
        return [f"{entry['id']}: layer {entry['layer']} is filed under {folders[0]}/"]
    if entry["layer"] == "domain" and len(folders) < 2:
        return [f"{entry['id']}: a domain entry is filed under a system"]
    return []


def _place(entry: Entry) -> str:
    """How a problem names where an entry lives: ``earth/methane``, or a layer.

    Examples:
        >>> _place({"layer": "domain", "_file": "domain/population/epidemic/n.yaml"})
        'population/epidemic'
        >>> _place({"layer": "general", "_file": "general/nouns.yaml"})
        'general'
    """
    folders = [folder for folder in home(entry) if folder is not None]
    if entry["layer"] == "general" and rule(entry) != COMPUTATION:
        folders = ["general", rule(entry).removeprefix("rule.")]
    return "/".join(folders) or entry["layer"]


def _check_systems(knowledge_base: KnowledgeBase) -> list[str]:
    """Every folder of rules is a kind of rule, and every system has its own entry,
    which lists the applications it has folders for and the rules each obeys.

    Examples:
        >>> kb = {"map_x": {"id": "map_x", "layer": "domain",
        ...                 "_file": "domain/earth/ocean/clauses.yaml"}}
        >>> _check_systems(kb)
        ["domain/earth/: no entry 'system.earth' lists its applications"]
    """
    problems = []
    for entry in knowledge_base.values():
        if entry.get("layer") == "general" and rule(entry) not in knowledge_base:
            problems.append(f"{entry['id']}: {rule(entry)!r} is not a kind of rule")
    filed: dict[str, set[str]] = {}
    for system, own in map(home, knowledge_base.values()):
        if system is not None:
            filed.setdefault(system, set()).update([own] if own else [])
    for system, folders in filed.items():
        entry = knowledge_base.get(f"system.{system}", {})
        if entry.get("part") != "system" or home(entry) != (system, None):
            problems.append(
                f"domain/{system}/: no entry 'system.{system}' lists its applications"
            )
            continue
        listed = entry.get("applications", {})
        problems += [
            f"{entry['id']}: {name} has a folder or a line here, and not both"
            for name in sorted(folders ^ listed.keys())
        ]
        problems += [
            f"{entry['id']}: {name} does not say which rules it obeys"
            for name, declared in listed.items()
            if not declared.get("obeys")
        ]
        problems += [
            f"{entry['id']}: {name} declares {kind}, which holds everywhere"
            for name, declared in listed.items()
            for kind in sorted(EVERYWHERE & set(declared.get("obeys", [])))
        ]
    return problems


def _check_made(principle: Entry) -> list[str]:
    """A rule people agreed on says who made it, where it holds and since when, and
    the first day it no longer holds, if known, comes after that.

    It is a principle of ``general/made/``, or one filed with the system or the
    application it holds for, which has one of these fields.

    Examples:
        >>> made = {"id": "x", "made_by": "a committee", "where": "everywhere",
        ...         "from": "1972-01-01", "until": "1970-01-01",
        ...         "_file": "general/made/principles.yaml"}
        >>> _check_made(made)
        ['x: ends on 1970-01-01, before it starts']
    """
    name = principle["id"]
    stated = [key for key in ("made_by", "where", "from", "until") if key in principle]
    if rule(principle) != "rule.made" and not stated:
        return []
    problems = [
        f"{name}: a made rule states {key}"
        for key in ("made_by", "where", "from")
        if not principle.get(key)
    ]
    dates = {}
    for key in ("from", "until"):
        if key not in principle:
            continue
        read, wrong = ageing.day(name, key, principle[key])
        problems += wrong
        if read:
            dates[key] = read
    if len(dates) == 2 and dates["until"] <= dates["from"]:
        problems.append(f"{name}: ends on {dates['until']}, before it starts")
    return problems


def _check_references(knowledge_base: KnowledgeBase, entry: Entry) -> list[str]:
    """Every entry one entry points at exists, and sits where it may build on it.

    A symbol's ``see_also``, what replaced an entry and what disagrees with it are
    links, not something the entry is built from, so they may go across to another
    system or application.
    """
    problems = []
    # a binding names a noun, or a part of one (``plume.mask``)
    bound = [
        noun.partition(".")[0]
        for binding in entry.get("bindings", {}).values()
        for side in ("inputs", "outputs", "passes")
        for noun in binding.get(side, {}).values()
    ]
    # an entry both linked to and built on follows the rule for what it is built on
    built_on = {name for name, role in uses(entry) if role not in LINKS} | set(bound)
    links = {name for name, role in uses(entry) if role in LINKS} - built_on
    # dict.fromkeys: once each, in order
    for name in dict.fromkeys([*references(entry), *bound]):
        target = knowledge_base.get(name)
        if target is None:
            problems.append(f"{entry['id']}: refers to unknown entry {name!r}")
            continue
        if entry.get("layer") not in LAYERS or target.get("layer") not in LAYERS:
            continue
        across = name in links and target["layer"] == entry["layer"]
        if not across and not may_build_on(knowledge_base, entry, target):
            problems.append(
                f"{entry['id']} ({_place(entry)}) builds on {name} ({_place(target)})"
            )
    return problems


def _check_contracts(knowledge_base: KnowledgeBase) -> list[str]:
    """A contract is named once two or more strategies share it, and only then.

    A named contract has inputs and outputs and at least two strategies that name
    it; no two strategies write the same contract inline, and none writes inline a
    contract that is already named.
    """
    problems = []
    named: dict[str, list[str]] = {
        entry["id"]: [] for entry in by_part(knowledge_base, "contract")
    }
    inline: dict[str, list[str]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        if strategy.get("named_contract"):
            named[strategy["named_contract"]].append(strategy["id"])
            continue
        if strategy.get("contract"):
            key = _contract_key(strategy["contract"])
            inline.setdefault(key, []).append(strategy["id"])
    for contract in by_part(knowledge_base, "contract"):
        name = contract["id"]
        if not isinstance(contract.get("inputs"), dict) or not isinstance(
            contract.get("outputs"), dict
        ):
            problems.append(f"{name}: a contract needs inputs and outputs")
            continue
        if len(named[name]) < 2:
            problems.append(
                f"{name}: a contract is named only when two strategies share it"
            )
        twins = inline.get(_contract_key(contract), [])
        if twins:
            problems.append(f"{name}: {', '.join(twins)} write it inline; name it")
    for strategies in inline.values():
        if len(strategies) > 1:
            problems.append(f"{', '.join(strategies)}: share a contract; name it once")
    return problems


def _contract_key(contract: Entry) -> str:
    """The inputs and outputs of a contract, as a key two equal contracts share."""
    sides = {side: contract.get(side, {}) for side in ("inputs", "outputs")}
    return json.dumps(sides, sort_keys=True)


def _check_requirements(knowledge_base: KnowledgeBase) -> list[str]:
    """Every requirement named is a requirement of the question kind it answers.

    A mood, a clause and a sentence each pair a question kind with a requirement;
    the requirement must be an entry of that kind (the closed list of D5), and
    every requirement entry is named somewhere.
    """
    problems = []
    named: set[str] = set()
    asked: list[tuple[str, str, str]] = []
    for strategy in by_part(knowledge_base, "strategy"):
        for mood in strategy.get("satisfies", []):
            asked.append((strategy["id"], mood["question"], mood["requirement"]))
    holders = by_part(knowledge_base, "clause") + by_part(knowledge_base, "sentence")
    for entry in holders:
        question = entry.get("question", {})
        if question.get("requirement"):
            asked.append((entry["id"], question["kind"], question["requirement"]))
    for holder, kind, requirement in asked:
        named.add(requirement)
        found = knowledge_base.get(requirement, {})
        if found.get("part") != "requirement":
            problems.append(f"{holder}: {requirement!r} is not a requirement")
        elif found.get("question") != kind:
            problems.append(
                f"{holder}: {requirement} is a requirement of {found.get('question')}, "
                f"not {kind}"
            )
    for requirement in by_part(knowledge_base, "requirement"):
        kind = knowledge_base.get(requirement.get("question") or "", {})
        if kind.get("part") != "question":
            problems.append(f"{requirement['id']}: names no question kind")
        if requirement["id"] not in named:
            problems.append(
                f"{requirement['id']}: no mood, clause or sentence names it"
            )
    return problems


def _check_strategy(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    problems = []
    name = strategy["id"]
    verb = knowledge_base.get(strategy.get("verb") or "", {})
    if verb.get("part") != "verb":
        problems.append(f"{name}: verb {strategy.get('verb')!r} is not a verb")
    for step in strategy.get("steps", []):
        # A named method is translated into steps, and every step is an entry.
        if knowledge_base.get(step, {}).get("part") != "strategy":
            problems.append(f"{name}: step {step!r} is not a strategy entry")
    for record in strategy.get("exercised_in", []):
        # A pointer only: the scenario lives with the bench, and its numbers in
        # the bench's file, never in the entry.
        exercised_for = knowledge_base.get(record.get("sentence"), {})
        if exercised_for.get("part") != "sentence":
            problems.append(f"{name}: a bench run must name its sentence")
        for step in record.get("plan", []):
            if knowledge_base.get(step, {}).get("part") != "strategy":
                problems.append(f"{name}: the plan the bench ran names {step!r}")
        if not record.get("plan"):
            problems.append(f"{name}: a bench run must name the plan it ran")
    status = strategy.get("status")
    if status is not None and status != SEED:
        problems.append(f"{name}: unknown status {status!r}")
    if status == SEED and not strategy.get("courses"):
        problems.append(f"{name}: a seed must name the course that teaches it")
    for course in strategy.get("courses", []):
        if course.get("name") not in COURSES:
            problems.append(f"{name}: unknown course {course.get('name')!r}")
        if not isinstance(course.get("chapter"), int) or not course.get("family"):
            problems.append(f"{name}: a course needs a chapter number and a family")
    for scale in strategy.get("scales", []):
        if scale not in SCALES:
            problems.append(f"{name}: unknown scale {scale!r}")
    problems += _check_places(knowledge_base, strategy)
    if "model" in strategy:
        problems += models.check(knowledge_base, strategy)
    if strategy.get("rung") not in ("primitive", "algorithm", "model"):
        problems.append(
            f"{name}: a strategy sits on rung primitive, algorithm or model"
        )
    for mood in strategy.get("satisfies", []):
        for key in mood.get("preconditions", {}):
            if knowledge_base.get(key, {}).get("part") != "property":
                problems.append(f"{name}: precondition {key!r} is not a known property")
    for criterion, cost in strategy.get("costs", {}).items():
        if knowledge_base.get(criterion, {}).get("part") != "criterion":
            problems.append(f"{name}: cost on unknown criterion {criterion!r}")
        problems += _check_basis(name, criterion, cost, strategy.get("notations", {}))
        if cost["expr"] == costs.DATA_DEPENDENT:
            continue
        try:
            costs.symbols(cost["expr"])
        except (SyntaxError, KnowledgeBaseError) as error:
            problems.append(f"{name}: cost {criterion} cannot be read ({error})")
    return problems


def _check_level(level: Entry) -> list[str]:
    """Problems with one level of the three stacks.

    Examples:
        >>> _check_level({"id": "score", "stack": "inference", "tier": "spec",
        ...               "ladder": ["point", "laplace"]})
        []
        >>> _check_level({"id": "x", "stack": "data", "tier": "spec",
        ...               "ladder": ["a", "a"]})
        ["x: unknown stack 'data'", "x: the ladder repeats 'a'"]
    """
    problems = []
    name = level["id"]
    if level.get("stack") not in STACKS:
        problems.append(f"{name}: unknown stack {level.get('stack')!r}")
    if level.get("tier") not in TIERS:
        problems.append(f"{name}: unknown tier {level.get('tier')!r}")
    if "slots" in level:
        return problems + models.check_slots(level)
    ladder = level.get("ladder", [])
    if not ladder:
        problems.append(f"{name}: a level needs a ladder of steps, or slots")
    for step in sorted({s for s in ladder if ladder.count(s) > 1}):
        problems.append(f"{name}: the ladder repeats {step!r}")
    return problems


def _check_places(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """Problems with where a strategy says it sits in the three stacks.

    Examples:
        >>> kb = {"score": {"id": "score", "part": "level", "ladder": ["a", "b"]}}
        >>> _check_places(kb, {"id": "s", "places": [{"level": "score", "step": "b"}]})
        []
        >>> _check_places(kb, {"id": "s", "places": [{"level": "score", "step": "c"},
        ...                                           {"level": "nope"}]})
        ["s: 'c' is not a step of score's ladder", "s: place 'nope' is not a level"]
    """
    problems = []
    name = strategy["id"]
    seen = set()
    for place in strategy.get("places", []):
        level = knowledge_base.get(place.get("level") or "", {})
        if level.get("part") != "level":
            problems.append(f"{name}: place {place.get('level')!r} is not a level")
            continue
        if level["id"] in seen:
            problems.append(f"{name}: sits at {level['id']} twice")
        seen.add(level["id"])
        step = place.get("step")
        if step is not None and step not in models.steps(level):
            problems.append(f"{name}: {step!r} is not a step of {level['id']}'s ladder")
    return problems


# What each basis of a cost must carry beside it, so a reader can check the number.
BASES = {
    "illustrative": (),
    "data_dependent": (),
    "code_default": (),
    "cited": ("source",),
    "derived": ("derivation",),
    "measured": ("form", "source", "evidence", "notation"),
    # a number read from a bench file by a stated rule, never typed: the copy holds it
    "read": ("evidence", "reading", "scenario"),
}

# The criteria a measurement may set without review: what the code costs on a named
# machine is a fact about that code and machine; what it gets right is a claim about
# the world, and only a researcher's review turns a bench number into one (rule 3).
MEASURED_WITHOUT_REVIEW = ("time", "memory", "storage", "io")


def _check_basis(
    name: str, criterion: str, cost: Entry, strategy_notations: Entry
) -> list[str]:
    """A cost's basis is a known one and carries what lets a reader check it.

    A measured cost is ``c*(form)``, or ``c1*(g) + c2*(f)`` for a form of two terms
    ``[g, f]`` (a fixed cost is the term ``1``, written as ``c1`` alone): the terms
    are cited (``source``), and the constants are fitted to the evidence file, which
    timed the strategy's ``notation``, in operations of the machine that ran it,
    which the sentence's platform turns into seconds. ``python -m geokb evidence``
    checks the fit.
    """
    basis = cost.get("basis")
    if basis is None:
        return []
    if basis not in BASES:
        return [f"{name}: cost {criterion} has unknown basis {basis!r}"]
    problems = [
        f"{name}: a {basis} cost {criterion} needs {field!r}"
        for field in BASES[basis]
        if not cost.get(field)
    ]
    if basis != "measured" or problems:
        return problems
    if cost["notation"] not in strategy_notations:
        problems.append(
            f"{name}: measured cost {criterion} timed the {cost['notation']!r} "
            "notation, which the strategy does not have"
        )
    if criterion not in MEASURED_WITHOUT_REVIEW and not cost.get("reviewed"):
        problems.append(
            f"{name}: a measured {criterion} needs 'reviewed': a bench number becomes "
            "a claim about the world only through review"
        )
    terms = [cost["form"]] if isinstance(cost["form"], str) else list(cost["form"])
    if not 1 <= len(terms) <= 2:
        problems.append(
            f"{name}: measured cost {criterion} has {len(terms)} terms, not one or two"
        )
        return problems
    try:
        is_sum = _is_sum_of_terms(str(cost["expr"]), terms)
    except SyntaxError as error:
        problems.append(
            f"{name}: measured cost {criterion} cannot be read ({error.msg}: "
            f"{cost['expr']!r} against {cost['form']!r})"
        )
        return problems
    if not is_sum:
        problems.append(
            f"{name}: measured cost {criterion} is not a positive constant times each "
            f"term of its form ({cost['expr']!r} against {cost['form']!r})"
        )
    return problems


def _is_sum_of_terms(expr: str, terms: list[str]) -> bool:
    """``expr`` is c₁·g + c₂·f for the terms [g, f], each cᵢ a positive number.

    The term ``1`` is written as its constant alone, a fixed cost.

    Examples:
        >>> _is_sum_of_terms("13.6*n", ["n"])
        True
        >>> _is_sum_of_terms("23300 + 0.0164*(n**3)", ["1", "n**3"])
        True
        >>> _is_sum_of_terms("0.0164*(n**3) + 23300", ["1", "n**3"])
        False
    """
    expression = ast.parse(expr, mode="eval").body
    parts = []
    while (
        len(parts) < len(terms) - 1
        and isinstance(expression, ast.BinOp)
        and isinstance(expression.op, ast.Add)
    ):
        parts.insert(0, expression.right)
        expression = expression.left
    parts.insert(0, expression)
    if len(parts) != len(terms):
        return False
    for part, term in zip(parts, terms, strict=True):
        written = ast.unparse(ast.parse(term, mode="eval").body)
        if written == "1":
            constant, rest = part, None
        elif isinstance(part, ast.BinOp) and isinstance(part.op, ast.Mult):
            constant, rest = part.left, ast.unparse(part.right)
        else:
            return False
        is_number = isinstance(constant, ast.Constant) and isinstance(
            constant.value, int | float
        )
        if not (is_number and constant.value > 0) or rest not in (None, written):
            return False
    return True


def _check_implementation(knowledge_base: KnowledgeBase, link: Entry) -> list[str]:
    problems = []
    name = link["id"]
    if knowledge_base.get(link["strategy"], {}).get("part") != "strategy":
        problems.append(f"{name}: {link['strategy']!r} is not a strategy")
    if link.get("status") == "not_found":
        if not link.get("searched"):
            problems.append(
                f"{name}: a link that was not found must say what was searched"
            )
        return problems
    for field in ("repo", "commit", "symbols", "notation"):
        if not link.get(field):
            problems.append(f"{name}: a link needs its {field}")
    notation = link.get("notation")
    if notation and knowledge_base.get(notation, {}).get("part") != "notation":
        problems.append(f"{name}: {notation!r} is not a notation")
    if link.get("status") == "run" and not link.get("exercised_in"):
        problems.append(f"{name}: a link that ran must point at the bench run")
    return problems


def bound_dims(template: list[str], binding: Entry) -> list[str] | None:
    """The dims a noun must have to fill one argument of a contract.

    A contract may name a dim as a free symbol, ``"{element}"``, and a binding says
    what it stands for: ``dims: {element: [time, cell]}``. A binding may also apply
    the strategy independently along dims the contract does not mention
    (``lifted_over``), and inside groups of the elements along some dims
    (``grouped``). An argument that holds the grouped dims is one group's members;
    any other argument holds one value per group, so it gains the group dim.

    Returns:
        The dims, or ``None`` when the contract uses a symbol the binding leaves free.

    Examples:
        >>> bound_dims(["cell"], {})
        ['cell']
        >>> bound_dims(["{element}"], {"dims": {"element": ["time", "cell"]}})
        ['time', 'cell']
        >>> bound_dims(["{element}"], {}) is None
        True
        >>> grouped = {"dims": ["time"], "by": "calendar_day", "as": "calendar_day"}
        >>> binding = {"dims": {"sample": ["time"]}, "lifted_over": ["cell"]}
        >>> binding["grouped"] = grouped
        >>> bound_dims(["{sample}"], binding)
        ['time', 'cell']
        >>> bound_dims([], binding)
        ['calendar_day', 'cell']
    """
    symbols = binding.get("dims", {})
    full: list[str] = []
    for dim in template:
        is_symbol = dim.startswith("{") and dim.endswith("}")
        if is_symbol and dim[1:-1] not in symbols:
            return None
        full += symbols[dim[1:-1]] if is_symbol else [dim]
    lifted = binding.get("lifted_over", [])
    grouped = binding.get("grouped")
    if grouped is not None and not set(grouped["dims"]) <= set(full):
        return [grouped["as"], *full, *lifted]
    return [*full, *lifted]


def _accepted_dims(expected: list[str], binding: Entry, side: str) -> list[list[str]]:
    accepted = [sorted(expected)]
    lifted = binding.get("lifted_over", [])
    if side == "inputs" and lifted:
        held_fixed = list(expected)
        for dim in lifted:
            held_fixed.remove(dim)
        accepted.append(sorted(held_fixed))
    return accepted


def _bound_units(template: str, units: dict[str, str]) -> str:
    """Fill the unit symbols of a contract with what a binding says they are.

    A power written after a symbol applies to the whole unit, so a unit of more
    than one factor is put in parentheses there.

    Examples:
        >>> _bound_units("{value} / {length}", {"value": "K", "length": "m"})
        'K / m'
        >>> _bound_units("{value}2", {"value": "m"})
        'm2'
        >>> _bound_units("{value}2", {"value": "kg h-1"})
        '(kg h-1)2'
    """
    bound = template
    for symbol, value in units.items():
        placeholder = "{" + symbol + "}"
        if " " in value:
            # (kg h-1)2, not kg h-12: the power is of the whole unit
            bound = re.sub(re.escape(placeholder) + r"(?=\d)", f"({value})", bound)
        bound = bound.replace(placeholder, value)
    return bound


def _check_bindings(knowledge_base: KnowledgeBase, clause: Entry) -> list[str]:
    problems = []
    for strategy_name, binding in clause.get("bindings", {}).items():
        strategy = knowledge_base.get(strategy_name)
        if strategy is None:
            continue
        where = f"{clause['id']}/{strategy_name}"
        if not verb_matches(knowledge_base, clause["verb"], strategy["verb"]):
            problems.append(f"{where}: strategy verb differs from the clause verb")
        for side in ("inputs", "outputs"):
            contract = strategy["contract"][side]
            bound = binding.get(side, {})
            if set(contract) != set(bound):
                problems.append(f"{where}: {side} do not match the contract")
                continue
            for argument, noun in bound.items():
                dims = noun_attribute(knowledge_base, noun, "dims")
                expected = bound_dims(contract[argument]["dims"], binding)
                if expected is None:
                    problems.append(f"{where}: {argument} has a dim left unbound")
                # Dims are names, so their order carries nothing. An input may also
                # lack the lifted dims: it is then the same for every element there.
                elif sorted(dims) not in _accepted_dims(expected, binding, side):
                    problems.append(f"{where}: {argument} dims differ from {noun}")
                units = _bound_units(contract[argument]["units"], binding["units"])
                if units != noun_attribute(knowledge_base, noun, "units"):
                    problems.append(f"{where}: {argument} units differ from {noun}")
        key = binding.get("grouped", {}).get("by")
        for criterion, cost in binding.get("costs", {}).items():
            if knowledge_base.get(criterion, {}).get("part") != "criterion":
                problems.append(f"{where}: cost on unknown criterion {criterion!r}")
            elif cost["expr"] != costs.DATA_DEPENDENT:
                try:
                    costs.symbols(cost["expr"])
                except (SyntaxError, KnowledgeBaseError) as error:
                    problems.append(
                        f"{where}: cost {criterion} cannot be read ({error})"
                    )
        read = (clause["input"], *clause.get("given", []))
        # The key may be one part of a compound noun: `attributed_plumes.facility`.
        if key is not None and key.partition(".")[0] not in read:
            problems.append(f"{where}: groups by {key}, which the clause does not read")
        for target, source in binding.get("passes", {}).items():
            passed = resolve_noun(knowledge_base, target)["id"]
            if passed != resolve_noun(knowledge_base, source)["id"]:
                problems.append(f"{where}: {target} is not a {source}")
    return problems


def _check_groups(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """A binding groups its elements exactly when its clause sits in a ``group_by``."""
    problems = []
    where = f"{sentence['id']}/{parse['id']}"
    for item in parse["clauses"]:
        phrase = item if isinstance(item, dict) else {"clauses": [item]}
        asked = phrase.get("group_by")
        for name in phrase["clauses"]:
            for strategy, binding in knowledge_base[name].get("bindings", {}).items():
                found = binding.get("grouped", {}).get("as")
                if found != asked:
                    problems.append(
                        f"{where}: {name}/{strategy} groups by {found}, "
                        f"and the parse by {asked}"
                    )
    return problems


def _check_lifted_sizes(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """Every dim a binding lifts over, and every symbol of its strategy's costs, has a
    size, since each multiplies or enters the cost."""
    problems = []
    for name, _ in flatten(parse):
        # An unknown clause or strategy is reported by the reference check; this
        # check skips it rather than stop the whole run on a KeyError.
        clause = knowledge_base.get(name, {})
        for strategy, binding in clause.get("bindings", {}).items():
            if strategy not in knowledge_base:
                continue
            sizes = {**sentence.get("sizes", {}), **binding.get("sizes", {})}
            where = f"{sentence['id']}: {name}/{strategy}"
            for dim in binding.get("lifted_over", []):
                if dim not in sizes:
                    problems.append(f"{where} lifts over {dim}, which has no size")
            # Every symbol of every cost the plan would evaluate has a size, so a
            # crossover between rivals can be computed and selection never stops on
            # an unbound symbol.
            declared_costs = {
                **knowledge_base[strategy].get("costs", {}),
                **binding.get("costs", {}),
            }
            for criterion, cost in sorted(declared_costs.items()):
                if cost.get("expr", costs.DATA_DEPENDENT) == costs.DATA_DEPENDENT:
                    continue
                try:
                    needed = costs.symbols(cost["expr"])
                except SyntaxError:
                    message = f"its {criterion} cost {cost['expr']!r} does not parse"
                    problems.append(f"{where}: {message}")
                    continue
                for symbol in sorted(needed - set(sizes)):
                    message = f"its {criterion} cost needs {symbol}, which has no size"
                    problems.append(f"{where}: {message}")
    return problems


def _check_scale_of(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """A strategy marked as another's scale is the same method at other scales: the
    same verb, the same contract's names, a shared mood, and no scale in common."""
    other_name = strategy.get("scale_of")
    if other_name is None:
        return []
    name = strategy["id"]
    other = knowledge_base.get(other_name, {})
    if other.get("part") != "strategy":
        return [f"{name}: scale_of names {other_name!r}, which is not a strategy"]
    problems = []
    if other.get("scale_of"):
        problems.append(f"{name}: {other_name} is itself a scale of another strategy")
    if strategy["verb"] != other["verb"]:
        problems.append(f"{name}: a scale of {other_name} must have its verb")
    for side in ("inputs", "outputs"):
        if set(strategy["contract"][side]) != set(other["contract"][side]):
            problems.append(f"{name}: a scale of {other_name} must have its {side}")
    moods = {(m["question"], m["requirement"]) for m in strategy.get("satisfies", [])}
    others = {(m["question"], m["requirement"]) for m in other.get("satisfies", [])}
    if not moods & others:
        problems.append(f"{name}: a scale of {other_name} must share a mood with it")
    shared = set(strategy.get("scales", [])) & set(other.get("scales", []))
    if shared or not strategy.get("scales") or not other.get("scales"):
        problems.append(f"{name}: a scale of {other_name} must live at other scales")
    return problems


def notation_of(knowledge_base: KnowledgeBase) -> dict[str, str]:
    """The notation each key names: a notation's own id, and each of its libraries.

    Examples:
        >>> kb = {"numpy": {"id": "numpy", "part": "notation", "libraries": ["scipy"]}}
        >>> notation_of(kb)
        {'numpy': 'numpy', 'scipy': 'numpy'}
    """
    found: dict[str, str] = {}
    for notation in by_part(knowledge_base, "notation"):
        found[notation["id"]] = notation["id"]
        for library in notation.get("libraries", []):
            found.setdefault(library, notation["id"])
    return found


def _check_notations(knowledge_base: KnowledgeBase) -> list[str]:
    """A notation says its language and scales, types only noun kinds, and shares no
    library with another; every notation key of a strategy and every measured cost
    names a notation or one of its libraries."""
    problems = []
    kinds = {
        entry["id"]
        for entry in by_part(knowledge_base, "noun")
        if entry.get("layer") == "core"
    }
    owners: dict[str, list[str]] = {}
    for notation in by_part(knowledge_base, "notation"):
        name = notation["id"]
        if not notation.get("language"):
            problems.append(f"{name}: a notation must say its language")
        for scale in notation.get("scales", []):
            if scale not in SCALES:
                problems.append(f"{name}: unknown scale {scale!r}")
        for kind in notation.get("glossary", {}):
            if kind not in kinds:
                problems.append(f"{name}: the glossary types {kind!r}, not a noun kind")
        for library in [name, *notation.get("libraries", [])]:
            owners.setdefault(library, []).append(name)
    for library, names in sorted(owners.items()):
        if len(names) > 1:
            problems.append(f"{library}: named by notations {sorted(names)}")
    named = notation_of(knowledge_base)
    for strategy in by_part(knowledge_base, "strategy"):
        for key in strategy.get("notations", {}):
            if key not in named:
                problems.append(f"{strategy['id']}: notation {key!r} names no notation")
        for criterion, cost in strategy.get("costs", {}).items():
            key = cost.get("notation") if isinstance(cost, dict) else None
            if key is not None and key not in named:
                message = f"its {criterion} cost's notation {key!r} names no notation"
                problems.append(f"{strategy['id']}: {message}")
        problems += _check_checked(knowledge_base, strategy, named)
    return problems


#: the repository a checked translation's test may live in
CHECKED_REPOS = ("jejjohnson/geobench",)


def _check_checked(
    knowledge_base: KnowledgeBase, strategy: Entry, named: dict[str, str]
) -> list[str]:
    """A checked translation names two notations, the first one the strategy is
    written in, a test at a full commit of the bench, and the tolerance it held."""
    name = strategy["id"]
    written = {named.get(key, key) for key in strategy.get("notations", {})}
    problems = []
    for record in strategy.get("checked", []):
        sides = (record.get("notation"), record.get("against"))
        for side in sides:
            if knowledge_base.get(side or "", {}).get("part") != "notation":
                problems.append(f"{name}: checked against {side!r}, not a notation")
        if sides[0] == sides[1]:
            problems.append(f"{name}: a checked translation needs two notations")
        if sides[0] not in written:
            problems.append(f"{name}: checked in {sides[0]!r}, a notation it lacks")
        by = record.get("by", {})
        if by.get("repo") not in CHECKED_REPOS:
            problems.append(f"{name}: checked by {by.get('repo')!r}, not the bench")
        if not FULL_COMMIT.fullmatch(str(by.get("commit", ""))):
            problems.append(f"{name}: a checked translation names a full commit")
        test = str(by.get("test", ""))
        if not (test.startswith("tests/") and "::" in test):
            problems.append(f"{name}: checked by {test!r}, not a test of the bench")
        if not record.get("tolerance"):
            problems.append(f"{name}: a checked translation says its tolerance")
    return problems


def _check_principle_order(knowledge_base: KnowledgeBase) -> list[str]:
    """A principle requires only principles, and no principle requires itself through
    others, so the principles can be taught in an order."""
    principles = {entry["id"]: entry for entry in by_part(knowledge_base, "principle")}
    problems = []
    for name, principle in principles.items():
        for required in principle.get("requires", []):
            if required not in principles:
                problems.append(
                    f"{name}: requires {required!r}, which is not a principle"
                )
    # depth-first search for a cycle, from each principle in id order
    state: dict[str, str] = {}

    def visit(name: str, path: list[str]) -> None:
        state[name] = "open"
        for required in principles[name].get("requires", []):
            if required not in principles:
                continue
            if state.get(required) == "open":
                cycle = " -> ".join([*path, name, required])
                problems.append(f"{name}: principles require each other ({cycle})")
            elif required not in state:
                visit(required, [*path, name])
        state[name] = "done"

    for name in sorted(principles):
        if name not in state:
            visit(name, [])
    return problems


def _check_near_misses(sentence: Entry) -> list[str]:
    """Each near miss says why, names the question it must raise, and removes only
    paths the sentence has; whether the check asks it is the tests' job."""
    problems = []
    for miss in sentence.get("near_misses", []):
        where = f"{sentence['id']}: near miss {miss.get('why', '')!r}"
        if not miss.get("why"):
            problems.append(f"{sentence['id']}: a near miss must say why")
        asks = miss.get("asks")
        if not (isinstance(asks, list) and len(asks) == 2):
            problems.append(f"{where} must ask [kind, subject]")
        if not miss.get("remove") and not miss.get("change"):
            problems.append(f"{where} removes and changes nothing")
        for path in miss.get("remove", []):
            holder: object = sentence
            for key in path.split("."):
                if not isinstance(holder, dict) or key not in holder:
                    problems.append(f"{where} removes {path!r}, which it does not have")
                    break
                holder = holder[key]
    return problems


def sentence_problems(knowledge_base: KnowledgeBase, sentence: Entry) -> list[str]:
    """Every rule the validator checks of one sentence: its platforms, declared
    properties, budgets, repeat sizes, groups, lifted sizes and the parse checks."""
    return _check_sentence(knowledge_base, sentence)


def _check_activity(knowledge_base: KnowledgeBase, sentence: Entry) -> list[str]:
    """The activity a sentence names is one of the closed list, and an attribution says
    which of its kinds it is. A sentence that names none is left alone: the word is a
    person's to choose, so nothing here guesses it."""
    name, kind = sentence.get("activity"), sentence.get("attribution")
    if name is None and kind is None:
        return []
    activity = knowledge_base.get(f"activity.{name}")
    if activity is None or activity["part"] != "activity":
        return [f"{sentence['id']}: unknown activity {name!r}"]
    kinds = activity.get("kinds", {})
    if kinds and kind not in kinds:
        return [
            f"{sentence['id']}: attribution is {kind!r}, not one of {', '.join(kinds)}"
        ]
    if kind is not None and not kinds:
        return [f"{sentence['id']}: only an attribution says which kind it is"]
    return []


def _check_sentence(knowledge_base: KnowledgeBase, sentence: Entry) -> list[str]:
    problems = _check_activity(knowledge_base, sentence)
    # Platforms are where a sentence runs, not words it builds on, so they are
    # checked here and not with the references.
    for name in [sentence["platform"], *sentence.get("also_on", [])]:
        if knowledge_base.get(name, {}).get("part") != "platform":
            problems.append(f"{sentence['id']}: unknown platform {name!r}")
    for key in sentence.get("declares", {}):
        if knowledge_base.get(key, {}).get("part") != "property":
            problems.append(f"{sentence['id']}: declares unknown property {key!r}")
    # A budget is read through a criterion, so one no criterion names is never checked.
    budget_keys = {
        criterion["budget"]["key"]
        for criterion in by_part(knowledge_base, "criterion")
        if criterion.get("budget", {}).get("from") == "sentence"
    }
    for key in sentence.get("budgets", {}):
        if key not in budget_keys:
            problems.append(f"{sentence['id']}: budget {key!r} names no criterion")
    problems += _check_near_misses(sentence)
    for parse in sentence["parses"]:
        for _, count in flatten(parse):
            if count is not None and count not in sentence["sizes"]:
                problems.append(f"{sentence['id']}: no size for repeat count {count!r}")
        problems += _check_groups(knowledge_base, sentence, parse)
        problems += _check_lifted_sizes(knowledge_base, sentence, parse)
        found = check_parse(knowledge_base, sentence, parse)
        if parse["status"] == "accepted":
            problems += found
        elif not found:
            problems.append(
                f"{sentence['id']}/{parse['id']}: rejected parse now passes"
            )
    return problems
