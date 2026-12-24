"""The template of a tutorial in MyST: its blanks, its checker and its figure packer."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
BLANKS = ROOT / "docs/templates/myst-tutorial"
if not BLANKS.is_dir():
    # A built distribution ships tests/ without the repository root.
    pytest.skip("docs/templates/myst-tutorial is absent", allow_module_level=True)

sys.path[:0] = [str(BLANKS), str(ROOT / "docs/templates/method-pages")]
import check_tutorial
import new_page
import pack_figures


del sys.path[:2]


@pytest.fixture
def tutorial(tmp_path: Path) -> Path:
    """The smallest tutorial that passes: a start page and a reference page."""
    start = ['label: "tides"', "", "{term}`Surge`, see [Words](#tides-glossary).", ""]
    start += [f"(tides-{part})=\n## {part}\n" for part in check_tutorial.START]
    end = ['label: "tides-reference"', ""]
    end += [f"(tides-{part})=\n## {part}\n" for part in check_tutorial.REFERENCE]
    end += [":::{glossary}", "Surge", ": Water that the wind piles up.", ":::", ""]
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs/tides.md").write_text("\n".join(start), encoding="utf-8")
    (tmp_path / "docs/tides_reference.md").write_text("\n".join(end), encoding="utf-8")
    toc = "toc:\n  - file: docs/tides.md\n  - file: docs/tides_reference.md\n"
    (tmp_path / "myst.yml").write_text(toc, encoding="utf-8")
    return tmp_path / "docs"


def test_a_complete_tutorial_passes(tutorial: Path) -> None:
    assert check_tutorial.check(tutorial, "tides") == {}


def test_the_checker_follows_links_words_and_contents(tutorial: Path) -> None:
    page = tutorial / "tides_harmonics.md"
    page.write_text(
        "(tides-idea)=\n(waves-m2)=\n"
        "{term}`Seiche <Seiche>`, [Step 9](#tides-step-9)\n",
        encoding="utf-8",
    )
    # The contents have to list the page before its labels count.
    toc = tutorial.parent / "myst.yml"
    assert check_tutorial.check(tutorial, "tides")[page.name] == [
        "not in the contents of myst.yml",
        "the label does not start with tides: waves-m2",
        "no such label: tides-step-9",
        "no glossary defines: Seiche",
    ]
    toc.write_text(toc.read_text() + "  - file: docs/tides_harmonics.md\n")
    assert check_tutorial.check(tutorial, "tides")[page.name] == [
        "the label is set twice: tides-idea",
        "the label does not start with tides: waves-m2",
        "no such label: tides-step-9",
        "no glossary defines: Seiche",
    ]


def test_the_checker_misses_no_section(tutorial: Path) -> None:
    page = tutorial / "tides_reference.md"
    page.write_text(page.read_text().replace("(tides-budget)=\n", ""))
    assert check_tutorial.check(tutorial, "tides") == {
        page.name: ["sections missing: budget"]
    }


@pytest.mark.parametrize("blank", ["start.md", "part.md", "reference.md"])
def test_the_checker_refuses_a_blank_page(blank: str) -> None:
    text = (BLANKS / blank).read_text(encoding="utf-8")
    assert check_tutorial.one_page(text)[0].startswith("blanks")


def test_the_checker_sees_what_a_page_lacks() -> None:
    page = """:::{prf:assumption} Calm water
:enumerator: A1
:::

### Step 1: Wait

```python
wait()
```

:::{anywidget} waves.mjs

{
  "figure": "waves"
}
:::

:::{prf:algorithm} Waiting
**Input:** time.
:::
"""
    assert check_tutorial.one_page(page) == [
        "no alt text: waves",
        "no input or output: :::{prf:algorithm} Waiting",
        "A1 does not say when it breaks",
        "a code block is not folded",
        "Step 1 has no label of its own",
    ]


def test_the_figures_of_a_walkthrough_pack_into_one_module() -> None:
    page = new_page.assemble("walkthrough")
    module, styles = pack_figures.pack(page)
    assert "@@" not in module + styles
    # A widget has no page around it, so nothing may look for the page's own elements.
    assert 'getElementById("gb-data")' not in module
    assert "data-theme" not in module
    assert re.search(r'const DATA = "[\w+/=]{100,}";', module)
    assert ".gb" in styles


def test_a_page_without_figures_is_refused() -> None:
    with pytest.raises(ValueError, match="no packed figures"):
        pack_figures.pack("<body><p>Only words.</p></body>")


def test_the_skill_names_files_that_exist() -> None:
    skill = ROOT / ".claude/skills/myst-tutorial/SKILL.md"
    text = skill.read_text(encoding="utf-8")
    paths = re.findall(r"(?<![\w/])docs/templates/[\w./-]+\.\w+", text)
    assert len(set(paths)) == 5
    for path in paths:
        assert (ROOT / path).is_file(), path
