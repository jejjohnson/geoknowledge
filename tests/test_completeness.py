"""Every strategy carries what the browser's first three progress bars count."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from geokb._src import entries


ROOT = Path(__file__).resolve().parent.parent / "kb"
# The macros of the site's maths block (myst.yml), and spacing it bans.
MACROS = ("vect", "gvect", "mat", "gmat", "op")
BANNED = (
    "\\,",
    "\\;",
    "\\!",
    "\\quad",
    "\\qquad",
    "\\cdots",
    "\\operatorname",
    "\\big",
)


@pytest.fixture(scope="module")
def strategies() -> list[dict]:
    return entries.by_part(entries.load(ROOT), "strategy")


def test_every_strategy_says_what_its_name_hides(strategies):
    assert [s["id"] for s in strategies if not s.get("hides")] == []


def test_every_strategy_has_an_equation(strategies):
    assert [s["id"] for s in strategies if not s["notations"].get("tex")] == []


def test_every_strategy_has_a_line_of_code(strategies):
    missing = [s["id"] for s in strategies if not set(s["notations"]) - {"tex"}]
    assert missing == []


def test_equations_use_the_site_macros_and_no_banned_spacing(strategies):
    problems = []
    for strategy in strategies:
        for equation in strategy["notations"]["tex"]:
            # Bold is written with a macro, so the kind of each symbol is explicit.
            if re.search(r"\\(mathbf|boldsymbol|bm)\{", equation):
                problems.append((strategy["id"], "bold without a macro"))
            for banned in BANNED:
                if re.search(re.escape(banned) + r"(?![A-Za-z])", equation):
                    problems.append((strategy["id"], banned))
            used = set(re.findall(r"\\(vect|gvect|mat|gmat|op)\{", equation))
            assert used <= set(MACROS)
    assert problems == []


# A citation of this project's own repositories, sites or pages.
OWN = re.compile(
    r"geo(knowledge|bench|stack)\b|jejjohnson(\.github\.io|/)|(?<![\w/])docs/",
    re.IGNORECASE,
)


def test_a_citation_of_our_own_pages_is_recognised():
    own = "GeoKnowledge (2026), The filter that improves itself, docs/background/x.md"
    assert OWN.search(own)
    assert OWN.search("https://jejjohnson.github.io/geostack/reports")
    # a published paper by the maintainer, and another project's documentation
    assert not OWN.search("Johnson et al. (2023), OceanBench, arXiv:2309.15599")
    assert not OWN.search("Arrow columnar format, https://arrow.apache.org/docs/format")


@pytest.mark.parametrize("part", ["strategy", "principle"])
def test_every_claim_cites_published_work_or_says_there_is_none(part):
    claims = entries.by_part(entries.load(ROOT), part)
    # one or the other, never both and never neither
    assert [c["id"] for c in claims if ("sources" in c) == ("unsourced" in c)] == []
    assert [
        c["id"] for c in claims if not (c.get("sources") or c.get("unsourced"))
    ] == []
    # our own pages hold evidence (exercised_in, hides), never the source of a method
    own = [(c["id"], s) for c in claims for s in c.get("sources", []) if OWN.search(s)]
    assert own == []
