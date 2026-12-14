"""Principles in an order a learner can follow (F7), and one method at two scales
marked as one word (F10), from the browsing-views design."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, render, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_principles_require_principles_in_an_order(knowledge_base):
    principles = entries.by_part(knowledge_base, "principle")
    edges = [
        (principle["id"], required)
        for principle in principles
        for required in principle.get("requires", [])
    ]
    assert len(edges) == 13
    assert ("detection_bias", "detection_limit") in edges
    assert validate._check_principle_order(knowledge_base) == []


def test_a_cycle_of_principles_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["detection_limit"]["requires"] = ["detection_bias"]
    problems = validate.validate(changed)
    assert any("principles require each other" in problem for problem in problems)


def test_a_principle_requiring_a_strategy_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["detection_bias"]["requires"] = ["sample_mean"]
    problems = validate.validate(changed)
    assert (
        "detection_bias: requires 'sample_mean', which is not a principle" in problems
    )


def test_the_distributed_mean_is_the_sample_mean_at_another_scale(knowledge_base):
    assert knowledge_base["distributed_mean"]["scale_of"] == "sample_mean"
    page = render.strategy_page(knowledge_base, "sample_mean")
    assert "At other scales: [`distributed_mean`](distributed_mean.md)." in page


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"verb": "integrate"}, "must have its verb"),
        ({"scales": ["in_memory"]}, "must live at other scales"),
        ({"satisfies": []}, "must share a mood"),
    ],
)
def test_a_scale_that_is_not_the_same_method_is_reported(
    knowledge_base, change, message
):
    changed = copy.deepcopy(knowledge_base)
    changed["distributed_mean"].update(change)
    problems = validate._check_scale_of(changed, changed["distributed_mean"])
    assert any(message in problem for problem in problems), problems
