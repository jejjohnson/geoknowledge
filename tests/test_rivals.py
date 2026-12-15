"""The unseparated rivals view, checked against the Thesaurus and against F6 (#41)."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import entries, rivals, thesaurus


ROOT = Path(__file__).resolve().parent.parent / "kb"
RIVALS = Path(__file__).with_name("unseparated_rivals.yaml")


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.fixture(scope="module")
def found(knowledge_base):
    return rivals.unseparated_rivals(knowledge_base)


def _pairs(found):
    return {(pair.first, pair.second) for pair in found}


def test_every_pair_is_unseparated_in_the_thesaurus(knowledge_base, found):
    assert _pairs(found) <= set(thesaurus.unseparated(knowledge_base))


def test_every_pair_has_a_candidate_or_fields_to_name(found):
    for pair in found:
        assert pair.similar or pair.own_words or pair.to_name, pair


def test_a_filed_pair_is_listed_unless_a_tolerance_separates_it(knowledge_base, found):
    # the filed pairs that need a property or a quality are what the view is for;
    # where their declared accuracies differ, a sentence's tolerance already decides
    filed = yaml.safe_load(RIVALS.read_text())
    for first, second in (tuple(sorted(pair)) for pair in filed["to_separate"]):
        told = rivals.tolerance_separates(knowledge_base[first], knowledge_base[second])
        assert ((first, second) in _pairs(found)) is not told, (first, second)
    # first order against fourth: the tolerance picks Runge-Kutta for a small error
    assert ("explicit_euler_step", "runge_kutta_step") not in _pairs(found)
    assert ("gev_return_period", "gpd_poisson_return_period") in _pairs(found)


def test_a_pair_a_quality_budget_separates_is_not_listed(found):
    # F6 (#41): sensitivity and approximation, declared differently on each side
    assert ("connected_excess_test", "peak_exceedance_test") not in _pairs(found)
    assert ("posterior_sampling", "variational_inference") not in _pairs(found)


def test_a_pair_a_precondition_separates_is_not_listed(found):
    assert ("cohens_kappa", "percent_agreement") not in _pairs(found)
    assert ("tikhonov_regularisation", "truncated_svd_solve") not in _pairs(found)


def test_the_pairs_of_f6_were_listed_before_it(knowledge_base):
    # undo F6: no sensitivity, no approximation, no spectral gap on the truncation
    before = copy.deepcopy(knowledge_base)
    for name in ("connected_excess_test", "peak_exceedance_test"):
        del before[name]["costs"]["sensitivity"]
    for name in ("posterior_sampling", "variational_inference"):
        del before[name]["costs"]["approximation"]
    for mood in before["truncated_svd_solve"]["satisfies"]:
        mood.get("preconditions", {}).pop("spectral_gap", None)
    listed = _pairs(rivals.unseparated_rivals(before))
    assert {
        ("connected_excess_test", "peak_exceedance_test"),
        ("posterior_sampling", "variational_inference"),
        ("tikhonov_regularisation", "truncated_svd_solve"),
    } <= listed
    # and each is offered the word that separates it today
    found = {(p.first, p.second): p for p in rivals.unseparated_rivals(before)}
    detection = found[("connected_excess_test", "peak_exceedance_test")]
    assert detection.similar or detection.own_words


def test_a_pair_with_nothing_to_offer_lists_what_differs(found):
    # GEV against Poisson-GPD return periods: nothing in the vocabulary yet
    pair = next(p for p in found if p.first == "gev_return_period")
    assert not pair.similar and not pair.own_words
    assert set(pair.to_name) >= {"hides"}
