"""The figures of the Lexicon's Gallery: what a record holds and where it is published.

A figure is one record (``part: figure``) with one id, ``fig.<slug>``: the one idea it
teaches, the methods and the data it shows, the standard plots it holds, a caption for
each level, and the script and saved fits it was drawn from. The pictures are not in git
and not in the Lexicon page: DVC tracks them in ``gallery/published/``, and the docs
build pulls them and serves them beside the site. For every slug there are the
interactive page (``<slug>.html``), the still (``<slug>.png``) and a small preview
(``<slug>.webp``).
"""

from __future__ import annotations

import re
from pathlib import Path

from geokb._src.entries import FULL_COMMIT, Entry, KnowledgeBase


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
# The standard plots a figure can hold, and the question each answers. The names of the
# default ones are the keys of geobench's `geobench.figures.standard.DEFAULTS`.
PLOTS = {
    "calibration-curve": "Do the intervals hold as much truth as they say?",
    "gappy-series": "How does it change, and what is missing?",
    "fitted-curve": "What does the method make of the record?",
    "forecast-band": "How sure is the forecast?",
    "scores-by-lead": "How far ahead is it useful?",
    "coverage-series": "When do the bands fail?",
    "field-map": "What does the field look like?",
    "mean-and-spread": "Where can we trust the map?",
    "difference-maps": "Where do two maps differ?",
    "wavenumber-spectrum": "Which scales does the map hold?",
    "hovmoller": "Does the feature move?",
    "error-map": "Where does it fail?",
    "space-time-score": "At which sizes and periods is it right?",
    "coverage-map": "Where do the bands fail?",
    "depth-section": "What is below the surface?",
    "ts-diagram": "Which water is it?",
    "density-scatter": "Does it match what was observed?",
    "error-by-depth": "At which depth is it wrong, and does it know?",
    "source-map": "Where are the emitters, and how big?",
    "exceedance": "Do a few sources dominate?",
    "roc": "How many are caught, at what cost?",
    # not defaults: a report adds them when its question needs them
    "track-map": "Where are the readings?",
    "cloud-gaps": "What did the satellite really see?",
    "filled-gap": "What happened while nobody was measuring?",
}
# The files each picture has in ``gallery/published/``.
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
        5. The plots are named, each a standard one; an empty list says that no
           standard plot fits.
        6. The source names a repository, a full commit and a script, and every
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
    if "plots" not in entry:
        problems.append(f"{name}: a figure names its standard plots, or none: []")
    for plot in entry.get("plots", []):
        if plot not in PLOTS:
            problems.append(f"{name}: {plot!r} is not a standard plot")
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
