"""The literature as pages: each sentence with its parse drawn, plan and verdicts.

``python -m geokb sentences`` writes these pages from the entries, so that the
literature on the site is always the one in ``kb/``: an index, one page per
application, and one fragment per sentence that holds its parse as a figure,
which the application pages and the worked examples include. Editing a page by
hand is never right: edit the entry and write the pages again.
"""

from __future__ import annotations

import html
from pathlib import Path

from geokb._src import selection
from geokb._src.entries import (
    Entry,
    EntryError,
    KnowledgeBase,
    Step,
    application,
    by_part,
    noun_attribute,
    walk,
)


NOTE = (
    "% Written by `python -m geokb sentences` from the entries in kb/. "
    "Do not edit by hand: edit the entry and write the pages again.\n"
)

# Each application's page, in the order the index lists them.
APPLICATIONS = (
    "ocean",
    "methane",
    "extremes",
    "geoapps",
    "floods",
    "catalogue",
    "solid_earth",
    "climate",
    "ice",
    "groundwater",
    "epidemic",
    "drug",
    "satellite",
    "exercise",
    "cooking",
    "prices_and_jobs",
)
TITLES = {
    "ocean": "The ocean",
    "methane": "Methane",
    "extremes": "Extremes",
    "geoapps": "Geoapps",
    "floods": "Floods",
    "catalogue": "The catalogue",
    "solid_earth": "The solid Earth",
    "climate": "The climate",
    "ice": "The ice",
    "groundwater": "Water in the ground",
    "epidemic": "The epidemic",
    "drug": "A drug in the blood",
    "satellite": "A satellite watching the sea",
    "exercise": "A person in training",
    "cooking": "Cooking a joint of meat",
    "prices_and_jobs": "Prices and jobs in one economy",
}

# How a phrase reads in a tag: "for each satellite", "by calendar day".
PHRASE_WORDS = {"for_each": "for each", "group_by": "by"}


def _words(name: str) -> str:
    """An id read as words: ``column_mass_field`` → ``column mass field``."""
    return name.replace("_", " ")


def _esc(text: object) -> str:
    return html.escape(" ".join(str(text).split()), quote=False)


def _noun_box(knowledge_base: KnowledgeBase, reference: str) -> str:
    """A noun as a plain box: its name, and its units when the entries say them."""
    try:
        units = noun_attribute(knowledge_base, reference, "units")
    except EntryError:
        units = None
    detail = f'<span class="gs-q">{_esc(units)}</span>' if units else ""
    return (
        f'<div class="gs-step gs-step-none"><span class="gs-name">'
        f"{_esc(_words(reference))}</span>{detail}</div>"
    )


def _clause_box(clause: Entry, method: str | None, context: str | None) -> str:
    """A clause as a box in the grammar's colour: what it does, its verb, its method."""
    tag = _words(clause["verb"])
    if context:
        tag = f"{tag} · {context}"
    given = clause.get("given") or []
    lines = f'<span class="gs-q">{_esc(clause.get("text", _words(clause["id"])))}'
    if given:
        lines += f"; given {_esc(', '.join(_words(name) for name in given))}"
    lines += "</span>"
    mono = f"{clause['id']} → {method}" if method else clause["id"]
    return (
        f'<div class="gs-step gs-step-describe"><span class="gs-name">'
        f'{_esc(_words(clause["id"]))}</span><span class="gs-ahead">{_esc(tag)}</span>'
        f'{lines}<span class="gs-libs">{_esc(mono)}</span></div>'
    )


def _arrow() -> str:
    return '<div class="gs-arrow"></div>'


def _chain(
    knowledge_base: KnowledgeBase,
    steps: tuple[Step, ...],
    methods: dict[str, str],
    context: str | None = None,
) -> list[str]:
    """The boxes of a run of steps: each clause, then the noun it hands on."""
    rows: list[str] = []
    for step in steps:
        if step.clause is None:
            inner = f"{PHRASE_WORDS[step.phrase or '']} {_words(step.over or '')}"
            rows += _chain(knowledge_base, step.steps, methods, inner)
            continue
        clause = knowledge_base[step.clause]
        rows += [
            _arrow(),
            _clause_box(clause, methods.get(step.clause), context),
            _arrow(),
            _noun_box(knowledge_base, clause["output"]),
        ]
    return rows


def _first_clause(knowledge_base: KnowledgeBase, steps: tuple[Step, ...]) -> Entry:
    first = steps[0]
    while first.clause is None:
        first = first.steps[0]
    return knowledge_base[first.clause]


def _parse_flow(
    knowledge_base: KnowledgeBase, parse: Entry, methods: dict[str, str]
) -> str:
    """One accepted parse as a column: the input noun, then each clause and noun."""
    steps = walk(parse)
    start = _first_clause(knowledge_base, steps)["input"]
    rows = [_noun_box(knowledge_base, start)]
    rows += _chain(knowledge_base, steps, methods)
    return "\n".join(rows)


def best_plans(
    knowledge_base: KnowledgeBase, sentence: Entry, bench: dict[str, Entry]
) -> tuple[dict[str, dict[str, list[selection.Verdict]]], list[selection.Plan]]:
    """Verdicts and ranked plans of a sentence, as selection gives them."""
    return selection.select_sentence(knowledge_base, sentence, bench)


def parse_figure(
    knowledge_base: KnowledgeBase, sentence: Entry, bench: dict[str, Entry]
) -> str:
    """A MyST fragment: the accepted parses of a sentence, drawn as live figures.

    Each reading is a column of boxes: a noun, the clause that takes it (with its
    verb, any phrase it repeats under, and the method the best plan of that reading
    chose), the noun it hands on, and so on. Two or more readings stand side by side.
    """
    _, plans = best_plans(knowledge_base, sentence, bench)
    accepted = [parse for parse in sentence["parses"] if parse["status"] == "accepted"]
    columns = []
    for parse in accepted:
        own = [plan for plan in plans if plan.parse == parse["id"]]
        methods = selection.chosen_methods(own[0] if own else None, parse)
        title = (
            f'<div class="gs-kb-col-title">{_esc(_words(parse["id"]))}</div>'
            if len(accepted) > 1
            else ""
        )
        columns.append(
            f'<div class="gs-flow gs-kb">{title}'
            + _parse_flow(knowledge_base, parse, methods)
            + "</div>"
        )
    if len(columns) == 1:
        body = columns[0].replace(
            '<div class="gs-flow gs-kb">',
            '<div class="gs-flow gs-kb" style="max-width: 560px">',
            1,
        )
    else:
        body = (
            '<div class="gs-kb-cols gs-kb" '
            'style="max-width: 760px; margin: 0.5rem auto">'
            + "\n".join(columns)
            + "</div>"
        )
    count = {2: "two", 3: "three", 4: "four"}.get(len(columns), str(len(columns)))
    readings = "Its reading" if len(columns) == 1 else f"Its {count} readings"
    caption = (
        f"{readings}, from the entries: nouns are plain boxes, clauses are in the "
        "grammar's colour with their verb, and the mono line names the method the "
        "best plan of the reading chose."
    )
    return (
        NOTE
        + "\n::::{div}\n:class: gs-figure\n\n"
        + body
        + "\n\n:::{div}\n:class: gs-figcap\n"
        + caption
        + "\n:::\n::::\n"
    )


def _plan_text(plan: selection.Plan) -> str:
    """A plan in one line: its methods, then its time, memory and error."""
    parts = [f"{selection._number(plan.time_seconds)} s"]
    parts.append(f"{selection._number(plan.memory_bytes)} bytes at most")
    if plan.accuracy is not None:
        parts.append(f"a relative error of {selection._number(plan.accuracy)}")
    else:
        parts.append("an error that depends on the data")
    methods = " → ".join(f"`{name}`" for name in plan.strategies)
    return f"{methods}: " + ", ".join(parts) + "."


def _verdict_rows(
    verdicts: dict[str, dict[str, list[selection.Verdict]]],
) -> list[str]:
    rows = []
    for parse, clauses in verdicts.items():
        for clause, judged in clauses.items():
            for verdict in judged:
                reason = " ".join(str(verdict.reason).split()) or ""
                rows.append(
                    f"| `{parse}` | `{clause}` | `{verdict.strategy}` "
                    f"| {verdict.verdict} | {reason.replace('|', '/')} |"
                )
    return rows


def sentence_section(
    knowledge_base: KnowledgeBase, sentence: Entry, bench: dict[str, Entry]
) -> str:
    """One sentence on its application's page: text, parse, plan, verdicts."""
    verdicts, plans = best_plans(knowledge_base, sentence, bench)
    feasible = [plan for plan in plans if plan.feasible]
    name = sentence["id"]
    lines = [
        f"(sentence-{name.replace('_', '-')})=",
        f"## {_words(name).capitalize()}",
        "",
        f"> {' '.join(str(sentence['text']).split())}",
        "",
        f"```{{include}} parses/{name}.md",
        "```",
        "",
    ]
    rejected = [p for p in sentence["parses"] if p["status"] != "accepted"]
    for parse in rejected:
        reason = " ".join(str(parse.get("reason", "")).split())
        lines += [f"A reading kept as rejected, `{parse['id']}`: {reason}", ""]
    if feasible:
        best = feasible[0]
        others = len(feasible) - 1
        lines += [f"**The chosen plan.** {_plan_text(best)}"]
        if best.caveats:
            lines += ["", "Beside it, as selection reports them:", ""]
            lines += [f"- {' '.join(str(caveat).split())}" for caveat in best.caveats]
            lines += [""]
        if others:
            lines += [f"{others} more plan{'s are' if others > 1 else ' is'} feasible."]
        lines += [""]
    else:
        lines += ["**No plan is feasible** on the sentence's platform and budgets.", ""]
    residue = sentence.get("residue") or []
    if residue:
        dropped = ", ".join(f"`{item}`" for item in residue)
        lines += [f"**Set aside by the parse:** {dropped}.", ""]
    pages = sentence.get("read_more") or []
    if pages:
        links = ", ".join(f"[{page['title']}]({page['url']})" for page in pages)
        lines += [f"**Read more:** {links}.", ""]
    rows = _verdict_rows(verdicts)
    if rows:
        lines += [
            ":::{dropdown} Every verdict",
            "| Reading | Clause | Method | Verdict | Reason |",
            "| --- | --- | --- | --- | --- |",
            *rows,
            ":::",
            "",
        ]
    return "\n".join(lines)


def sentences_of(knowledge_base: KnowledgeBase, app: str) -> list[Entry]:
    """The sentences filed under one application, by id."""
    found = [
        sentence
        for sentence in by_part(knowledge_base, "sentence")
        if application(sentence) == app
    ]
    return sorted(found, key=lambda entry: entry["id"])


def application_page(
    knowledge_base: KnowledgeBase, app: str, bench: dict[str, Entry]
) -> str:
    """The page of one application: every sentence filed under it."""
    found = sentences_of(knowledge_base, app)
    head = (
        "---\n"
        f'title: "{TITLES[app]}"\n'
        f'subtitle: "Knowledge base · literature · {len(found)} sentences"\n'
        f'short_title: "{TITLES[app]}"\n'
        f'label: "literature-{app}"\n'
        f'description: "The {len(found)} sentences of the {app} application, '
        'each with its parse, its plan and its verdicts, written from the entries."\n'
        "---\n\n"
    )
    intro = (
        f"The {len(found)} sentences filed under `{app}`, by id. "
        "Each is drawn from its entry, selected as `python -m geokb select` "
        "selects it, "
        "and written again whenever the entries change.\n\n"
    )
    sections = [sentence_section(knowledge_base, entry, bench) for entry in found]
    return head + NOTE + "\n" + intro + "\n".join(sections)


def index_page(knowledge_base: KnowledgeBase) -> str:
    """The index of the literature: how many sentences each application holds."""
    counts = {app: len(sentences_of(knowledge_base, app)) for app in APPLICATIONS}
    total = sum(counts.values())
    head = (
        "---\n"
        'title: "The sentences"\n'
        f'subtitle: "Knowledge base · literature · {total} sentences"\n'
        'short_title: "Sentences"\n'
        'label: "design-knowledge-base-sentences"\n'
        f'description: "All {total} sentences of the knowledge base, by application, '
        'each with its parse drawn, its plan and its verdicts."\n'
        "---\n\n"
    )
    body = [
        f"The literature holds {total} sentences, in {len(APPLICATIONS)} applications. "
        "Each page below is written from the entries by `python -m geokb sentences`, "
        "so it is the literature as it stands in `kb/`: every sentence with its "
        "readings drawn, the plan selection chooses, and every verdict behind it.",
        "",
        "The [first seven, worked](#design-knowledge-base-worked) are the same "
        "sentences told as the design was built on them.",
        "",
    ]
    for app in APPLICATIONS:
        body.append(f"- [{TITLES[app]}](#literature-{app}): {counts[app]} sentences")
    return head + NOTE + "\n" + "\n".join(body) + "\n"


def pages(knowledge_base: KnowledgeBase, bench: dict[str, Entry]) -> dict[str, str]:
    """Every literature file, keyed by its path relative to the design folder."""
    written = {"knowledge_base_sentences.md": index_page(knowledge_base)}
    for app in APPLICATIONS:
        written[f"sentences/{app}.md"] = application_page(knowledge_base, app, bench)
    for sentence in by_part(knowledge_base, "sentence"):
        written[f"sentences/parses/{sentence['id']}.md"] = parse_figure(
            knowledge_base, sentence, bench
        )
    return written


def write_pages(
    knowledge_base: KnowledgeBase, directory: Path, bench: dict[str, Entry]
) -> list[Path]:
    """Write every literature file under ``directory``.

    Parse fragments of sentences that no longer exist are removed.
    """
    written = pages(knowledge_base, bench)
    parses = directory / "sentences" / "parses"
    keep = {directory / name for name in written}
    if parses.exists():
        for stale in parses.glob("*.md"):
            if stale not in keep:
                stale.unlink()
    paths = []
    for name, text in written.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        paths.append(path)
    return paths
