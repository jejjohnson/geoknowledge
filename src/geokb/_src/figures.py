"""The figures of the Lexicon's Gallery: what a record holds and where it is published.

A figure is one record (``part: figure``) with one id, ``fig.<slug>``: the one idea it
teaches, the methods and the data it shows, a caption for each level, and the script and
saved fits it was drawn from. The pictures are not in git and not in the Lexicon page:
they are one archive, attached to a release of this repository, that ``fetch`` checks
and unpacks beside the site. For every slug it holds the interactive page
(``<slug>.html``), the still (``<slug>.png``) and a small preview (``<slug>.webp``).
"""

from __future__ import annotations

import hashlib
import io
import re
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

import yaml

from geokb._src.entries import FULL_COMMIT, Entry, KnowledgeBase, by_part
from geokb._src.errors import EntryError


PREFIX = "fig."
# The levels a figure has a caption for, from no background to working knowledge.
LEVELS = ("intro", "working", "deep")
# How the data of a figure is laid out, in the words of the dataset catalogue.
STRUCTURES = (
    "time_series",
    "point_network",
    "profile",
    "track",
    "swath_scene",
    "spatial_field",
    "space_time",
    "model_state",
    "patches",
    "events",
)
# The files each picture has in the archive.
SUFFIXES = (".html", ".png", ".webp")

_SLUG = re.compile(r"[a-z][a-z0-9_]*")
# a page shows a figure by its published address or by a path to it
_SHOWN = re.compile(r"figures/([a-z][a-z0-9_-]*)\.(?:html|png|webp)")


def slug(entry: Entry) -> str:
    """The name of a figure's files: its id without ``fig.``.

    Examples:
        >>> slug({"id": "fig.rain_day"})
        'rain_day'
    """
    return entry["id"].removeprefix(PREFIX)


def pictures(entry: Entry) -> dict[str, Entry]:
    """The pictures of one figure: its own, then its variants (simpler versions).

    Args:
        entry: A figure's record.

    Returns:
        For each picture, by the name of its files, the mapping that says where its
        ``html`` and ``png`` are in the repository that draws it.

    Examples:
        >>> plain = {"name": "plain", "html": "b.html", "png": "b.png"}
        >>> figure = {"id": "fig.rain", "source": {"html": "a.html", "png": "a.png"},
        ...           "variants": [plain]}
        >>> list(pictures(figure))
        ['rain', 'rain-plain']
    """
    found = {slug(entry): entry.get("source", {})}
    for variant in entry.get("variants", []):
        found[f"{slug(entry)}-{variant.get('name')}"] = variant
    return found


def check(knowledge_base: KnowledgeBase, entry: Entry) -> list[str]:
    """Problems with one figure's record.

    Algorithm:
        1. The id is ``fig.<slug>``, and the title, ``teaches`` and ``shows`` are there.
        2. There is a caption for every level, and for no other.
        3. The data names a dataset, a variable and a known structure.
        4. Every method is a strategy, and there is at least one.
        5. The source names a repository, a full commit and a script, and every
           picture names its page and its still.

    Examples:
        >>> check({}, {"id": "rain", "part": "figure"})[0]
        "rain: a figure's id is fig.<slug>, in lower case"
    """
    name = entry["id"]
    problems = []
    if not (name.startswith(PREFIX) and _SLUG.fullmatch(slug(entry))):
        problems.append(f"{name}: a figure's id is fig.<slug>, in lower case")
    for field in ("title", "teaches", "shows"):
        if not entry.get(field):
            problems.append(f"{name}: a figure needs {field!r}")
    captions = entry.get("captions", {})
    if set(captions) != set(LEVELS) or not all(captions.values()):
        problems.append(f"{name}: a figure has one caption each for {LEVELS}")
    data = entry.get("data", {})
    for field in ("dataset", "variable"):
        if not data.get(field):
            problems.append(f"{name}: the data needs its {field}")
    if data.get("structure") not in STRUCTURES:
        problems.append(f"{name}: unknown data structure {data.get('structure')!r}")
    if not entry.get("methods"):
        problems.append(f"{name}: a figure names the methods it shows")
    for method in entry.get("methods", []):
        if knowledge_base.get(method, {}).get("part") != "strategy":
            problems.append(f"{name}: {method!r} is not a method")
    source = entry.get("source", {})
    if not source.get("repo") or not source.get("script"):
        problems.append(f"{name}: the source needs a repo and a script")
    if not FULL_COMMIT.fullmatch(str(source.get("commit", ""))):
        problems.append(f"{name}: the source names a full commit")
    for picture, where in pictures(entry).items():
        if not where.get("html") or not where.get("png"):
            problems.append(f"{name}: {picture} needs its html and its png")
    return problems


def shown_in(docs: Path) -> dict[str, list[str]]:
    """Which pages of the docs show each picture: found by reading them, never typed.

    Args:
        docs: The ``docs`` directory; a missing one shows nothing.

    Returns:
        For each picture, by the name of its files, the pages that link or embed it,
        as paths under ``docs``. The Lexicon itself is not one of them.
    """
    found: dict[str, list[str]] = {}
    for page in sorted([*docs.rglob("*.md"), *docs.rglob("*.html")]):
        if page.name == "lexicon.html":
            continue
        for name in sorted(set(_SHOWN.findall(page.read_text(encoding="utf-8")))):
            found.setdefault(name, []).append(page.relative_to(docs).as_posix())
    return found


def read_release(path: Path) -> dict[str, Any]:
    """The archive the pictures are published in.

    Args:
        path: ``gallery/release.yaml``.

    Returns:
        ``repo``, ``tag`` and ``file`` of the release's archive, its ``sha256``, and
        the names of the ``pictures`` it holds.
    """
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def unpublished(knowledge_base: KnowledgeBase, release: dict[str, Any]) -> list[str]:
    """The pictures the records name and the published archive lacks.

    Examples:
        >>> kb = {"fig.a": {"id": "fig.a", "part": "figure"}}
        >>> unpublished(kb, {"pictures": []})
        ['a']
    """
    named = {
        name for entry in by_part(knowledge_base, "figure") for name in pictures(entry)
    }
    return sorted(named - set(release["pictures"]))


def unpack(archive: bytes, release: dict[str, Any], out: Path) -> list[Path]:
    """Check an archive against the release's checksum and write its files.

    Args:
        archive: The bytes of the zip file.
        release: What ``read_release`` returns.
        out: Where the files go; made if it is missing.

    Returns:
        The files written, in name order.

    Raises:
        EntryError: If the checksum differs, or the archive holds anything but the
            files of the pictures the release lists.
    """
    digest = hashlib.sha256(archive).hexdigest()
    if digest != release["sha256"]:
        raise EntryError(
            f"{release['file']}: checksum {digest} is not the one in "
            "gallery/release.yaml, so it was changed after it was published"
        )
    expected = {
        f"{name}{suffix}" for name in release["pictures"] for suffix in SUFFIXES
    }
    out.mkdir(parents=True, exist_ok=True)
    written = []
    with zipfile.ZipFile(io.BytesIO(archive)) as files:
        names = files.namelist()
        if set(names) != expected or any(PurePosixPath(n).name != n for n in names):
            stray = sorted(set(names) ^ expected)
            raise EntryError(f"{release['file']}: does not match its list: {stray}")
        for name in sorted(names):
            (out / name).write_bytes(files.read(name))
            written.append(out / name)
    return written


def fetch(release: dict[str, Any], out: Path) -> list[Path]:
    """Download the archive from its release and unpack it.

    The archive is public, so no login is needed.

    Args:
        release: What ``read_release`` returns.
        out: Where the files go.

    Returns:
        The files written, in name order.
    """
    address = (
        f"https://github.com/{release['repo']}/releases/download/"
        f"{release['tag']}/{release['file']}"
    )
    with urllib.request.urlopen(address, timeout=120) as response:
        return unpack(response.read(), release, out)
