"""The house notation, written out from the ``symbol`` entries: a page to read and
refine, a flat index for agents, and a lookup by letter or by words.

The entries are the one source (``kb/general/symbols/``, ``kb/domain/geoscience/``);
the page and the index are generated from them, so a letter changes in one place. The
lookup answers the two questions a page or an agent asks: *what does this letter mean
here?* (a letter, in Unicode or LaTeX, or a letter papers use) and *how do we write
this?* (words, matched against names and meanings).
"""

from __future__ import annotations

import dataclasses
import math
import re
from pathlib import Path

from geokb._src.entries import Entry, KnowledgeBase, by_part
from geokb._src.house_notation import GROUPS, TOPICS


PAGE = "notation.md"
INDEX = "notation.tsv"
NOTE = (
    "% Written by `python -m geokb notation` from the symbol entries in kb/. "
    "Do not edit by hand: edit the entry and write the page again.\n"
)
#: the heading and one line of what each topic holds, in the order the page lists them
TOPIC_TITLES = {
    "typography": (
        "Typography",
        "How a symbol is set: the kind-named macros and the rules every page follows.",
    ),
    "roles": (
        "Roles",
        "One letter per role: what is observed, estimated, held fixed or produced.",
    ),
    "role_families": (
        "Role families",
        "The moments, covariances and maps that come with each role, named by role "
        "and subscript.",
    ),
    "indices": (
        "Indices, sets and sizes",
        "What a subscript counts, the set it runs over and the size of that set.",
    ),
    "linear_algebra": ("Linear algebra", "Matrices, factors, norms and products."),
    "probability": ("Probability", "Densities, moments, sampling and conditioning."),
    "extremes": ("Extremes", "Thresholds, exceedances and the tail families."),
    "stochastic_processes": (
        "Stochastic processes",
        "Noise, state-space models and SDEs.",
    ),
    "functions": (
        "Functions and linear maps",
        "Dynamics, observation operators and emulators.",
    ),
    "calculus": ("Calculus", "Derivatives, integrals and adjoints."),
    "neural_operators": (
        "Neural operators",
        "Kernels, lifts and projections of operator learning.",
    ),
    "optimisation": ("Optimisation", "Costs, losses, steps and optima."),
    "kernels": (
        "Kernels and Gaussian processes",
        "Kernel matrices, features and hyperparameters.",
    ),
    "geoscience": ("Geoscience", "Coordinates, fields and radiative transfer."),
    "methane": ("Methane", "The matched filter, the plume and the emission rate."),
}
#: the heading and one line of what each group of the roles topic holds
GROUP_TITLES = {
    "coordinates": (
        "Coordinates",
        "Where, when and at what wavelength: a point in space, a time, a "
        "spectral and a Fourier coordinate.",
    ),
    "geometries": (
        "Geometries",
        "The domains the coordinates range over: space, time, the spectrum, the "
        "vertical. Each role is known on its own part of them.",
    ),
    "fields": (
        "Fields",
        "Each role as a function of the coordinates, declared with the part of "
        "each domain it is known on: the state grid, the input grid, the "
        "footprints. They differ, which is why maps between roles also move "
        "between geometries.",
    ),
    "vectors": ("Vectors", "A field sampled on its geometry: what the code holds."),
    "stacks": ("Stacks", "Many vectors of one role, one per row."),
    "other": (
        "Other roles",
        "Parameters, constants, noise and predictions, which have no geometry of "
        "their own.",
    ),
}
#: columns of the agents' index, in order
INDEX_FIELDS = (
    "id",
    "unicode",
    "latex",
    "name",
    "topic",
    "group",
    "object",
    "shape",
    "domain",
    "units",
    "code",
    "meaning",
    "papers",
    "never",
    "decided",
)


def symbols(knowledge_base: KnowledgeBase) -> list[Entry]:
    """Every symbol entry, in the page's order: by topic, then by group where a
    topic has groups, as its file lists them."""
    order = {topic: rank for rank, topic in enumerate(TOPICS)}
    groups = {group: rank for rank, group in enumerate(GROUPS)}
    # a grouped topic keeps the order its file gives, which reads as a story
    position = {name: rank for rank, name in enumerate(knowledge_base)}
    entries = by_part(knowledge_base, "symbol")

    def key(entry: Entry) -> tuple[int, int, int]:
        if "group" not in entry:
            return order.get(entry["topic"], len(order)), 0, 0
        return order[entry["topic"]], groups[entry["group"]], position[entry["id"]]

    return sorted(entries, key=key)


#: a row of the decisions table on the design page: | N# | what | decided | follows |
_DECISION = re.compile(r"^\| (N\d+) \| (.+?) \| (.+?) \| (.+?) \|$")


def decisions(page: Path) -> list[dict[str, str]]:
    """The settled conflicts, one record per row of the decisions table of
    ``docs/design/knowledge_base_notation.md``; none when the page is missing.

    Examples:
        >>> import tempfile
        >>> page = Path(tempfile.mkdtemp()) / "design.md"
        >>> _ = page.write_text("| N1 | λ and φ | λ is longitude | `style-math` |")
        >>> decisions(page)[0]["number"], decisions(page)[0]["decided"]
        ('N1', 'λ is longitude')
        >>> decisions(page.with_name("missing.md"))
        []
    """
    if not page.exists():
        return []
    rows = []
    for line in page.read_text(encoding="utf-8").splitlines():
        if found := _DECISION.match(line):
            number, what, decided, follows = found.groups()
            rows.append(
                {
                    "number": number,
                    "what": what,
                    "decided": decided.replace("\\|", "|"),
                    "follows": follows,
                }
            )
    return rows


def lexicon_record(
    knowledge_base: KnowledgeBase, design: Path | None
) -> dict[str, object]:
    """What the Lexicon's Notation view needs beyond the entries themselves: the
    symbols in the page's order, the topic and group headings, and the decisions.

    Args:
        knowledge_base: Every entry.
        design: ``docs/design/knowledge_base_notation.md``, for the decisions
            table; none gives no decisions.

    Returns:
        ``order`` (symbol ids), ``topics`` and ``groups`` (id to heading and one
        line) and ``decisions`` (as :func:`decisions` reads them).
    """
    return {
        "order": [entry["id"] for entry in symbols(knowledge_base)],
        "topics": {key: list(value) for key, value in TOPIC_TITLES.items()},
        "groups": {key: list(value) for key, value in GROUP_TITLES.items()},
        "decisions": decisions(design) if design else [],
    }


def _flat(text: object) -> str:
    """One line, no tabs: for a table cell or an index field."""
    return " ".join(str(text).split())


def _cell(text: object) -> str:
    """Text for a Markdown table cell: one line, pipes escaped."""
    return _flat(text).replace("|", "\\|")


def _maths(latex: str) -> str:
    """Inline maths for the page, or code where the form is itself Markdown."""
    if "$" in latex or "`" in latex:
        return f"``{latex}``"
    return f"${_cell(latex)}$"


def _letters(values: list[str] | None) -> str:
    return "; ".join(_flat(value) for value in values or [])


def _code(entry: Entry) -> str:
    """Its name and dims in code, as ``name (dim, dim)``."""
    code = entry.get("code") or {}
    name = code.get("name", "")
    dims = code.get("dims") or []
    return (name + (f" ({', '.join(dims)})" if dims else "")).strip()


def _meaning_cell(entry: Entry) -> str:
    parts = [_cell(entry["meaning"])]
    if entry.get("domain"):
        parts.append(f"*Known on:* {_maths(entry['domain'])}.")
    if entry.get("classic"):
        parts.append(f"*Papers write:* {_cell(_letters(entry['classic']))}.")
    if entry.get("avoid"):
        never = ", ".join(f"``{_cell(form)}``" for form in entry["avoid"])
        parts.append(f"*Never:* {never}.")
    if _code(entry):
        parts.append(f"*In code:* ``{_cell(_code(entry))}``.")
    if entry.get("decided"):
        decided = ", ".join(entry["decided"])
        parts.append(f"*Decided:* {decided} ([decisions](#tbl-notation-decisions)).")
    return " ".join(parts)


def page(knowledge_base: KnowledgeBase) -> str:
    """The Notation page: one table per topic, every symbol with its forms."""
    entries = symbols(knowledge_base)
    lines = [
        NOTE,
        "# Notation",
        "",
        "Every letter the GeoStack writes, one row per symbol, grouped as "
        "`style-math` groups them. Each row is a `symbol` entry of the knowledge "
        f"base ({len(entries)} of them), so a letter is changed in its entry and "
        "this page written again (`python -m geokb notation`). The decisions that "
        "settled the conflicts between the skills are in "
        "[the notation design](knowledge_base_notation.md).",
        "",
        "To look a letter up from the command line, `python -m geokb symbol a` "
        "(a letter, in Unicode or LaTeX, or one papers use) or "
        "`python -m geokb symbol unit absorption` (words). Agents without Python "
        f"read [`{INDEX}`]({INDEX}), one tab-separated line per symbol.",
        "",
    ]
    for topic in TOPICS:
        chosen = [entry for entry in entries if entry["topic"] == topic]
        if not chosen:
            continue
        title, blurb = TOPIC_TITLES.get(topic, (topic.replace("_", " ").title(), ""))
        lines += [f"## {title}", "", blurb, ""] if blurb else [f"## {title}", ""]
        grouped = any("group" in entry for entry in chosen)
        for group in GROUPS if grouped else [None]:
            rows = [entry for entry in chosen if entry.get("group") == group]
            if not rows:
                continue
            if group:
                heading, line = GROUP_TITLES[group]
                lines += [f"### {heading}", "", line, ""]
            lines += _table(rows)
    return "\n".join(lines)


def _table(entries: list[Entry]) -> list[str]:
    """One Markdown table of symbols, with a blank line after it."""
    lines = [
        "| Symbol | LaTeX | Unicode | Name | Shape | Units | Meaning |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for entry in entries:
        shape = _maths(entry["shape"]) if entry.get("shape") else ""
        lines.append(
            "| "
            + " | ".join(
                [
                    _maths(entry["macro"]),
                    f"``{_cell(entry['macro'])}``",
                    _cell(entry["unicode"]),
                    _cell(entry["name"]),
                    shape,
                    _cell(entry.get("units", "")),
                    _meaning_cell(entry),
                ]
            )
            + " |"
        )
    return [*lines, ""]


def index(knowledge_base: KnowledgeBase) -> str:
    """The agents' index: a header, then one tab-separated line per symbol."""
    rows = ["\t".join(INDEX_FIELDS)]
    for entry in symbols(knowledge_base):
        row = {
            "id": entry["id"],
            "unicode": entry["unicode"],
            "latex": entry["macro"],
            "name": entry["name"],
            "topic": entry["topic"],
            "group": entry.get("group", ""),
            "object": entry["object"],
            "shape": entry.get("shape", ""),
            "domain": entry.get("domain", ""),
            "units": entry.get("units", ""),
            "code": _code(entry),
            "meaning": entry["meaning"],
            "papers": _letters(entry.get("classic")),
            "never": _letters(entry.get("avoid")),
            "decided": ", ".join(entry.get("decided") or []),
        }
        rows.append("\t".join(_flat(row[field]) for field in INDEX_FIELDS))
    return "\n".join(rows) + "\n"


def pages(knowledge_base: KnowledgeBase) -> dict[str, str]:
    """The page and the index, keyed by their path relative to the design folder."""
    return {PAGE: page(knowledge_base), INDEX: index(knowledge_base)}


def write_pages(knowledge_base: KnowledgeBase, directory: Path) -> list[Path]:
    """Write the page and the index under ``directory``."""
    paths = []
    for name, text in pages(knowledge_base).items():
        path = directory / name
        path.write_text(text, encoding="utf-8")
        paths.append(path)
    return paths


# --- lookup ---

#: how much each kind of match counts; a letter beats a word
LETTER, HEAD, PAPERS, INNER, NAME, MEANING = 10.0, 8.0, 6.0, 4.0, 3.0, 1.0
_SPLIT = re.compile(r";\s*|,\s+|\s+(?:or|and)\s+")
_HEAD = re.compile(r"\s*[=(_\[^∣|]|\s")
#: how a form says a coordinate ranges over a set
_IN = (" ∈ ", " \\in ")
_CITATION = re.compile(r"\s+\(.*$")
_KINDS = re.compile(
    r"\\(?:vect|mat|gvect|gmat|op|mathbf|boldsymbol|mathrm|mathcal|text)\{([^{}]*)\}"
)
_WORD = re.compile(r"[a-z0-9]+")
_COMMON = frozenset(
    re.findall(r"\w+", "a an and as at by for from in is it its of on or the to with")
)
_GREEK_NAMES = re.findall(
    r"\w+",
    "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi "
    "omicron pi rho sigma tau upsilon phi chi psi omega Gamma Delta Theta Lambda "
    "Xi Pi Sigma Phi Psi Omega",
)
#: Greek letters by name, so ``kappa`` finds κ
GREEK = dict(zip(_GREEK_NAMES, "αβγδεζηθικλμνξοπρστυφχψωΓΔΘΛΞΠΣΦΨΩ", strict=True))


#: script capitals, so ``\\mathcal{T}`` reads as 𝒯
SCRIPT = dict(
    zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵", strict=True)
)


def _unicode(latex: str) -> str:
    """A rough Unicode reading of simple LaTeX, enough for a lookup to match a
    domain written ``\\vect{s} \\in \\Omega_x`` against the query ``Ω_x``.

    Examples:
        >>> _unicode(r"\\vect{s} \\in \\Omega_x, t \\in \\mathcal{T}_x")
        's ∈ Ω_x, t ∈ 𝒯_x'
    """
    text = re.sub(r"\\mathcal\{([A-Z])\}", lambda m: SCRIPT[m.group(1)], latex)
    text = _KINDS.sub(r"\1", text).replace(r"\in", "∈")
    return re.sub(r"\\([A-Za-z]+)", lambda m: GREEK.get(m.group(1), m.group(0)), text)


@dataclasses.dataclass(frozen=True)
class Hit:
    """A symbol a query points at, with its score and why."""

    entry: Entry
    score: float
    why: tuple[str, ...]


def _split(text: str) -> list[str]:
    """The forms a field lists: split at ``, ``, ``; ``, `` or `` and `` and ``,
    but never inside brackets, so ``g(x, t; θ)`` stays one form."""
    pieces, depth, start = [], 0, 0
    for match in re.finditer(r"[([{⟨]|[)\]}⟩]|" + _SPLIT.pattern, text):
        token = match.group()
        if token in "([{⟨":
            depth += 1
        elif token in ")]}⟩":
            depth = max(depth - 1, 0)
        elif depth == 0:
            pieces.append(text[start : match.start()])
            start = match.end()
    pieces.append(text[start:])
    return pieces


def _pieces(text: str) -> list[str]:
    """The forms a field lists, each without a trailing citation and with the
    kind-named macros stripped to the letter (``\\gmat{\\Sigma}_x`` → ``\\Sigma_x``);
    a form ``s ∈ Ω_x`` also gives the set it ranges over, ``Ω_x``."""
    pieces = []
    for piece in _split(text):
        piece = _CITATION.sub("", piece.strip())
        # a form that says where a coordinate ranges, ``s ∈ Ω_x``, names the set too
        ranges = [piece.split(sep, 1)[1].strip() for sep in _IN if sep in piece]
        for whole in (piece, *ranges):
            for form in (whole, _KINDS.sub(r"\1", whole)):
                if form and form not in pieces:
                    pieces.append(form)
    return pieces


def _head(piece: str) -> str:
    """The letter a form is named by: the part before a subscript, a bracket, an
    equals sign or a space."""
    return _HEAD.split(piece, maxsplit=1)[0]


def _letter_score(query: str, fields: list[str]) -> float:
    """How well a letter matches a symbol's written forms: the whole form, the head
    of its first form (its own letter), or the head of a later one."""
    pieces = [piece for field in fields for piece in _pieces(field)]
    if query in pieces or query in fields:
        return LETTER
    if pieces and _head(pieces[0]) == query:
        return HEAD
    if any(_head(piece) == query for piece in pieces[1:]):
        return INNER
    return 0.0


def _words(text: str) -> set[str]:
    """The words of a text that can name something: two letters or more, not common."""
    return {
        word
        for word in _WORD.findall(text.lower())
        if len(word) > 1 and word not in _COMMON
    }


def _rarity(entries: list[Entry], words: set[str]) -> dict[str, float]:
    """How rare each word is among the symbols' names and meanings (an inverse
    document frequency), so ``condition`` outweighs ``number``."""
    texts = [_words(f"{entry['name']} {entry['meaning']}") for entry in entries]
    return {
        word: math.log((1 + len(texts)) / (1 + sum(word in text for text in texts))) + 1
        for word in words
    }


def lookup(knowledge_base: KnowledgeBase, query: str, limit: int = 5) -> list[Hit]:
    """The symbols a query points at, best first.

    A query that is a letter (``a``, ``Σ_x``, ``\\gmat{\\Sigma}_x``, a Greek
    letter's name, or the symbol's name in code, ``state_size``) matches the
    symbols written that way, then the symbols papers write that way; a query of
    words matches names, then meanings. The same query gives the same hits.
    """
    query = query.strip()
    letter = GREEK.get(query, query)
    words = _words(query)
    entries = symbols(knowledge_base)
    rarity = _rarity(entries, words)
    hits = []
    for entry in entries:
        score, why = 0.0, []
        code = entry.get("code") or {}
        own = _letter_score(
            letter,
            [
                entry["unicode"],
                entry["macro"],
                *filter(
                    None,
                    [
                        entry.get("domain"),
                        _unicode(entry.get("domain", "")),
                        code.get("name"),
                    ],
                ),
            ],
        )
        if own:
            score += own
            why.append("letter" if own == LETTER else "letter, with a subscript")
        papers = _letter_score(letter, list(entry.get("classic") or []))
        if papers:
            score += PAPERS * papers / LETTER
            why.append("papers write it")
        if words:
            in_name = words & _words(entry["name"])
            in_meaning = words & _words(entry["meaning"])
            # rare words count more, and a symbol that has every word beats one that
            # has some of them twice
            total = sum(rarity.values()) or 1.0
            coverage = len(in_name | in_meaning) / len(words)
            if in_name:
                score += coverage * NAME * sum(rarity[word] for word in in_name) / total
                why.append("name: " + ", ".join(sorted(in_name)))
            if in_meaning:
                score += (
                    coverage
                    * MEANING
                    * sum(rarity[word] for word in in_meaning)
                    / total
                )
                why.append("meaning: " + ", ".join(sorted(in_meaning)))
        if score:
            hits.append(Hit(entry, score, tuple(why)))
    hits.sort(key=lambda hit: (-hit.score, hit.entry["id"]))
    return hits[:limit]


def describe(entry: Entry) -> str:
    """A symbol as a few lines of plain text, for a terminal or an agent."""
    lines = [
        f"{entry['id']}  {entry['unicode']}  ({entry['name']})",
        f"  latex:   {entry['macro']}",
    ]
    for label, field in (("shape", "shape"), ("on", "domain"), ("units", "units")):
        if entry.get(field):
            lines.append(f"  {label + ':':<9}{_flat(entry[field])}")
    if _code(entry):
        lines.append(f"  code:    {_code(entry)}")
    lines.append(f"  meaning: {_flat(entry['meaning'])}")
    if entry.get("classic"):
        lines.append(f"  papers:  {_letters(entry['classic'])}")
    if entry.get("avoid"):
        lines.append(f"  never:   {_letters(entry['avoid'])}")
    return "\n".join(lines)
