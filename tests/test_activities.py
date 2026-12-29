"""A sentence may name the activity it serves, and only a word of the closed list."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import browse, entries, validate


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
