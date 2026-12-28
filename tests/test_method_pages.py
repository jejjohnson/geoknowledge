"""The blank method pages assemble, and the checker sees what is wrong with a page."""

from __future__ import annotations

import base64
import gzip
import json
import re
import sys
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "docs" / "templates" / "method-pages"
SKILLS = ["overview-page", "algorithm-page", "walkthrough-page"]
KINDS = ["overview", "component", "walkthrough"]
if not FOLDER.is_dir():
    # A built distribution ships tests/ without the repository root.
    pytest.skip("docs/templates/method-pages is not present", allow_module_level=True)

sys.path.insert(0, str(FOLDER))
import check_page
import figures
import new_page


sys.path.remove(str(FOLDER))


@pytest.mark.parametrize("kind", KINDS)
def test_a_blank_page_is_complete_in_one_file(kind: str) -> None:
    page = new_page.assemble(kind)
    assert not new_page.INCLUDE.search(page)
    for part in ("head.html", "page.css", "figures.css", "viewer.js"):
        assert page.count((FOLDER / part).read_text(encoding="utf-8")) == 1, part
    assert "claude.ai" not in page


@pytest.mark.parametrize("kind", KINDS)
def test_the_checker_refuses_a_blank_page(kind: str) -> None:
    page = new_page.assemble(kind)
    bad, _ = check_page.check(page)
    assert check_page.Page(page).kind == kind
    assert {"blanks left", "template instructions left"} <= set(bad)
    assert "a figure still shows the made-up placeholder: data" in bad
    # The blank has every block, in order: only its content is missing.
    shape = ("no one-sentence", "pieces are not", "no contract", "no solved example")
    assert not [complaint for complaint in bad if complaint.startswith(shape)]


@pytest.mark.parametrize(
    ("line", "complaint"),
    [
        ("mean = x.mean(axis=0)", "use einx"),
        ("# p(y | θ)", "conditioning is written ∣"),
        ("# θₛ ~ q(θ)", "letter subscripts are plain"),
        ("x" * 89, "longer than 88 columns"),
    ],
)
def test_the_checker_reads_the_code(line: str, complaint: str) -> None:
    page = f"<body><pre># Shapes: N readings\n{line}</pre>"
    found = check_page.code_style(check_page.Page(page))
    assert len(found) == 1
    assert found[0].startswith(complaint)


def test_the_checker_follows_assumptions_to_their_steps() -> None:
    page = (
        '<body><h2 class="inside">The inside</h2>'
        '<div class="asm1"><span class="aid">A1</span> Breaks when it rains.</div>'
        '<div class="step"><span class="sn">Step 2</span><h3>Solve</h3>'
        '<span class="uses">uses A3</span></div><p>We solve.</p>'
    )
    assert check_page.steps(check_page.Page(page)) == [
        "A1 is never used by a step",
        "A3 is used but never stated",
        "step numbers do not run on: [2]",
    ]


def test_packed_numbers_come_back() -> None:
    values = np.array([[1.5, -2.25, np.nan], [0.0, 3.125, 10.0]])
    raw = gzip.decompress(base64.b64decode(figures.pack({"values": values})))
    end = 4 + int.from_bytes(raw[:4], "little")
    entry = json.loads(raw[4:end])["values"]
    halves = np.frombuffer(raw[end:], np.uint8).astype(int).reshape(2, -1)
    codes = np.cumsum(halves[0] + 256 * halves[1]) & 65535
    decoded = np.where(codes == 65535, np.nan, entry["low"] + codes * entry["step"])
    np.testing.assert_allclose(
        decoded.reshape(entry["shape"]), values, atol=entry["step"]
    )


def test_put_fills_a_page_and_refuses_a_storage_address(tmp_path: Path) -> None:
    path = tmp_path / "page.html"
    page = new_page.assemble("component")
    path.write_text(page, encoding="utf-8")
    made_up = new_page.placeholders()
    with pytest.raises(ValueError, match="the page has"):
        figures.put(path, {"data": made_up["data"]})
    real = {name: made_up[name] | {"placeholder": False} for name in ("data", "result")}
    figures.put(path, real)
    bad, _ = check_page.check(path.read_text(encoding="utf-8"))
    assert not [complaint for complaint in bad if "placeholder" in complaint]
    path.write_text(page + "https://x.blob.core.windows.net/", encoding="utf-8")
    with pytest.raises(ValueError, match="storage address"):
        figures.put(path, real)


@pytest.mark.parametrize("skill", SKILLS)
def test_the_skills_name_files_that_exist(skill: str) -> None:
    text = (ROOT / ".claude/skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    assert "claude.ai" not in text
    paths = re.findall(r"docs/templates/method-pages/[\w.]+", text)
    assert paths
    for path in paths:
        assert (ROOT / path).is_file(), path
