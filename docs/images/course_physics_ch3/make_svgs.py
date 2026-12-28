"""Draw the box and its walls (walls-light.svg, walls-dark.svg) of physics chapter 3."""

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


if __name__ == "__main__":
    walls().save(HERE, "walls")
