"""Write a blank method page, complete in one file, from the parts in this folder.

The three blanks (``overview.html``, ``component.html``, ``walkthrough.html``) hold
only what is theirs. What they share is written once, in ``head.html``, ``page.css``,
``figures.css`` and ``viewer.js``, and is put in here. A finished page needs nothing
but its own file.

Usage::

    pixi run python docs/templates/method-pages/new_page.py overview page.html
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Literal

import cyclopts
import numpy as np
from figures import HEAT, SPREAD, pack, scale
from loguru import logger


HERE = Path(__file__).resolve().parent
Kind = Literal["overview", "component", "walkthrough"]
INCLUDE = re.compile(r"(?:<!--|/\*) include ([\w.]+) (?:-->|\*/)\n")
FIGURE = re.compile(r'<div class="gb" data-gb="([\w-]+)">')


def placeholders() -> dict[str, dict]:
    """Return the made-up figures a blank page shows until it is filled.

    Returns:
        The readings (``data``), a solved picture (``result``) and a fitted curve
        (``settings``). Each is marked as a placeholder, which ``check_page.py``
        refuses.
    """
    rng = np.random.default_rng(0)
    lon, lat = np.linspace(-20, -8, 61), np.linspace(30, 38, 41)
    x, y = rng.uniform(-19.5, -8.5, 60), rng.uniform(30.4, 37.6, 60)

    def temperature(east: np.ndarray, north: np.ndarray) -> np.ndarray:
        waves = 3 * np.sin(east / 2.2) * np.cos(north / 1.7)
        return 18 + waves - 0.5 * (north - 34)

    def field(values: np.ndarray, name: str) -> dict:
        box = {"x": [-20, -8], "y": [30, 38]}
        return {"kind": "field", "values": values, "name": name, **box}

    def matern(lengthscale: float) -> np.ndarray:
        # k(r) = (1 + s + s²/3) exp(-s),  s = √5 r / l
        s = 5**0.5 * km / lengthscale
        return (1 + s + s**2 / 3) * np.exp(-s)

    seen = temperature(x, y) + rng.normal(0, 0.3, 60)
    dots = {"kind": "dots", "x": x, "y": y, "values": seen}
    dots |= {"size": 3.4, "name": "made up", "edge": True}
    east, north = np.meshgrid(lon, lat)
    nearest = np.hypot(east[..., None] - x, north[..., None] - y).min(axis=-1)
    unsure = 1.9 * (1 - np.exp(-nearest))
    km = np.linspace(0, 800, 161)

    heat = scale(HEAT, 13, 23, "°C")
    maps = {"kind": "maps", "box": [-20, -8, 30, 38], "axes": "lonlat"}
    maps |= {"aspect": 1.2, "placeholder": True}
    readings = {
        "title": "Placeholder: 60 made-up readings",
        "alt": "Sixty made-up dots",
        "scale": heat,
        "layers": [dots],
    }
    estimate = {
        "title": "Placeholder: the estimate",
        "alt": "A made-up map",
        "scale": heat,
        "layers": [field(temperature(east, north), "estimate"), dots],
    }
    spread = {
        "title": "Placeholder: how unsure it is",
        "alt": "A made-up map",
        "scale": scale(SPREAD, 0, 2, "°C", "max"),
        "layers": [field(unsure, "one standard deviation")],
    }
    band = {"kind": "band", "x": km, "low": matern(200), "high": matern(420)}
    band |= {"name": "90 % of the draws", "colour": "f4"}
    middle = {"kind": "line", "x": km, "y": matern(300)}
    middle |= {"name": "the middle draw", "pen": ["f4", 2, []]}
    curve = {
        "title": "Placeholder: how alike two places are",
        "alt": "A made-up curve that falls with distance",
        "unit": "correlation",
        "digits": 2,
        "layers": [band, middle],
    }
    series = {"kind": "series", "placeholder": True, "say": "% km apart"}
    series |= {"decimals": 0, "height": 220}
    return {
        "data": maps | {"columns": 1, "width": "34rem", "panels": [readings]},
        "result": maps | {"columns": 2, "panels": [estimate, spread]},
        "settings": series | {"columns": 1, "panels": [curve]},
    }


def assemble(kind: Kind) -> str:
    """Return the blank page of one kind, with the shared parts written into it.

    Args:
        kind: ``"overview"``, ``"component"`` or ``"walkthrough"``.

    Returns:
        A whole HTML document, its figures filled with placeholders.
    """

    def part(name: str) -> str:
        return (HERE / name).read_text(encoding="utf-8")

    blank = part(f"{kind}.html")
    figures = placeholders()
    # A figure the blank adds for a further example shows the result's placeholder.
    drawn = {n: figures.get(n, figures["result"]) for n in FIGURE.findall(blank)}
    page = INCLUDE.sub(lambda found: part(found[1]), blank).rstrip()
    return (
        f"{page}\n"
        "<!-- The figures: the numbers, written by figures.py, then the script that"
        " draws them. Keep both. -->\n"
        '<script type="application/octet-stream" id="gb-data">'
        f"{pack(drawn)}</script>\n"
        f"<script>\n{part('viewer.js')}</script>\n</body></html>\n"
    )


app = cyclopts.App(help=__doc__.splitlines()[0], result_action="return_value")


@app.default
def main(kind: Kind, out: Path) -> int:
    """Write a blank page to fill in.

    Args:
        kind: The kind of page.
        out: The file to write. An existing file is left alone.

    Returns:
        ``0`` when the page was written, ``1`` when ``out`` already exists.
    """
    if out.exists():
        logger.error("{} exists: choose another name, or delete it first", out)
        return 1
    out.write_text(assemble(kind), encoding="utf-8")
    logger.success("wrote {}", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(app())
