# ruff: noqa: E501  (long lines of SVG markup)
"""Write the figures of docs/background/cycle_station_map.md, as light and dark SVGs.

Run from anywhere:
pixi exec --spec python --spec fonttools --spec brotli python docs/images/background_cycle_station_map/make_svgs.py
Every point, line and number is read from results.json beside this script, which
notebooks/background/cycle_station_map.py writes. Colours are tokens, ``var(--name)``,
replaced by their light or dark value.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from svg_tex import FONT_STACK, font_faces


RESULTS = json.loads((HERE / "results.json").read_text())
POINTS = RESULTS["points"]
LAPS = RESULTS["laps"]
PALETTES = {
    "light": {
        "ink": "#0e1e28",
        "mut": "#5b6b74",
        "line": "#d5dde1",
        "panel": "#f3f6f7",
        "model": "#23796d",
        "orc": "#985710",
        "orcb": "#f3e4cf",
        "str": "#2b5d9b",
        "modelb": "#ddeeea",
    },
    "dark": {
        "ink": "#dae5ea",
        "mut": "#94a4ac",
        "line": "#2a363d",
        "panel": "#172026",
        "model": "#55b9aa",
        "orc": "#e2a65c",
        "orcb": "#33240f",
        "str": "#86ade6",
        "modelb": "#142d29",
    },
}
STYLE = (
    f"text{{fill:var(--ink);font:13px {FONT_STACK}}}"
    ".t{font-weight:700;font-size:14px}.m{fill:var(--mut)}"
    ".lo{fill:var(--orc);font-weight:600}.lm{fill:var(--model);font-weight:600}"
    ".ls{fill:var(--str);font-weight:600}.n{font-weight:700;font-size:20px}"
)
TOKEN = re.compile(r"var\(--([a-z]+)\)")


def text(x: float, y: float, label: str, kind: str = "", anchor: str = "start") -> str:
    """One label."""
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{kind}" text-anchor="{anchor}">{label}</text>'


def rule(
    x1: float, y1: float, x2: float, y2: float, token: str = "line", more: str = ""
) -> str:
    """One straight line."""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="var(--{token})" {more}/>'


def dot(x: float, y: float, height_m: float) -> str:
    """One station, in the accent colour above 2000 m."""
    token, radius = ("orc", 4.2) if height_m > 2000 else ("model", 3.2)
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="var(--{token})" fill-opacity=".75"/>'


def svg(width: int, height: int, label: str, parts: list[str]) -> str:
    """The whole figure."""
    return f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{label}">{"".join(parts)}</svg>'


def network_figure() -> str:
    """Where the stations stand, and their mean high against their height."""
    parts = [text(20, 24, "149 stations and one grid of 200 km squares", "t")]
    east, north = POINTS["east_km"], POINTS["north_km"]
    left, right, low, top = -800, 400, 3800, 5000
    scale = 366 / (right - left)

    def place(x: float, y: float) -> tuple[float, float]:
        return 40 + (x - left) * scale, 44 + (top - y) * scale

    for x in range(left, right + 1, 200):
        parts.append(rule(*place(x, low), *place(x, top)))
    for y in range(low, top + 1, 200):
        parts.append(rule(*place(left, y), *place(right, y)))
    for x, y, h in zip(east, north, POINTS["height_m"], strict=True):
        parts.append(dot(*place(x, y), h))
    parts += [
        text(40, 430, "Each square is mapped from the stations outside it."),
        text(*place(30, 4860), "ten stations above 2000 m", "lo", "end"),
    ]
    x0, x1, y0, y1 = 560, 970, 44, 410

    def point(h: float, t: float) -> tuple[float, float]:
        return x0 + h / 2700 * (x1 - x0), y1 - (t - 4) / 24 * (y1 - y0)

    parts.append(text(520, 24, "mean daytime high (°C) against height (m)", "t"))
    for t in range(5, 30, 5):
        parts += [
            rule(*point(0, t), *point(2700, t)),
            text(x0 - 8, point(0, t)[1] + 4, str(t), "m", "end"),
        ]
    for h in range(0, 2501, 500):
        parts.append(text(point(h, 4)[0], y1 + 20, str(h), "m", "middle"))
    for h, t in zip(POINTS["height_m"], POINTS["high_degC"], strict=True):
        parts.append(dot(*point(h, t), h))
    a, b = RESULTS["line"]
    parts.append(
        rule(
            *point(0, a),
            *point(2600, a + b * 2.6),
            "str",
            'stroke-width="2" stroke-dasharray="6 4"',
        )
    )
    a, b, c = RESULTS["curve"]
    path = " ".join(
        "{:.1f},{:.1f}".format(*point(h, a + b * h / 1000 + c * (h / 1000) ** 2))
        for h in range(0, 2601, 50)
    )
    parts += [
        f'<polyline points="{path}" fill="none" stroke="var(--ink)" stroke-width="2"/>',
        text(*point(2060, 13.2), "line", "ls"),
        text(*point(1340, 17.6), "curve", "t"),
    ]
    return svg(
        1000,
        446,
        "Left, the 149 stations on a map with one grid of 200 km squares; half crowd into the north-east, and the ten above 2000 m stand together in the Pyrenees. Right, their mean daytime high against height: it falls slowly near the sea and faster in the mountains, so a curve follows it and a line does not.",
        parts,
    )


def misfit_figure() -> str:
    """Reading minus map at held-out stations, for the first three laps."""
    names = [
        ("constant", "lap 1 · constant"),
        ("line", "lap 2 · line in height"),
        ("curve", "lap 3 · curve in height"),
    ]
    parts = [
        text(
            20,
            24,
            "reading minus map (°C) at held-out stations, against height (m)",
            "t",
        )
    ]
    y0, y1 = 64, 330

    def level(value: float) -> float:
        return y1 - (value + 16) / 24 * (y1 - y0)

    for index, (name, title) in enumerate(names):
        x0 = 52 + 318 * index
        x1 = x0 + 290
        parts.append(text(x0, 52, title, "t"))
        for value in range(-15, 6, 5):
            heavy = value == 0
            parts.append(
                rule(
                    x0,
                    level(value),
                    x1,
                    level(value),
                    "mut" if heavy else "line",
                    'stroke-width="1.4"' if heavy else "",
                )
            )
            if index == 0:
                parts.append(
                    text(
                        x0 - 8,
                        level(value) + 4,
                        str(value).replace("-", "−"),
                        "m",
                        "end",
                    )
                )
        for h in range(0, 2501, 500):
            parts.append(text(x0 + h / 2700 * 290, y1 + 18, str(h), "m", "middle"))
        for h, value in zip(POINTS["height_m"], POINTS["misfit"][name], strict=True):
            parts.append(dot(x0 + h / 2700 * 290, level(value), h))
        band = LAPS[name]["bands"][-1]["mean_misfit"]
        parts += [
            text(x0, y1 + 46, f"error {LAPS[name]['rmse']:.1f} °C"),
            text(
                x0 + 100,
                y1 + 46,
                f"above 2000 m: {band:+.1f} °C".replace("-", "−"),
                "lo",
            ),
        ]
    return svg(
        1000,
        392,
        "The misfit at held-out stations against height, for three laps. With a constant trend it falls steadily with height, to 12 degrees below zero above 2000 m. With a line it is near zero except above 2000 m, where the readings are 3 degrees colder than the map. With a curve the misfit stays within about 3 degrees of zero at every height, and those ten average 0.8 degrees warmer than the map.",
        parts,
    )


def route_figure() -> str:
    """The four laps as columns: the model, its score, what the misfit said, what changed."""
    high = {name: lap["high_inside_90"] for name, lap in LAPS.items()}
    columns = [
        (
            "lap 1",
            "constant",
            ["constant + field"],
            ["the misfit follows", "the mountains"],
            ["systematic:", "add a line in height"],
        ),
        (
            "lap 2",
            "line",
            ["line in height + field"],
            ["10 stations are 3 °C", "colder than the map"],
            ["systematic:", "bend the line"],
        ),
        (
            "lap 3",
            "curve",
            ["curve in height + field"],
            [
                "little pattern left, but",
                f"the bars hold {100 * high['curve']:.0f} % up high",
            ],
            ["the inference:", "carry the curve's error"],
        ),
        (
            "lap 4",
            "curve_carried",
            ["curve in height + field"],
            [f"the bars hold {100 * high['curve_carried']:.0f} %", "up high"],
            ["stop:", f"{RESULTS['seconds_per_map']:.1f} s a map"],
        ),
    ]
    parts = [
        '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mut)"/></marker></defs>'
    ]
    for y, label in (
        (66, "model"),
        (124, "held-out error"),
        (184, "what is left"),
        (258, "decision"),
    ):
        parts.append(text(14, y, label, "m"))
    for index, (title, name, model, seen, decision) in enumerate(columns):
        x = 124 + 220 * index
        last = index == len(columns) - 1
        parts += [
            f'<rect x="{x}" y="14" width="196" height="200" rx="6" fill="var(--panel)" stroke="var(--line)"/>',
            f'<rect x="{x}" y="228" width="196" height="58" rx="6" fill="var(--{"modelb" if last else "orcb"})" stroke="var(--{"model" if last else "orc"})"/>',
            text(x + 12, 38, title, "t"),
            text(x + 12, 66, model[0]),
            text(x + 12, 128, f"{LAPS[name]['rmse']:.2f} °C", "n"),
            text(x + 12, 176, seen[0]),
            text(x + 12, 194, seen[1]),
            text(x + 12, 252, decision[0], "lm" if last else "lo"),
            text(x + 12, 272, decision[1]),
        ]
        if not last:
            parts.append(
                rule(
                    x + 198,
                    257,
                    x + 217,
                    257,
                    "mut",
                    'stroke-width="1.8" marker-end="url(#a)"',
                )
            )
    return svg(
        1000,
        300,
        "Four laps of the modeling cycle. Lap 1, a constant and a field, error 3.65 degrees, the misfit follows the mountains, so add a line in height. Lap 2, error 1.14, ten stations are 3 degrees colder than the map, so bend the line. Lap 3, error 0.93, little pattern left, but the error bars are too narrow up high, so carry the error of the curve. Lap 4, error 0.94, the bars hold 90 percent up high, stop.",
        parts,
    )


FIGURES = {
    "station_map_network": network_figure(),
    "station_map_misfit": misfit_figure(),
    "station_map_route": route_figure(),
}


def main() -> None:
    """Write every figure in both palettes."""
    for name, markup in FIGURES.items():
        head = markup.index(">") + 1
        labels = re.findall(r"<text[^>]*>([^<]*)</text>", markup)
        style = font_faces("".join(sorted(set("".join(labels) + " ")))) + STYLE
        styled = markup[:head] + f"<style>{style}</style>" + markup[head:]
        styled = styled.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        for theme, palette in PALETTES.items():
            painted = TOKEN.sub(
                lambda match, palette=palette: palette[match.group(1)], styled
            )
            (HERE / f"{name}-{theme}.svg").write_text(painted + "\n")


if __name__ == "__main__":
    main()
