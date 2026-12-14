"""The sentences read from the body of work (docs/design/knowledge_base_body_of_work.md):
a retrieval with known input noise, a coordinate network, the resolution of a map and
the information between two blocks of variables."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "sst_from_iasi_with_input_noise": ("error_propagated_gaussian_process",),
    "neural_field_of_gulf_stream_sla": ("sine_activated_neural_field",),
    "effective_resolution_of_sla_maps": ("effective_resolution_from_spectra",),
    "what_the_land_tells_the_heat": ("rbig_mutual_information",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _feasible(knowledge_base, sentence) -> list[tuple[str, ...]]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return [plan.strategies for plan in plans if plan.feasible]


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert _feasible(knowledge_base, sentence)[0] == PLANS[name]


def test_negligible_input_noise_admits_the_plain_regression(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["sst_from_iasi_with_input_noise"])
    sentence["declares"]["input_noise_negligible"] = True
    assert ("gaussian_process_regression",) in _feasible(knowledge_base, sentence)


def test_noise_known_but_curved_function_admits_neither(knowledge_base):
    # The first-order term is wrong where the function curves within the noise, and the
    # plain regression ignores the noise: no plan is left.
    sentence = copy.deepcopy(knowledge_base["sst_from_iasi_with_input_noise"])
    sentence["declares"]["locally_linear_at_noise_scale"] = False
    assert _feasible(knowledge_base, sentence) == []


def test_jointly_gaussian_blocks_admit_the_closed_form(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["what_the_land_tells_the_heat"])
    sentence["declares"]["jointly_gaussian"] = True
    assert ("gaussian_mutual_information",) in _feasible(knowledge_base, sentence)
