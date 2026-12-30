"""A sentence may name the activity it serves, and only a word of the closed list.

The tag says what a stored question asks of a system. It is optional and never guessed,
so these tests check what is stored, not what a script thinks a question is about.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import activities, browse, entries, validate
from tests.helpers import clause_verdicts, first_feasible


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


@pytest.mark.parametrize(
    ("said", "expected"),
    [
        ({}, None),
        ({"activity": "monitoring"}, None),
        ({"activity": "attribution", "attribution": "intervention"}, None),
        ({"activity": "watching"}, "unknown activity 'watching'"),
        ({"activity": "attribution"}, "attribution is None"),
        ({"activity": "attribution", "attribution": "luck"}, "attribution is 'luck'"),
        ({"activity": "analysis", "attribution": "source"}, "only an attribution"),
        ({"attribution": "source"}, "unknown activity None"),
    ],
)
def test_the_word_is_checked_and_never_chosen(knowledge_base, said, expected):
    stored = knowledge_base["how_many_ill_next_week"]
    sentence = {k: v for k, v in stored.items() if k not in ("activity", "attribution")}
    problems = validate.sentence_problems(knowledge_base, sentence | said)
    if expected is None:
        assert problems == []
    else:
        assert len(problems) == 1
        assert expected in problems[0]


def test_the_page_lists_the_activities_and_their_sentences(knowledge_base):
    data = browse.browser_data(knowledge_base, REPOSITORY / "docs" / "courses")
    assert data["activities"] == [
        "activity.discovery",
        "activity.monitoring",
        "activity.attribution",
        "activity.analysis",
    ]
    asked = data["entries"]["activity.monitoring"]["pointed_at_by"]
    assert "how_many_ill_next_week" in asked


def test_every_activity_says_what_to_check_before_believing_an_answer(knowledge_base):
    found = entries.by_part(knowledge_base, "activity")
    assert {entry["id"] for entry in found} == {
        "activity.discovery",
        "activity.monitoring",
        "activity.attribution",
        "activity.analysis",
    }
    for entry in found:
        for field in activities.FIELDS:
            assert entry[field].strip(), (entry["id"], field)


def test_each_activity_is_asked_of_more_than_one_system(knowledge_base):
    # An activity asked nowhere, or in one system alone, is a gap: nothing would show
    # whether the kind of question travels.
    asked = activities.asked(knowledge_base)
    assert set(asked) == {"discovery", "monitoring", "attribution", "analysis"}
    for name, systems in asked.items():
        assert systems, name
    # Discovery is the one still asked of the Earth alone, which the plan leaves open.
    narrow = [name for name, systems in asked.items() if len(systems) == 1]
    assert narrow == ["discovery"]


def test_the_tag_is_never_guessed(knowledge_base):
    # Most stored questions are a step, a check of our own tools, or a choice of what to
    # do, and none of those asks anything of the world, so none carries a tag.
    untagged = activities.untagged(knowledge_base)
    tagged = [
        sentence
        for sentence in entries.by_part(knowledge_base, "sentence")
        if sentence.get("activity") is not None
    ]
    assert len(untagged) > len(tagged)
    for sentence in untagged:
        assert "attribution" not in sentence


def test_an_attribution_says_which_of_the_three_questions_it_asks(knowledge_base):
    kinds = activities.attributions(knowledge_base)
    assert set(kinds) == set(activities.KINDS)
    for name, asked in kinds.items():
        assert asked, name
    # The notices and the wage rise are the two interventions: both ask whether an
    # action worked, and both compare with the places the action never reached.
    assert kinds["intervention"] == [
        "did_the_notices_shorten_the_leaks",
        "how_many_jobs_did_the_wage_rise_cost",
    ]


def test_the_notices_question_reuses_the_method_written_for_a_wage_rise(
    knowledge_base,
):
    sentence = knowledge_base["did_the_notices_shorten_the_leaks"]
    assert sentence["activity"] == "attribution"
    assert sentence["attribution"] == "intervention"
    # One method is feasible, and it is the universal one, reached untouched: the only
    # difference from the economy's binding is the unit axis and what the value means.
    assert first_feasible(knowledge_base, sentence) == ("difference_in_differences",)
    verdicts = clause_verdicts(
        knowledge_base, sentence, "plume_share_either_side_of_the_notices"
    )
    admitted = [name for name, verdict in verdicts.items() if verdict == "admitted"]
    assert admitted == ["difference_in_differences"]
    clause = knowledge_base["plume_share_either_side_of_the_notices"]
    binding = clause["bindings"]["difference_in_differences"]
    assert binding["dims"] == {"period": ["time"], "unit": ["source"]}


def test_a_notice_that_changes_nothing_reads_as_nothing(knowledge_base):
    # Both groups drift the same way, which is what the comparison group is for: the
    # share seen falls everywhere by a tenth, and the answer is zero, not minus a tenth.
    share = np.array([[0.5, 0.5, 0.4, 0.4], [0.4, 0.4, 0.3, 0.3]])
    after = np.array([False, True])
    reached = np.array([True, True, False, False])
    effect, _ = _two_differences(share, reached, after)
    assert effect == pytest.approx(0.0)


def test_the_notices_are_sent_where_a_plume_was_just_seen(knowledge_base):
    # The residue the question names, as numbers: pick the facilities to write to by the
    # month a plume was seen at them, and a record where nothing at all happens still
    # reads as the notices helping, because what goes up comes back down.
    generator = np.random.default_rng(11)
    share = generator.binomial(10, 0.4, size=(2, 400)) / 10.0
    # written to where the first month was unusually bad, which is how a campaign runs
    reached = share[0] >= 0.6
    effect, spread = _two_differences(share, reached, np.array([False, True]))
    assert effect < -0.1
    assert abs(effect) > 2.0 * spread


def _two_differences(values, reached, after):
    """The numpy notation of difference_in_differences, as the entry writes it."""
    change = values[after].mean(axis=0) - values[~after].mean(axis=0)
    one, nil = change[reached], change[~reached]
    effect = one.mean() - nil.mean()
    spread = np.sqrt(one.var(ddof=1) / one.size + nil.var(ddof=1) / nil.size)
    return effect, spread
