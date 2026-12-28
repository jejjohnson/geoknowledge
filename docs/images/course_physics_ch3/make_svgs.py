"""Draw the sketches of physics chapter 3: boxes, walls, and what crosses them."""

from __future__ import annotations

import sys
from pathlib import Path


HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from svg_kit import Figure


def walls() -> Figure:
    """One box of sea, and what crosses its top, its floor and its sides."""
    figure = Figure(560, 372)
    figure.rect(150, 120, 260, 140, fill="data_band", stroke="data")
    figure.text(280, 172, "the box", "name", anchor="middle")
    figure.text(280, 197, "heat it holds", anchor="middle")
    figure.text(280, 222, "$\\rho_0 c_p h T$", "name", anchor="middle")
    figure.path("M200 62 V116", "data", width=2.6)
    figure.text(200, 48, "sunlight", "strong", colour="data", anchor="middle")
    figure.path("M350 116 V62", "describe", width=2.6)
    figure.text(
        350, 30, "glow, evaporation,", "strong", colour="describe", anchor="middle"
    )
    figure.text(
        350, 48, "contact with the air", "strong", colour="describe", anchor="middle"
    )
    figure.text(24, 92, "surface", "note")
    figure.path("M200 264 V318", "data", width=2.6, dash=True)
    figure.text(200, 340, "sunlight that", "strong", colour="data", anchor="middle")
    figure.text(200, 358, "passes through", "strong", colour="data", anchor="middle")
    figure.path("M350 318 V264", "fit", width=2.6, tail=True)
    figure.text(350, 340, "mixing with the", "strong", colour="fit", anchor="middle")
    figure.text(350, 358, "water below", "strong", colour="fit", anchor="middle")
    figure.text(24, 296, "floor", "note")
    figure.path("M84 190 H146", "physics", width=2.6)
    figure.path("M414 190 H476", "physics", width=2.6)
    figure.text(24, 174, "sides", "note")
    figure.text(24, 195, "currents", "strong", colour="physics")
    figure.text(484, 195, "currents", "strong", colour="physics")
    return figure


def shared() -> Figure:
    """Two boxes with one wall in common, and three arrows."""
    figure = Figure(560, 178)
    for x, name in [(110, "left box"), (280, "right box")]:
        figure.rect(x, 52, 170, 92, fill="data_band", stroke="data")
        figure.text(x + 85, 134, name, "note", anchor="middle")
    for x, number in [(110, "5"), (280, "3"), (450, "1")]:
        figure.path(f"M{x - 34} 92 H{x + 34}", "physics", width=3)
        figure.text(x, 34, number, "name", colour="physics", anchor="middle")
    figure.text(195, 98, "?", "name", anchor="middle")
    figure.text(365, 98, "?", "name", anchor="middle")
    figure.text(280, 170, "the wall they share", "note", anchor="middle")
    return figure


def thin() -> Figure:
    """One thin layer: what enters at x, what leaves a little further."""
    figure = Figure(560, 200)
    figure.rect(230, 46, 100, 110, fill="data_band", stroke="data")
    figure.path("M130 100 H224", "physics", width=5)
    figure.path("M336 100 H430", "physics", width=2.5)
    figure.text(177, 82, "enters", "strong", colour="physics", anchor="middle")
    figure.text(177, 128, "$J(x)$", "name", anchor="middle")
    figure.text(383, 82, "leaves", "strong", colour="physics", anchor="middle")
    figure.text(383, 128, "$J(x + \\Delta x)$", "name", anchor="middle")
    figure.text(280, 106, "$\\phi \\Delta x$", "name", anchor="middle")
    figure.text(280, 32, "what it holds", "note", anchor="middle")
    figure.path("M230 172 H330", "muted", tail=True)
    figure.text(280, 194, "$\\Delta x$", "text", anchor="middle")
    return figure


def slab() -> Figure:
    """The slab of water that goes through a wall in a given time."""
    figure = Figure(560, 200)
    figure.rect(150, 50, 180, 100, fill="physics_band", stroke="physics")
    figure.path("M330 28 V172", "ink", width=3, head=False)
    figure.text(330, 20, "the wall", "strong", anchor="middle")
    figure.text(240, 94, "this water", "text", anchor="middle")
    figure.text(240, 114, "goes through", "text", anchor="middle")
    figure.path("M346 100 H440", "physics", width=3)
    figure.text(393, 86, "$u$", "name", anchor="middle")
    figure.path("M150 168 H326", "muted", tail=True)
    figure.text(238, 192, "$u \\Delta t$", "name", anchor="middle")
    return figure


def swap() -> Figure:
    """Two boxes that swap the same amount of water through their wall."""
    figure = Figure(560, 190)
    figure.rect(90, 40, 190, 110, fill="data_band", stroke="data")
    figure.rect(280, 40, 190, 110, fill="describe_band", stroke="describe")
    figure.text(150, 100, "20 °C", "name", anchor="middle")
    figure.text(410, 100, "16 °C", "name", anchor="middle")
    figure.path("M225 78 H335", "data", width=3)
    figure.path("M335 116 H225", "describe", width=3)
    figure.text(
        280, 26, "warm water goes right", "strong", colour="data", anchor="middle"
    )
    figure.text(
        280,
        176,
        "as much cool water goes left",
        "strong",
        colour="describe",
        anchor="middle",
    )
    return figure


# How far to cut each sketch on the left, and its width: a phone shows them larger.
CROPS = {"shared": (66, 428), "thin": (122, 316), "slab": (138, 314), "swap": (82, 396)}


if __name__ == "__main__":
    for draw in (walls, shared, thin, slab, swap):
        name = draw.__name__
        draw().save(HERE, name)
        if name not in CROPS:
            continue
        left, width = CROPS[name]
        for theme in ("light", "dark"):
            path = HERE / f"{name}-{theme}.svg"
            text = path.read_text().replace(
                'viewBox="0 0 560', f'viewBox="{left} 0 {width}', 1
            )
            path.write_text(text.replace('width="560"', f'width="{width}"', 1))
