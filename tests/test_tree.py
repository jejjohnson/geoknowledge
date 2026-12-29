"""The Lexicon's tree offers each reader what the validator lets them build on."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import browse, entries, tree


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


@pytest.fixture(scope="module")
def drawn(knowledge_base) -> dict:
    return tree.tree(knowledge_base)


def test_a_place_reads_what_the_validator_lets_it_build_on(knowledge_base, drawn):
    """Every method, against every application: one rule, never two."""
    for system in drawn["systems"]:
        for application in system["applications"]:
            asking = {
                "layer": "domain",
                "_file": f"domain/{application['place']}/sentences.yaml",
            }
            for method in entries.by_part(knowledge_base, "strategy"):
                offered = (
                    tree.place(knowledge_base, method)
                    in drawn["reads"][application["place"]]
                )
                allowed = entries.may_build_on(knowledge_base, asking, method)
                assert offered == allowed, (application["place"], method["id"])


def test_the_sea_is_not_offered_the_epidemic(knowledge_base, drawn):
    epidemic = {
        entry["id"]
        for entry in entries.by_part(knowledge_base, "strategy")
        if tree.place(knowledge_base, entry) == "population/epidemic"
    }
    assert epidemic
    assert "population/epidemic" not in drawn["reads"]["earth/ocean"]
    assert "earth" in drawn["reads"]["earth/ocean"]
    assert "rule.computation" in drawn["reads"]["earth/ocean"]


def test_a_system_reads_what_its_applications_do(drawn):
    for system in drawn["systems"]:
        for application in system["applications"]:
            own = set(drawn["reads"][application["place"]])
            assert own <= set(drawn["reads"][system["place"]])


def test_every_entry_can_be_read_from_somewhere(knowledge_base, drawn):
    """No entry is left out of every place, which would hide it from the chooser."""
    seen = {""}.union(*drawn["reads"].values())
    for entry in knowledge_base.values():
        assert tree.place(knowledge_base, entry) in seen, entry["id"]


def test_the_page_has_the_chooser():
    page = browse.page_template()
    assert '<select id="at"' in page
    assert "?in=" in page


def test_a_system_on_the_map_is_not_also_planned(drawn):
    """A system that has entries leaves the list of those that wait for one."""
    script = (browse.TEMPLATE_PARTS / "places.js").read_text(encoding="utf-8")
    planned = script.split("const PLANNED = ", 1)[1].split("\n", 1)[0].lower()
    for system in drawn["systems"]:
        assert f'["{system["place"].replace("_", " ")}"' not in planned
