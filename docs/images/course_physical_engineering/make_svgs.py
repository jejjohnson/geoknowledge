# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Draw the running-example scene of the physical systems engineering course (scene.svg), light and dark in one file."""

from __future__ import annotations

from pathlib import Path


HERE = Path(__file__).parent

STYLE = """svg{--sky1:#bfe0f5;--sky2:#eef6fb;--ink:#1a2328;--muted:#5b6b74;--bg:#f6f8f9;--surface:#ffffff;--body:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif}
@media (prefers-color-scheme:dark){svg{--sky1:#1c2a3c;--sky2:#2a3648;--ink:#e2e9ed;--muted:#94a4ac;--bg:#11171b;--surface:#172026}}
.sl{font:600 17px var(--body);fill:var(--ink)}
.sm{font:500 13px var(--body);fill:var(--ink)}
.mk circle{fill:var(--ink);stroke:var(--bg);stroke-width:3}
.mk text{font:700 19px var(--body);fill:var(--bg);text-anchor:middle}"""


def marker(number: int, x: float, y: float) -> str:
    """One numbered stage marker."""
    return f'<g class="mk"><circle cx="{x}" cy="{y}" r="18"/><text x="{x}" y="{y + 6}">{number}</text></g>'


def scene() -> str:
    """The SWIR imager over a methane plume, with its six stages."""
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" '
        'aria-label="A SWIR imager in orbit over a methane plume: sunlight down and back through the plume, the telescope, spectrometer and cooled detector, radiator and solar array, star tracker, downlink to a ground station, and a calibration target">',
        f"<style>\n{STYLE}\n</style>",
        "<defs>"
        '<linearGradient id="pesky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>'
        '<radialGradient id="peplume"><stop offset="0" stop-color="#b4442f" stop-opacity=".75"/><stop offset="1" stop-color="#b4442f" stop-opacity="0"/></radialGradient>'
        '<marker id="pearr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink)"/></marker>'
        "</defs>",
        '<rect width="1200" height="460" fill="url(#pesky)"/>',
        # ground
        '<rect x="0" y="370" width="1200" height="90" fill="#c9b48a"/>',
        '<path d="M0,370 L1200,370" stroke="#8c7a55" stroke-width="2"/>',
        # well pad and plume
        '<rect x="330" y="350" width="40" height="20" fill="#5b6672"/><line x1="350" y1="350" x2="350" y2="325" stroke="#5b6672" stroke-width="5"/>',
        '<ellipse cx="450" cy="335" rx="120" ry="28" fill="url(#peplume)"/>',
        '<text x="300" y="400" class="sm">well pad, Q ≈ 100 kg h⁻¹</text>',
        # sunlight path
        '<g stroke="#f2a65a" stroke-width="3" stroke-dasharray="7 6" fill="none" marker-end="url(#pearr)">'
        '<line x1="120" y1="40" x2="440" y2="345"/><line x1="440" y1="345" x2="640" y2="120"/></g>',
        '<circle cx="100" cy="30" r="26" fill="#f2c14e"/>',
        '<text x="150" y="40" class="sl">sunlight crosses the plume twice at 2.3 µm</text>',
        # spacecraft
        '<g transform="translate(700,95)">'
        '<rect x="-40" y="-30" width="80" height="60" rx="4" style="fill:var(--surface);stroke:var(--ink)" stroke-width="2"/>'
        '<circle cx="-20" cy="30" r="12" fill="#2f4b5d"/>'
        '<rect x="-5" y="-22" width="30" height="14" fill="#74569f"/><rect x="-5" y="2" width="12" height="12" fill="#4f86b5"/>'
        '<rect x="40" y="-24" width="70" height="18" fill="#4f86b5"/><rect x="40" y="0" width="70" height="18" fill="#4f86b5"/>'
        '<rect x="-62" y="-30" width="18" height="50" fill="#d5dde1" stroke="#5b6b74"/>'
        '<line x1="0" y1="-30" x2="-30" y2="-75" stroke="#5b6b74" stroke-width="2"/><circle cx="-30" cy="-78" r="5" fill="#f2c14e"/>'
        "</g>",
        '<text x="760" y="40" class="sm">telescope, spectrometer, detector at 150 K</text>',
        '<text x="830" y="100" class="sm">solar array</text>',
        '<text x="560" y="70" class="sm">radiator</text>',
        '<text x="600" y="22" class="sm">star tracker</text>',
        # line of sight cone
        '<path d="M680,125 L420,360 L480,360 Z" fill="#4f86b5" opacity=".15"/>',
        # downlink
        '<path d="M760,130 L1040,330" stroke="#2a7590" stroke-width="3" stroke-dasharray="10 6" marker-end="url(#pearr)"/>',
        '<path d="M1020,370 a40,40 0 0 1 80,0" fill="#5b6b74"/><line x1="1060" y1="370" x2="1060" y2="340" stroke="#5b6b74" stroke-width="4"/>',
        '<text x="960" y="400" class="sm">ground station, X-band</text>',
        '<text x="895" y="200" class="sm">data budget</text>',
        # calibration target
        '<rect x="80" y="345" width="90" height="25" fill="#ffffff" stroke="#5b6b74"/>',
        '<text x="40" y="400" class="sm">calibration site, controlled release</text>',
        marker(1, 560, 300),
        marker(2, 760, 160),
        marker(3, 540, 95),
        marker(4, 620, 200),
        marker(5, 950, 270),
        marker(6, 200, 330),
        "</svg>",
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    # one final newline, as the end-of-file hook expects
    (HERE / "scene.svg").write_text(scene() + "\n")
