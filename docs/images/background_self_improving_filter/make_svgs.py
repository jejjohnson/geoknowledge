# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the figures of the self-improving filter page, as light and dark SVGs.

Run from anywhere, with Node on the path:
pixi exec --spec python --spec fonttools --spec brotli python docs/images/background_self_improving_filter/make_svgs.py
Every number comes from ``results.json``, which notebooks/background/self_improving_filter.py writes.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from svg_kit import Figure


DATA = json.loads((HERE / "results.json").read_text())
LOOPS = DATA["loops"]
FLOOR = LOOPS["told the truth, look"]["real"]


def cycle() -> Figure:
    """The modelling cycle of the decision stack, its loops numbered, and a fourth one."""
    f = Figure(780, 806)
    f.box(
        140, 8, 500, 66, "Real-world system", ("the ocean as it is, never seen whole",)
    )
    f.path("M390 74V100H260V126")
    f.path("M390 100H520V126")
    f.box(
        140,
        130,
        240,
        86,
        "Model",
        ("how the state moves on:", "drift, damping, noise"),
        tone="physics",
    )
    f.box(
        400,
        130,
        240,
        86,
        "Observations",
        ("what we see, and where", "we chose to look"),
        tone="data",
    )
    f.path("M260 216V240H520V216", head=False)
    f.path("M390 240V262")
    f.box(
        140,
        266,
        500,
        66,
        "Compare",
        ("how well did the forecast predict the new data?",),
        tone="orch",
    )
    f.path("M390 332V352H260V382")
    f.path("M390 352H520V382")
    f.text(250, 372, "random", "note", anchor="end")
    f.text(530, 372, "systematic", "note")
    f.box(
        140,
        386,
        240,
        86,
        "Inner loop",
        ("update the belief about", "the state"),
        tone="fit",
    )
    f.box(
        400,
        386,
        240,
        86,
        "Outer loop",
        ("revise a rung of the ladder:", "noise, closure, physics"),
    )
    f.path("M260 472V512")
    f.text(270, 497, "the belief", "note")
    f.box(
        140,
        516,
        500,
        66,
        "Decide",
        ("the policy: which action to take, given the belief",),
        tone="decide",
    )
    f.path("M260 582V672", "flag")
    f.text(270, 622, "what it chose, and", "note")
    f.text(270, 639, "how that turned out", "note")
    f.path("M520 676V586", "flag")
    f.text(504, 660, "better settings", "note", anchor="end")
    f.box(
        140,
        676,
        500,
        86,
        "Improve the policy",
        ("change how we decide, judged on data the policy", "did not pick for itself"),
        tone="describe",
    )
    f.path("M140 429H106V173H136")
    f.text(96, 301, "the belief is the next prior", "note", anchor="middle", turn=-90)
    f.path("M140 549H50V41H136", "decide")
    f.text(
        40,
        295,
        "control: the action changes the system",
        "note",
        anchor="middle",
        turn=-90,
    )
    f.path("M640 429H674V100H526", dash=True)
    f.text(684, 265, "the ladder", "note", anchor="middle", turn=90)
    f.path("M640 549H730V173H644", "decide", dash=True)
    f.text(
        740,
        361,
        "tasking: the action changes what is seen",
        "note",
        anchor="middle",
        turn=90,
    )
    for x, y, number, colour in [(106, 429, 1, "ink"), (674, 429, 2, "ink"), (50, 549, 3, "decide"), (730, 549, 3, "decide"), (520, 622, 4, "flag")]:  # fmt: skip
        f.badge(x, y, number, colour)
    return f


def ocean() -> Figure:
    """The true size of the noise in each box, against the filter's first guess."""
    f = Figure(780, 236)
    left, right, top, bottom = 52, 770, 38, 182
    wide = (right - left) / 24

    def up(v: float) -> float:
        return bottom - (bottom - top) * v / 8

    for v in (0, 4, 8):
        f.path(f"M{left} {up(v):.1f}H{right}", "line", width=1, head=False)
        f.text(left - 8, up(v) + 4, f"{v} cm" if v else "0", "note", anchor="end")
    for i, v in enumerate(DATA["sigma_true"]):
        f.rect(
            left + i * wide + 1.5, up(v), wide - 3, bottom - up(v), fill="data", rx=2
        )
    f.path(f"M{left} {up(4):.1f}H{right}", "fit", width=2.2, dash=True, head=False)
    f.text(
        right,
        up(4) - 9,
        "the filter\N{RIGHT SINGLE QUOTATION MARK}s first guess",
        "strong",
        colour="fit",
        anchor="end",
    )
    f.text(left + 8.5 * wide, 24, "the jet", "strong", anchor="middle")
    f.text(left, 206, "24 boxes, 50 km each", "note")
    f.text(right - 60, 206, "eddies drift this way", "note", anchor="end")
    f.path(f"M{right - 52} 202H{right}")
    return f


class Chart:
    """Errors in cm against the generation, on axes from 0 to ``top_value``."""

    def __init__(
        self, f: Figure, x: float, y: float, w: float, h: float, count: int, every: int
    ) -> None:
        self.f, self.x, self.y, self.w, self.h, self.count = f, x, y, w, h, count
        for v in (0, 2, 4, 6, 8):
            f.path(f"M{x} {self.up(v):.1f}H{x + w}", "line", width=1, head=False)
            f.text(x - 9, self.up(v) + 4, str(v), "note", anchor="end")
        for i in range(0, count, every):
            f.text(self.across(i), y + h + 20, str(i + 1), "note", anchor="middle")
        f.text(x + w / 2, y + h + 40, "generation", "note", anchor="middle")

    def across(self, i: float) -> float:
        """The x of generation ``i``, counted from 0."""
        return self.x + self.w * i / (self.count - 1)

    def up(self, v: float) -> float:
        """The y of an error of ``v`` cm."""
        return self.y + self.h * (1 - v / 9)

    def line(
        self, values: list[float], colour: str, *, dots: bool = True, width: float = 2.6
    ) -> None:
        """One series, with a dot per generation."""
        points = [(self.across(i), self.up(v)) for i, v in enumerate(values)]
        self.f.path(
            "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points),
            colour,
            width=width,
            head=False,
        )
        for x, y in points if dots else []:
            self.f.dot(x, y, 3, colour)


def curves() -> Figure:
    """The real error by generation as loops are added; the other combinations in grey."""
    f = Figure(780, 400)
    c = Chart(f, 34, 14, 500, 330, 10, 1)
    shown = [
        ("cycle", "Cycling only", "flag", -4),
        ("no_cycling", "No cycling", "orch", 12),
        ("cycle+drift", "+ learn the drift", "physics", -12),
        ("cycle+drift+noise", "+ learn the noise", "data", 12),
        ("cycle+drift+noise+look", "+ choose where to look", "fit", -4),
    ]
    names = [name for name, *_ in shown]
    for name, run in LOOPS.items():
        if name.startswith("cycle") and "rota" not in name and name not in names:
            c.line(run["real_by_generation"], "ghost", dots=False, width=1.5)
    for name, label, colour, dy in shown:
        values = LOOPS[name]["real_by_generation"]
        c.line(values, colour)
        f.text(
            550,
            c.up(values[-1]) + 5 + dy,
            f"{label}: {LOOPS[name]['real']:.2f} cm",
            "strong",
            colour=colour,
        )
    f.path(
        f"M{c.x} {c.up(FLOOR):.1f}H{c.x + c.w}", "ink", width=1.4, dash=True, head=False
    )
    f.text(c.x + 8, c.up(FLOOR) + 20, f"the floor: {FLOOR:.2f} cm", "note")
    return f


def bars(rows: list[tuple[str, str, bool]]) -> Figure:
    """One bar per run: its label, the real error of the run, and whether it stands out."""
    f = Figure(780, 36 * len(rows) + 8)
    for i, (label, name, strong) in enumerate(rows):
        y, v = 6 + i * 36, LOOPS[name]["real"]
        f.text(208, y + 18, label, "strong" if strong else "text", anchor="end")
        f.rect(222, y, 470 * v / 8.5, 26, fill="fit" if strong else "ghost", rx=4)
        f.text(232 + 470 * v / 8.5, y + 18, f"{v:.2f} cm", "strong")
    return f


def system() -> Figure:
    """Loop 2 one rung at a time, with the visits on a rota."""
    return bars([("Nothing learned", "cycle", False), ("Noise only", "cycle+noise", False), ("Drift only", "cycle+drift", False), ("Drift and noise", "cycle+drift+noise", True)])  # fmt: skip


def together() -> Figure:
    """Loops 2 and 3, alone and together, with the drift learned in all four."""
    return bars([("Rota, noise not learned", "cycle+drift", False), ("Policy only", "cycle+drift+look", False), ("Learned noise only", "cycle+drift+noise", False), ("Both", "cycle+drift+noise+look", True)])  # fmt: skip


def insurance() -> Figure:
    """Loop 4: how many of the three visits stay on the rota."""
    both = "cycle+drift+noise+look"
    return bars([("0 visits on the rota", both, True), ("1 of 3", f"{both}, 1 on the rota", False), ("2 of 3", f"{both}, 2 on the rota", False), ("3 of 3, all rota", "cycle+drift+noise", False)])  # fmt: skip


def examiners() -> Figure:
    """The real and the reported error of one filter, tuned by two different scores."""
    f = Figure(780, 330)
    panels = [
        (30, "Scored by its own error bars", "own", (10.4, 6.4, "end"), (5.6, 1.1, "end")),
        (430, "Scored on forecasts of new data", "new data", (8, 2.5, "middle"), (2.4, 5.6, "start")),
    ]  # fmt: skip
    for x, title, name, real_at, reported_at in panels:
        f.text(x, 18, title, "name")
        c = Chart(f, x, 34, 336, 240, 16, 5)
        c.line(DATA["examiners"][name]["reported_by_generation"], "data")
        c.line(DATA["examiners"][name]["real_by_generation"], "describe")
        for label, colour, (i, v, anchor) in [("real error", "describe", real_at), ("reported error", "data", reported_at)]:  # fmt: skip
            f.text(c.across(i), c.up(v), label, "strong", colour=colour, anchor=anchor)
    return f


FIGURES = {
    "cycle": cycle,
    "ocean": ocean,
    "curves": curves,
    "system": system,
    "together": together,
    "insurance": insurance,
    "examiners": examiners,
}


if __name__ == "__main__":
    for name, draw in FIGURES.items():
        draw().save(HERE, name)
