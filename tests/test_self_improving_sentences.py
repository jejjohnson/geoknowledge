"""The sentences of docs/background/self_improving_filter.md: learning the noise from
the misfits, and choosing where to look next."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries, validate
from tests.helpers import feasible_plans


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "learn_the_noise_of_an_ocean_section": ("noise_from_misfits",),
    "choose_the_next_boxes_to_visit": ("visits_that_shrink_the_error",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


@pytest.mark.parametrize("name", PLANS)
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert feasible_plans(knowledge_base, sentence) == [PLANS[name]]


@pytest.mark.parametrize("name", PLANS)
def test_each_method_says_whether_geobench_has_tested_it(knowledge_base, name):
    # The note goes from the method and the sentence once a scenario exercises it.
    (method,) = PLANS[name]
    untested = "exercised_in" not in knowledge_base[method]
    assert ("Not yet tested in GeoBench" in knowledge_base[method]["hides"]) == untested
    assert ("not_tested_in_geobench" in knowledge_base[name]["residue"]) == untested


def test_the_visits_go_where_the_error_drops_the_most(knowledge_base):
    # Cell 0 has the largest variance, and cells 2 and 3 share one error: reading either
    # takes 2 · 4² / (4 + 1) = 6.4 off the total, against 5² / (5 + 1) = 4.2 for cell 0.
    # Once cell 2 is read, 3 has little left to give and cell 0 is next.
    covariance = np.diag([5.0, 1.0, 4.0, 4.0])
    covariance[2, 3] = covariance[3, 2] = 4.0
    code = knowledge_base["visits_that_shrink_the_error"]["notations"]["numpy"]
    for visits, expected in ((1, [2]), (2, [0, 2])):
        names = {
            "np": np,
            "covariance": covariance,
            "visits": visits,
            "noise_variance": 1.0,
        }
        exec(code, names)
        assert np.flatnonzero(names["chosen"]).tolist() == expected
