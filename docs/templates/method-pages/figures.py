"""Put interactive figures into a page made from one of the blanks in this folder.

    # with this folder on the path (PYTHONPATH=docs/templates/method-pages)
    from figures import HEAT, put, scale
    put("page.html", {"data": {...}, "result": {...}})

The page draws figure "data" wherever it has <div class="gb" data-gb="data"></div>.
`put` writes the numbers only: the script and the CSS that draw them are already in
the page. Needs numpy.

A figure is a dict with one or more panels, side by side and stacked on a phone.
Moving one map moves all the maps of its figure.

  maps    kind="maps", box=[west, east, south, north], panels=[...]
          axes="lonlat" when the box is in degrees (it draws the degrees);
          km=dict(by=1, x="east", y="north") when it is in km from a corner;
          aspect=1/cos(latitude) for degrees; outline=(n, 2) coast, NaN rows between
          pieces; cut=True to draw only inside the outline (a country), False to
          cover it (the sea).
          panel: title, line, alt, scale=scale(...), layers=[...]
          layers: dict(kind="field", values=(ny, nx) south row first, x=[first, last],
                       y=[first, last], name=...)       cells=True for blocky pixels
                  dict(kind="dots", x, y, values, size=3.4, name, labels=[...],
                       edge=True)
                  dict(kind="rings", x, y, name, labels)       to point at some readings
                  dict(kind="box", edges=[west, east, south, north])
  series  kind="series", panels=[...], columns=1, height=250, linked=True for a shared
          y axis; dates=True when x is days since 1970; else say="% km", decimals=0 for
          the text that names the x position
          panel: title, line, alt, unit (of y), digits, layers=[...],
                 shade=[[x0, x1, "f1"]]
          layers: dict(kind="line", x, y, name, pen=[colour, width, dash])
                  dict(kind="band", x, low, high, name, colour=...)
                  dict(kind="points", x, y, name, style="seen", colour=...)
          Curves such as a posterior density or a correlation are series too.
  colours of the page: "f1" orange, "f2" purple, "f3" green, "f4" blue, "ink", "muted"

Every panel needs a unit, and an `alt` that says in words what the picture shows.
"""

from __future__ import annotations

import base64
import gzip
import json
import re
import struct
from pathlib import Path

import numpy as np
from loguru import logger


# Temperatures and other "how much": dark is low.
HEAT = [
    "#000004",
    "#160b39",
    "#420a68",
    "#6a176e",
    "#932667",
    "#bc3754",
    "#dd513a",
    "#f37819",
    "#fca50a",
    "#f6d746",
    "#fcffa4",
]
# Rain, chance, counts: pale is none.
WET = [
    "#ffffd9",
    "#edf8b1",
    "#c7e9b4",
    "#7fcdbb",
    "#41b6c4",
    "#1d91c0",
    "#225ea8",
    "#253494",
    "#081d58",
]
# Uncertainty: pale is sure.
SPREAD = [
    "#fcfbfd",
    "#efedf5",
    "#dadaeb",
    "#bcbddc",
    "#9e9ac8",
    "#807dba",
    "#6a51a3",
    "#54278f",
    "#3f007d",
]
# Above and below a middle: set low = -high.
DIVERGE = [
    "#053061",
    "#2166ac",
    "#4393c3",
    "#92c5de",
    "#d1e5f0",
    "#f7f7f7",
    "#fddbc7",
    "#f4a582",
    "#d6604d",
    "#b2182b",
    "#67001f",
]
# What a storage address or its token looks like: never on a page.
SECRET = re.compile(r"blob\.core\.|[?&]sig=|[?&]sv=20\d\d")
NUMBERS = ("x", "y", "values", "low", "high")
# The code of a missing value; the others run from 0 to 65534.
MISSING = 65535


def scale(
    steps: list[str], low: float, high: float, unit: str, extend: str = "both"
) -> dict:
    """Return a colour scale.

    Args:
        steps: The colours, from low to high.
        low: The value of the first colour.
        high: The value of the last colour.
        unit: The unit the scale is read in.
        extend: Which ends run on: ``"both"``, ``"min"``, ``"max"`` or ``"neither"``.

    Returns:
        The ``scale`` entry of a map's panel.
    """
    ends = {"low": float(low), "high": float(high)}
    return {"steps": steps, **ends, "unit": unit, "extend": extend}


def pack(figures: dict[str, dict]) -> str:
    """Compress figures into the text a page carries.

    Args:
        figures: The figures by name; the numbers inside them are arrays.

    Returns:
        Base64 of a gzip: the head's length, the head as JSON, then every array as
        the differences of its 16-bit codes, low bytes first.
    """
    chunks: list[bytes] = []

    def store(node):
        if isinstance(node, dict):
            return {key: store(value) for key, value in node.items()}
        if isinstance(node, list | tuple):
            return [store(value) for value in node]
        if isinstance(node, np.generic):
            return node.item()
        if not isinstance(node, np.ndarray):
            return node
        array = node.astype(float)
        # An outline is stored as all its x, then all its y: it compresses better.
        flat = (array.T if array.shape[1:] == (2,) else array).ravel()
        good = np.isfinite(flat)
        low, high = (flat[good].min(), flat[good].max()) if good.any() else (0.0, 1.0)
        step = (high - low) / (MISSING - 1) or 1.0
        whole = np.allclose(flat[good], np.round(flat[good]))
        if high - low < MISSING - 1 and whole:
            low, step = np.round(low), 1.0
        codes = np.full(flat.size, MISSING)
        codes[good] = np.round((flat[good] - low) / step)
        change = np.diff(codes, prepend=0) & 65535
        start = sum(map(len, chunks))
        halves = np.concatenate([change & 255, change >> 8])
        chunks.append(halves.astype(np.uint8).tobytes())
        place = {"$array": start, "shape": list(array.shape)}
        return {**place, "low": float(low), "step": float(step)}

    stored = store(figures)
    head = json.dumps(stored, ensure_ascii=False, separators=(",", ":")).encode()
    raw = struct.pack("<I", len(head)) + head + b"".join(chunks)
    # mtime=0: the same figures give the same page.
    return base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode()


def as_arrays(figures: dict[str, dict]) -> dict[str, dict]:
    """Turn the lists of numbers inside layers into arrays, in place."""
    for figure in figures.values():
        if "outline" in figure:
            figure["outline"] = np.asarray(figure["outline"], float)
        for panel in figure["panels"]:
            for layer in panel["layers"]:
                for key in NUMBERS:
                    # A field's x and y are its first and last cell, not a list.
                    corner = layer["kind"] == "field" and key in "xy"
                    if key in layer and not corner:
                        layer[key] = np.asarray(layer[key], float)
    return figures


def put(path: str | Path, figures: dict[str, dict]) -> None:
    """Replace the data of every figure on a page.

    Args:
        path: The page, made by ``new_page.py``; it is rewritten.
        figures: One figure for each ``data-gb`` name on the page.

    Raises:
        ValueError: If the names differ from the page's, the page has no place for
            the data, or the page holds a storage address or a token.
    """
    path = Path(path)
    page = path.read_text(encoding="utf-8")
    wanted = set(re.findall(r'data-gb="([^"{]+)"', page))
    if wanted != set(figures):
        raise ValueError(f"the page has {sorted(wanted)}, but got {sorted(figures)}")
    data = pack(as_arrays(figures))
    place = r'(<script type="application/octet-stream" id="gb-data">)[^<]*'
    page, count = re.subn(place, lambda found: found[1] + data, page)
    if count != 1:
        raise ValueError("the page needs one gb-data script: start from new_page.py")
    if SECRET.search(page):
        raise ValueError("the page holds a storage address or a token: take it out")
    path.write_text(page, encoding="utf-8")
    logger.success("{}: {} figures, {} kB", path, len(figures), len(page) // 1000)
