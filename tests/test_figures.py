"""The Gallery: its records, its published pictures, and where the site shows them."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import zipfile
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from geokb._src import browse, concordance, entries, figures
from geokb._src.errors import EntryError


REPOSITORY = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "pack_figures", REPOSITORY / "scripts" / "pack_figures.py"
)
assert _spec is not None and _spec.loader is not None
pack = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pack)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def _figure(**changes) -> entries.Entry:
    """A record with nothing wrong, and the changes a test makes to it."""
    figure = {
        "id": "fig.rain_day",
        "part": "figure",
        "title": "Rain",
        "teaches": "one idea",
        "shows": "a map",
        "methods": ["kriging"],
        "data": {"dataset": "GHCN", "variable": "rain", "structure": "point_network"},
        "captions": {"intro": "a", "working": "b", "deep": "c"},
        "source": {
            "repo": "o/r",
            "commit": "0" * 40,
            "script": "draw.py",
            "html": "rain.html",
            "png": "rain.png",
        },
    }
    return figure | changes


def _release(files: dict[str, str]) -> tuple[bytes, dict]:
    """An archive with these files, and the record that publishes it."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, text in files.items():
            archive.writestr(name, text)
    packed = buffer.getvalue()
    digest = hashlib.sha256(packed).hexdigest()
    return packed, {"file": "f.zip", "sha256": digest, "pictures": ["rain"]}


RAIN = {"rain.html": "page", "rain.png": "still", "rain.webp": "preview"}


@pytest.mark.parametrize(
    ("changes", "said"),
    [
        ({"id": "rain_day"}, "a figure's id is fig.<slug>"),
        ({"teaches": ""}, "needs 'teaches'"),
        ({"captions": {"intro": "a", "deep": "c"}}, "one caption each"),
        ({"captions": {"intro": "", "working": "b", "deep": "c"}}, "one caption each"),
        ({"methods": []}, "names the methods"),
        ({"methods": ["rain"]}, "'rain' is not a method"),
        ({"data": {"dataset": "GHCN", "variable": "rain"}}, "unknown data structure"),
        ({"source": {"repo": "o/r", "commit": "main", "script": "s"}}, "full commit"),
        ({"variants": [{"name": "plain", "html": "p.html"}]}, "rain_day-plain needs"),
    ],
)
def test_a_wrong_record_is_reported(changes, said):
    known = {"kriging": {"part": "strategy"}}
    assert figures.check(known, _figure()) == []
    assert any(said in line for line in figures.check(known, _figure(**changes)))


def test_every_figure_has_its_pictures_in_the_release(knowledge_base):
    release = figures.read_release(REPOSITORY / "gallery" / "release.yaml")
    assert len(entries.by_part(knowledge_base, "figure")) >= 24
    assert figures.unpublished(knowledge_base, release) == []


def test_the_pages_that_show_a_figure_are_found(tmp_path):
    (tmp_path / "pages").mkdir()
    (tmp_path / "a.md").write_text(":::{iframe} https://x.org/figures/rain_day.html")
    (tmp_path / "pages" / "b.html").write_text('<img src="../figures/rain_day.png">')
    (tmp_path / "pages" / "lexicon.html").write_text('<a href="figures/rain_day.png">')
    assert figures.shown_in(tmp_path) == {"rain_day": ["a.md", "pages/b.html"]}


def test_an_archive_is_checked_before_it_is_unpacked(tmp_path):
    packed, release = _release(RAIN)
    written = figures.unpack(packed, release, tmp_path / "out")
    assert [path.name for path in written] == sorted(RAIN)
    assert (tmp_path / "out" / "rain.png").read_text() == "still"
    with pytest.raises(EntryError, match="checksum"):
        figures.unpack(packed, release | {"sha256": "0" * 64}, tmp_path / "changed")
    assert not (tmp_path / "changed").exists()


@pytest.mark.parametrize("stray", ["../rain.txt", "snow.png"])
def test_an_archive_holds_only_what_it_lists(tmp_path, stray):
    packed, release = _release(RAIN | {stray: "x"})
    with pytest.raises(EntryError, match="does not match its list"):
        figures.unpack(packed, release, tmp_path / "out")
    assert not list(tmp_path.rglob("*.*"))


def test_the_lexicon_shows_a_figure_and_does_not_count_it_as_a_use(
    knowledge_base, tmp_path
):
    (tmp_path / "page.md").write_text("![](../figures/madrid_wet_days.png)")
    record = browse.browser_data(knowledge_base, tmp_path, site=tmp_path)["entries"]
    figure = record["fig.madrid_wet_days"]
    assert figure["pictures"] == ["madrid_wet_days"]
    assert figure["shown_in"] == ["page.md"]
    assert figure["text"] == figure["teaches"]
    assert "kalman_smoother" in figure["points_at"]
    assert "fig.madrid_wet_days" not in record["kalman_smoother"]["pointed_at_by"]
    users = concordance.concordance_index(knowledge_base)["kalman_smoother"]
    assert not any(user.startswith("fig.") for user, _, _ in users)


def test_a_preview_shows_the_first_panel():
    # two dark panels, side by side, with a white strip between them
    picture = np.full((200, 1000, 3), 255, dtype=np.uint8)
    picture[:, 0:480] = (200, 0, 0)
    picture[:, 520:1000] = (0, 0, 200)
    image = Image.open(io.BytesIO(pack.preview(Image.fromarray(picture))))
    assert image.size == (pack.WIDTH, pack.HEIGHT)
    red, _, blue = np.asarray(image.convert("RGB")).astype(int).transpose(2, 0, 1)
    assert (red - blue).max() > 150  # the first panel is there
    assert (blue - red).max() < 50  # and nothing of the second
