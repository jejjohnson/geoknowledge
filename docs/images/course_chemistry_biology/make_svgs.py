# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Draw the running-example scene of the chemistry and biology course (scene.svg), light and dark in one file."""

from __future__ import annotations

from pathlib import Path


HERE = Path(__file__).parent

STYLE = """svg{--sky1:#bfe0f5;--sky2:#eef6fb;--ink:#1a2328;--muted:#5b6b74;--bg:#f6f8f9;--surface:#ffffff;--body:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif}
@media (prefers-color-scheme:dark){svg{--sky1:#1c2a3c;--sky2:#2a3648;--ink:#e2e9ed;--muted:#94a4ac;--bg:#11171b;--surface:#172026}}
.sl{font:600 17px var(--body);fill:var(--ink)}
.sm{font:500 13px var(--body);fill:var(--ink)}
.sw{font:500 13px var(--body);fill:#ffffff}
.mk circle{fill:var(--ink);stroke:var(--bg);stroke-width:3}
.mk text{font:700 19px var(--body);fill:var(--bg);text-anchor:middle}"""


def marker(number: int, x: float, y: float) -> str:
    """One numbered stage marker."""
    return f'<g class="mk"><circle cx="{x}" cy="{y}" r="18"/><text x="{x}" y="{y + 6}">{number}</text></g>'


def molecule(x: float, y: float, label: str, colour: str) -> str:
    """A labelled molecule as a small circle."""
    return f'<circle cx="{x}" cy="{y}" r="13" fill="{colour}"/><text x="{x}" y="{y + 4}" style="font:600 10px var(--body);fill:#ffffff;text-anchor:middle">{label}</text>'


def scene() -> str:
    """The methane budget from source to sink, with its six stages."""
    bubbles = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".8"/>'
        for x, y, r in [
            (150, 360, 5),
            (165, 340, 4),
            (180, 352, 6),
            (200, 330, 4),
            (215, 345, 5),
        ]
    )
    microbes = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#2f7a4a" transform="rotate({a} {x} {y})"/>'
        for x, y, a in [
            (120, 420, 20),
            (160, 430, -15),
            (210, 418, 35),
            (250, 432, -30),
            (290, 422, 10),
        ]
    )
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" '
        'aria-label="The methane budget in cross-section: microbes in a wetland releasing bubbles, an oil and gas facility with a plume, wind mixing the methane, sunlight making OH that destroys it, an isotope fingerprint, and a satellite and an inventory meeting in the budget">',
        f"<style>\n{STYLE}\n</style>",
        "<defs>"
        '<linearGradient id="cbsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>'
        '<radialGradient id="cbplume"><stop offset="0" stop-color="#b4442f" stop-opacity=".6"/><stop offset="1" stop-color="#b4442f" stop-opacity="0"/></radialGradient>'
        '<marker id="cbarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink)"/></marker>'
        "</defs>",
        '<rect width="1200" height="460" fill="url(#cbsky)"/>',
        # wetland and soil
        '<rect x="0" y="380" width="380" height="80" fill="#4a3b2a"/><rect x="0" y="370" width="380" height="14" fill="#2a7590" opacity=".8"/>',
        '<g stroke="#2f7a4a" stroke-width="3">'
        + "".join(
            f'<line x1="{x}" y1="370" x2="{x + 4}" y2="340"/>'
            for x in range(20, 360, 30)
        )
        + "</g>",
        bubbles,
        microbes,
        '<text x="20" y="452" class="sw">methanogens below the water table</text>',
        # facility
        '<rect x="380" y="380" width="820" height="80" fill="#c9b48a"/>',
        '<rect x="620" y="350" width="50" height="30" fill="#5b6672"/><line x1="645" y1="350" x2="645" y2="318" stroke="#5b6672" stroke-width="6"/>',
        '<ellipse cx="740" cy="320" rx="110" ry="26" fill="url(#cbplume)"/>',
        '<text x="590" y="410" class="sm">oil and gas facility</text>',
        # wind and mixing
        '<g stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#cbarr)">'
        '<path d="M200,300 C260,240 340,250 400,200"/><path d="M770,290 C810,250 840,250 870,215"/></g>',
        '<text x="300" y="200" class="sm">wind mixes it upward</text>',
        # sun and OH
        '<circle cx="560" cy="45" r="30" fill="#f2c14e"/>',
        '<g stroke="#f2a65a" stroke-width="3" stroke-dasharray="7 6"><line x1="560" y1="80" x2="540" y2="130"/><line x1="585" y1="72" x2="610" y2="125"/></g>',
        molecule(520, 150, "CH₄", "#b4442f"),
        molecule(560, 150, "OH", "#74569f"),
        molecule(620, 145, "CO₂", "#5b6672"),
        '<path d="M575,150 L600,148" stroke="var(--ink)" stroke-width="2" marker-end="url(#cbarr)"/>',
        '<text x="460" y="190" class="sm">sunlight makes OH; OH destroys CH₄ in about nine years</text>',
        # isotopes
        '<g transform="translate(40,60)"><rect x="0" y="0" width="230" height="78" rx="8" style="fill:var(--surface)" opacity=".92"/>'
        '<text x="12" y="22" class="sm">δ¹³C fingerprint</text>'
        '<text x="12" y="44" style="font:500 12px var(--body);fill:#2f7a4a">microbial ≈ −60 ‰</text>'
        '<text x="12" y="64" style="font:500 12px var(--body);fill:#b4442f">fossil ≈ −44 ‰</text></g>',
        # satellite and budget
        '<g transform="translate(980,60)"><rect x="-18" y="-12" width="36" height="24" rx="3" style="fill:var(--ink)"/>'
        '<rect x="-70" y="-6" width="46" height="12" fill="#4f86b5"/><rect x="24" y="-6" width="46" height="12" fill="#4f86b5"/></g>',
        '<line x1="980" y1="75" x2="760" y2="300" stroke="#4f86b5" stroke-width="2" stroke-dasharray="4 5"/>',
        '<g transform="translate(940,230)"><rect x="0" y="0" width="230" height="120" rx="8" style="fill:var(--surface)" opacity=".92"/>'
        '<text x="12" y="22" class="sm">budget, Tg yr⁻¹</text>'
        '<rect x="30" y="40" width="40" height="60" fill="#c9b48a"/><rect x="110" y="30" width="40" height="70" fill="#4f86b5"/>'
        '<line x1="20" y1="100" x2="210" y2="100" style="stroke:var(--ink)"/>'
        '<g style="font:500 11px var(--body);fill:var(--muted)"><text x="18" y="114">bottom-up</text><text x="104" y="114">top-down</text></g></g>',
        marker(1, 90, 330),
        marker(2, 230, 300),
        marker(3, 420, 230),
        marker(4, 650, 110),
        marker(5, 290, 80),
        marker(6, 915, 230),
        "</svg>",
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    # one final newline, as the end-of-file hook expects
    (HERE / "scene.svg").write_text(scene() + "\n")
