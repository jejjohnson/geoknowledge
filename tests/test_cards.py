"""The cards: what each application follows, sees and can decide."""

from __future__ import annotations

import copy
import subprocess
from pathlib import Path

import pytest

from geokb._src import cards, entries


ROOT = Path(__file__).resolve().parents[1]
# The applications that still have no card. This list only shrinks.
WITHOUT_A_CARD = {"catalogue", "extremes", "floods", "geoapps", "methane"}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


@pytest.fixture
def epidemic(knowledge_base) -> entries.Entry:
    """The epidemic's card, to be broken in one way per test."""
    return copy.deepcopy(knowledge_base["card.epidemic"])


def test_every_other_application_has_a_card(knowledge_base):
    applications = {
        name
        for system in entries.by_part(knowledge_base, "system")
        for name in system["applications"]
    }
    carded = {entries.home(card)[1] for card in entries.by_part(knowledge_base, "card")}
    assert applications - carded == WITHOUT_A_CARD


def test_the_cards_hold_together(knowledge_base):
    for card in entries.by_part(knowledge_base, "card"):
        assert cards.check(knowledge_base, card) == []


def test_no_data_file_is_kept_here():
    """Data stays with its owner, so what a card may use is a link, never a copy."""
    data = {".csv", ".nc", ".parquet", ".zarr", ".h5", ".hdf5", ".xlsx", ".npy", ".npz"}
    listed = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    kept = [name for name in listed.stdout.splitlines() if Path(name).suffix in data]
    assert kept == []


def test_what_a_lever_touches_is_a_step_of_the_decision_ladder(knowledge_base):
    ladder = knowledge_base["decision_action"]["ladder"]
    assert set(cards.TOUCHES.values()) == set(ladder)


@pytest.mark.parametrize(
    ("path", "value", "complaint"),
    [
        (("balance",), "", "no balance"),
        (("id",), "card.flu", "a card is card.<application>"),
        (("state", "ill", "units"), None, "ill does not say 'units'"),
        (("rates", "infection", "changes"), ["sick"], "changes 'sick'"),
        (("rates", "infection", "loop"), "round", "unknown loop 'round'"),
        (("observation", "reported_ill", "of"), ["sick"], "sees 'sick'"),
        (("observation", "reported_ill", "may_use"), None, "does not say 'may_use'"),
        (("observation", "reported_ill", "may_use"), "maybe", "unknown may_use"),
        (("observation", "reported_ill", "may_use"), "open", "does not link its terms"),
        (
            ("observation", "reported_ill", "about_people"),
            "some",
            "about_people 'some'",
        ),
        (("decision", "stay_home", "harm"), None, "does not say 'harm'"),
        (("decision", "stay_home", "goal"), None, "does not say 'goal'"),
        (("decision", "stay_home", "touches"), "luck", "not one of the four"),
        (("decision", "stay_home", "which"), ["mixing"], "touches 'mixing'"),
        (("decision", "stay_home", "which"), None, "does not say 'which'"),
        (("decision", "stay_home", "asked_in"), [], "no lever is asked_in it"),
        (("scale", "size"), ["one town"], "no smallest and largest size"),
    ],
)
def test_a_broken_card_is_reported(knowledge_base, epidemic, path, value, complaint):
    *parents, key = path
    part = epidemic
    for parent in parents:
        part = part[parent]
    if value is None:
        del part[key]
    else:
        part[key] = value
    found = cards.check(knowledge_base, epidemic)
    assert len(found) == 1
    assert complaint in found[0]


def test_an_application_may_have_nothing_to_decide(epidemic):
    assert cards.check({}, {**epidemic, "decision": {}}) == []
