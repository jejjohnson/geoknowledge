"""Pages for people, written from the entries: one Markdown page per strategy.

A page holds nothing that is not in the knowledge base. Its text is the entry's
own fields, the entries it points to, the entries that point to it, what
selection decides for it in each sentence, and what the bench found where an
entry points at a run, read from the mirror of the bench's metrics. Editing a
page by hand is never right: edit the entry and render again.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

from geokb._src import ageing, evidence, models, selection
from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    by_part,
    core_verb,
    flatten,
    statements,
)


# The verdicts per parse and clause and the ranked plans, as ``select_sentence``
# returns them; then those of every sentence by id, for each platform by name.
SentenceSelection = tuple[
    dict[str, dict[str, list[selection.Verdict]]], list[selection.Plan]
]
Selections = dict[str, dict[str, SentenceSelection]]

# The criteria a strategy page lists, in this order, when the strategy declares them.
CRITERIA = (
    "time",
    "memory",
    "accuracy",
    "storage",
    "io",
    "latency",
    "human_effort",
    "sensitivity",
    "approximation",
)


def _sentences(text: str) -> str:
    """One sentence per line, the house rule for Markdown."""
    joined = " ".join(str(text).split())
    return re.sub(r"(?<=[.!?]) (?=[A-Z])", "\n", joined)


def _table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + " --- |" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def _link(name: str) -> str:
    return f"[`{name}`]({name}.md)"


def _cited(source: str) -> str:
    """A citation with its DOI or arXiv number as a Markdown link.

    Examples:
        >>> _cited("Kalman (1960), J. Basic Eng. 82, 35–45, doi:10.1115/1.3662552")
        'Kalman (1960), J. Basic Eng. 82, 35–45, [doi:10.1115/1.3662552](https://doi.org/10.1115/1.3662552)'
    """
    source = re.sub(
        r"doi:(10\.\S+)",
        lambda found: f"[{found[0]}](https://doi.org/{quote(found[1])})",
        source,
    )
    return re.sub(
        r"arXiv:(\d{4}\.\d+)", r"[arXiv:\1](https://arxiv.org/abs/\1)", source
    )


def _in_force(principle: Entry) -> str:
    """Who made a rule that people agreed on and when it holds, or nothing for a law.

    Examples:
        >>> _in_force({"made_by": "a committee", "from": "1972-01-01"})
        ' Made by a committee, in force from 1972-01-01.'
        >>> _in_force({})
        ''
    """
    if "made_by" not in principle:
        return ""
    until = f" until {principle['until']}" if "until" in principle else ""
    return f" Made by {principle['made_by']}, in force from {principle['from']}{until}."


def _dims(spec: Entry) -> str:
    dims = spec.get("dims", [])
    return "(" + ", ".join(dims) + ")" if dims else "scalar"


def _contract(strategy: Entry) -> str:
    rows = []
    for role, key in (("input", "inputs"), ("output", "outputs")):
        for name, spec in strategy["contract"].get(key, {}).items():
            rows.append([role, f"`{name}`", _dims(spec), f"`{spec['units']}`"])
    return _table(["", "Name", "Shape", "Units"], rows)


def _steps(knowledge_base: KnowledgeBase, strategy: Entry) -> str:
    rows = []
    for position, name in enumerate(strategy["steps"], start=1):
        step = knowledge_base.get(name)
        if step is None:
            # a plain label: the step is named and has no entry of its own
            rows.append([str(position), f"`{name}`", "", "No entry yet."])
            continue
        summary = " ".join(str(step.get("summary", "")).split())
        rows.append([str(position), _link(name), f"`{step['verb']}`", summary])
    return _table(["", "Step", "Verb", "What it does"], rows)


def _moods(strategy: Entry) -> str:
    rows = []
    for mood in strategy["satisfies"]:
        needs = ", ".join(
            f"`{key}` = {value}" for key, value in mood.get("preconditions", {}).items()
        )
        rows.append(
            [f"`{mood['question']}`", f"`{mood['requirement']}`", needs or "none"]
        )
    return _table(["Question", "Requirement", "Needs the sentence to declare"], rows)


def _costs(strategy: Entry, bench: dict[str, Entry]) -> str:
    rows = []
    for criterion in CRITERIA:
        cost = strategy["costs"].get(criterion)
        if cost is None:
            continue
        basis = str(cost.get("basis", "")).replace("_", " ")
        # where a grounded number comes from, so a reader can check it
        if cost.get("basis") == "measured":
            basis = f"measured, `{cost['notation']}` notation, in `{cost['evidence']}`"
            # the sizes the constant was fitted between, so a reader sees its reach
            if cost["evidence"] in bench:
                timed = evidence.timed_range(
                    bench[cost["evidence"]]["metrics"],
                    strategy["id"],
                    cost["form"],
                    evidence.QUANTITY[criterion],
                )
                ranges = ", ".join(
                    f"{symbol} from {lowest:g} to {highest:g}"
                    for symbol, (lowest, highest) in timed.items()
                )
                basis += f", timed at {ranges}"
        elif cost.get("basis") == "read":
            rule = ", ".join(f"{key} {value}" for key, value in cost["reading"].items())
            basis = f"read from `{cost['evidence']}` ({rule})"
        elif cost.get("basis") in ("cited", "derived"):
            basis = f"{basis}: {cost.get('source') or cost.get('derivation')}"
        rows.append([criterion, f"`{cost['expr']}`", basis])
    return _table(["Criterion", "Declared", "Basis"], rows)


def _detection_rates(scenario: str, numbers: dict[str, Any]) -> str:
    rates = numbers["detection_rate"]
    header = ["Source rate (kg h⁻¹)", *[str(rate) for rate in rates]]
    shares = [f"{share:.0%}" for share in rates.values()]
    table = _table(header, [["Scenes detected", *shares]])
    note = (
        f"On `{scenario}`, {numbers['scenes']} scenes per rate; "
        f"false alarms in {numbers['false_alarms']}."
    )
    return table + "\n\n" + note


def _exercised(strategy: Entry, bench: dict[str, Entry]) -> list[str]:
    """Where the bench ran the strategy and what it found, read from the mirror."""
    rows, curves = [], []
    for pointer in strategy["exercised_in"]:
        numbers = evidence.reading(pointer, strategy["id"], bench)
        found = "file not copied here" if numbers is None else evidence.summary(numbers)
        plan = " → ".join(pointer["plan"])
        rows.append(
            [
                f"`{pointer['scenario']}`",
                pointer["realism"].replace("_", " "),
                plan,
                found,
                f"`evidence/{pointer['evidence']}`",
            ]
        )
        if numbers and "detection_rate" in numbers:
            curves.append(_detection_rates(pointer["scenario"], numbers))
    header = ["Scenario", "Realism", "Plan", "What the bench found", "Evidence"]
    lines = [
        "## Where the bench exercised it",
        "",
        "Caveats, not costs: selection ranks plans on the declared numbers above, "
        "and each finding holds for the world its scenario built.",
        "",
        _table(header, rows),
        "",
    ]
    for curve in curves:
        lines += [curve, ""]
    return lines


def _select_every_sentence(knowledge_base: KnowledgeBase) -> Selections:
    """What selection decides for each sentence, on every platform it is asked on.

    A page reads all of it, so pages written together share one.
    """
    return {
        sentence["id"]: selection.select_on_platforms(knowledge_base, sentence)
        for sentence in by_part(knowledge_base, "sentence")
    }


def _uses(
    knowledge_base: KnowledgeBase, name: str, selections: Selections
) -> list[str]:
    """One line per sentence that can reach the strategy, with selection's decision."""
    lines = []
    for sentence in by_part(knowledge_base, "sentence"):
        found_on = selections[sentence["id"]]
        verdicts, plans = found_on[sentence["platform"]]
        feasible = [plan for plan in plans if plan.feasible]
        best = feasible[0] if feasible else None
        for parse in sentence["parses"]:
            if parse["status"] != "accepted":
                continue
            for clause, _ in flatten(parse):
                found = [
                    verdict
                    for verdict in verdicts[parse["id"]][clause]
                    if verdict.strategy == name
                ]
                if not found:
                    continue
                verdict = found[0]
                line = (
                    f"- `{sentence['id']}`, clause `{clause}`: "
                    f"{verdict.verdict.replace('_', ' ')}"
                )
                if verdict.reason:
                    line += f" ({verdict.reason})"
                line += "."
                with_it = [plan for plan in plans if name in plan.strategies]
                if with_it and best is not None and name in best.strategies:
                    line += " It is in the plan selection chose."
                elif with_it and any(plan.feasible for plan in with_it):
                    line += " A feasible plan uses it, but a faster one was chosen."
                elif with_it:
                    line += f" No plan with it is feasible: {with_it[0].reason}."
                line += _elsewhere(found_on, sentence, name)
                lines.append(line)
    return lines


def _elsewhere(
    found_on: dict[str, SentenceSelection], sentence: Entry, name: str
) -> str:
    """A clause naming the other platforms a sentence is asked on where the
    strategy's place in the chosen plan changes."""
    chosen = {}
    for platform, (_, plans) in found_on.items():
        feasible = [plan for plan in plans if plan.feasible]
        chosen[platform] = bool(feasible) and name in feasible[0].strategies
    own = chosen.pop(sentence["platform"])
    differ = [platform for platform, used in chosen.items() if used != own]
    text = ""
    for platform in differ:
        state = "is" if chosen[platform] else "is not"
        text += f" On `{platform}` it {state} in the plan selection chose."
    return text


def _implementations(knowledge_base: KnowledgeBase, name: str) -> list[str]:
    blocks = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        if link["status"] == "not_found":
            searched = _sentences(link["searched"])
            blocks.append("Searched for and not found.\nSearched: " + searched)
            continue
        header = f"**{link['repo']}** ({link['stack_layer']}), {link['status']}"
        lines = [header + "."]
        base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
        for symbol in link.get("symbols", []):
            url = f"{base}/{symbol['path']}#L{symbol['line']}"
            lines.append(f"- [`{symbol['name']}`]({url}) in `{symbol['path']}`")
        for pointer in link.get("exercised_in", []):
            lines.append("")
            lines.append(
                f"Run by the bench on `{pointer['scenario']}` "
                f"({pointer['realism'].replace('_', ' ')} rung), calling "
                f"{pointer['called']}; what it found is in "
                f"`evidence/{pointer['evidence']}`."
            )
        if link.get("differs"):
            lines.append("")
            lines.append("How the code differs from this entry:")
            lines.append(_sentences(link["differs"]))
        blocks.append("\n".join(lines))
    return blocks


def _model(strategy: Entry) -> str:
    """The slots of a model and the word each holds, as a table, and what one view of it
    says about the other."""
    said = strategy["model"]
    card = said.get("card")
    lines = [
        f"It answers `{card}`."
        if card
        else "It holds no physics, so it is described from the data alone.",
        "",
        "| Slot | Says |",
        "| --- | --- |",
    ]
    lines += [
        f"| {slot.replace('_', ' ')} | {word.replace('_', ' ')} |"
        for slot, word in models.filled(said).items()
    ]
    across = models.read_across(said)
    if across:
        read = "; ".join(
            f"{slot.replace('_', ' ')}: {word.replace('_', ' ')}"
            for slot, word in across.items()
        )
        lines += ["", f"Read by the script from what is said above: {read}."]
    return "\n".join(lines)


def _places(knowledge_base: KnowledgeBase, strategy: Entry) -> str:
    """Where a strategy sits in the three stacks, in words.

    Examples:
        >>> kb = {"inference_approximation": {"stack": "inference", "tier": "spec"}}
        >>> _places(kb, {"places": [{"level": "inference_approximation",
        ...                          "step": "laplace"}]})
        'inference approximation (inference stack, spec tier), step laplace'
    """
    said = []
    for place in strategy["places"]:
        level = knowledge_base[place["level"]]
        text = (
            f"{place['level'].replace('_', ' ')} "
            f"({level['stack']} stack, {level['tier']} tier)"
        )
        if place.get("step"):
            said_as = "word" if "slots" in level else "step"
            text += f", {said_as} {place['step'].replace('_', ' ')}"
        said.append(text)
    return "; ".join(said)


def strategy_page(
    knowledge_base: KnowledgeBase,
    name: str,
    bench: dict[str, Entry] | None = None,
    selections: Selections | None = None,
) -> str:
    """Markdown page of one strategy.

    Args:
        knowledge_base: All entries.
        name: Id of the strategy.
        bench: The mirror of the bench's metrics, from ``evidence.load``; what a
            pointer's file holds is shown only when its copy is here.
        selections: What selection decides for every sentence, when the caller
            writes several pages; worked out here when missing.

    Returns:
        The page, ending in a newline.

    Raises:
        KeyError: If there is no entry of that name.
        ValueError: If the entry is not a strategy.
    """
    strategy = knowledge_base[name]
    if strategy["part"] != "strategy":
        raise ValueError(f"{name} is a {strategy['part']}, not a strategy")
    verb = strategy["verb"]
    core = core_verb(knowledge_base, verb)
    verb_text = f"`{verb}`" if core == verb else f"`{verb}`, a kind of `{core}`"
    parts = [f"# {name}", ""]
    if strategy.get("aliases"):
        parts += ["Also called: " + ", ".join(strategy["aliases"]) + ".", ""]
    if strategy.get("courses"):
        taught = ", ".join(
            f"{course['name'].replace('_', ' ')} (chapter {course['chapter']})"
            for course in strategy["courses"]
        )
        parts += [f"Taught in: {taught}.", ""]
    if strategy.get("status") == "seed":
        parts += ["A seed: a course teaches it, and no sentence uses it yet.", ""]
    if strategy.get("scales"):
        scales = ", ".join(scale.replace("_", " ") for scale in strategy["scales"])
        parts += [f"Lives: {scales}.", ""]
    if strategy.get("scale_of"):
        other = strategy["scale_of"]
        parts += [f"The same method as [`{other}`]({other}.md), at another scale.", ""]
    at_other_scales = [
        entry["id"]
        for entry in by_part(knowledge_base, "strategy")
        if entry.get("scale_of") == name
    ]
    if at_other_scales:
        links = ", ".join(f"[`{other}`]({other}.md)" for other in at_other_scales)
        parts += [f"At other scales: {links}.", ""]
    if strategy.get("places"):
        parts += [f"Sits at: {_places(knowledge_base, strategy)}.", ""]
    parts += [
        f"Verb: {verb_text}.",
        f"Rung: {strategy['rung']}.",
        f"Layer: {strategy['layer']}.",
        "",
        _sentences(strategy["summary"]),
        "",
    ]
    if strategy.get("replaced_by"):
        parts += [f"**Replaced by {_link(strategy['replaced_by'])}.**", ""]
    if strategy.get("hides"):
        parts += ["## What the name hides", "", _sentences(strategy["hides"]), ""]
    if strategy.get("steps"):
        connective = strategy.get("connective", "then")
        parts += [
            "## Steps",
            "",
            f"The name stands for these steps, joined by `{connective}`.",
            "",
            _steps(knowledge_base, strategy),
            "",
        ]
    if strategy.get("math"):
        parts += ["## In maths", "", "```text", strategy["math"], "```", ""]
    parts += ["## Contract", ""]
    if strategy.get("named_contract"):
        shared = strategy["named_contract"]
        others = sorted(
            _link(other["id"])
            for other in by_part(knowledge_base, "strategy")
            if other.get("named_contract") == shared and other["id"] != name
        )
        parts += [f"The contract `{shared}`, shared with {', '.join(others)}.", ""]
    if strategy.get("contract"):
        parts += [_contract(strategy), ""]
    else:
        parts += ["Not written yet: the entry names the step and nothing more.", ""]
    settings = strategy.get("settings") or {}
    if settings:
        listed = ", ".join(f"`{key}` = `{value}`" for key, value in settings.items())
        parts += [f"Settings: {listed}.", ""]
    if strategy.get("model"):
        parts += ["## What it assumes as a model", "", _model(strategy), ""]
    if strategy.get("satisfies"):
        parts += ["## What it can answer", "", _moods(strategy), ""]
    else:
        parts += [
            "## What it can answer",
            "",
            "Nothing on its own: it is a step inside other methods.",
            "",
        ]
    if strategy.get("costs"):
        parts += ["## Costs", "", _costs(strategy, bench or {}), ""]
    if strategy.get("exercised_in"):
        parts += _exercised(strategy, bench or {})
    inside = [
        other["id"]
        for other in by_part(knowledge_base, "strategy")
        if name in other.get("steps", [])
    ]
    if selections is None:
        selections = _select_every_sentence(knowledge_base)
    uses = _uses(knowledge_base, name, selections)
    if inside or uses:
        parts += ["## Where it is used", ""]
    if inside:
        parts += ["A step of " + ", ".join(_link(other) for other in inside) + ".", ""]
    if uses:
        parts += [*uses, ""]
    implementations = _implementations(knowledge_base, name)
    if implementations:
        parts += ["## In GeoStack", ""]
        for block in implementations:
            parts += [block, ""]
    notations = strategy.get("notations") or {}
    if notations:
        parts += ["## Other notations", ""]
        for language, code in notations.items():
            parts += [f"```{language}", *code_lines(language, code), "```", ""]
    if strategy.get("requires"):
        parts += ["## Principles it rests on", ""]
        for principle in strategy["requires"]:
            entry = knowledge_base[principle]
            parts.append(f"- `{principle}`: {entry['statement']}{_in_force(entry)}")
        parts.append("")
    against = ageing.disagreements(knowledge_base, name)
    if against:
        parts += ["## What says otherwise", ""]
        parts += [f"- `{other}`: {why}" for other, why in against.items()]
        parts.append("")
    if strategy.get("retire_if"):
        parts += ["## What would retire it", "", _sentences(strategy["retire_if"]), ""]
    if strategy.get("sources"):
        parts += ["## Sources", ""]
        parts += [f"- {_cited(source)}" for source in strategy["sources"]]
        parts.append("")
        if strategy.get("looked_up"):
            parts += [f"Last looked up on {strategy['looked_up']}.", ""]
    elif strategy.get("unsourced"):
        parts += [
            "## Sources",
            "",
            f"No published source: {strategy['unsourced']}.",
            "",
        ]
    return "\n".join(parts).rstrip("\n") + "\n"


FRAGMENT_NOTE = (
    "<!-- Generated by `python -m geokb fragment`. Edit the entries, not this file. -->"
)


# Languages whose statements end in a semicolon of their own.
ONE_LINE = ("sql", "sql_rollup")


def code_lines(language: str, code: object) -> list[str]:
    """A notation as the lines to show: one equation, or one statement, per line."""
    if isinstance(code, list):
        return [str(line) for line in code]
    if language in ONE_LINE:
        return [str(code).rstrip()]
    return statements(str(code))


def _equations(strategy: Entry, indent: str = "") -> list[str]:
    """The strategy's TeX notation, one display equation per item."""
    lines: list[str] = []
    for equation in strategy.get("notations", {}).get("tex", []):
        lines += [f"{indent}$$", f"{indent}{equation}", f"{indent}$$", ""]
    return lines


def _code_items(knowledge_base: KnowledgeBase, name: str) -> list[str]:
    """Paragraphs for each link from a strategy to code, led by the bold name."""
    items = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        if link["status"] == "not_found":
            items += [f"**`{name}`**: searched for in the stack, and not found.", ""]
            continue
        base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
        names = ", ".join(
            f"[`{symbol['name']}`]({base}/{symbol['path']}#L{symbol['line']})"
            for symbol in link.get("symbols", [])
        )
        library = link["repo"].rpartition("/")[2]
        items += [f"**`{name}`**, {link['status']} in {library}: {names}.", ""]
        differs = " ".join(str(link.get("differs", "")).split())
        if differs:
            items += [f"How the code differs: {differs}", ""]
    return items


def strategy_fragment(knowledge_base: KnowledgeBase, name: str) -> str:
    """A MyST fragment of one strategy, for a course page to include.

    It holds what a chapter should not keep by hand: what the name stands for and
    hides, its steps with their maths, and where the stack implements each.
    Equations come from the ``tex`` notation, written with the site's macros.

    Args:
        knowledge_base: All entries.
        name: Id of the strategy.

    Returns:
        The fragment, ending in a newline.

    Raises:
        KeyError: If there is no entry of that name.
        ValueError: If the entry is not a strategy.
    """
    strategy = knowledge_base[name]
    if strategy["part"] != "strategy":
        raise ValueError(f"{name} is a {strategy['part']}, not a strategy")
    core = core_verb(knowledge_base, strategy["verb"])
    verb = f"`{strategy['verb']}`"
    if core != strategy["verb"]:
        verb += f", a kind of {core}"
    members = [knowledge_base[step] for step in strategy.get("steps", [])]
    lines = [
        FRAGMENT_NOTE,
        "",
        f"**`{name}`** · verb {verb} · {strategy['rung']} · {strategy['layer']} layer",
        "",
        _sentences(strategy["summary"]),
        "",
    ]
    hidden = [strategy, *members]
    if any("hides" in entry for entry in hidden):
        lines += ["**What the names hide**", ""]
        for entry in hidden:
            if "hides" in entry:
                text = " ".join(str(entry["hides"]).split())
                lines += [f"**`{entry['id']}`.** {text}", ""]
    if members:
        joined = strategy.get("connective", "then")
        lines += [f"**Its steps, joined by `{joined}`**", ""]
        for number, step in enumerate(members, start=1):
            summary = " ".join(str(step.get("summary", "")).split())
            lead = f"**{number}. `{step['id']}`** (`{step['verb']}`)."
            lines += [f"{lead} {summary}", ""]
            lines += _equations(step)
    else:
        lines += _equations(strategy)
    code = [
        item for entry in hidden for item in _code_items(knowledge_base, entry["id"])
    ]
    if code:
        lines += ["**Where the stack implements it**", "", *code]
    return "\n".join(lines).rstrip("\n") + "\n"


def write_fragment(knowledge_base: KnowledgeBase, name: str, directory: Path) -> Path:
    """Write one strategy's fragment as ``<name>.md``, through a temporary file."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{name}.md"
    temporary = path.with_suffix(".md.tmp")
    temporary.write_text(strategy_fragment(knowledge_base, name), encoding="utf-8")
    temporary.replace(path)
    return path


def index_page(knowledge_base: KnowledgeBase) -> str:
    """Markdown index of every strategy page, grouped by core verb."""
    groups: dict[str, list[Entry]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        core = core_verb(knowledge_base, strategy["verb"])
        groups.setdefault(core, []).append(strategy)
    parts = [
        "# Strategies",
        "",
        "Every page here is written from the entries by `python -m geokb render`.",
        "",
    ]
    for core in sorted(groups):
        parts += [f"## {core}", ""]
        rows = []
        for strategy in sorted(groups[core], key=lambda entry: entry["id"]):
            summary = " ".join(str(strategy.get("summary", "")).split())
            rows.append([_link(strategy["id"]), strategy["rung"], summary])
        parts += [_table(["Strategy", "Rung", "What it does"], rows), ""]
    return "\n".join(parts).rstrip("\n") + "\n"


def pages(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None = None
) -> dict[str, str]:
    """Every page by file name: one per strategy, and the index as ``README.md``."""
    out = {"README.md": index_page(knowledge_base)}
    selections = _select_every_sentence(knowledge_base)
    for strategy in by_part(knowledge_base, "strategy"):
        name = strategy["id"]
        out[f"{name}.md"] = strategy_page(knowledge_base, name, bench, selections)
    return out


def write_pages(
    knowledge_base: KnowledgeBase,
    directory: Path,
    bench: dict[str, Entry] | None = None,
) -> list[Path]:
    """Write every page under ``directory``, each through a temporary file.

    Returns:
        The paths written.
    """
    directory.mkdir(parents=True, exist_ok=True)
    written = []
    for file_name, text in pages(knowledge_base, bench).items():
        path = directory / file_name
        temporary = path.with_suffix(".md.tmp")
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)
        written.append(path)
    return written
