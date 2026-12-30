"""The Lexicon is built from the entries and holds all of them, as four books."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from geokb._src import browse, entries, practice


REPOSITORY = Path(__file__).resolve().parent.parent
COURSES = REPOSITORY / "docs" / "courses"
DESIGN = REPOSITORY / "docs" / "design" / "knowledge_base_notation.md"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


@pytest.fixture(scope="module")
def data(knowledge_base) -> dict:
    return browse.browser_data(knowledge_base, COURSES, design=DESIGN)


def test_every_entry_is_in_the_data(knowledge_base, data):
    assert set(data["entries"]) == set(knowledge_base)
    assert data["progress"]["entries"] == len(knowledge_base)


def test_references_run_both_ways(data):
    for name, record in data["entries"].items():
        if record["part"] == "figure":
            continue  # a method's page shows its figures as pictures instead
        for target in record["points_at"]:
            if target != name:
                assert name in data["entries"][target]["pointed_at_by"], (name, target)


def test_coverage_counts_what_the_entries_carry(knowledge_base, data):
    strategies = entries.by_part(knowledge_base, "strategy")
    hides = data["progress"]["coverage"][0]
    assert hides["label"] == "Say what the name hides"
    assert hides["of"] == len(strategies)
    assert hides["have"] == sum(1 for strategy in strategies if strategy.get("hides"))
    assert hides["have"] + len(hides["missing"]) == hides["of"]


def test_a_sentence_carries_its_verdicts_and_plans(data):
    parse = data["entries"]["estimate_methane_flux"]["parses"][0]
    first = parse["clauses"][0]
    assert first["id"] == "retrieve_column"
    assert {"strategy": "matched_filter", "verdict": "admitted", "reason": ""} in (
        first["verdicts"]
    )
    assert any(plan["feasible"] for plan in parse["plans"])


def test_a_chapter_teaches_a_strategy_and_its_steps(data):
    if not COURSES.is_dir():
        pytest.skip("the course pages are not in this checkout")
    taught = data["entries"]["matched_filter"]["taught_in"]
    assert [chapter["page"] for chapter in taught] == ["course_operators_ch1"]
    assert data["entries"]["sample_mean_covariance"]["taught_in"] == taught


def test_no_courses_teach_nothing(tmp_path):
    assert browse.taught_in(tmp_path / "absent") == {}


def test_the_page_holds_the_data_once(knowledge_base, data):
    page = browse.browser_page(knowledge_base, COURSES, design=DESIGN)
    assert browse.DATA_MARK not in page
    start = page.index("const DATA = ") + len("const DATA = ")
    end = page.index(";\nconst E = DATA.entries")
    # "</" is written "<\/" so that no entry can close the script element
    assert "</" not in page[start:end]
    assert json.loads(page[start:end]) == json.loads(json.dumps(data))


def test_a_method_s_code_is_held_once(knowledge_base, data):
    for strategy in entries.by_part(knowledge_base, "strategy"):
        for cell in data["entries"][strategy["id"]]["rosetta"]["notations"].values():
            # the Rosetta Stone names the entry and the key, and the page looks there
            for name, key in cell["forms"].values():
                assert data["entries"][name]["notations"][key]


def test_a_model_says_its_choices_on_the_page(data):
    sir = data["entries"]["susceptible_infected_recovered_model"]
    assert sir["model"]["card"] == "card.epidemic"
    assert sir["model_slots"]["space"] == "one_box"
    assert data["entries"]["card.epidemic"]["place"] == "population/epidemic"


def test_a_practice_problem_has_its_place(knowledge_base):
    problems = practice.load(REPOSITORY / "kb")
    record = browse.browser_data(knowledge_base, COURSES, practice=problems)
    shown = {problem["id"]: problem for problem in record["practice"]}
    assert len(shown) == len(problems)
    floods = shown["hydrology_flood_frequency"]
    assert floods["place"] == "earth/floods"
    assert "_file" not in floods
    # the ice, the climate and the water in the ground have applications now, so
    # their problems sit in their own folders and carry no `within`; the air has none
    # of its own, so its problems stay with the Earth and say which part they are about
    ice = [each for each in shown.values() if each["id"].startswith("glaciology_")]
    assert {each["place"] for each in ice} == {"earth/ice"}
    pipeline = shown["climate_warming_in_the_pipeline"]
    assert pipeline["place"] == "earth/climate" and "within" not in pipeline
    well = shown["what_a_pumped_well_says_about_the_ground"]
    assert well["place"] == "earth/groundwater" and "within" not in well
    air = [each for each in shown.values() if each.get("within") == "atmosphere"]
    assert {each["place"] for each in air} == {"earth/atmosphere"}


def test_the_page_stays_small_enough_to_open(knowledge_base):
    page = browse.browser_page(knowledge_base, COURSES, design=DESIGN)
    # 7.3 MB on 30 December 2026, 6.5 of them the entries, about 7 kB for a method;
    # past the limit, look for text held twice first
    assert len(page.encode()) < 8_000_000


def test_the_courses_are_counted_in_one_order(knowledge_base, data):
    names = []
    for strategy in entries.by_part(knowledge_base, "strategy"):
        taught = {course["name"] for course in strategy.get("courses", [])}
        names += sorted(taught) or ["none yet"]
    # a set's order changes from one run of Python to the next, and so did the page
    assert list(data["progress"]["courses"]) == list(dict.fromkeys(names))


def test_the_page_is_put_together_from_every_part():
    shell = browse.TEMPLATE.read_text(encoding="utf-8")
    listed = browse.PART_MARK.findall(shell)
    # a file nobody lists would be edited in vain, and one listed twice would clash
    on_disk = sorted(path.name for path in browse.TEMPLATE_PARTS.iterdir())
    assert sorted(listed) == on_disk
    template = browse.page_template()
    assert "/*PART" not in template
    # the script draws the page only after every part has run
    assert listed[-1] == "events.js"
    assert template.count(browse.DATA_MARK) == 1


def test_the_dictionary_board_counts_the_language_only(data):
    # the bench's runs and measurements are claims in the encyclopedia, not bars here
    labels = [line["label"] for line in data["progress"]["coverage"]]
    assert not any(
        "run" in label.lower() or "measured" in label.lower() for label in labels
    )
    assert labels[-1] == "Are attested: used by a sentence or taught"


def test_a_strategy_is_attested_by_the_sentences_that_use_it(data):
    # matched_filter is bound by a clause of both methane sentences
    attested = data["entries"]["matched_filter"]["attested_by"]
    assert {"detect_methane_plume", "estimate_methane_flux"} <= set(attested)


def test_every_declared_cost_is_a_claim_with_its_source(knowledge_base, data):
    declared = [
        (strategy["id"], axis)
        for strategy in entries.by_part(knowledge_base, "strategy")
        for axis in strategy.get("costs", {})
    ]
    found = [
        (c["about"], c["criterion"]) for c in data["claims"] if c["source"] != "bench"
    ]
    assert sorted(found) == sorted(declared)
    bench = [claim for claim in data["claims"] if claim["source"] == "bench"]
    assert bench and all(claim["scenario"] for claim in bench)


def test_the_grammar_counts_what_the_literature_exercises(knowledge_base, data):
    verbs = {verb["id"]: verb for verb in data["grammar"]["verbs"]}
    assert set(verbs) == {v["id"] for v in entries.by_part(knowledge_base, "verb")}
    # a narrower verb hangs under the verb it narrows
    assert "retrieve" in verbs["inversion"]["narrower"]
    exercised = {line["label"]: line for line in data["grammar"]["exercised"]}
    used = exercised["Verbs in use"]
    # retrieve is used by the methane sentences, and so is the core verb it narrows
    assert "retrieve" not in used["missing"]
    assert "inversion" not in used["missing"]


def test_the_links_are_counted_by_status(knowledge_base):
    record = browse.progress(knowledge_base, {})
    links = entries.by_part(knowledge_base, "implementation")
    # the readings of the sentences once took this name over
    assert sum(record["links"]["status"].values()) == len(links)
    assert set(record["links"]["status"]) <= {"read", "run", "not_found"}


def test_a_symbolised_strategy_carries_its_symbols_to_the_page(knowledge_base, data):
    matched = data["entries"]["matched_filter"]["symbols"]
    roles = [row["role"] for row in matched["rows"]]
    # what comes in, what is made inside, what comes out; then symbols with no role
    assert roles == ["input", "external", "estimated", "estimated", "output", ""]
    assert matched["contract"][0] == {
        "side": "inputs",
        "name": "samples",
        "type": 'Float[Array, "obs channel"]',
        "units": "{signal}",
        "symbol": "\\mat{Y}",
        "role": "input",
    }
    assert matched["code"][:2] == ["jax", "rust"]
    grouped = data["entries"]["group_by_aggregate"]["symbols"]
    assert [item["name"] for item in grouped["contract"]] == ["rows", "groups"]
    assert grouped["code"][:2] == ["duckdb", "polars"]
    # every strategy is symbolised now; an entry of another part carries no symbols
    strategies = {e["id"] for e in entries.by_part(knowledge_base, "strategy")}
    assert [name for name in strategies if "symbols" not in data["entries"][name]] == []
    assert "symbols" not in data["entries"]["dim.cell"]


def test_the_page_draws_the_roles_and_the_code_tabs():
    page = browse.page_template()
    assert "function viewSymbols(entry)" in page
    assert "function viewCodeTabs(entry)" in page
    # .stack sets display: flex, which would otherwise win over [hidden]
    assert ".codetabs [data-panel][hidden] { display: none; }" in page
    # one dark colour for each role, so the maths stays readable on a dark page
    assert page.count("--r-in: #6cb6ff") == 2


def test_the_dictionary_has_a_notation_view(knowledge_base, data):
    symbols = [key for key in knowledge_base if key.startswith("sym.")]
    notation = data["notation"]
    # every symbol once, in the order the Notation page lists them
    assert sorted(notation["order"]) == sorted(symbols)
    assert notation["decisions"]
    assert all(row["number"].startswith("N") for row in notation["decisions"])
    page = browse.page_template()
    assert "function viewNotation()" in page
    assert "function viewSymbol(entry)" in page
