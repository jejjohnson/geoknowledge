"""What the sentence tests ask of selection, written once: the verdicts on one clause,
and the plans of a sentence that fit their budgets."""

from __future__ import annotations

import numpy as np
import scipy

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


def run_array_form(method: Entry, given: dict) -> dict:
    """Every name a method's stored array form leaves behind, run on its inputs."""
    forms = method["notations"]
    names = {"np": np, "scipy": scipy, **(method.get("settings") or {}), **given}
    exec(forms.get("numpy") or forms["scipy"], names)
    return names


def asked(outcome, blocking=True):
    """The (kind, subject) of each question an outcome asks, blocking or not."""
    return [(q.kind, q.subject) for q in outcome.questions if q.blocking == blocking]


def first_crossing(positions, values, level) -> float | None:
    """`first_crossing_of_a_level`, as the general entry writes it: the first place a
    series reaches a level, on the straight line between the last sample below it and
    the first sample at or above it.

    The entry says a series that never reaches the level has no answer at all, so this
    returns ``None`` rather than a position; a series already at or above the level at
    its first sample crosses at that sample, there being nothing before it to join to.

    >>> first_crossing([0.0, 1.0, 2.0], [0.0, 1.0, 2.0], 1.5)
    1.5
    >>> first_crossing([0.0, 1.0], [0.0, 1.0], 2.0) is None
    True
    >>> first_crossing([5.0, 6.0], [3.0, 4.0], 1.0)
    5.0
    """
    for index in range(len(values)):
        if values[index] < level:
            continue
        if index == 0:
            return float(positions[0])
        before, after = values[index - 1], values[index]
        if after == before:
            return float(positions[index])
        share = (level - before) / (after - before)
        return float(
            positions[index - 1] + share * (positions[index] - positions[index - 1])
        )
    return None
