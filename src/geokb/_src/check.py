"""Checking a candidate sentence, and turning each failure into a question.

An agent reads a request (a user's rambling, a paper's prose) and proposes a
sentence: what is asked, what is given, the budgets, the platform and one or more
parses. That proposal is a guess. This module checks it with the knowledge base's
own rules (the references, the joins of each parse, selection) and turns every way
it fails into a question for the person who asked, so the next guess is an answer
and not another guess. The check is deterministic: the same candidate gives the same
questions and the same plans.
"""

from __future__ import annotations

import copy
import dataclasses
import re

from geokb._src import ageing, lookup, selection, validate
from geokb._src.entries import Entry, KnowledgeBase, by_part, flatten


# A candidate must say these; without them nothing else can be checked.
REQUIRED = ("text", "question", "given", "budgets", "platform", "parses")
# The budget every plan is measured against; the others are optional.
TIME_BUDGET = "time_seconds"
# How many entries a question offers in place of an unknown one.
SUGGESTIONS = 3
# The validator's line for a cost symbol no size is given for.
SIZE_NEEDED = re.compile(r"cost needs (\w+), which has no size")


@dataclasses.dataclass(frozen=True)
class Question:
    """One thing to ask the person, because the candidate cannot answer it.

    Args:
        kind: What failed: ``missing`` (a field the candidate must say),
            ``unknown`` (a word the knowledge base does not have), ``dropped``,
            ``join``, ``keeps``, ``given``, ``answer`` (a parse does not fit, as in
            ``validate.ParseFinding``), ``property`` (a method needs a fact about
            the data nobody declared), ``no_method`` (no method gives what a clause
            asks), ``budget`` (no plan meets the budgets), ``residue`` (part of the
            request the parse set aside), ``size`` (a size a method's cost needs
            and nobody gave) or ``other`` (any other rule of the validator).
        subject: What it is about: a field, an entry, a clause, a property.
        text: The question, in words the person can answer.
        blocking: Whether the candidate gets no plan until it is answered. A
            question that is not blocking narrows or widens the choice.
    """

    kind: str
    subject: str
    text: str
    blocking: bool = True


@dataclasses.dataclass(frozen=True)
class Outcome:
    """What checking a candidate gives.

    Args:
        questions: Every question, blocking ones first, each kind in the order the
            check found it.
        plans: The plans selection gives once nothing blocks, feasible and fastest
            first; empty while anything blocks.
    """

    questions: tuple[Question, ...]
    plans: tuple[selection.Plan, ...]

    @property
    def passes(self) -> bool:
        """No blocking question, and a plan within every budget."""
        blocked = any(question.blocking for question in self.questions)
        feasible = any(plan.feasible for plan in self.plans)
        return not blocked and feasible


def _suggest(knowledge_base: KnowledgeBase, name: str, part: str) -> str:
    """Up to three entries of a part whose words are closest to an unknown id."""
    hits = lookup.lookup(knowledge_base, name, (part,), SUGGESTIONS)
    if not hits:
        return ""
    return " Did you mean " + " or ".join(f"`{hit.id}`" for hit in hits) + "?"


def _missing(candidate: Entry) -> list[Question]:
    """A question for each field the candidate must say and does not."""
    asked = {
        "text": "What is the request, in the words it came in?",
        "question": "What should the answer be: a number, a map, a yes or no, "
        "a ranking?",
        "given": "What data do you have to start from?",
        "budgets": "How long may it take, and how accurate must it be?",
        "platform": "Where will it run?",
        "parses": "Which steps would answer it?",
    }
    questions = [
        Question("missing", field, asked[field])
        for field in REQUIRED
        if not candidate.get(field)
    ]
    budgets = candidate.get("budgets") or {}
    if candidate.get("budgets") and TIME_BUDGET not in budgets:
        questions.append(
            Question("missing", TIME_BUDGET, "How long may it take, in seconds?")
        )
    # The fields inside: an answer of a kind and a requirement, and steps in every
    # parse, without which the later checks have nothing to walk.
    question = candidate.get("question")
    if isinstance(question, dict):
        if not question.get("kind"):
            text = "What kind of answer: a number, a distribution, a set, a yes or no?"
            questions.append(Question("missing", "question.kind", text))
        if not question.get("requirement"):
            text = "What must the answer be: a best estimate, an interval, a count?"
            questions.append(Question("missing", "question.requirement", text))
    for parse in candidate.get("parses") or []:
        if not parse.get("clauses"):
            text = f"Which steps would answer it in the reading `{parse['id']}`?"
            questions.append(Question("missing", f"{parse['id']}.clauses", text))
    return questions


def _unknown(knowledge_base: KnowledgeBase, candidate: Entry) -> list[Question]:
    """A question for each word the candidate uses that the knowledge base lacks."""
    wanted = [
        (name, "clause") for parse in candidate["parses"] for name, _ in flatten(parse)
    ]
    wanted += [(name, "noun") for name in candidate["given"]]
    wanted.append((candidate["question"].get("kind"), "question"))
    wanted.append((candidate["platform"], "platform"))
    wanted += [(name, "property") for name in candidate.get("declares", {})]
    questions = []
    for name, part in dict.fromkeys(wanted):
        if knowledge_base.get(name, {}).get("part") == part:
            continue
        text = f"There is no {part} `{name}`." + _suggest(
            knowledge_base, str(name), part
        )
        questions.append(Question("unknown", str(name), text))
    return questions


def _parse_questions(
    knowledge_base: KnowledgeBase, candidate: Entry, finding: validate.ParseFinding
) -> Question:
    """The question a parse finding asks of the person."""
    if finding.kind == "dropped":
        text = (
            f"The answer needs {finding.subject}, which this reading sets aside: "
            "should the request keep it?"
        )
    elif finding.kind == "join":
        clause = knowledge_base[finding.subject]
        given = knowledge_base[finding.previous or ""]["output"]
        # clauses that take what the step before gives to what this one needs
        bridges = [
            entry["id"]
            for entry in by_part(knowledge_base, "clause")
            if entry["input"] == given and entry["output"] == clause["input"]
        ]
        text = (
            f"`{finding.subject}` needs `{clause['input']}`, and `{finding.previous}` "
            f"gives `{given}`: is there a step between them, or is this another "
            "reading?"
        )
        if bridges:
            names = " or ".join(f"`{name}`" for name in bridges[:SUGGESTIONS])
            text += f" {names} would join them."
    elif finding.kind == "keeps":
        text = (
            f"`{finding.subject}` would change the grid of the field: should the "
            "result stay where the data are?"
        )
    elif finding.kind == "given":
        noun = knowledge_base[finding.subject]
        summary = noun.get("summary", finding.subject)
        text = f"Do you have `{finding.subject}` ({summary})?"
    else:
        asked = candidate["question"]
        text = (
            f"The last step gives something else than "
            f"{asked['kind']} ({asked['requirement']}): which do you want?"
        )
    return Question(finding.kind, finding.subject, text)


def _selection_questions(
    knowledge_base: KnowledgeBase,
    candidate: Entry,
    verdicts: dict[str, dict[str, list[selection.Verdict]]],
    plans: list[selection.Plan],
    hoped: frozenset[str] = frozenset(),
) -> list[Question]:
    """Questions from what selection could not decide or could not fit.

    ``hoped`` holds the clauses some method would answer, within the budget, if the
    facts it waits on were declared as it needs them.
    """
    questions = []
    # A clause no method answers blocks only when no other reading has a plan.
    planned = any(plan.feasible for plan in plans)
    # property → the methods that need it, and whether a clause waits on it
    needed: dict[str, list[str]] = {}
    waiting: dict[str, bool] = {}
    for clauses in verdicts.values():
        for clause, clause_verdicts in clauses.items():
            admitted = any(v.verdict == "admitted" for v in clause_verdicts)
            stuck = not admitted and not planned
            # a method the clause cannot bind is never chosen, whatever the facts
            # say, so a fact only it waits on is no question (#82)
            undecided = _bound_undetermined(knowledge_base, clause, clause_verdicts)
            for verdict in undecided:
                key = verdict.undeclared or ""
                needed.setdefault(key, [])
                if verdict.strategy not in needed[key]:
                    needed[key].append(verdict.strategy)
                waiting[key] = waiting.get(key, False) or stuck
            if admitted:
                continue
            too_slow = [v for v in clause_verdicts if v.verdict == "infeasible"]
            # A method waiting on a fact may still answer within the budget: ask for
            # the fact first. If no answer to it could bring a method within the
            # budget, the budget is the question as well.
            if undecided and (clause in hoped or not too_slow):
                continue
            if too_slow:
                fastest = min(too_slow, key=lambda v: v.time_seconds or 0.0)
                text = (
                    f"Every method for `{clause}` is over a budget; the fastest, "
                    f"`{fastest.strategy}`, {fastest.reason.replace('declared ', '')}: "
                    "can the budget move?"
                )
                questions.append(Question("budget", clause, text, blocking=stuck))
                continue
            asked = knowledge_base[clause]["question"]["requirement"]
            text = (
                f"No method gives `{clause}` what it asks ({asked.replace('_', ' ')}): "
                "could a different answer do?"
            )
            questions.append(Question("no_method", clause, text, blocking=stuck))
    for key, strategies in needed.items():
        summary = knowledge_base[key].get("summary", key)
        methods = ", ".join(f"`{name}`" for name in strategies)
        verb = "needs" if len(strategies) == 1 else "need"
        text = (
            f"Is this true of your data: {summary} (`{key}`)? {methods} {verb} to know."
        )
        questions.append(Question("property", key, text, blocking=waiting[key]))
    if plans and not planned:
        best = plans[0]
        text = (
            f"The best plan ({' → '.join(best.strategies)}) is over a budget "
            f"({best.reason}): can the budget move?"
        )
        questions.append(Question("budget", best.parse, text))
    for fact in candidate.get("residue", []):
        text = (
            f"You also said something about {fact.replace('_', ' ')}: does it matter?"
        )
        questions.append(Question("residue", fact, text, blocking=False))
    return questions


def _bound_undetermined(
    knowledge_base: KnowledgeBase,
    clause: str,
    clause_verdicts: list[selection.Verdict],
) -> list[selection.Verdict]:
    """The undetermined verdicts of a clause whose method the clause binds.

    Selection judges a mood's preconditions before the clause's bindings, so an
    unbound method can be reported undetermined; no answer about the fact it waits
    on could make the clause choose it.

    Examples:
        >>> verdict = selection.Verdict("c", "m", "undetermined", "", undeclared="p")
        >>> kb = {"c": {"bindings": {}}}
        >>> _bound_undetermined(kb, "c", [verdict])
        []
        >>> kb = {"c": {"bindings": {"m": {}}}}
        >>> [v.strategy for v in _bound_undetermined(kb, "c", [verdict])]
        ['m']
    """
    bindings = knowledge_base[clause].get("bindings", {})
    return [
        verdict
        for verdict in clause_verdicts
        if verdict.verdict == "undetermined" and verdict.strategy in bindings
    ]


def _admitted_if_declared(
    knowledge_base: KnowledgeBase,
    candidate: Entry,
    verdicts: dict[str, dict[str, list[selection.Verdict]]],
) -> frozenset[str]:
    """The clauses a method would answer if every fact a method waits on were
    declared as that method needs it."""
    declares = dict(candidate.get("declares", {}))
    for clauses in verdicts.values():
        for clause_name, clause_verdicts in clauses.items():
            for verdict in _bound_undetermined(
                knowledge_base, clause_name, clause_verdicts
            ):
                strategy = knowledge_base[verdict.strategy]
                # the mood selection judged: the one that answers this clause
                moods = selection.answering_moods(strategy, knowledge_base[clause_name])
                if not moods:
                    continue
                # every fact that mood waits on, not only the first selection named:
                # the method answers only once all of them are declared
                for name, required in moods[0].get("preconditions", {}).items():
                    # a minimum is met by the minimum itself
                    if isinstance(required, dict) and "min" in required:
                        required = required["min"]
                    # an absent fact and one declared "unknown" are both pending
                    if declares.get(name, "unknown") == "unknown":
                        declares[name] = required
    if declares == candidate.get("declares", {}):
        return frozenset()
    hypothesis = {**candidate, "declares": declares}
    hoped_verdicts, _ = selection.select_sentence(knowledge_base, hypothesis)
    return frozenset(
        clause
        for clauses in hoped_verdicts.values()
        for clause, clause_verdicts in clauses.items()
        if any(v.verdict == "admitted" for v in clause_verdicts)
    )


def check(knowledge_base: KnowledgeBase, candidate: Entry) -> Outcome:
    """Check a candidate sentence and say what to ask the person.

    Algorithm:
        1. Fields: the candidate says its text, question, givens, budgets (with a
           time), platform and parses. Stop here if one is missing.
        2. Words: every clause, given noun, question kind, platform and declared
           property is an entry of the right part; an unknown one is offered the
           closest entries by lookup. Stop here if one is unknown.
        3. Parses: every parse passes the join check (``validate.parse_findings``),
           and the validator's other rules for a sentence hold. Stop here if one
           fails.
        4. Selection: every clause admits a method, or the facts that would decide
           one are asked for; some plan meets every budget, or the budget is asked
           about; what the parse set aside is asked about without blocking.

    Args:
        knowledge_base: All entries.
        candidate: One sentence, as the knowledge base stores one, kept outside
            ``kb/``. Its ``layer`` defaults to ``domain`` and its parses' ``status``
            to ``accepted``; its ``near_misses``, if any, are set aside.

    Returns:
        The questions, and the plans once nothing blocks.

    Examples:
        A request with only its words asks for everything else first:

        >>> outcome = check({}, {"id": "leak", "text": "is the site still leaking?"})
        >>> [question.subject for question in outcome.questions]
        ['question', 'given', 'budgets', 'platform', 'parses']
        >>> outcome.passes
        False
    """
    candidate = {
        "id": "candidate",
        "layer": "domain",
        "part": "sentence",
        "sizes": {},
        **candidate,
    }
    # The near misses are readings stored beside the sentence, checked by the
    # validator and the tests; they are nothing to ask the person about.
    candidate.pop("near_misses", None)
    # An id is a label, not something to ask the person: a parse without one gets one.
    candidate["parses"] = [
        {"id": f"reading_{number}", "status": "accepted", **parse}
        for number, parse in enumerate(candidate.get("parses") or [], start=1)
    ]
    # --- fields ---
    questions = _missing(candidate)
    if questions:
        return Outcome(tuple(questions), ())
    # --- words ---
    questions = _unknown(knowledge_base, candidate)
    if questions:
        return Outcome(tuple(questions), ())
    # --- parses ---
    # A rejected reading is kept to say why it fails; only the accepted ones must fit.
    accepted = [parse for parse in candidate["parses"] if parse["status"] == "accepted"]
    findings = [
        finding
        for parse in accepted
        for finding in validate.parse_findings(knowledge_base, candidate, parse)
    ]
    questions = [
        _parse_questions(knowledge_base, candidate, finding) for finding in findings
    ]
    seen = {finding.message for finding in findings}
    seen |= {
        message
        for parse in candidate["parses"]
        if parse["status"] != "accepted"
        for message in validate.check_parse(knowledge_base, candidate, parse)
    }
    with_candidate = {**knowledge_base, candidate["id"]: candidate}
    problems = validate.sentence_problems(with_candidate, candidate)
    # a stored sentence is held to this by ``validate``, a candidate only here
    problems += ageing.check(with_candidate, candidate, validate.uses(candidate))
    for problem in problems:
        if problem in seen:
            continue
        # A cost that needs a size nobody gave is a size to ask for.
        unsized = SIZE_NEEDED.search(problem)
        if unsized:
            symbol = unsized.group(1)
            text = f"How large is `{symbol}`? A method's cost needs it ({problem})."
            asked = {(q.kind, q.subject) for q in questions}
            if ("size", symbol) not in asked:
                questions.append(Question("size", symbol, text))
            continue
        questions.append(Question("other", candidate["id"], problem))
    if questions:
        return Outcome(tuple(questions), ())
    # --- selection ---
    verdicts, plans = selection.select_sentence(knowledge_base, candidate)
    hoped = _admitted_if_declared(knowledge_base, candidate, verdicts)
    questions = _selection_questions(knowledge_base, candidate, verdicts, plans, hoped)
    questions.sort(key=lambda question: not question.blocking)
    return Outcome(tuple(questions), tuple(plans))


def apply_near_miss(candidate: Entry, miss: Entry) -> Entry:
    """A sentence with one of its near misses applied: the wrong reading to check.

    A near miss is a reading that keeps the right parse but drops or changes a fact,
    stored on the sentence beside the parses it is not. Its ``remove`` paths are dotted
    (``given.wind_estimate``) and its ``change`` fields replace the sentence's own.

    Args:
        candidate: The sentence, or a candidate built from it.
        miss: One entry of the sentence's ``near_misses``: ``why``, ``remove``,
            ``change`` and the question it must raise in ``asks``.

    Returns:
        A copy of the candidate with the miss applied, without its ``near_misses``.

    Examples:
        >>> sentence = {"id": "s", "given": {"wind": {}, "column": {}}}
        >>> apply_near_miss(sentence, {"remove": ["given.wind"]})["given"]
        {'column': {}}
        >>> apply_near_miss(sentence, {"change": {"budgets": {"time_seconds": 1}}})
        {'id': 's', 'given': {'wind': {}, 'column': {}}, 'budgets': {'time_seconds': 1}}
        >>> sentence["given"]
        {'wind': {}, 'column': {}}
    """
    changed = copy.deepcopy(candidate)
    changed.pop("near_misses", None)
    for path in miss.get("remove", []):
        *parents, last = path.split(".")
        holder = changed
        for key in parents:
            holder = holder[key]
        del holder[last]
    changed.update(copy.deepcopy(miss.get("change", {})))
    return changed


def candidates(knowledge_base: KnowledgeBase) -> list[Entry]:
    """The knowledge base's own sentences, each as a candidate would be written."""
    return [
        {key: value for key, value in sentence.items() if key != "_file"}
        for sentence in by_part(knowledge_base, "sentence")
    ]
