"""Command line: ``python -m geokb`` with a command (``validate``, ``select``, …)."""

from __future__ import annotations

import sys
from pathlib import Path

import cyclopts
import yaml
from loguru import logger

from geokb._src import (
    activities as activity_report,
    ageing,
    browse as browsing,
    cards,
    check as checking,
    entries,
    evidence as evidencing,
    links as links_,
    literature,
    lookup as looking,
    models as modelling,
    notation as notating,
    patterns as patterning,
    practice as practising,
    render as rendering,
    reuse as reusing,
    selection,
    validate as validation,
)


app = cyclopts.App(help="Check and exercise the knowledge base under kb/.")
REPOSITORY = Path(__file__).resolve().parents[2]
DEFAULT_ROOT = REPOSITORY / "kb"
DEFAULT_EVIDENCE = REPOSITORY / "evidence"


@app.command
def validate(root: Path = DEFAULT_ROOT) -> None:
    """Check references, layers, bindings, the joins of every stored parse, and the
    tags of every practice problem."""
    knowledge_base = entries.load(root)
    problems = validation.validate(knowledge_base)
    problems += practising.check(knowledge_base, practising.load(root))
    for problem in problems:
        logger.error(problem)
    if problems:
        sys.exit(1)
    logger.info(f"{len(knowledge_base)} entries, no problems")


@app.command
def select(
    sentence: str | None = None,
    root: Path = DEFAULT_ROOT,
    evidence: Path = DEFAULT_EVIDENCE,
) -> None:
    """Show every verdict for every parse of a sentence, then the plans of all parses.

    Without a sentence, every sentence in the knowledge base is selected. Plans are
    costed with what the entries declare; what the bench found for a plan, read
    from the copies under ``evidence/``, is printed under it as a caveat.
    """
    knowledge_base = entries.load(root)
    bench = evidencing.load(evidence)
    sentences = entries.by_part(knowledge_base, "sentence")
    chosen = [entry for entry in sentences if sentence in (None, entry["id"])]
    for entry in chosen:
        logger.info(f"sentence {entry['id']}")
        verdicts, plans = selection.select_sentence(knowledge_base, entry, bench)
        for parse, clauses in verdicts.items():
            for clause, clause_verdicts in clauses.items():
                logger.info(f"  parse {parse}, clause {clause}")
                for verdict in clause_verdicts:
                    line = f"{verdict.strategy}: {verdict.verdict} {verdict.reason}"
                    logger.info(f"    {line}")
        for plan in plans:
            state = "feasible" if plan.feasible else f"rejected ({plan.reason})"
            chain = " → ".join(plan.strategies)
            error = "to be measured"
            if plan.accuracy is not None:
                error = f"{plan.accuracy:.2f}"
            costs = f"{plan.time_seconds:.0f} s, declared error {error}"
            # the other resources the sentence budgets, in their criteria's units
            for criterion in selection.budgeted(knowledge_base):
                key = criterion["budget"]["key"]
                spent = plan.resources.get(criterion["id"])
                if key in entry["budgets"] and spent is not None:
                    costs += f", {criterion['id']} {spent:.3g} {criterion['unit']}"
            logger.info(f"  plan [{plan.parse}] {chain}: {state}; {costs}")
            for caveat in plan.caveats:
                logger.info(f"    caveat: {caveat}")
        # The same sentence on the other platforms it is asked on: the chosen plan.
        elsewhere = selection.select_on_platforms(knowledge_base, entry, bench)
        for platform, (_, platform_plans) in list(elsewhere.items())[1:]:
            feasible = [plan for plan in platform_plans if plan.feasible]
            chosen = " → ".join(feasible[0].strategies) if feasible else "no plan"
            logger.info(f"  on {platform}: {chosen}")


@app.command
def render(out: Path = DEFAULT_ROOT.parent / "pages" / "strategies") -> None:
    """Write one Markdown page per strategy, and an index, from the entries."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    bench = evidencing.load(DEFAULT_EVIDENCE)
    written = rendering.write_pages(knowledge_base, out, bench)
    logger.info(f"{len(written)} pages under {out}")


DESIGN = REPOSITORY / "docs" / "design"


@app.command
def sentences(out: Path = DESIGN) -> None:
    """Write the literature: an index, a page per application, a parse per sentence."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    bench = evidencing.load(DEFAULT_EVIDENCE)
    written = literature.write_pages(knowledge_base, out, bench)
    logger.info(f"{len(written)} files under {out}")


@app.command
def notation(out: Path = DESIGN) -> None:
    """Write the Notation page and the agents' index (``notation.tsv``) from the
    symbol entries."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    for path in notating.write_pages(knowledge_base, out):
        logger.info(f"{path}")


@app.command
def symbol(*query: str, limit: int = 5, root: Path = DEFAULT_ROOT) -> None:
    """Look a symbol up: by a letter (``a``, ``Σ_x``, ``\\gmat{\\Sigma}_x``, or one
    papers use) or by words (``unit absorption``), best first."""
    knowledge_base = entries.load(root)
    hits = notating.lookup(knowledge_base, " ".join(query), limit)
    for hit in hits:
        print(notating.describe(hit.entry))
        print(f"  match:   {'; '.join(hit.why)}")
    if not hits:
        logger.info("no symbol is written that way or named with those words")


@app.command
def practice(courses: Path = REPOSITORY / "docs" / "courses") -> None:
    """Write the Problem Bank's grid and list from the practice problems in ``kb/``."""
    problems = practising.load(DEFAULT_ROOT)
    bank = courses / "course_problem_bank.md"
    course = (courses / "course_maths.md").read_text(encoding="utf-8")
    text = practising.page(
        bank.read_text(encoding="utf-8"), problems, practising.modules(course)
    )
    bank.write_text(text, encoding="utf-8")
    logger.info(f"{len(problems)} problems, {bank}")


FRAGMENTS = REPOSITORY / "docs" / "courses" / "shared" / "kb"


@app.command
def fragment(*names: str, out: Path = FRAGMENTS) -> None:
    """Write MyST fragments of strategies, for course pages to include.

    Without a name, every fragment already under ``out`` is written again.
    """
    knowledge_base = entries.load(DEFAULT_ROOT)
    chosen = names or tuple(sorted(path.stem for path in out.glob("*.md")))
    for name in chosen:
        path = rendering.write_fragment(knowledge_base, name, out)
        logger.info(f"{path}")


COURSES = REPOSITORY / "docs" / "courses"
LEXICON = REPOSITORY / "docs" / "design" / "pages" / "lexicon.html"


@app.command
def lexicon(
    out: Path = LEXICON,
    courses: Path = COURSES,
    design: Path = DESIGN / "knowledge_base_notation.md",
) -> None:
    """Write the Lexicon: one HTML page of the dictionary, encyclopedia, grammar
    and literature, and the gallery of figures, with a progress board for each.

    The page is written where the docs link to it, and the docs build writes it
    again each time; it is not committed. The same entries give the same bytes.
    """
    knowledge_base = entries.load(DEFAULT_ROOT)
    bench = evidencing.load(DEFAULT_EVIDENCE)
    path = browsing.write_lexicon(
        knowledge_base,
        courses,
        out,
        bench,
        design,
        REPOSITORY / "docs",
        practising.load(DEFAULT_ROOT),
    )
    logger.info(f"{path}")


@app.command
def lookup(
    *request: str,
    part: tuple[str, ...] = looking.PARTS,
    limit: int = 10,
    root: Path = DEFAULT_ROOT,
) -> None:
    """Show the entries a request's words point at, best first.

    The request can be any words (a question, a rambling, a paper's abstract); each
    entry is scored by the rare words it shares with it, so the same words always
    give the same entries.
    """
    knowledge_base = entries.load(root)
    hits = looking.lookup(knowledge_base, " ".join(request), part, limit)
    for hit in hits:
        logger.info(
            f"{hit.score:6.2f}  {hit.part:<9}  {hit.id}  ({', '.join(hit.words)})"
        )
    if not hits:
        logger.info("no entry shares a word with the request")


@app.command
def check(candidate: Path, root: Path = DEFAULT_ROOT) -> None:
    """Check a candidate sentence kept outside kb/, and print what to ask.

    The candidate is one sentence in the knowledge base's YAML form. Every way it
    fails (a missing field, an unknown word, a parse that does not join, a fact a
    method needs, a budget no plan meets) is printed as a question, blocking ones
    first. Once nothing blocks, the plans follow. Exits non-zero while anything
    blocks or no plan meets the budgets.
    """
    knowledge_base = entries.load(root)
    sentence = yaml.safe_load(candidate.read_text(encoding="utf-8"))
    outcome = checking.check(knowledge_base, sentence)
    for question in outcome.questions:
        tag = "ask" if question.blocking else "note"
        logger.info(f"{tag}  [{question.kind}] {question.text}")
    for plan in outcome.plans[:3]:
        state = "feasible" if plan.feasible else plan.reason
        logger.info(f"plan [{plan.parse}] {' → '.join(plan.strategies)}: {state}")
    if not outcome.passes:
        sys.exit(1)


@app.command
def reuse(root: Path = DEFAULT_ROOT) -> None:
    """Say, for each sentence, how much of what it reaches was already general."""
    knowledge_base = entries.load(root)
    for row in reusing.reuse(knowledge_base):
        logger.info(f"{row.sentence}: {row.summary}")


@app.command
def compare(first: str, second: str, root: Path = DEFAULT_ROOT) -> None:
    """Say in which slots two models of one card differ; a model with no card, described
    by its data alone, can be laid beside any other."""
    knowledge_base = entries.load(root)
    one, two = (knowledge_base.get(name, {}).get("model") for name in (first, second))
    if one is None or two is None:
        logger.error(f"{first} and {second} are not both described as models")
        sys.exit(1)
    cards = {model["card"] for model in (one, two) if "card" in model}
    if len(cards) > 1:
        logger.error(f"{first} and {second} answer different cards")
        sys.exit(1)
    print(f"slots that differ ({first} | {second}):")
    for slot, here, there in modelling.differences(one, two):
        print(f"  {slot}: {here} | {there}")


@app.command(name="looked-up")
def looked_up(root: Path = DEFAULT_ROOT) -> None:
    """List the entries by when their sources were last read, the longest ago first."""
    knowledge_base = entries.load(root)
    for day, name in ageing.oldest_first(knowledge_base):
        print(f"{day}  {name}")
    never = sum(
        "looked_up" not in entry
        for entry in knowledge_base.values()
        if entry.get("sources")
    )
    print(f"{never} more entries name a source and no day it was read")


@app.command()
def allowed(root: Path = DEFAULT_ROOT) -> None:
    """List what each application's card lets us do with the data it sees, and who a
    wrong choice of each of its levers could hurt."""
    for card in entries.by_part(entries.load(root), "card"):
        print(card["id"])
        for seen, said in card["observation"].items():
            keep = "may be kept" if cards.may_keep(said) else "not to be kept"
            print(f"  {seen}: {said['may_use']}, {said['about_people']}, {keep}")
        for lever, said in card["decision"].items():
            print(f"  {lever}, if wrong: {said['harm']}")


@app.command()
def links(root: Path = DEFAULT_ROOT) -> None:
    """List the links between systems, and for each what the watched system's rates
    carry to what the link sees, and what stays hidden from it."""
    knowledge_base = entries.load(root)
    for link in entries.by_part(knowledge_base, "link"):
        print(f"{link['id']}  {link['from']} {link['kind']} {link['to']}")
        if link["kind"] != "observes":
            continue
        seen, hidden = links_.reaches(knowledge_base, link)
        print(f"  read directly: {', '.join(sorted(link['of']))}")
        carried = ", ".join(sorted(seen - set(link["of"]))) or "nothing"
        print(f"  reached through the rates: {carried}")
        print(f"  hidden from it: {', '.join(sorted(hidden)) or 'nothing'}")


@app.command()
def activities(root: Path = DEFAULT_ROOT) -> None:
    """List the four activities: what each asks, what has to be true of the looks before
    the answer means anything, and the stored questions that ask it, by system."""
    knowledge_base = entries.load(root)
    asked = activity_report.asked(knowledge_base)
    kinds = activity_report.attributions(knowledge_base)
    for entry in entries.by_part(knowledge_base, "activity"):
        name = entry["id"].removeprefix("activity.")
        print(f"{entry['id']}  {entry['summary']}")
        print(f"  check first: {' '.join(entry['check_first'].split())}")
        for system, questions in sorted(asked[name].items()):
            print(f"  {system}: {', '.join(sorted(questions))}")
        if not asked[name]:
            print("  asked nowhere")
        if name == "attribution":
            for kind, questions in sorted(kinds.items()):
                asks = ", ".join(sorted(questions)) or "asked nowhere"
                print(f"  asked as {kind} attribution: {asks}")
    print(f"{len(activity_report.untagged(knowledge_base))} questions name none")


@app.command()
def patterns(root: Path = DEFAULT_ROOT) -> None:
    """List the shared patterns: the one number each turns on, and where it was seen."""
    knowledge_base = entries.load(root)
    for pattern in entries.by_part(knowledge_base, "pattern"):
        print(f"{pattern['id']}  {pattern['shape']}")
        print(f"  turns on: {pattern['decides']['number']}")
        seen = patterning.sightings(knowledge_base, pattern)
        for system, applications in sorted(seen.items()):
            print(f"  {system}: {', '.join(sorted(applications))}")


@app.command(name="evidence")
def evidence_(
    geobench: Path | None = None,
    root: Path = DEFAULT_ROOT,
    evidence: Path = DEFAULT_EVIDENCE,
) -> None:
    """Copy the bench's metrics, then check every ``exercised_in`` pointer against them.

    With ``--geobench <checkout>``, every metrics file committed there is copied to
    ``evidence/geobench/`` with the commit it came from. Then every pointer, on a
    strategy or an implementation link, must name a realism rung and a copy that
    holds what it claims was run. The entries hold no numbers, so nothing is
    written into them.
    """
    if geobench is not None:
        for path in evidencing.copy_metrics(geobench, evidence / "geobench"):
            logger.info(f"copied {path.relative_to(evidence)}")
    found = evidencing.load(evidence)
    problems = evidencing.check(entries.load(root), found)
    for problem in problems:
        logger.error(problem)
    if problems:
        sys.exit(1)
    logger.info(f"{len(found)} evidence files, every pointer resolves")


if __name__ == "__main__":
    app()
