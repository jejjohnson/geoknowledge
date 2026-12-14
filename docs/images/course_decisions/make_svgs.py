# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Draw the running-example scene of the decisions and incentives course (scene.svg), light and dark in one file."""

from __future__ import annotations

from pathlib import Path


HERE = Path(__file__).parent

STYLE = """svg{--sky1:#bfe0f5;--sky2:#eef6fb;--ink:#1a2328;--muted:#5b6b74;--bg:#f6f8f9;--surface:#ffffff;--body:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif}
@media (prefers-color-scheme:dark){svg{--sky1:#1c2a3c;--sky2:#2a3648;--ink:#e2e9ed;--muted:#94a4ac;--bg:#11171b;--surface:#172026}}
.sm{font:500 13px var(--body);fill:var(--ink)}
.sx{font:500 11px var(--body);fill:var(--muted)}
.mk circle{fill:var(--ink);stroke:var(--bg);stroke-width:3}
.mk text{font:700 19px var(--body);fill:var(--bg);text-anchor:middle}"""

ACCENT = "#c8642a"


def marker(number: int, x: float, y: float) -> str:
    """One numbered stage marker."""
    return f'<g class="mk"><circle cx="{x}" cy="{y}" r="18"/><text x="{x}" y="{y + 6}">{number}</text></g>'


def card(x: float, y: float, w: float, title: str, lines: list[str]) -> str:
    """A rounded card with a title and muted lines."""
    h = 30 + 17 * len(lines)
    body = "".join(
        f'<text x="12" y="{40 + 17 * i}" class="sx">{line}</text>'
        for i, line in enumerate(lines)
    )
    return f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" rx="8" style="fill:var(--surface)" opacity=".94"/><text x="12" y="21" class="sm">{title}</text>{body}</g>'


def satellite(x: float, y: float) -> str:
    """A small satellite."""
    return (
        f'<g transform="translate({x},{y})"><rect x="-16" y="-11" width="32" height="22" rx="3" style="fill:var(--ink)"/>'
        '<rect x="-60" y="-5" width="40" height="10" fill="#4f86b5"/><rect x="20" y="-5" width="40" height="10" fill="#4f86b5"/></g>'
    )


def arrow(path: str) -> str:
    """A curved arrow along a path."""
    return f'<path d="{path}" fill="none" stroke="var(--ink)" stroke-width="2.5" marker-end="url(#dearr)"/>'


def scene() -> str:
    """The notification decision as a loop, with its six stages."""
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" '
        'aria-label="The notification decision as a loop: a satellite detects a plume with a probability that it is real, an analyst decides whether to notify, hold or task another overpass, a second satellite is tasked, the operator responds given its costs and the chance of being seen, a follow-up measurement verifies the result, and the emissions avoided are valued against the cost of false alarms">',
        f"<style>\n{STYLE}\n</style>",
        "<defs>"
        '<linearGradient id="desky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>'
        '<radialGradient id="deplume"><stop offset="0" stop-color="#b4442f" stop-opacity=".6"/><stop offset="1" stop-color="#b4442f" stop-opacity="0"/></radialGradient>'
        '<marker id="dearr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink)"/></marker>'
        "</defs>",
        '<rect width="1200" height="460" fill="url(#desky)"/>',
        # ground and facility
        '<rect x="0" y="394" width="1200" height="66" fill="#c9b48a"/>',
        '<rect x="150" y="368" width="44" height="26" fill="#5b6672"/><line x1="184" y1="368" x2="184" y2="336" stroke="#5b6672" stroke-width="5"/>',
        '<ellipse cx="250" cy="330" rx="90" ry="22" fill="url(#deplume)"/>',
        '<text x="20" y="440" style="font:500 13px var(--body);fill:#1a2328">a Permian well pad and its operator</text>',
        # stage 1: detection
        satellite(140, 60),
        '<line x1="140" y1="74" x2="240" y2="318" stroke="#4f86b5" stroke-width="2" stroke-dasharray="4 5"/>',
        card(
            20, 110, 180, "detection", ["P(real) = 0.7", "rate 180 kg h⁻¹ (110 to 290)"]
        ),
        # stage 2: decision
        '<g transform="translate(420,150)"><path d="M0,-58 L80,0 L0,58 L-80,0 Z" style="fill:var(--surface)" opacity=".94" stroke="var(--ink)" stroke-width="1.5"/>'
        '<text x="0" y="-6" class="sm" text-anchor="middle">notify, hold</text><text x="0" y="12" class="sm" text-anchor="middle">or look again?</text></g>',
        arrow("M205,140 C280,130 310,140 338,148"),
        '<text x="250" y="122" class="sx">expected loss</text>',
        # stage 3: tasking
        satellite(640, 60),
        arrow("M470,110 C520,70 560,62 578,62"),
        '<text x="500" y="56" class="sx">value of information</text>',
        # stage 4: operator response
        card(
            520,
            250,
            210,
            "operator",
            ["repair, deny, or vent when", "no satellite passes?"],
        ),
        arrow("M440,210 C460,240 490,262 516,272"),
        '<text x="368" y="250" class="sx">notice</text>',
        '<line x1="518" y1="300" x2="230" y2="360" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="3 4"/>',
        # stage 5: verification
        satellite(900, 60),
        '<line x1="900" y1="74" x2="830" y2="300" stroke="#4f86b5" stroke-width="2" stroke-dasharray="4 5"/>',
        card(780, 140, 200, "verify", ["measured, not reported:", "did it stop?"]),
        arrow("M732,280 C760,270 790,240 800,214"),
        # stage 6: value
        card(980, 250, 205, "value", ["tonnes avoided × SC", "− false-alarm cost"]),
        arrow("M984,190 C1020,200 1050,220 1070,246"),
        # loop back
        '<path d="M1080,316 L1080,350 Q1080,368 1062,368 L486,368 Q468,368 467,350 L458,218" fill="none" stroke="var(--muted)" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#dearr)"/>',
        '<text x="760" y="386" class="sx">the loop: the next threshold, the next season</text>',
        marker(1, 28, 92),
        marker(2, 420, 72),
        marker(3, 700, 60),
        marker(4, 742, 268),
        marker(5, 992, 140),
        marker(6, 1180, 238),
        "</svg>",
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    # one final newline, as the end-of-file hook expects
    (HERE / "scene.svg").write_text(scene() + "\n")
