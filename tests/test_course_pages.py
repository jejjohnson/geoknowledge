"""The blanks of the course pages, and the skill that fills them."""

import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
BLANKS = ROOT / "docs/templates/course-pages"
if not BLANKS.is_dir():
    pytest.skip("docs/templates/course-pages is absent", allow_module_level=True)
STYLES = ROOT / "docs/assets/geostack.css"


@pytest.mark.parametrize("name", ["lesson", "overview", "component"])
def test_a_blank_uses_styles_that_exist_and_labels_of_its_own(name: str) -> None:
    text = (BLANKS / f"{name}.md").read_text(encoding="utf-8")
    styles = STYLES.read_text(encoding="utf-8")
    used = set(re.findall(r"gs-cp-[a-z]+", text))
    assert used
    assert not {style for style in used if f".{style}" not in styles}
    labels = re.findall(r"^\((\S+)\)=$|^:label: (\S+)$", text, re.M)
    found = ["".join(pair) for pair in labels]
    assert len(found) == len(set(found))
    assert all("{{prefix}}" in label for label in found)


def test_the_skill_names_files_that_exist() -> None:
    skill = ROOT / ".claude/skills/course-page/SKILL.md"
    text = skill.read_text(encoding="utf-8")
    paths = set(re.findall(r"(?:docs|notebooks)/[\w/-]+\.(?:md|py)", text))
    # The command that makes a component names a page that the reader chooses.
    assert len(paths) == 8
    for path in paths:
        assert (ROOT / path).is_file(), path
