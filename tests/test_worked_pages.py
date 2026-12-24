"""The finished HTML pages the site serves as they are: their links resolve."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted((ROOT / "docs/courses/pages/gp").glob("*.html"))
TUTORIALS = ROOT / "docs/courses/tutorials_gaussian_processes.md"
#: the tutorials page, as seen from ``tutorials/gp/`` in the built site
BACK = "../../tutorials-gaussian-processes"


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.stem)
def test_every_link_on_a_worked_page_resolves(page: Path) -> None:
    html = page.read_text(encoding="utf-8")
    links = re.findall(r'<a [^>]*href="([^"]+)"', html)
    assert BACK in links
    for link in set(links) - {BACK}:
        # A claude.ai link opens only for the account that owns the page behind it.
        assert "claude.ai" not in link
        if link.startswith("https://"):
            continue
        name, _, fragment = link.partition("#")
        target = page.with_name(name) if name else page
        assert target in PAGES, link
        if fragment:
            assert f'id="{fragment}"' in target.read_text(encoding="utf-8"), link


def test_the_tutorials_page_links_every_worked_page() -> None:
    text = TUTORIALS.read_text(encoding="utf-8")
    linked = re.findall(r":link: \S+/tutorials/gp/([\w-]+)\.html", text)
    assert sorted(linked) == [page.stem for page in PAGES]
