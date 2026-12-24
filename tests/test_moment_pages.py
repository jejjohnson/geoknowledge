"""The MyST pages on the moment form: the finished page's figures, and live links."""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "docs/images/gp_moment"
PAGES = sorted((ROOT / "docs/courses").glob("gp_moment*.md"))


def test_the_figure_module_matches_the_finished_page() -> None:
    script = FIGURES / "make_widget.py"
    spec = importlib.util.spec_from_file_location("make_widget", script)
    assert spec and spec.loader
    maker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(maker)
    module, styles = maker.widget()
    assert (FIGURES / "gp-figures.mjs").read_text(encoding="utf-8") == module
    assert (FIGURES / "gp-figures.css").read_text(encoding="utf-8") == styles


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.stem)
def test_every_figure_a_page_asks_for_exists(page: Path) -> None:
    module = (FIGURES / "gp-figures.mjs").read_text(encoding="utf-8")
    html = (ROOT / "docs/courses/pages/gp/moment.html").read_text(encoding="utf-8")
    text = page.read_text(encoding="utf-8")
    for block in re.findall(r"\{anywidget\}.*?\n\n(\{.*?\n\})\n:::", text, re.S):
        model = json.loads(block)
        if "figure" in model:
            assert model["alt"]
            assert f'"{model["figure"]}"' in html
        for plot in model.get("plots", []):
            assert plot["alt"]
            assert f"'{plot['name']}'" in module


def test_every_link_between_the_pages_has_a_target() -> None:
    text = "\n".join(page.read_text(encoding="utf-8") for page in PAGES)
    # a heading's, a directive's, a page's and an equation's
    kinds = [r"\(([\w-]+)\)=", r":label: ([\w-]+)", r'label: "([\w-]+)"']
    kinds.append(r"\$\$ \(([\w-]+)\)")
    labels = [label for kind in kinds for label in re.findall(f"^{kind}$", text, re.M)]
    assert len(labels) == len(set(labels))
    linked = set(re.findall(r"\]\(#((?:fig-)?gp-moment[\w-]*)\)", text))
    linked |= set(re.findall(r"\{embed\} #([\w-]+)", text))
    assert linked and linked <= set(labels)
