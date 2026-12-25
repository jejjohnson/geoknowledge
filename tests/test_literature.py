"""The literature pages: written from the entries, current, and drawing each parse."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, literature


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def bench() -> dict[str, entries.Entry]:
    return evidence.load(ROOT / "evidence")


@pytest.fixture(scope="module")
def written(knowledge_base, bench) -> dict[str, str]:
    return literature.pages(knowledge_base, bench)


def test_the_literature_on_disk_is_current(written):
    stale = [
        name
        for name, text in written.items()
        if not (ROOT / "docs/design" / name).exists()
        or (ROOT / "docs/design" / name).read_text(encoding="utf-8") != text
    ]
    assert not stale, f"run python -m geokb sentences; stale: {stale[:5]}"


def test_no_parse_fragment_outlives_its_sentence(written):
    on_disk = {
        f"sentences/parses/{path.name}"
        for path in (ROOT / "docs/design/sentences/parses").glob("*.md")
    }
    assert on_disk <= set(written)


def test_every_sentence_is_on_its_application_page(knowledge_base, written):
    for sentence in entries.by_part(knowledge_base, "sentence"):
        app = entries.application(sentence)
        assert app in literature.APPLICATIONS, sentence["id"]
        page = written[f"sentences/{app}.md"]
        assert f"parses/{sentence['id']}.md" in page


def test_a_sentence_links_the_pages_that_explain_it(knowledge_base, written):
    linked = [
        sentence
        for sentence in entries.by_part(knowledge_base, "sentence")
        if "read_more" in sentence
    ]
    assert linked
    for sentence in linked:
        page = written[f"sentences/{entries.application(sentence)}.md"]
        label = f"(sentence-{sentence['id'].replace('_', '-')})="
        section = page.split(label)[1].split("\n(sentence-")[0]
        for target in sentence["read_more"]:
            assert target["url"].startswith("https://")
            assert f"[{target['title']}]({target['url']})" in section


def test_the_flux_parse_draws_its_four_clauses_in_order(written):
    figure = written["sentences/parses/estimate_methane_flux.md"]
    order = ["retrieve column", "convert column units", "mask plume", "quantify flux"]
    places = [figure.index(f'<span class="gs-name">{name}</span>') for name in order]
    assert places == sorted(places)
    assert "retrieve_column → matched_filter" in figure
    assert "kg m-2" in figure


def test_a_phrase_tags_the_clauses_it_repeats(written):
    figure = written["sentences/parses/find_heatwave_events.md"]
    assert "by calendar day" in figure
    assert "by event" in figure


def test_two_readings_stand_side_by_side(knowledge_base, written):
    sentence = knowledge_base["estimate_heat_return_period"]
    accepted = [p for p in sentence["parses"] if p["status"] == "accepted"]
    assert len(accepted) == 2
    figure = written["sentences/parses/estimate_heat_return_period.md"]
    assert "gs-kb-cols" in figure


def test_a_rejected_reading_keeps_its_reason(written):
    page = written["sentences/methane.md"]
    assert "A reading kept as rejected, `retrieve_mask_quantify`" in page


def test_the_index_counts_every_sentence(knowledge_base, written):
    total = len(entries.by_part(knowledge_base, "sentence"))
    assert f"{total} sentences" in written["knowledge_base_sentences.md"]


def test_the_chosen_plan_keeps_its_caveats(knowledge_base, bench, written):
    _, plans = literature.best_plans(
        knowledge_base, knowledge_base["estimate_methane_flux"], bench
    )
    best = next(plan for plan in plans if plan.feasible)
    assert best.caveats
    page = written["sentences/methane.md"]
    for caveat in best.caveats:
        assert " ".join(str(caveat).split()) in page
