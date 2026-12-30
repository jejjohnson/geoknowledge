"""The links between systems: the first one, what each kind must say, and the cheap half
of the observability check.

A link sits outside the two systems it joins, so it is the one entry that may name two
of them. Nothing may name a link back, which is what keeps a system standing when a
link is deleted.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, links


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def watcher_and_watched() -> entries.KnowledgeBase:
    """Two small cards to try a link against, with one state nothing carries."""
    return {
        "card.watcher": {
            "id": "card.watcher",
            "part": "card",
            "_file": "domain/observing/watcher/card.yaml",
            "state": {"where_it_points": {"what": "its angle", "units": "rad"}},
            "rates": {},
            "decision": {
                "where_to_look": {"what": "where to point it next", "touches": "state"}
            },
        },
        "card.sea": {
            "id": "card.sea",
            "part": "card",
            "_file": "domain/earth/sea/card.yaml",
            "state": {
                "warmth": {"what": "the heat of the top", "units": "degC"},
                "salt": {"what": "how salty", "units": "1"},
                "deep_warmth": {"what": "the heat far below", "units": "degC"},
            },
            "rates": {
                "carried": {"what": "the water moves", "changes": ["warmth", "salt"]}
            },
        },
    }


def watching_link() -> entries.Entry:
    return {
        "id": "link.watcher_observes_sea",
        "layer": "links",
        "part": "link",
        "kind": "observes",
        "from": "observing/watcher",
        "to": "earth/sea",
        "summary": "it reads the top of the sea",
        "of": ["warmth"],
        "sees": "the top of the water",
        "misses": "everything below it",
        "sample": {"size": 1000.0, "units": "m"},
        "delay": {"size": 10800.0, "units": "s"},
        "noise": {"size": 0.3, "units": "degC"},
    }


def test_the_first_link_joins_the_satellite_and_the_ocean(knowledge_base):
    link = knowledge_base["link.satellite_observes_ocean"]
    assert link["kind"] == "observes"
    assert links.card_of(knowledge_base, link["from"])["id"] == "card.satellite"
    assert links.card_of(knowledge_base, link["to"])["id"] == "card.ocean"
    # it reads a state the ocean's card follows, in the units that card gives
    assert link["of"] == ["temperature"]
    assert (
        link["noise"]["units"]
        == knowledge_base["card.ocean"]["state"]["temperature"]["units"]
    )


def test_every_link_passes_its_own_check(knowledge_base):
    for link in entries.by_part(knowledge_base, "link"):
        assert links.check(knowledge_base, link) == [], link["id"]


def test_no_card_law_or_method_names_a_link(knowledge_base):
    assert links.check_nothing_names_a_link(knowledge_base) == []


def test_a_link_may_name_two_systems_where_a_card_may_not(knowledge_base):
    # the rule that holds the tree together: a system never builds on another system,
    # and a link is how two of them meet
    link = knowledge_base["link.satellite_observes_ocean"]
    ocean = knowledge_base["card.ocean"]
    satellite = knowledge_base["card.satellite"]
    assert entries.may_build_on(knowledge_base, link, ocean)
    assert entries.may_build_on(knowledge_base, link, satellite)
    assert not entries.may_build_on(knowledge_base, satellite, ocean)


def test_each_kind_of_link_has_its_entry_in_the_core_list(knowledge_base):
    kinds = {kind["id"] for kind in entries.by_part(knowledge_base, "link_kind")}
    assert kinds == {f"link_kind.{name}" for name in links.KINDS}


def test_a_watched_state_the_card_does_not_follow_is_caught():
    found = links.check(watcher_and_watched(), {**watching_link(), "of": ["sea_level"]})
    assert found == ["link.watcher_observes_sea: card.sea follows no sea_level"]


def test_noise_in_other_units_than_the_state_is_caught():
    link = {**watching_link(), "noise": {"size": 0.3, "units": "K"}}
    found = links.check(watcher_and_watched(), link)
    assert found == ["link.watcher_observes_sea: the noise is in K and warmth in degC"]


def test_a_missing_end_and_a_missing_field_are_caught():
    kb = watcher_and_watched()
    assert links.check(kb, {**watching_link(), "to": "earth/lake"}) == [
        "link.watcher_observes_sea: no card at earth/lake"
    ]
    thin = {key: value for key, value in watching_link().items() if key != "misses"}
    assert links.check(kb, thin) == [
        "link.watcher_observes_sea: an observes link says its misses"
    ]


def test_a_sample_delay_or_noise_without_a_number_is_caught():
    link = {**watching_link(), "delay": {"size": "three hours", "units": "s"}}
    assert links.check(watcher_and_watched(), link) == [
        "link.watcher_observes_sea: the delay needs a number"
    ]


def test_an_exchange_names_the_same_quantity_on_both_sides():
    kb = watcher_and_watched()
    exchange = {
        "id": "link.sea_exchanges_with_watcher",
        "part": "link",
        "kind": "exchanges_with",
        "from": "earth/sea",
        "to": "observing/watcher",
        "summary": "heat crosses",
        "crosses": "warmth",
        "units": "W m-2",
        "positive": "into the watcher",
    }
    # the watcher neither holds warmth nor changes it, so the pair does not match
    found = links.check(kb, exchange)
    assert found == [
        "link.sea_exchanges_with_watcher: card.watcher neither holds nor changes warmth"
    ]


def test_an_action_names_a_lever_of_the_one_who_acts():
    kb = watcher_and_watched()
    acting = {
        "id": "link.watcher_acts_on_sea",
        "part": "link",
        "kind": "acts_on",
        "from": "observing/watcher",
        "to": "earth/sea",
        "summary": "it stirs the sea, somehow",
        "lever": "where_to_go",
        "changes": "warmth",
    }
    assert links.check(kb, acting) == [
        "link.watcher_acts_on_sea: card.watcher has no lever where_to_go"
    ]
    kept = {**acting, "lever": "where_to_look", "changes": "the_tide"}
    assert links.check(kb, kept) == [
        "link.watcher_acts_on_sea: card.sea has no the_tide to change"
    ]


def test_a_state_no_rate_carries_is_hidden_from_what_is_seen():
    seen, hidden = links.reaches(watcher_and_watched(), watching_link())
    # one rate changes the warmth and the salt together, so one reaches the other
    assert seen == {"warmth", "salt"}
    # nothing carries the heat far below to anything the link reads
    assert hidden == {"deep_warmth"}


def test_the_ocean_hides_nothing_from_the_satellite_in_words_alone(knowledge_base):
    # The cheap step can only say no. Every state of the ocean's card shares a rate
    # with the temperature, so the words hide none of them; whether the data can really
    # tell them apart needs the model run, which happens in the bench and not here.
    link = knowledge_base["link.satellite_observes_ocean"]
    seen, hidden = links.reaches(knowledge_base, link)
    assert hidden == set()
    assert seen == set(knowledge_base["card.ocean"]["state"])


def test_the_reach_of_a_link_that_watches_nothing_is_empty():
    acting = {
        "id": "link.watcher_acts_on_sea",
        "part": "link",
        "kind": "acts_on",
        "from": "observing/watcher",
        "to": "earth/sea",
        "lever": "where_to_look",
        "changes": "warmth",
    }
    assert links.reaches(watcher_and_watched(), acting) == (set(), set())
