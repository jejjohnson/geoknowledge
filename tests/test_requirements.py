"""Requirements as a closed list per question kind (decision D5, #39)."""

from __future__ import annotations

import copy
from collections import defaultdict
from pathlib import Path

import pytest

from geokb._src import entries, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_every_requirement_named_is_an_entry_of_its_kind(knowledge_base):
    problems = validate.validate(knowledge_base)
    assert [p for p in problems if "requirement" in p] == []
    for strategy in entries.by_part(knowledge_base, "strategy"):
        for mood in strategy.get("satisfies", []):
            requirement = knowledge_base[mood["requirement"]]
            assert requirement["part"] == "requirement", strategy["id"]
            assert requirement["question"] == mood["question"], strategy["id"]
    for clause in entries.by_part(knowledge_base, "clause"):
        asked = clause["question"].get("requirement")
        if asked:
            assert knowledge_base[asked]["question"] == clause["question"]["kind"]


def test_the_axis_of_an_answer_is_not_a_requirement(knowledge_base):
    # the binding's dims say which axis an answer is given over (#39)
    axes = ("_per_cell", "_per_query", "_per_element", "_per_bin", "_per_value")
    names = [entry["id"] for entry in entries.by_part(knowledge_base, "requirement")]
    assert [name for name in names if name.endswith(axes)] == []


def test_no_two_requirements_of_a_kind_hold_the_same_methods(knowledge_base):
    held: dict[str, set[str]] = defaultdict(set)
    for strategy in entries.by_part(knowledge_base, "strategy"):
        for mood in strategy.get("satisfies", []):
            held[mood["requirement"]].add(strategy["id"])
    seen: dict[tuple[str, frozenset[str]], str] = {}
    for requirement in entries.by_part(knowledge_base, "requirement"):
        methods = frozenset(held[requirement["id"]])
        if not methods:
            continue
        key = (requirement["question"], methods)
        assert key not in seen, (seen.get(key), requirement["id"])
        seen[key] = requirement["id"]


def test_a_requirement_of_another_kind_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["cholesky_solve"]["satisfies"][0]["requirement"] = "calibrated_interval"
    problems = validate.validate(changed)
    kind = changed["cholesky_solve"]["satisfies"][0]["question"]
    assert (
        f"cholesky_solve: calibrated_interval is a requirement of distribution, "
        f"not {kind}"
    ) in problems


def test_a_free_text_requirement_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["cholesky_solve"]["satisfies"][0]["requirement"] = "solved_nicely"
    problems = validate.validate(changed)
    assert "cholesky_solve: 'solved_nicely' is not a requirement" in problems
