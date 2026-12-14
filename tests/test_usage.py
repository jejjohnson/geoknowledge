"""The Usage Guide, checked against selection and the entries."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, usage
from geokb._src.entries import flatten


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def bench():
    return evidence.load(ROOT / "evidence")


@pytest.fixture(scope="module")
def guide(knowledge_base, bench):
    return usage.usage_index(knowledge_base, bench)


def test_why_not_adds_up_to_the_verdicts_that_were_not_admitted(
    knowledge_base, bench, guide
):
    expected: dict[str, set[tuple[tuple[str, str], str]]] = {}
    for sentence in entries.by_part(knowledge_base, "sentence"):
        verdicts, _ = selection.select_sentence(knowledge_base, sentence, bench)
        for by_clause in verdicts.values():
            for clause, found in by_clause.items():
                for verdict in found:
                    if verdict.verdict == "admitted":
                        continue
                    cause = verdict.cause or ("other", verdict.reason)
                    expected.setdefault(verdict.strategy, set()).add((cause, clause))
    for name, found in guide.items():
        lines = {
            (cause, clause)
            for cause, clauses in found.why_not.items()
            for clause in clauses
        }
        assert lines == expected.get(name, set()), name


def test_every_strategy_has_a_guide(knowledge_base, guide):
    assert set(guide) == {s["id"] for s in entries.by_part(knowledge_base, "strategy")}
    assert all(found.hides for found in guide.values())


def test_a_declared_fact_shows_as_a_cause(guide):
    causes = guide["percent_agreement"].why_not
    assert ("precondition", "chance_agreement_negligible") in causes


def test_near_misses_teach_the_methods_their_clauses_can_serve(
    knowledge_base, bench, guide
):
    sentence = knowledge_base["estimate_methane_flux"]
    wrong = usage.misreadings(sentence)
    assert any(which == "near miss" for _, which, _ in wrong)
    verdicts, _ = selection.select_sentence(knowledge_base, sentence, bench)
    served = {
        verdict.strategy
        for parse in sentence["parses"]
        if parse["id"] in verdicts
        for clause, _ in flatten(parse)
        for verdict in verdicts[parse["id"]][clause]
        if verdict.verdict == "admitted"
    }
    assert served
    for name in served:
        for line in wrong:
            assert line in guide[name].misreadings, (name, line)


def test_principles_at_risk_follow_what_principles_require(knowledge_base, guide):
    principles = {p["id"]: p for p in entries.by_part(knowledge_base, "principle")}
    chained = [p for p in principles.values() if p.get("requires")]
    assert chained
    for strategy in entries.by_part(knowledge_base, "strategy"):
        held = {name for name, _ in guide[strategy["id"]].at_risk}
        for name in strategy.get("requires", []):
            if name in principles and principles[name].get("reveals"):
                assert name in held
                for deeper in principles[name].get("requires", []):
                    if principles[deeper].get("reveals"):
                        assert deeper in held
