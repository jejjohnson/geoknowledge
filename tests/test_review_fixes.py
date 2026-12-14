"""Fixes for review comments on merged pull requests; each fails on the old code."""

from __future__ import annotations

import copy
import math
from pathlib import Path

import pytest

from geokb._src import check, entries, evidence, lookup, validate
from tests.helpers import asked


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def candidate_of(knowledge_base, sentence_id):
    stored = knowledge_base[sentence_id]
    kept = {k: v for k, v in stored.items() if k not in ("_file", "near_misses")}
    return copy.deepcopy(kept)


# --- check on an incomplete candidate (geoknowledge #21) ---


def test_a_candidate_without_ids_is_checked(knowledge_base):
    candidate = candidate_of(knowledge_base, "estimate_methane_flux")
    candidate.pop("id")
    candidate["parses"][0].pop("id")
    assert asked(check.check(knowledge_base, candidate)) == []


def test_a_missing_requirement_is_asked_not_raised(knowledge_base):
    candidate = candidate_of(knowledge_base, "estimate_methane_flux")
    candidate["question"].pop("requirement")
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert "missing" in kinds


def test_an_empty_parse_is_asked_not_raised(knowledge_base):
    candidate = candidate_of(knowledge_base, "estimate_methane_flux")
    candidate["parses"][0]["clauses"] = []
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert "missing" in kinds


def test_a_cost_symbol_without_a_size_is_asked_once(knowledge_base):
    candidate = candidate_of(knowledge_base, "estimate_methane_flux")
    candidate.pop("sizes")
    outcome = check.check(knowledge_base, candidate)
    sizes = [subject for kind, subject in asked(outcome) if kind == "size"]
    assert sizes
    assert len(sizes) == len(set(sizes))


# --- a budget question waits on a fact only while the fact could help (#24) ---


def test_the_budget_waits_while_a_pending_fact_could_bring_a_method_within_it(
    knowledge_base,
):
    # 0.01 s: RBIG (0.7 s) is over it, the Gaussian estimate (3.5 ms) is not, and the
    # Gaussian one waits on whether the variables are jointly Gaussian.
    candidate = candidate_of(knowledge_base, "shared_information_at_a_mooring")
    candidate["budgets"] = {"time_seconds": 0.01}
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert kinds == ["property"]


def test_a_fact_declared_unknown_is_pending_like_an_absent_one(knowledge_base):
    candidate = candidate_of(knowledge_base, "shared_information_at_a_mooring")
    candidate["budgets"] = {"time_seconds": 0.01}
    candidate["declares"] = {"jointly_gaussian": "unknown"}
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert kinds == ["property"]


def test_every_pending_fact_of_a_method_is_assumed_at_once(knowledge_base):
    # two facts pending for one method: selection names only the first, and the
    # hypothesis must declare both before it rules the method out of the budget
    candidate = candidate_of(knowledge_base, "estimate_methane_flux")
    for fact in ("linear_regime", "background_fraction"):
        candidate["declares"].pop(fact, None)
    candidate["budgets"] = {**candidate["budgets"], "time_seconds": 30}
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert "budget" not in kinds
    assert "property" in kinds


def test_the_facts_assumed_are_those_of_the_mood_the_clause_asks_for(knowledge_base):
    # optimal interpolation has two moods; the interval this map asks for needs the
    # noise as well as the prior covariance, and both are pending
    candidate = candidate_of(knowledge_base, "map_sea_surface_height")
    candidate["parses"] = [p for p in candidate["parses"] if p["id"] == "interpolate"]
    candidate["sizes"] = {**candidate["sizes"], "N": 1000, "M": 100}
    candidate["budgets"] = {"time_seconds": 0.01}
    candidate["declares"] = {"trained_model_available": True}
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert "budget" not in kinds
    assert "property" in kinds


def test_the_budget_is_asked_when_no_answer_to_the_fact_could_meet_it(
    knowledge_base,
):
    # 1 ms: even the Gaussian estimate (3.5 ms) is over it, whatever the answer.
    candidate = candidate_of(knowledge_base, "shared_information_at_a_mooring")
    candidate["budgets"] = {"time_seconds": 0.001}
    kinds = [kind for kind, _ in asked(check.check(knowledge_base, candidate))]
    assert sorted(kinds) == ["budget", "property"]


# --- the validator on malformed entries (geoknowledge #37) ---


def test_a_cost_that_does_not_parse_is_reported_not_raised(knowledge_base):
    broken = copy.deepcopy(knowledge_base)
    sentence = broken["average_basin_column_over_a_decade"]
    parse = sentence["parses"][0]
    name, _ = entries.flatten(parse)[0]
    strategy = next(iter(broken[name]["bindings"]))
    broken[strategy] = {**broken[strategy], "costs": {"time": {"expr": "n *"}}}
    problems = validate._check_lifted_sizes(broken, sentence, parse)
    assert any("does not parse" in problem for problem in problems)


def test_a_binding_to_an_unknown_strategy_is_skipped(knowledge_base):
    broken = copy.deepcopy(knowledge_base)
    sentence = broken["average_basin_column_over_a_decade"]
    parse = sentence["parses"][0]
    name, _ = entries.flatten(parse)[0]
    broken[name] = {**broken[name], "bindings": {"no_such_strategy": {}}}
    assert validate._check_lifted_sizes(broken, sentence, parse) == []


# --- an empty input is infinitely beyond the timed range (geoknowledge #16) ---


def test_a_zero_size_is_beyond_the_range_without_dividing_by_zero():
    timed = {"n": (1000.0, 64000.0)}
    assert evidence.beyond_range(timed, {"n": 0.0}) == {"n": math.inf}


# --- plurals stem to their singular (geoknowledge #27) ---


@pytest.mark.parametrize(
    ("plural", "singular"),
    [("speeds", "speed"), ("mappings", "mapping"), ("eddies", "eddy")],
)
def test_a_plural_stems_as_its_singular(plural, singular):
    assert lookup._stem(plural) == lookup._stem(singular)
