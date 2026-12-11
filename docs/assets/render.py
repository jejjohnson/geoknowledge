"""Render the GeoKnowledge assets: the icon and the two logos.

Every output is a plain SVG written next to this file. The icon shares the tile
of GeoStack and its libraries (a 120-unit rounded square, r = 26) in a
violet-to-teal gradient, a sibling of GeoStack's blue-to-teal. Its glyph is an
open book whose page lines are the levels of a parse tree: a sentence at the
root, its clauses below, and the method chosen for each clause at the leaves,
which is how the knowledge base reads a problem.

The logos come in a light and a dark variant for GitHub's ``<picture>`` /
``prefers-color-scheme`` switch.

Run from the repo root (any Python 3.12+, no dependencies)::

    python docs/assets/render.py
"""

from __future__ import annotations

from pathlib import Path


OUT = Path(__file__).resolve().parent

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

# Violet to teal: the knowledge base's hue to GeoStack's states.
C1, C2 = "#7C3AED", "#0D9488"
INK = "#6D28D9"
ACCENT = {"light": "#6D28D9", "dark": "#C4B5FD"}
TEXT = {"light": "#1F2937", "dark": "#E5E7EB"}
W = "#FFFFFF"

# The tree: one root, two clauses, four leaves, as (x, y, radius, opacity).
NODES = [
    (64, 52, 5.5, 1.0),
    (44, 68, 4.5, 0.9),
    (84, 68, 4.5, 0.9),
    (34, 84, 4.0, 0.75),
    (54, 84, 4.0, 0.75),
    (74, 84, 4.0, 0.75),
    (94, 84, 4.0, 0.75),
]
EDGES = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
LEVELS = (52, 68, 84)


def glyph_book_tree() -> str:
    """An open book; on its pages, one faint line per level of a parse tree."""
    top, bottom = 36, 104
    pages = (
        f'<path d="M64 {top} C52 {top - 7} 38 {top - 9} 24 {top - 7}'
        f" L24 {bottom - 7} C38 {bottom - 9} 52 {bottom - 7} 64 {bottom}"
        f' Z" fill="{W}" fill-opacity="0.95"/>'
        f'<path d="M64 {top} C76 {top - 7} 90 {top - 9} 104 {top - 7}'
        f" L104 {bottom - 7} C90 {bottom - 9} 76 {bottom - 7} 64 {bottom}"
        f' Z" fill="{W}" fill-opacity="0.75"/>'
    )
    lines = "".join(
        f'<path d="M30 {y + 1} C42 {y - 1} 52 {y} 60 {y + 2}" stroke="{INK}"'
        ' stroke-width="2" stroke-opacity="0.25" fill="none"/>'
        f'<path d="M68 {y + 2} C76 {y} 86 {y - 1} 98 {y + 1}" stroke="{INK}"'
        ' stroke-width="2" stroke-opacity="0.25" fill="none"/>'
        for y in LEVELS
    )
    edges = "".join(
        f'<line x1="{NODES[a][0]}" y1="{NODES[a][1]}" x2="{NODES[b][0]}"'
        f' y2="{NODES[b][1]}" stroke="{INK}" stroke-width="3"'
        ' stroke-linecap="round" stroke-opacity="0.85"/>'
        for a, b in EDGES
    )
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" fill-opacity="{a}"/>'
        for x, y, r, a in NODES
    )
    return pages + lines + edges + nodes


def tile(gid: str, x: float = 0, y: float = 0, size: float = 128) -> str:
    """The gradient tile with the book-and-tree glyph, at (x, y), ``size`` wide."""
    s = size / 128
    return (
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{C1}"/><stop offset="1" stop-color="{C2}"/>'
        "</linearGradient></defs>"
        f'<g transform="translate({x} {y}) scale({s:g})">'
        f'<rect x="4" y="4" width="120" height="120" rx="26" fill="url(#{gid})"/>'
        f"{glyph_book_tree()}</g>"
    )


def svg(width: int, height: int, label: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"'
        f' viewBox="0 0 {width} {height}" role="img" aria-label="{label}">\n'
        f"<title>{label}</title>\n{body}\n</svg>\n"
    )


def write_icon() -> None:
    (OUT / "icon.svg").write_text(svg(128, 128, "GeoKnowledge", tile("ic")))


def write_logos() -> None:
    for mode in ("light", "dark"):
        body = tile(f"logo-{mode}", x=6, y=6) + (
            f'<text x="154" y="92" font-family="{SANS}" font-size="72"'
            f' font-weight="700" letter-spacing="-1.5" fill="{TEXT[mode]}">'
            f'Geo<tspan fill="{ACCENT[mode]}">Knowledge</tspan></text>'
        )
        (OUT / f"logo-{mode}.svg").write_text(svg(690, 140, "GeoKnowledge", body))


if __name__ == "__main__":
    write_icon()
    write_logos()
