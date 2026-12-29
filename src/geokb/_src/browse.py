"""The Lexicon: one page that shows the knowledge base as its four books.

The dictionary (every word and method), the encyclopedia (every claim about a
method, with its source), the grammar (how words combine, and what the
literature exercises) and the literature (the sentences, with their parses),
with one progress board per book.
"""

from __future__ import annotations

import dataclasses
import json
import re
from pathlib import Path
from typing import Any

from geokb._src import (
    atlas,
    evidence,
    figures,
    models,
    notation,
    phrasebook,
    selection,
    symbols,
    tree,
)
from geokb._src.concordance import collocations_index, concordance_index
from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    application,
    by_part,
    core_verb,
    flatten,
)
from geokb._src.field_guide import field_guide
from geokb._src.render import code_lines
from geokb._src.rivals import as_records, unseparated_rivals
from geokb._src.rosetta import grid, row
from geokb._src.thesaurus import thesaurus, unseparated
from geokb._src.usage import usage_index
from geokb._src.validate import bound_strategies, references


TEMPLATE = Path(__file__).with_name("lexicon.html")
# The page's styles and script, one file per concern, in the order TEMPLATE lists them.
TEMPLATE_PARTS = TEMPLATE.with_name("lexicon")
PART_MARK = re.compile(r"^/\*PART (\S+)\*/\n", re.MULTILINE)
DATA_MARK = "/*DATA*/"
# The parts a reader meets as plain vocabulary, in the order the page lists them.
WORDS = ("verb", "noun", "property", "question", "connective", "criterion", "principle")
INCLUDE = re.compile(r"\{include\}\s+shared/kb/([a-z0-9_]+)\.md")
SHORT_TITLE = re.compile(r'^short_title:\s*"?(.*?)"?\s*$', re.MULTILINE)
# The parts of speech: how concepts combine, as the grammar view introduces them.
# Each starts from the Lexicon's everyday sentence, "the thermometer measured the
# temperature of the cold morning air", then says what the part is here, on the
# Kalman filter's problem, updating today's sea level map.
PARTS = {
    "verb": (
        "like measured in our sentence, the action. Here, what a step does: "
        "the Kalman filter's step assimilates"
    ),
    "noun": (
        "like thermometer, temperature or air, a thing. Here, the data a step "
        "takes in or gives back: yesterday's map, today's satellite tracks"
    ),
    "property": (
        "like cold, an adjective that describes. Here, a fact about the data "
        "that a method may need: the Kalman filter's error bars need Gaussian "
        "noise and a linear regime"
    ),
    "clause": (
        "like “the thermometer measured the temperature”: one verb with what "
        "it acts on. Here, one step: a verb, what it takes in, what it gives back"
    ),
    "connective": (
        "like then or and between two clauses. Here, how steps join: one after "
        "another, or once for each item"
    ),
    "question": (
        "like asking how cold it was, rather than whether it was cold. Here, the "
        "kind of answer wanted: yes or no, how many, how much, or a value with "
        "its uncertainty, as the sea level map asks"
    ),
    "requirement": (
        "like wanting the temperature to the nearest degree. Here, what the "
        "answer must be, from a closed list for each kind of question: the sea "
        "level map asks for an error bar on each cell that can be trusted"
    ),
}
# The other parts are not grammar; each belongs with the book named here. Like the
# parts of speech, each starts from the everyday sentence, then the Kalman filter.
NOT_GRAMMAR = {
    "criterion": (
        "encyclopedia",
        "like judging a thermometer by how fast it settles and how close it reads. "
        "Here, what a method is judged on: time, memory, accuracy. The Kalman "
        "filter's memory grows as the square of the number of map cells",
    ),
    "principle": (
        "encyclopedia",
        "like “cold air is denser than warm air”: true of the world, whoever "
        "measures it. Here, a statement that explains why a method works or "
        "fails: the Kalman filter rests on error propagation",
    ),
    "platform": (
        "literature",
        "like where the thermometer hangs: a balcony or a lab. Here, where a "
        "problem is solved, with its memory and speed: today's sea level map "
        "runs on one 16 GB workstation",
    ),
    "contract": (
        "dictionary",
        "like the thermometer taking in air and giving back degrees. Here, what "
        "goes in and comes out of a method, which methods may share: the Kalman "
        "filter takes a forecast and observations, and gives a map with its "
        "error",
    ),
    "dim": (
        "dictionary",
        "like counting the readings in a morning. Here, a size a contract names, "
        "with its symbol: the Kalman filter's map cells and its observations",
    ),
    "carrier": (
        "dictionary",
        "like the notebook the readings are written in. Here, a type that holds "
        "an array with what it means: today's satellite tracks travel as "
        "scattered points",
    ),
}


#: the parts whose Lexicon records carry their concordance and collocations
CONCORDANCE_PARTS = ("noun", "verb", "property", "clause")


def _text(entry: Entry) -> str:
    """The one line that says what an entry is, whatever its part calls it."""
    for key in ("summary", "intent", "statement", "text", "teaches"):
        if entry.get(key):
            return " ".join(str(entry[key]).split())
    return ""


def _plain(value: Any) -> Any:
    """A value as JSON can hold it, with the whitespace of folded text collapsed."""
    if isinstance(value, str):
        return " ".join(value.split())
    if isinstance(value, dict):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def _public(entry: Entry) -> dict[str, Any]:
    """The fields an entry's file holds, as JSON can hold them."""
    return {key: _plain(value) for key, value in entry.items() if key != "_file"}


def _links(knowledge_base: KnowledgeBase, name: str) -> list[dict[str, Any]]:
    """The code links of one strategy, each symbol with its address."""
    links = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        item: dict[str, Any] = {"id": link["id"], "status": link["status"]}
        if "repo" in link:
            base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
            item["library"] = link["repo"].rpartition("/")[2]
            item["symbols"] = [
                {
                    "name": symbol["name"],
                    "url": f"{base}/{symbol['path']}#L{symbol['line']}",
                }
                for symbol in link.get("symbols", [])
            ]
        for key in ("differs", "searched", "exercised_in", "stack_layer"):
            if key in link:
                item[key] = _plain(link[key])
        links.append(item)
    return links


def taught_in(docs: Path) -> dict[str, list[dict[str, str]]]:
    """Which course pages include the generated block of which strategy.

    Args:
        docs: The ``docs/courses`` directory; a missing one teaches nothing.

    Returns:
        For each strategy id, the pages that include its block, as file stem and
        short title.
    """
    taught: dict[str, list[dict[str, str]]] = {}
    if not docs.is_dir():
        return taught
    for page in sorted(docs.glob("*.md")):
        source = page.read_text(encoding="utf-8")
        title = SHORT_TITLE.search(source)
        chapter = {"page": page.stem, "title": title.group(1) if title else page.stem}
        for name in INCLUDE.findall(source):
            taught.setdefault(name, []).append(chapter)
    return taught


def _sentence(
    knowledge_base: KnowledgeBase, sentence: Entry, bench: dict[str, Entry]
) -> dict[str, Any]:
    """A sentence with its parses, the verdict on every method, and its plans."""
    verdicts, plans = selection.select_sentence(knowledge_base, sentence, bench)
    parses = []
    for parse in sentence["parses"]:
        judged = verdicts.get(parse["id"], {})
        clauses = [
            {
                "id": clause,
                "repeat": repeat,
                "verdicts": [
                    {
                        "strategy": verdict.strategy,
                        "verdict": verdict.verdict,
                        "reason": verdict.reason,
                    }
                    for verdict in judged.get(clause, [])
                ],
            }
            for clause, repeat in flatten(parse)
        ]
        parses.append(
            {
                "id": parse["id"],
                "status": parse.get("status", ""),
                "clauses": clauses,
                "plans": [
                    dataclasses.asdict(plan)
                    for plan in plans
                    if plan.parse == parse["id"]
                ],
            }
        )
    return {"parses": parses}


def _share(entries: list[Entry], test) -> dict[str, Any]:
    """How many entries pass a test, and which do not."""
    missing = sorted(entry["id"] for entry in entries if not test(entry))
    return {"have": len(entries) - len(missing), "of": len(entries), "missing": missing}


def attestations(knowledge_base: KnowledgeBase) -> dict[str, list[str]]:
    """The sentences that use each strategy: the literature that attests it.

    A sentence uses a strategy when one of its clauses binds it, or binds a
    strategy that has it as a step.

    Args:
        knowledge_base: All entries.

    Returns:
        For each strategy id a sentence uses, the ids of those sentences.

    Examples:
        >>> sentence = {"id": "s", "part": "sentence", "parses": [{"clauses": ["c"]}]}
        >>> clause = {"id": "c", "part": "clause", "bindings": {"a": {}}}
        >>> method = {"id": "a", "part": "strategy", "steps": ["b"]}
        >>> step = {"id": "b", "part": "strategy"}
        >>> attestations({"s": sentence, "c": clause, "a": method, "b": step})
        {'a': ['s'], 'b': ['s']}
    """
    found: dict[str, list[str]] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        pending = [
            name
            for parse in sentence["parses"]
            for clause, _ in flatten(parse)
            for name in knowledge_base.get(clause, {}).get("bindings", {})
        ]
        seen: set[str] = set()
        while pending:
            name = pending.pop()
            if name in seen:
                continue
            seen.add(name)
            pending += knowledge_base.get(name, {}).get("steps", [])
        for name in sorted(seen):
            found.setdefault(name, []).append(sentence["id"])
    return found


def grammar(knowledge_base: KnowledgeBase) -> dict[str, Any]:
    """How the words combine, and which of them the literature exercises.

    Args:
        knowledge_base: All entries.

    Returns:
        ``parts`` (each part of speech with what it is and how many entries it
        has), ``other_parts`` (the parts that are not grammar, with their
        book), ``verbs`` (the verb tree: each verb with the verbs it narrows to,
        the strategies that carry it out, and the nouns its clauses take and
        give), ``properties`` (each with the strategies whose preconditions
        need it and the sentences that declare it) and ``exercised`` (one bar
        per kind of word: how many the concordance finds in use, in any role).
    """
    sentences = by_part(knowledge_base, "sentence")
    clauses_used = {
        clause
        for sentence in sentences
        for parse in sentence["parses"]
        for clause, _ in flatten(parse)
    }
    # a word is in use when the concordance has a line for it, in any role
    in_use = {
        name for name, lines in concordance_index(knowledge_base).items() if lines
    }
    declared = {
        key: [s["id"] for s in sentences if key in s.get("declares", {})]
        for key in (p["id"] for p in by_part(knowledge_base, "property"))
    }
    needed: dict[str, list[str]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        for mood in strategy.get("satisfies", []):
            for key in mood.get("preconditions", {}):
                if strategy["id"] not in needed.get(key, []):
                    needed.setdefault(key, []).append(strategy["id"])
    strategies_of: dict[str, list[str]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        strategies_of.setdefault(strategy.get("verb", ""), []).append(strategy["id"])
    verbs = []
    for verb in by_part(knowledge_base, "verb"):
        takes = sorted(
            {
                (knowledge_base[c]["input"], knowledge_base[c]["output"])
                for c in clauses_used
                if knowledge_base[c]["verb"] == verb["id"]
            }
        )
        verbs.append(
            {
                "id": verb["id"],
                "intent": _text(verb),
                "is": verb.get("is"),
                "narrower": sorted(
                    v["id"]
                    for v in by_part(knowledge_base, "verb")
                    if v.get("is") == verb["id"]
                ),
                "strategies": sorted(strategies_of.get(verb["id"], [])),
                "takes": [list(pair) for pair in takes],
            }
        )
    properties = [
        {
            "id": prop["id"],
            "summary": _text(prop),
            "needed_by": sorted(needed.get(prop["id"], [])),
            "declared_by": declared[prop["id"]],
        }
        for prop in by_part(knowledge_base, "property")
    ]
    labels = {
        "verb": "Verbs in use",
        "noun": "Nouns in use",
        "property": "Properties in use",
    }
    exercised = [
        {
            "label": label,
            **_share(by_part(knowledge_base, part), lambda e: e["id"] in in_use),
        }
        for part, label in labels.items()
    ]
    counts: dict[str, int] = {}
    for entry in knowledge_base.values():
        counts[entry["part"]] = counts.get(entry["part"], 0) + 1
    parts = [
        {"part": part, "what": what, "count": counts.get(part, 0)}
        for part, what in PARTS.items()
    ]
    other_parts = [
        {"part": part, "book": book, "what": what, "count": counts.get(part, 0)}
        for part, (book, what) in NOT_GRAMMAR.items()
    ]
    return {
        "parts": parts,
        "other_parts": other_parts,
        "verbs": verbs,
        "properties": properties,
        "exercised": exercised,
    }


def claims(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None = None
) -> list[dict[str, Any]]:
    """Every claim the knowledge base holds about a method: the encyclopedia.

    A claim says something is true of a method in the world: what it costs in
    time or memory, how accurate it is, how it behaved when the bench ran it.
    Each carries its source, so a reader can tell a declared guess from a
    measurement in one simulated world. The entries hold no bench numbers: an
    ``exercised_in`` pointer names the file, and the numbers are read from its
    copy in the mirror.

    Args:
        knowledge_base: All entries.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        One record per claim: ``about`` (the strategy), ``criterion``, ``value``,
        ``source`` (the basis of a declared cost, or ``bench``) and, for the
        bench, the ``scenario``, its ``realism`` and the ``evidence`` file.
    """
    copies = bench or {}
    found = []
    for strategy in by_part(knowledge_base, "strategy"):
        for criterion, cost in strategy.get("costs", {}).items():
            found.append(
                {
                    "about": strategy["id"],
                    "criterion": criterion,
                    "value": cost["expr"],
                    "source": cost.get("basis") or "not said",
                }
            )
    for holder, pointer in evidence.pointers(knowledge_base):
        copy = copies.get(pointer["evidence"])
        if holder["part"] == "strategy":
            about = holder["id"]
            numbers = evidence.reading(pointer, about, copies)
            criterion = "accuracy"
            if numbers and "detection_rate" in numbers:
                criterion = "detection"
            value: Any = numbers or {"result": "file not copied here"}
        else:
            about = holder["strategy"]
            criterion = "behaviour of the linked code"
            result = "file not copied here"
            if copy is not None:
                metrics = copy["metrics"]
                expected = metrics["as_expected"] == metrics["variants"]
                result = "every variant as expected" if expected else "not as expected"
            value = {"called": pointer["called"], "result": result}
        found.append(
            {
                "about": about,
                "criterion": criterion,
                "value": value,
                "source": "bench",
                "scenario": pointer["scenario"],
                "realism": pointer["realism"],
                "evidence": pointer["evidence"],
            }
        )
    return [_plain(claim) for claim in found]


def progress(
    knowledge_base: KnowledgeBase,
    taught: dict[str, Any],
    bench: dict[str, Entry] | None = None,
) -> dict[str, Any]:
    """Counts and coverage of the knowledge base, with what is missing by name.

    Args:
        knowledge_base: All entries.
        taught: The result of :func:`taught_in`.
        bench: The mirror of the bench's metrics, for the encyclopedia's board.

    Returns:
        ``counts`` by part and layer, ``coverage`` of the strategies (one record per
        thing a strategy can carry), ``links`` by status and by library, the
        ``applications`` with their sentences, the number of ``seeds`` and the
        strategies per ``courses``.

    Examples:
        >>> strategy = {"id": "a", "part": "strategy", "layer": "general", "hides": "x"}
        >>> record = progress({"a": strategy}, {})
        >>> record["coverage"][0]["label"], record["coverage"][0]["have"]
        ('Say what the name hides', 1)
    """
    counts: dict[str, dict[str, int]] = {}
    for entry in knowledge_base.values():
        row = counts.setdefault(entry["part"], {})
        row[entry["layer"]] = row.get(entry["layer"], 0) + 1
    strategies = by_part(knowledge_base, "strategy")
    links = by_part(knowledge_base, "implementation")
    linked = {link["strategy"]: link["status"] for link in links}
    found = {link["strategy"] for link in links if link["status"] != "not_found"}
    used = bound_strategies(knowledge_base)
    # The dictionary's bars count what the language covers; the bench's runs and
    # measurements are claims, counted on the encyclopedia's board.
    tests = [
        ("Say what the name hides", lambda entry: bool(entry.get("hides"))),
        ("Have an equation to show", lambda entry: "tex" in entry.get("notations", {})),
        (
            "Have a line of code",
            lambda entry: bool(set(entry.get("notations", {})) - {"tex"}),
        ),
        ("Were looked for in the stack", lambda entry: entry["id"] in linked),
        ("Are linked to code in the stack", lambda entry: entry["id"] in found),
        ("Are used by a sentence", lambda entry: entry["id"] in used),
        ("Are taught in a built chapter", lambda entry: entry["id"] in taught),
        (
            "Are attested: used by a sentence or taught",
            lambda entry: entry["id"] in used or entry["id"] in taught,
        ),
    ]
    coverage = [{"label": label, **_share(strategies, test)} for label, test in tests]
    status: dict[str, int] = {}
    library: dict[str, int] = {}
    for link in links:
        status[link["status"]] = status.get(link["status"], 0) + 1
        name = link.get("repo", "nowhere").rpartition("/")[2]
        library[name] = library.get(name, 0) + 1
    applications: dict[str, list[str]] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        applications.setdefault(application(sentence) or "general", []).append(
            sentence["id"]
        )
    courses: dict[str, int] = {}
    for strategy in strategies:
        # sorted, so that the same entries give the same page at every build
        names = sorted({course["name"] for course in strategy.get("courses", [])})
        for name in names or ["none yet"]:
            courses[name] = courses.get(name, 0) + 1
    seeds = sum(1 for strategy in strategies if strategy.get("status") == "seed")
    readings: dict[str, int] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        for parse in sentence["parses"]:
            reading = parse.get("status") or "not said"
            readings[reading] = readings.get(reading, 0) + 1
    chapters: dict[str, dict[str, Any]] = {}
    for name, pages in taught.items():
        for page in pages:
            chapter = chapters.setdefault(page["page"], {**page, "teaches": []})
            chapter["teaches"].append(name)
    by_source: dict[str, int] = {}
    by_criterion: dict[str, int] = {}
    for claim in claims(knowledge_base, bench):
        by_source[claim["source"]] = by_source.get(claim["source"], 0) + 1
        by_criterion[claim["criterion"]] = by_criterion.get(claim["criterion"], 0) + 1
    return {
        "entries": len(knowledge_base),
        "seeds": seeds,
        "courses": courses,
        "counts": counts,
        "coverage": coverage,
        "links": {"status": status, "library": library},
        "applications": applications,
        "literature": {
            "readings": readings,
            "chapters": sorted(chapters.values(), key=lambda chapter: chapter["page"]),
        },
        "grammar": grammar(knowledge_base)["exercised"],
        "encyclopedia": {"by_source": by_source, "by_criterion": by_criterion},
    }


def browser_data(
    knowledge_base: KnowledgeBase,
    docs: Path,
    bench: dict[str, Entry] | None = None,
    design: Path | None = None,
    site: Path | None = None,
    practice: list[Entry] | None = None,
) -> dict[str, Any]:
    """Everything the page shows, as one JSON-ready record.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory, read for which chapters teach what.
        bench: The mirror of the bench's metrics, from ``evidence.load``.
        design: ``docs/design/knowledge_base_notation.md``, read for the notation
            decisions; none shows no decisions.
        site: The ``docs`` directory, read for which pages show which figure; none
            says no page does.
        practice: Every practice problem, from ``practice.load``; none shows none.

    Returns:
        ``entries`` keyed by id (each with its fields, its one-line ``text``, its
        ``application``, the ids it points at and the ids that point at it; a
        strategy also with the sentences that attest it, its Usage Guide,
        ``usage``, its neighbours in the Thesaurus, ``neighbours``, and its
        row of the Rosetta Stone, ``rosetta``; a
        noun, verb, property or clause also with its concordance lines,
        ``used_in``, and its collocations, ``found_with``; a figure also with the
        names of its ``pictures``, the question each of its standard plots ``answers``
        and the pages it is ``shown_in``), the ``grammar``,
        the rival pairs nothing tells apart (``unseparated``) and those no quality
        budget tells apart either, with what might (``rivals``), the Rosetta
        Stone's grid (``rosetta``), the ``atlas`` (across, down and the
        syllabus of every course), the ``phrasebook`` (every binding idiom and
        phrase with its uses), the Field Guide's key for every verb
        (``field_guide``), the ``claims``, ``progress``, the
        ``activities`` in the order their file lists them, every ``practice`` problem
        with its ``place`` in the tree (a part of a system with no
        application yet, such as ice, is a place of its own), and the house
        ``notation`` (its order, headings and decisions).
    """
    taught = taught_in(docs)
    # a block shows the steps of its strategy too, so a chapter teaches those as well
    for name, chapters in list(taught.items()):
        for step in knowledge_base.get(name, {}).get("steps", []):
            known = taught.setdefault(step, [])
            known += [chapter for chapter in chapters if chapter not in known]
    pointed: dict[str, list[str]] = {}
    for entry in knowledge_base.values():
        # a method's page shows its figures as pictures, not among its uses
        if entry["part"] == "figure":
            continue
        for name in references(entry):
            if name in knowledge_base and name != entry["id"]:
                pointed.setdefault(name, []).append(entry["id"])
    shown = figures.shown_in(site) if site else {}
    attested = attestations(knowledge_base)
    used_in = concordance_index(knowledge_base)
    found_with = collocations_index(knowledge_base)
    guide = usage_index(knowledge_base, bench)
    near = thesaurus(knowledge_base)
    records: dict[str, Any] = {}
    for name in sorted(knowledge_base):
        entry = knowledge_base[name]
        record = _public(entry)
        record["file"] = entry["_file"]
        record["text"] = _text(entry)
        record["application"] = application(entry)
        record["place"] = tree.place(knowledge_base, entry)
        record["points_at"] = sorted(
            {name_ for name_ in references(entry) if name_ in knowledge_base}
        )
        record["pointed_at_by"] = sorted(set(pointed.get(name, [])))
        if entry["part"] == "strategy":
            # code is shown one statement per line; equations stay a list
            record["notations"] = {
                language: code if language == "tex" else code_lines(language, code)
                for language, code in entry.get("notations", {}).items()
            }
            record["core_verb"] = core_verb(knowledge_base, entry["verb"])
            record["links"] = _links(knowledge_base, name)
            record["taught_in"] = taught.get(name, [])
            record["attested_by"] = attested.get(name, [])
            record["usage"] = guide[name].as_record()
            record["neighbours"] = [
                [n.other, n.relation, list(n.differs_on)] for n in near[name]
            ]
            record["rosetta"] = _plain(row(knowledge_base, name))
            if "model" in entry:
                record["model_slots"] = models.filled(entry["model"])
                record["model_across"] = models.read_across(entry["model"])
            if symbols.is_symbolised(entry):
                record["symbols"] = _plain(symbols.describe(knowledge_base, entry))
        if entry["part"] in CONCORDANCE_PARTS:
            record["used_in"] = [list(line) for line in used_in.get(name, [])]
            record["found_with"] = {
                kind: [list(pair) for pair in pairs]
                for kind, pairs in found_with.get(name, {}).items()
            }
        if entry["part"] == "figure":
            record["pictures"] = list(figures.pictures(entry))
            record["answers"] = {plot: figures.PLOTS[plot] for plot in entry["plots"]}
            record["shown_in"] = sorted(
                {page for name_ in record["pictures"] for page in shown.get(name_, [])}
            )
        if entry["part"] == "sentence":
            record.update(_sentence(knowledge_base, entry, bench or {}))
        records[name] = record
    return {
        "entries": records,
        "tree": tree.tree(knowledge_base),
        # in the order of the file, which by_part would sort by id
        "activities": [
            item["id"]
            for item in knowledge_base.values()
            if item.get("part") == "activity"
        ],
        "practice": [
            {
                **_public(problem),
                "place": tree.place(knowledge_base, problem)
                + (f"/{problem['within']}" if problem.get("within") else ""),
            }
            for problem in practice or []
        ],
        "grammar": grammar(knowledge_base),
        "unseparated": [list(pair) for pair in unseparated(knowledge_base)],
        "rivals": as_records(unseparated_rivals(knowledge_base)),
        "rosetta": grid(knowledge_base),
        "atlas": _atlas(knowledge_base, bench),
        "phrasebook": [
            {
                "pattern": idiom.pattern,
                "over": idiom.over,
                "uses": [list(use) for use in idiom.uses],
                "applications": list(idiom.applications),
                "changes_mood": idiom.changes_mood,
            }
            for idiom in [
                *phrasebook.idioms(knowledge_base),
                *phrasebook.chain_idioms(knowledge_base),
            ]
        ],
        "field_guide": field_guide(knowledge_base),
        "claims": claims(knowledge_base, bench),
        "progress": progress(knowledge_base, taught, bench),
        # the house notation: the symbols in order, their headings, the decisions
        "notation": notation.lexicon_record(knowledge_base, design),
    }


def _atlas(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None
) -> dict[str, Any]:
    """The Atlas across, each sentence's grain tree, each course's syllabus, and
    each compound noun's parts tree."""
    return {
        "across": atlas.across(knowledge_base),
        "grain": {
            sentence["id"]: atlas.grain(
                knowledge_base,
                sentence,
                atlas.chosen_plan(knowledge_base, sentence, bench),
            )
            for sentence in by_part(knowledge_base, "sentence")
        },
        "syllabus": {
            course: atlas.syllabus(knowledge_base, course)
            for course in atlas.courses(knowledge_base)
        },
        "parts": {
            noun["id"]: atlas.parts_tree(knowledge_base, noun["id"])
            for noun in by_part(knowledge_base, "noun")
            if noun.get("parts")
        },
    }


def page_template() -> str:
    """The template in one piece: each part written in place of its mark.

    The parts share one scope, so the order of the marks in the template is the
    order the script runs in.

    Returns:
        The page without its data, which ``DATA_MARK`` still stands for.
    """
    shell = TEMPLATE.read_text(encoding="utf-8")
    return PART_MARK.sub(
        lambda mark: (TEMPLATE_PARTS / mark[1]).read_text(encoding="utf-8"), shell
    )


def browser_page(
    knowledge_base: KnowledgeBase,
    docs: Path,
    bench: dict[str, Entry] | None = None,
    design: Path | None = None,
    site: Path | None = None,
    practice: list[Entry] | None = None,
) -> str:
    """The page: the template with the data written into it.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory.
        bench: The mirror of the bench's metrics, from ``evidence.load``.
        design: ``docs/design/knowledge_base_notation.md``, for the decisions.
        site: The ``docs`` directory, for the pages that show each figure.
        practice: Every practice problem, from ``practice.load``.

    Returns:
        One self-contained HTML document.
    """
    data = json.dumps(
        browser_data(knowledge_base, docs, bench, design, site, practice),
        ensure_ascii=False,
    )
    # "</" inside a script element would end it early
    data = data.replace("</", "<\\/")
    return page_template().replace(DATA_MARK, data, 1)


def write_lexicon(
    knowledge_base: KnowledgeBase,
    docs: Path,
    path: Path,
    bench: dict[str, Entry] | None = None,
    design: Path | None = None,
    site: Path | None = None,
    practice: list[Entry] | None = None,
) -> Path:
    """Write the page, through a temporary file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        browser_page(knowledge_base, docs, bench, design, site, practice),
        encoding="utf-8",
    )
    temporary.replace(path)
    return path
