# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Draw the running-example scene of the physics course (scene.svg), light and dark in one file."""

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


def scene() -> str:
    """The marine heatwave from sunlight to satellite, with its six stages."""
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" '
        'aria-label="A marine heatwave in cross-section: sunlight absorbed in a warm mixed layer, air-sea fluxes, an eddy, the thermocline, a satellite measuring infrared and microwave radiance, and the heat budget">',
        f"<style>\n{STYLE}\n</style>",
        "<defs>"
        '<linearGradient id="phsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>'
        '<linearGradient id="phsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8743b"/><stop offset="0.22" stop-color="#d9833f"/><stop offset="0.32" stop-color="#2a7590"/><stop offset="1" stop-color="#0f3354"/></linearGradient>'
        '<marker id="pharr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink)"/></marker>'
        '<marker id="pharw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ffffff"/></marker>'
        "</defs>",
        '<rect width="1200" height="460" fill="url(#phsky)"/>',
        # sun and shortwave
        '<circle cx="110" cy="70" r="38" fill="#f2c14e"/>',
        '<g stroke="#f2a65a" stroke-width="3" stroke-dasharray="7 6">'
        '<line x1="140" y1="100" x2="230" y2="300"/><line x1="160" y1="90" x2="290" y2="300"/><line x1="175" y1="78" x2="350" y2="300"/></g>',
        '<text x="160" y="40" class="sl">shortwave in</text>',
        # sea
        '<rect x="0" y="230" width="1200" height="230" fill="url(#phsea)"/>',
        '<path d="M0,230 Q50,222 100,230 T200,230 T300,230 T400,230 T500,230 T600,230 T700,230 T800,230 T900,230 T1000,230 T1100,230 T1200,230" fill="none" stroke="#ffffff" stroke-width="2" opacity=".7"/>',
        '<line x1="0" y1="300" x2="1200" y2="300" stroke="#ffffff" stroke-width="1.5" stroke-dasharray="4 6" opacity=".7"/>',
        '<text x="20" y="262" class="sw">warm mixed layer, h ≈ 15 m</text>',
        '<text x="20" y="322" class="sw">thermocline, N ≈ 0.02 s⁻¹</text>',
        '<text x="20" y="440" class="sw">cold deep water</text>',
        # air-sea fluxes
        '<g stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#pharr)">'
        '<path d="M430,225 C425,190 440,170 430,140"/><path d="M470,225 C465,195 480,175 470,150"/></g>',
        '<text x="400" y="128" class="sm">latent, sensible, longwave</text>',
        '<g stroke="var(--ink)" stroke-width="2.5" marker-end="url(#pharr)"><line x1="520" y1="185" x2="640" y2="185"/></g>',
        '<text x="520" y="175" class="sm">weak wind</text>',
        # eddy
        '<g fill="none" stroke="#ffffff" stroke-width="2.5" opacity=".9">'
        '<ellipse cx="700" cy="275" rx="110" ry="22"/><ellipse cx="700" cy="275" rx="70" ry="13"/><ellipse cx="700" cy="275" rx="30" ry="6"/></g>',
        '<path d="M810,268 l10,6 l-11,5" fill="#ffffff"/>',
        '<text x="640" y="345" class="sw">eddy, Ro ≈ 0.1</text>',
        # satellite and radiance
        '<g transform="translate(960,60)"><rect x="-18" y="-12" width="36" height="24" rx="3" style="fill:var(--ink)"/>'
        '<rect x="-70" y="-6" width="46" height="12" fill="#4f86b5"/><rect x="24" y="-6" width="46" height="12" fill="#4f86b5"/></g>',
        '<path d="M900,225 q10,-15 0,-30 q-10,-15 0,-30 q10,-15 0,-30 q-10,-15 0,-30 q10,-15 0,-30 l0,-14" fill="none" stroke="#b4442f" stroke-width="3" marker-end="url(#pharr)"/>',
        '<text x="990" y="110" class="sm">infrared, 11 µm</text>',
        '<text x="990" y="128" class="sm">microwave, 6.9 GHz</text>',
        # budget
        '<g transform="translate(960,330)"><rect x="0" y="0" width="210" height="110" rx="8" style="fill:var(--surface)" opacity=".92"/>'
        '<text x="12" y="22" class="sm">heat budget, W m⁻²</text>'
        '<rect x="18" y="40" width="26" height="50" fill="#f2a65a"/><rect x="58" y="60" width="26" height="30" fill="#4f86b5"/>'
        '<rect x="98" y="70" width="26" height="20" fill="#74569f"/><rect x="138" y="80" width="26" height="10" fill="#2a7590"/>'
        '<line x1="10" y1="90" x2="200" y2="90" style="stroke:var(--ink)"/>'
        '<g style="font:500 10px var(--body);fill:var(--muted)"><text x="18" y="104">in</text><text x="58" y="104">out</text><text x="98" y="104">mix</text><text x="134" y="104">eddy</text></g></g>',
        marker(1, 230, 70),
        marker(2, 360, 160),
        marker(3, 300, 262),
        marker(4, 560, 275),
        marker(5, 860, 120),
        marker(6, 940, 330),
        "</svg>",
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    # one final newline, as the end-of-file hook expects
    (HERE / "scene.svg").write_text(scene() + "\n")
