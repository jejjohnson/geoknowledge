"""Practice problems: one Markdown file each, and the course page written from them.

A practice problem is something a student works on. It is not a stored sentence, which
the knowledge base plans: it can only point at one, and at the strategies it practises.
Its file sits in a ``practice/`` folder at the most precise level it belongs to
(``kb/domain/earth/ocean/practice/`` or ``kb/domain/earth/practice/``), with its tags as
YAML between two ``---`` lines and its words below them.
"""

from __future__ import annotations

import html
import re
from collections import Counter
from pathlib import Path

import yaml

from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    home,
    may_build_on,
    obeys,
)
from geokb._src.errors import EntryError
from geokb._src.render import _cited


DIFFICULTIES = ("starter", "practice", "core", "project")
KINDS = ("running example", "classic", "problem")
# The corners of Earth science a course shows its problems under. The order is the one
# of the page's columns and of their colours in the stylesheet (``gs-pb-sf0``, …).
SUBFIELDS = (
    "Methane & Remote Sensing",
    "Atmosphere & Climate",
    "Oceans",
    "Ice",
    "Hydrology",
    "Solid Earth",
    "Volcanoes & Hazards",
    "Resources & Storage",
    "Planetary",
)
REQUIRED = ("id", "title", "courses", "difficulty", "kind", "subfield", "rules")
OPTIONAL = ("within", "collection", "practises", "leads_to", "solved_in", "sources")
# The deepest colour the stylesheet has for a cell of the coverage grid.
DEEPEST = 4


def load(root: Path) -> list[Entry]:
    """Read every practice problem under ``root``, in the order of its file name.

    Each problem is the mapping in its front matter, with its words under ``text``, its
    ``layer``, and under ``_file`` the place it belongs to: its path without the
    ``practice`` folder, so that ``entries.home`` reads it as it reads an entry.

    Args:
        root: The knowledge base's directory, ``kb/``.

    Raises:
        EntryError: If a file does not open with YAML between two ``---`` lines.
    """
    problems = []
    for path in sorted(root.rglob("practice/*.md")):
        opening, *rest = path.read_text(encoding="utf-8").split("---\n", 2)
        tags = yaml.safe_load(rest[0]) if len(rest) == 2 and not opening else None
        if not isinstance(tags, dict):
            raise EntryError(f"{path}: no tags between two --- lines")
        filed = path.relative_to(root)
        problems.append(
            {
                **tags,
                "text": rest[1].strip(),
                "layer": filed.parts[0],
                "_file": str(filed.parents[1] / filed.name),
            }
        )
    return problems


def check(knowledge_base: KnowledgeBase, problems: list[Entry]) -> list[str]:
    """Check the tags of every practice problem against the knowledge base.

    A problem's rules are kinds its application obeys, the strategies it practises are
    ones it may build on, and the sentence it leads to is one of its own system.

    Returns:
        One line per problem found, as ``validate`` gives.

    Examples:
        >>> kb = {"rule.computation": {"id": "rule.computation", "part": "rule"}}
        >>> tides = {"id": "tides", "title": "Tides", "text": "When is high water?",
        ...          "courses": [{"name": "maths", "chapter": 9, "place": 1}],
        ...          "difficulty": "starter", "kind": "problem", "subfield": "Oceans",
        ...          "rules": ["rule.computation"], "layer": "domain",
        ...          "_file": "domain/earth/ocean/tides.md"}
        >>> check(kb, [tides])
        []
        >>> check(kb, [{**tides, "difficulty": "easy"}])
        ["tides: unknown difficulty 'easy'"]
    """
    found: list[str] = []
    counted = Counter(problem.get("id") for problem in problems)
    for problem in problems:
        name = Path(problem["_file"]).stem
        missing = [key for key in REQUIRED if not problem.get(key)]
        if missing or not problem["text"]:
            found.append(f"{name}: no {', '.join(missing or ['text'])}")
            continue
        if problem["id"] != name:
            found.append(f"{name}: its id is {problem['id']!r}, not its file's name")
        if counted[problem["id"]] > 1 or problem["id"] in knowledge_base:
            found.append(f"{name}: another entry or problem has this id")
        known = {*REQUIRED, *OPTIONAL, "text", "layer", "_file"}
        found += [f"{name}: unknown tag {key!r}" for key in problem if key not in known]
        for key, words in (
            ("difficulty", DIFFICULTIES),
            ("kind", KINDS),
            ("subfield", SUBFIELDS),
        ):
            if problem[key] not in words:
                found.append(f"{name}: unknown {key} {problem[key]!r}")
        sources = problem.get("sources", ["none needed"])
        if (
            not isinstance(sources, list)
            or not sources
            or not all(isinstance(source, str) and source for source in sources)
        ):
            found.append(f"{name}: sources is not a list of published works")
        found += _check_links(knowledge_base, problem)
    return found


def _check_links(knowledge_base: KnowledgeBase, problem: Entry) -> list[str]:
    """The rules, strategies and sentences a problem names exist, within its reach."""
    name, found = problem["id"], []
    for key, part in (
        ("rules", "rule"),
        ("practises", "strategy"),
        ("leads_to", "sentence"),
    ):
        for target in problem.get(key, []):
            if knowledge_base.get(target, {}).get("part") != part:
                found.append(f"{name}: {key} names {target!r}, which is no {part}")
    if found:
        return found
    if problem["layer"] == "domain":
        allowed = obeys(knowledge_base, problem)
        found += [
            f"{name}: {rule} is not a rule its application obeys"
            for rule in problem["rules"]
            if rule not in allowed
        ]
    found += [
        f"{name}: practises {target}, which it may not build on"
        for target in problem.get("practises", [])
        if not may_build_on(knowledge_base, problem, knowledge_base[target])
    ]
    found += [
        f"{name}: leads to {target}, a sentence of another system"
        for target in problem.get("leads_to", [])
        if home(knowledge_base[target])[0] != home(problem)[0]
    ]
    return found


def modules(course: str) -> dict[int, str]:
    """The number and title of every module of the maths course, read from its page.

    Examples:
        >>> modules("(course-maths-m0)=\\n### 0 · Your Computational Lab\\n")
        {0: 'Your Computational Lab'}
    """
    heading = r"^\(course-maths-m(\d+)\)=\n### \d+ · (.+)$"
    return {int(n): title for n, title in re.findall(heading, course, re.MULTILINE)}


def page(text: str, problems: list[Entry], titles: dict[int, str]) -> str:
    """The Problem Bank page with its coverage grid and its list written again.

    Each part sits between a ``% practice: <part>, …`` comment and ``% practice: end``;
    everything outside them is kept as it is.

    Args:
        text: The page as it is.
        problems: Every practice problem; those of other courses are left out.
        titles: The modules of the course, from ``modules``.

    Raises:
        EntryError: If a problem names a module the course does not have, two problems
            share a place in one, or the page lacks one of the two parts.
    """
    placed: dict[tuple[int, int], Entry] = {}
    for problem in problems:
        for course in problem["courses"]:
            if course["name"] != "maths":
                continue
            place = (course["chapter"], course["place"])
            if place[0] not in titles or place in placed:
                raise EntryError(
                    f"{problem['id']}: module {place[0]}, place {place[1]} "
                    "is not in the course, or is taken"
                )
            placed[place] = problem
    by_module = {
        module: [placed[place] for place in sorted(placed) if place[0] == module]
        for module in titles
    }
    for part, body in (
        ("grid", _grid(by_module, titles)),
        ("list", _list(by_module, titles)),
    ):
        between = rf"(^% practice: {part},[^\n]*\n)(.*?)(^% practice: end$)"
        text, count = re.subn(
            between,
            # a function, so that a backslash in a formula is kept as it is
            lambda found, body=body: f"{found[1]}\n{body}\n\n{found[3]}",
            text,
            flags=re.DOTALL | re.MULTILINE,
        )
        if count != 1:
            raise EntryError(f"the page has {count} parts '% practice: {part}', not 1")
    return text


def _grid(by_module: dict[int, list[Entry]], titles: dict[int, str]) -> str:
    """The coverage grid as one line of HTML: how many problems per module, subfield."""
    cells = ['<div class="gs-pb-corner"></div>']
    cells += [
        f'<div class="gs-pb-col gs-pb-sf{column}">'
        f"<span>{html.escape(name)}</span></div>"
        for column, name in enumerate(SUBFIELDS)
    ]
    for module, problems in by_module.items():
        cells.append(
            f'<a class="gs-pb-row" href="#course-problem-bank-m{module}">'
            f"{module} · {html.escape(titles[module], quote=False)}</a>"
        )
        counted = Counter(problem["subfield"] for problem in problems)
        cells += [
            f'<div class="gs-pb-cell gs-pb-sf{column} '
            f'gs-pb-v{min(counted[name], DEEPEST)}">{counted[name] or "·"}</div>'
            for column, name in enumerate(SUBFIELDS)
        ]
    everywhere = Counter(p["subfield"] for of in by_module.values() for p in of)
    cells.append('<div class="gs-pb-row gs-pb-total">Total</div>')
    cells += [
        f'<div class="gs-pb-cell gs-pb-total">{everywhere[name]}</div>'
        for name in SUBFIELDS
    ]
    label = 'aria-label="Problems per module and subfield"'
    return f'<div class="gs-pb-matrix" {label}>{"".join(cells)}</div>'


def _list(by_module: dict[int, list[Entry]], titles: dict[int, str]) -> str:
    """Every problem under its module, with its difficulty, subfield and kind."""
    return "\n\n".join(
        f"(course-problem-bank-m{module})=\n### Module {module} · {titles[module]}\n\n"
        f"[The module](#course-maths-m{module}) · {len(problems)} problems\n\n"
        + "\n\n".join(_item(problem) for problem in problems)
        for module, problems in by_module.items()
    )


def _item(problem: Entry) -> str:
    """One problem as a definition: its title, then its tags and its words."""
    subfield = problem["subfield"]
    colour = f"gs-pb-sf{SUBFIELDS.index(subfield)}"
    tags = [
        f"**{problem['difficulty'].capitalize()}**",
        f"{{span .gs-pb-sf .{colour}}}`{subfield}`",
        problem["kind"].capitalize(),
    ]
    if "collection" in problem:
        tags.append(problem["collection"].capitalize())
    said = f"{problem['title']}\n: {' · '.join(tags)}. {problem['text']}"
    said += _links(problem)
    if "sources" in problem:
        said += f" *After {'; '.join(map(_cited, problem['sources']))}.*"
    return said


def _links(problem: Entry) -> str:
    """What the problem practises and which stored question it leads to, if any."""
    said = ""
    if "practises" in problem:
        names = ", ".join(f"`{name}`" for name in problem["practises"])
        said += f" Practises {names}."
    if "leads_to" in problem:
        names = ", ".join(f"`{name}`" for name in problem["leads_to"])
        said += f" Leads to {names}."
    return said
