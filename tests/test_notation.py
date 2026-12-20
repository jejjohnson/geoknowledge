"""The Notation page and the agents' index: written from the symbol entries, current,
and the lookup finds a symbol by its letter, by a letter papers use, and by words."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, notation


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def written(knowledge_base) -> dict[str, str]:
    return notation.pages(knowledge_base)


def test_the_page_and_the_index_on_disk_are_current(written):
    stale = [
        name
        for name, text in written.items()
        if not (ROOT / "docs/design" / name).exists()
        or (ROOT / "docs/design" / name).read_text(encoding="utf-8") != text
    ]
    assert not stale, f"run python -m geokb notation; stale: {stale}"


def test_the_page_is_in_the_table_of_contents():
    assert "file: docs/design/notation.md" in (ROOT / "myst.yml").read_text()


def test_every_symbol_has_one_row_of_the_index(knowledge_base, written):
    lines = written[notation.INDEX].splitlines()
    assert lines[0].split("\t") == list(notation.INDEX_FIELDS)
    rows = [line.split("\t") for line in lines[1:]]
    assert all(len(row) == len(notation.INDEX_FIELDS) for row in rows)
    ids = [row[0] for row in rows]
    symbols = [entry["id"] for entry in entries.by_part(knowledge_base, "symbol")]
    assert sorted(ids) == sorted(symbols)


def test_every_symbol_is_on_the_page_under_its_topic(knowledge_base, written):
    text = written[notation.PAGE]
    for entry in entries.by_part(knowledge_base, "symbol"):
        assert f"``{entry['macro']}``".replace("|", "\\|") in text, entry["id"]
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    titles = [notation.TOPIC_TITLES[topic][0] for topic in notation.TOPICS]
    assert headings == [f"## {title}" for title in titles]


def test_roles_are_chunked_in_the_order_of_the_groups(knowledge_base, written):
    text = written[notation.PAGE]
    roles = text.split("## Roles", 1)[1].split("\n## ", 1)[0]
    headings = [line[4:] for line in roles.splitlines() if line.startswith("### ")]
    groups = [
        g
        for g in notation.GROUPS
        if any(e.get("group") == g for e in entries.by_part(knowledge_base, "symbol"))
    ]
    assert headings == [notation.GROUP_TITLES[g][0] for g in groups]
    order = [e["id"] for e in notation.symbols(knowledge_base) if e["topic"] == "roles"]
    assert order.index("sym.coord_space") < order.index("sym.field")
    assert order.index("sym.domain_space") < order.index("sym.input_field")
    assert order.index("sym.input_field") < order.index("sym.state")


def test_every_topic_has_a_title():
    from geokb._src.house_notation import TOPICS

    assert set(notation.TOPIC_TITLES) == set(TOPICS)


def _first(knowledge_base, query: str) -> str:
    hits = notation.lookup(knowledge_base, query)
    assert hits, query
    return hits[0].entry["id"]


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("a", "sym.unit_absorption"),
        ("Σ_x", "sym.prior_cov"),
        ("\\gmat{\\Sigma}_x", "sym.prior_cov"),
        ("kappa", "sym.wavenumber"),
        ("κ", "sym.wavenumber"),
        ("c_infl", "sym.inflation"),
        ("unit absorption", "sym.unit_absorption"),
        ("condition number", "sym.wavenumber"),
        ("plume length", "sym.plume_length"),
        ("num_steps", "sym.size.t"),
        ("Ω_x", "sym.field"),
        ("Π_{y←x}", "sym.transfer_operator"),
        ("ODESolve", "sym.ode_solve"),
        ("PDESolve", "sym.pde_solve"),
        ("SDESolve", "sym.sde_solve"),
        (r"\Pi_{y \leftarrow x}", "sym.transfer_operator"),
        (r"\Omega_x", "sym.field"),
        (r"\mathcal{T}_y", "sym.obs_field"),
        ("𝒫_x", "sym.field"),
        (r"\mathcal{P}_x", "sym.field"),
        ("Ω_u", "sym.input_field"),
        ("𝒮_y", "sym.obs_field"),
        ("Ω", "sym.domain_space"),
    ],
)
def test_lookup_finds_a_symbol_by_its_letter_or_its_words(
    knowledge_base, query, expected
):
    assert _first(knowledge_base, query) == expected


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("B", "sym.prior_cov"),
        ("Q_c", "sym.linear_sde"),
        ("m(x)", "sym.gaussian_process"),
    ],
)
def test_lookup_finds_a_symbol_by_the_letter_papers_use(
    knowledge_base, query, expected
):
    hits = notation.lookup(knowledge_base, query)
    assert hits[0].entry["id"] == expected
    assert "papers write it" in hits[0].why


def test_a_letter_of_its_own_beats_a_letter_papers_use(knowledge_base):
    ids = [hit.entry["id"] for hit in notation.lookup(knowledge_base, "t")]
    assert ids[0] == "sym.time"
    assert "sym.unit_absorption" in ids  # Thompson's and Foote's t


def test_a_form_inside_brackets_is_not_a_letter_of_its_own(knowledge_base):
    hits = notation.lookup(knowledge_base, "t", limit=20)
    assert "sym.score" not in [hit.entry["id"] for hit in hits]


def test_lookup_is_empty_for_a_letter_nobody_writes(knowledge_base):
    assert notation.lookup(knowledge_base, "qqqq") == []


def test_describe_gives_the_forms_an_agent_needs(knowledge_base):
    (entry,) = [
        entry
        for entry in entries.by_part(knowledge_base, "symbol")
        if entry["id"] == "sym.unit_absorption"
    ]
    text = notation.describe(entry)
    for label in ("latex:", "shape:", "units:", "meaning:", "papers:"):
        assert label in text
