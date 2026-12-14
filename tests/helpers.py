"""What the sentence tests ask of selection, written once: the verdicts on one clause,
and the plans of a sentence that fit their budgets."""

from __future__ import annotations

from geokb._src import selection
from geokb._src.entries import Entry, KnowledgeBase


def clause_verdicts(
    knowledge_base: KnowledgeBase, sentence: Entry, clause: str
) -> dict[str, str]:
    """Each strategy's verdict on one clause of a sentence."""
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


def feasible_plans(
    knowledge_base: KnowledgeBase, sentence: Entry
) -> list[tuple[str, ...]]:
    """The strategies of each plan within the budgets, fastest first."""
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return [plan.strategies for plan in plans if plan.feasible]


def first_feasible(knowledge_base: KnowledgeBase, sentence: Entry) -> tuple[str, ...]:
    """The strategies of the fastest plan within the budgets."""
    return feasible_plans(knowledge_base, sentence)[0]


def asked(outcome, blocking=True):
    """The (kind, subject) of each question an outcome asks, blocking or not."""
    return [(q.kind, q.subject) for q in outcome.questions if q.blocking == blocking]
