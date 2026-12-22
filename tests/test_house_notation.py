"""The house notation as entries (docs/design/knowledge_base_notation.md): one symbol
entry per symbol of the maths skills, each well formed, each conflict, open or
decided, listed on the design page, and every reference file of style-math drawn on."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from geokb._src import entries, house_notation, validate


REPO = Path(__file__).resolve().parent.parent
PAGE = REPO / "docs" / "design" / "knowledge_base_notation.md"
# The reference files of style-math (plugins/geostack/skills/style-math/references).
STYLE_MATH_FILES = (
    "probability.md",
    "indices.md",
    "functions-and-calculus.md",
    "linear-algebra.md",
    "optimisation.md",
    "kernels.md",
    "geoscience.md",
    "crosswalks.md",
    "targets.md",
    "macros.yml",
)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPO / "kb")


@pytest.fixture(scope="module")
def symbols(knowledge_base) -> list[entries.Entry]:
    return entries.by_part(knowledge_base, "symbol")


def test_every_symbol_is_well_formed(knowledge_base, symbols):
    assert len(symbols) > 200
    problems = [p for s in symbols for p in house_notation.check(knowledge_base, s)]
    assert problems == []


def test_every_symbol_id_starts_sym(symbols):
    assert all(s["id"].startswith("sym.") for s in symbols)


def test_every_reference_file_of_style_math_is_drawn_on(symbols):
    sources = " ".join(source for s in symbols for source in s["source"])
    missing = [name for name in STYLE_MATH_FILES if name not in sources]
    assert missing == []


def test_every_topic_has_symbols(symbols):
    assert {s["topic"] for s in symbols} == set(house_notation.TOPICS)


def test_a_code_name_names_one_symbol(symbols):
    seen: dict[str, str] = {}
    for symbol in symbols:
        name = symbol.get("code", {}).get("name")
        if name is None:
            continue
        assert name not in seen, f"{name}: {seen[name]} and {symbol['id']}"
        seen[name] = symbol["id"]


def test_every_conflict_is_on_the_design_page_and_back(symbols):
    page = PAGE.read_text(encoding="utf-8")
    decisions, open_section = page.split("### Open conflicts", 1)
    open_section = open_section.split("\n## ", 1)[0]
    decided_on_page = set(re.findall(r"\| (N\d+) \|", decisions))
    open_on_page = set(re.findall(r"\*\*(N\d+),", open_section))
    decided = {conflict for s in symbols for conflict in s.get("decided", [])}
    still_open = {conflict for s in symbols for conflict in s.get("open", [])}
    assert decided == decided_on_page
    assert still_open == open_on_page
    assert not decided & still_open


def test_a_physical_symbol_points_up_to_the_letter_it_collides_with(
    knowledge_base, symbols
):
    for symbol in symbols:
        if symbol["layer"] != "domain" or symbol["object"] == "convention":
            continue
        targets = [knowledge_base[name] for name in symbol.get("see_also", [])]
        assert targets, symbol["id"]


@pytest.mark.parametrize(
    ("field", "value", "fault"),
    [
        ("macro", r"\bm{x}", "MathJax rejects"),
        ("macro", r"\operatorname{diag}", "GitHub rejects"),
        ("macro", r"\theta^*", "conjugate"),
        ("macro", r"a\,b", "spacing macro"),
        ("macro", r"a\qquad b", "spacing macro"),
        ("macro", r"a\!b", "spacing macro"),
        ("macro", r"\big(x\big)", "sizing macro"),
        ("macro", r"\Bigg(x\Bigg)", "sizing macro"),
        ("macro", r"\dfrac{a}{b}", "sizing macro"),
        ("unicode", "𝐱", "mathematical bold"),
        ("unicode", "Σᵧ", "mathematical bold"),
        ("object", "tensor", "unknown object"),
        ("topic", "geometry", "unknown topic"),
        ("role", "target", "unknown role"),
        ("group", "vectors", "only roles symbols are grouped"),
        ("source", ["a blog post"], "names no known skill"),
        ("open", ["C3"], "is not N<number>"),
        ("decided", ["N 3"], "is not N<number>"),
        ("code", {"name": "PriorCov"}, "not snake_case"),
        ("code", {"dims": ["band"]}, "not in kb/core/dims.yaml"),
    ],
)
def test_check_catches_what_style_math_forbids(knowledge_base, field, value, fault):
    entry = {**knowledge_base["sym.prior_cov"], field: value}
    problems = house_notation.check(knowledge_base, entry)
    assert any(fault in problem for problem in problems), problems


def test_a_roles_symbol_needs_a_known_group(knowledge_base):
    entry = {**knowledge_base["sym.state"], "group": "lists"}
    problems = house_notation.check(knowledge_base, entry)
    assert any("needs a group" in problem for problem in problems), problems


def test_a_dim_alias_is_a_dim(knowledge_base):
    entry = {**knowledge_base["sym.gram_test"], "code": {"dims": ["test"]}}
    assert house_notation.check(knowledge_base, entry) == []


def test_see_also_is_a_reference_the_validator_follows(knowledge_base):
    entry = {**knowledge_base["sym.state"], "see_also": ["sym.no_such_symbol"]}
    assert validate.references(entry) == ["sym.no_such_symbol"]
