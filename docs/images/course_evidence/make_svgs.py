# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Draw the running-example scene of the evidence and attribution course (scene.svg), light and dark in one file."""

from __future__ import annotations

from pathlib import Path


HERE = Path(__file__).parent

STYLE = """svg{--sky1:#bfe0f5;--sky2:#eef6fb;--ink:#1a2328;--muted:#5b6b74;--bg:#f6f8f9;--surface:#ffffff;--body:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif}
@media (prefers-color-scheme:dark){svg{--sky1:#1c2a3c;--sky2:#2a3648;--ink:#e2e9ed;--muted:#94a4ac;--bg:#11171b;--surface:#172026}}
.sl{font:600 17px var(--body);fill:var(--ink)}
.sm{font:500 13px var(--body);fill:var(--ink)}
.sx{font:500 11px var(--body);fill:var(--muted)}
.mk circle{fill:var(--ink);stroke:var(--bg);stroke-width:3}
.mk text{font:700 19px var(--body);fill:var(--bg);text-anchor:middle}"""

NOTIFIED = "#c8642a"
COMPARISON = "#4f86b5"


def marker(number: int, x: float, y: float) -> str:
    """One numbered stage marker."""
    return f'<g class="mk"><circle cx="{x}" cy="{y}" r="18"/><text x="{x}" y="{y + 6}">{number}</text></g>'


def pad(x: float, notified: bool) -> str:
    """A well pad: a tank and a flare stack, with an envelope above it if it was notified."""
    body = f'<rect x="{x}" y="372" width="34" height="22" fill="#5b6672"/><line x1="{x + 26}" y1="372" x2="{x + 26}" y2="346" stroke="#5b6672" stroke-width="4"/>'
    if notified:
        body += (
            f'<g transform="translate({x + 2},318)"><rect width="30" height="20" rx="2" fill="{NOTIFIED}"/>'
            f'<path d="M0,0 L15,11 L30,0" fill="none" stroke="#ffffff" stroke-width="2"/></g>'
        )
    return body


def series(points: list[tuple[float, float]], colour: str) -> str:
    """A line through the given points."""
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x},{y}" for i, (x, y) in enumerate(points)
    )
    return f'<path d="{path}" fill="none" stroke="{colour}" stroke-width="3"/>'


def scene() -> str:
    """The notification question, from a detection to a claim, with its six stages."""
    pads = "".join(
        pad(x, n)
        for x, n in [
            (60, True),
            (150, False),
            (240, True),
            (330, False),
            (420, True),
            (510, False),
        ]
    )
    notified_line = [
        (760, 210),
        (800, 205),
        (840, 212),
        (880, 206),
        (920, 208),
        (960, 238),
        (1000, 252),
        (1040, 258),
        (1080, 262),
        (1120, 260),
    ]
    comparison_line = [
        (760, 222),
        (800, 218),
        (840, 224),
        (880, 219),
        (920, 221),
        (960, 225),
        (1000, 229),
        (1040, 226),
        (1080, 231),
        (1120, 229),
    ]
    spec_dots = "".join(
        f'<line x1="{x}" y1="{y - 9}" x2="{x}" y2="{y + 9}" stroke="var(--muted)" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="3" fill="{NOTIFIED}"/>'
        for x, y in zip(
            range(790, 1125, 21),
            [
                418,
                416,
                414,
                413,
                412,
                410,
                409,
                408,
                406,
                405,
                404,
                402,
                401,
                399,
                396,
                392,
            ],
            strict=True,
        )
    )
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" '
        'aria-label="The notification question as a scene: a satellite detects plumes over Permian well pads, a plume is traced to its pad and operator, some pads receive a notification, and two emission records, notified and comparison sites, are compared before and after the notification against a baseline period, with the claim checked across many analysis choices">',
        f"<style>\n{STYLE}\n</style>",
        "<defs>"
        '<linearGradient id="evsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>'
        '<radialGradient id="evplume"><stop offset="0" stop-color="#b4442f" stop-opacity=".6"/><stop offset="1" stop-color="#b4442f" stop-opacity="0"/></radialGradient>'
        '<marker id="evarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink)"/></marker>'
        "</defs>",
        '<rect width="1200" height="460" fill="url(#evsky)"/>',
        # basin floor and pads
        '<rect x="0" y="394" width="620" height="66" fill="#c9b48a"/>',
        pads,
        '<text x="20" y="440" style="font:500 13px var(--body);fill:#1a2328">Permian well pads: some notified, some not</text>',
        # plume and its attribution
        '<ellipse cx="320" cy="330" rx="95" ry="22" fill="url(#evplume)"/>',
        '<path d="M380,296 C340,320 300,336 272,350" stroke="var(--ink)" stroke-width="2" stroke-dasharray="4 4" fill="none" marker-end="url(#evarr)"/>',
        '<g transform="translate(360,250)"><rect x="0" y="0" width="200" height="46" rx="8" style="fill:var(--surface)" opacity=".92"/>'
        '<text x="10" y="20" class="sm">pad C, operator X</text><text x="10" y="37" class="sx">posterior over sources</text></g>',
        # satellite
        '<g transform="translate(150,60)"><rect x="-18" y="-12" width="36" height="24" rx="3" style="fill:var(--ink)"/>'
        '<rect x="-70" y="-6" width="46" height="12" fill="#4f86b5"/><rect x="24" y="-6" width="46" height="12" fill="#4f86b5"/></g>',
        '<line x1="150" y1="75" x2="300" y2="318" stroke="#4f86b5" stroke-width="2" stroke-dasharray="4 5"/>',
        '<text x="40" y="118" class="sm">a plume above the detection limit</text>',
        # chart: baseline, notification, two series
        '<g><rect x="700" y="40" width="470" height="300" rx="8" style="fill:var(--surface)" opacity=".94"/>'
        '<text x="716" y="66" class="sm">persistence of emissions</text>'
        '<rect x="760" y="120" width="180" height="180" fill="var(--muted)" opacity=".12"/>'
        '<text x="766" y="138" class="sx">baseline</text>'
        '<line x1="940" y1="110" x2="940" y2="300" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="5 4"/>'
        '<text x="946" y="124" class="sx">notification</text>'
        '<line x1="750" y1="300" x2="1140" y2="300" style="stroke:var(--ink)"/>'
        '<text x="1110" y="318" class="sx">time</text>'
        + series(notified_line, NOTIFIED)
        + series(comparison_line, COMPARISON)
        + '<path d="M1128,232 L1128,256" stroke="var(--ink)" stroke-width="2" marker-start="url(#evarr)" marker-end="url(#evarr)"/>'
        '<text x="1080" y="196" class="sx">effect?</text>'
        f'<g style="font:500 12px var(--body)"><text x="716" y="90" style="fill:{NOTIFIED}">notified sites</text><text x="830" y="90" style="fill:{COMPARISON}">comparison sites</text></g></g>',
        # specification curve
        '<g><rect x="700" y="360" width="470" height="88" rx="8" style="fill:var(--surface)" opacity=".94"/>'
        '<text x="716" y="380" class="sm">the effect under every defensible choice</text>'
        '<line x1="780" y1="430" x2="1140" y2="430" stroke="var(--muted)" stroke-dasharray="3 3"/>'
        + spec_dots
        + "</g>",
        marker(1, 300, 290),
        marker(2, 580, 273),
        marker(3, 60, 300),
        marker(4, 742, 152),
        marker(5, 1150, 196),
        marker(6, 690, 404),
        "</svg>",
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    # one final newline, as the end-of-file hook expects
    (HERE / "scene.svg").write_text(scene() + "\n")
