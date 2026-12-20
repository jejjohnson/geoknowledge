# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the four figures of the six-step cycle on the mathematical modelling lens, as light and dark SVGs.

Run from anywhere, with Node on the path (MathJax typesets the maths):
pixi exec --spec python --spec fonttools --spec brotli python docs/images/lens_mathematical_modelling/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows <name>-light.svg or <name>-dark.svg to match the theme. The figures are the
model axis, the inference axis, the climb across the two walls, and the full plane.
The bar heights are illustrative orders of magnitude, not measured costs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from svg_tex import FONT_STACK, TextStyle, typeset_labels


PALETTES = {
    "light": dict(
        text="#1d2b33",
        muted="#5b6b74",
        line="#d5dde1",
        surface="#ffffff",
        panel="#eef2f4",
        model="#23796d",
        model_band="#ddeeea",
        fit="#74569f",
        fit_band="#ece6f4",
        oracle="#985710",
        oracle_band="#f3e4cf",
        flag="#b4442f",
    ),
    "dark": dict(
        text="#e3eaee",
        muted="#94a4ac",
        line="#2a363d",
        surface="#172026",
        panel="#1b262d",
        model="#55b9aa",
        model_band="#142d29",
        fit="#ae92d9",
        fit_band="#231d2e",
        oracle="#e2a65c",
        oracle_band="#33240f",
        flag="#e07a62",
    ),
}

STYLE = """
text {{ font-family: FONT_STACK; font-size: 13px; font-kerning: none; fill: {text}; }}
.t {{ font-size: 14px; font-weight: 650; }}
.c {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; fill: {muted}; }}
.m {{ fill: {muted}; }}
.lw {{ fill: {flag}; font-weight: 600; }}
.lm {{ fill: {model}; font-weight: 600; }}
.li {{ fill: {fit}; font-weight: 600; }}
"""

# the stroke and fill of each kind of box: (fill, stroke, stroke width)
BOXES = {
    "plain": ("panel", "text", 1),
    "model": ("model_band", "model", 1),
    "model_strong": ("panel", "model", 2.5),
    "fit": ("fit_band", "fit", 1),
    "fit_strong": ("fit_band", "fit", 2.5),
    "oracle": ("oracle_band", "oracle", 2.5),
}

# the colour of each kind of arrow, and the marker that ends it
ARROWS = {
    "model": "model",
    "fit": "fit",
    "flag": "flag",
    "ink": "text",
    "muted": "muted",
}

F_K = "$f_K$"


def defs(palette: dict[str, str], prefix: str) -> str:
    """One arrowhead marker per arrow colour, with ids unique to the figure."""
    markers = "".join(
        f'<marker id="{prefix}-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{palette[colour]}"/></marker>'
        for name, colour in ARROWS.items()
    )
    return f"<defs>{markers}</defs>"


def box(
    palette: dict[str, str],
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    sub: str = "",
    cost: str = "",
    kind: str = "plain",
) -> str:
    """A rounded box with a bold title, a one-line description and a cost tag."""
    fill, stroke, width = BOXES[kind]
    cx = x + w / 2
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{palette[fill]}" stroke="{palette[stroke]}" stroke-width="{width}"/>'
    out += f'<text x="{cx}" y="{y + 27}" text-anchor="middle" class="t">{title}</text>'
    if sub:
        out += f'<text x="{cx}" y="{y + 50}" text-anchor="middle">{sub}</text>'
    if cost:
        out += (
            f'<text x="{cx}" y="{y + 74}" text-anchor="middle" class="c">{cost}</text>'
        )
    return out


def arrow(
    palette: dict[str, str],
    prefix: str,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    kind: str,
    width: float = 2,
    dash: str = "",
) -> str:
    """A straight arrow in the colour of its kind."""
    dashing = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{palette[ARROWS[kind]]}" stroke-width="{width}"{dashing} marker-end="url(#{prefix}-{kind})"/>'


def bars(
    palette: dict[str, str],
    centres: list[float],
    heights: list[float],
    base: float,
    colour: str,
    labels: list[str],
) -> str:
    """Cost bars on a shared baseline, each labelled with its order of magnitude."""
    out = ""
    for x, h, label in zip(centres, heights, labels, strict=True):
        out += f'<rect x="{x - 30}" y="{base - h}" width="60" height="{h}" fill="{palette[colour]}" opacity="0.85"/>'
        out += f'<text x="{x}" y="{base - h - 6}" text-anchor="middle" class="c">{label}</text>'
    return out


# the size, weight and colour of each text class, as STYLE sets them
CLASSES = {
    "": (13.0, 400, "text"),
    "t": (14.0, 600, "text"),
    "c": (12.0, 400, "muted"),
    "m": (13.0, 400, "muted"),
    "lw": (13.0, 600, "flag"),
    "lm": (13.0, 600, "model"),
    "li": (13.0, 600, "fit"),
}

CODE_WITH_MATHS = re.compile(r'<text([^>]*)class="c"([^>]*)>([^<]*\$[^<]*)</text>')


def svg(palette: dict[str, str], width: int, height: int, label: str, body: str) -> str:
    """Wrap a drawing in an SVG document with the palette's style, its maths typeset."""
    style = STYLE.format(**palette).replace("FONT_STACK", FONT_STACK)
    document = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{label}">'
        f"<style>{style}</style>{body}</svg>\n"
    )
    # a code label with maths in it is set in the prose font, which the maths sits in
    document = CODE_WITH_MATHS.sub(
        r'<text\1class="m" style="font-size:12px"\2>\3</text>', document
    )

    def style_of(attrs: dict[str, str]) -> TextStyle:
        size, weight, colour = CLASSES[attrs.get("class", "")]
        if "font-size:12px" in attrs.get("style", ""):
            size = 12.0
        return TextStyle(size=size, weight=weight, fill=palette[colour])

    return typeset_labels(document, style_of)


def model_axis(palette: dict[str, str]) -> str:
    """Figure 1: the models, each costlier to run, and the emulator beside the complex one."""
    p = "mm1"
    out = defs(palette, p)
    out += box(palette, 40, 40, 180, 90, r"$f_0$ simple", "fewest processes")
    out += box(palette, 290, 40, 180, 90, r"$f_1$ richer", "more processes")
    out += box(
        palette,
        540,
        40,
        180,
        90,
        F_K + " complex",
        "every process we trust",
        kind="model_strong",
    )
    out += box(
        palette,
        790,
        40,
        180,
        90,
        r"$\hat{f}$ emulator",
        "a fit to runs of " + F_K,
        kind="model",
    )
    out += arrow(palette, p, 220, 85, 286, 85, "model") + arrow(
        palette, p, 470, 85, 536, 85, "model"
    )
    out += '<text x="253" y="75" text-anchor="middle" class="lm">add</text><text x="503" y="75" text-anchor="middle" class="lm">add</text>'
    out += (
        arrow(palette, p, 720, 75, 786, 75, "model", 2.5)
        + '<text x="753" y="66" text-anchor="middle" class="lm">fit once</text>'
    )
    out += (
        arrow(palette, p, 786, 98, 722, 98, "model", 1.5, "4 4")
        + '<text x="753" y="117" text-anchor="middle" class="m">scored on</text>'
    )
    out += '<text x="630" y="150" text-anchor="middle" class="m">more trusted, slower</text>'
    out += '<text x="880" y="150" text-anchor="middle" class="m">fast, as good as its training</text>'
    out += f'<line x1="20" y1="330" x2="990" y2="330" stroke="{palette["line"]}"/>'
    out += (
        '<text x="20" y="352" class="m">cost of one forward run (illustrative)</text>'
    )
    out += bars(
        palette,
        [130, 380, 630, 880],
        [12, 45, 115, 16],
        330,
        "model",
        ["ms", "seconds", "hours", "ms"],
    )
    label = "The model axis: a simple model, a richer one and a complex one, each costlier to run, then an emulator fitted to the complex one that is cheap again."
    return svg(palette, 1000, 370, label, out)


def inference_axis(palette: dict[str, str]) -> str:
    """Figure 2: four ways to compute the posterior, and the cost of one query by each."""
    p = "mm2"
    out = defs(palette, p)
    out += box(palette, 40, 40, 180, 90, "Exact", "closed-form posterior")
    out += box(
        palette,
        290,
        40,
        180,
        90,
        "Approximate",
        "sample or iterate",
        "thorough",
        kind="fit",
    )
    out += box(
        palette,
        540,
        40,
        180,
        90,
        "Approximate",
        "local or low-rank",
        "cheap",
        kind="fit",
    )
    out += box(
        palette,
        790,
        40,
        180,
        90,
        "Amortized",
        r"$q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$",
        "one pass",
        kind="fit_strong",
    )
    out += (
        arrow(palette, p, 220, 85, 286, 85, "flag")
        + '<text x="253" y="75" text-anchor="middle" class="lw">①</text>'
    )
    out += (
        arrow(palette, p, 470, 85, 536, 85, "fit")
        + '<text x="503" y="75" text-anchor="middle" class="li">cheapen</text>'
    )
    out += (
        arrow(palette, p, 720, 85, 786, 85, "fit")
        + '<text x="753" y="75" text-anchor="middle" class="li">train</text>'
    )
    out += '<text x="130" y="150" text-anchor="middle" class="m">only if $f$ is linear-Gaussian</text>'
    out += '<text x="380" y="150" text-anchor="middle" class="m">thousands of runs of $f$</text>'
    out += '<text x="630" y="150" text-anchor="middle" class="m">tens of runs of $f$</text>'
    out += '<text x="880" y="150" text-anchor="middle" class="m">zero runs per query</text>'
    out += f'<line x1="20" y1="330" x2="990" y2="330" stroke="{palette["line"]}"/>'
    out += '<text x="20" y="352" class="m">cost of one query, given a model (illustrative)</text>'
    out += bars(
        palette,
        [130, 380, 630, 880],
        [14, 115, 55, 8],
        330,
        "fit",
        ["seconds", "hours", "minutes", "ms"],
    )
    label = "The inference axis: exact, thorough approximate, cheap approximate and amortized. Exact needs a linear-Gaussian model; the thorough approximation is slow per query, the cheap one faster, and amortized costs milliseconds per query after one training."
    return svg(palette, 1000, 370, label, out)


def plane(palette: dict[str, str], stage: str) -> str:
    """Figures 3 and 4: models against inference; the climb alone, or the full plane."""
    p = "mm3" if stage == "climb" else "mm4"
    faded = ' opacity="0.13"' if stage == "climb" else ""
    # --- the climb: start, the two walls, the oracle ---
    climb = '<rect x="20" y="40" width="110" height="44" rx="6" fill="{panel}" stroke="{text}"/>'.format(
        **palette
    )
    climb += '<text x="75" y="67" text-anchor="middle" class="t">observations $\\vect{y}$</text>'
    climb += f'<path d="M75 84V118H240V146" fill="none" stroke="{palette["text"]}" marker-end="url(#{p}-ink)"/><text x="140" y="112" class="m">invert with a model</text>'
    climb += '<text x="300" y="140" text-anchor="middle" class="li">exact</text><text x="540" y="140" text-anchor="middle" class="li">approximate · thorough</text><text x="780" y="140" text-anchor="middle" class="li">approximate · cheap</text>'
    for y, name in [
        (200, r"$f_0$ simple"),
        (320, r"$f_1$ richer"),
        (450, F_K + " complex"),
        (600, r"$\hat{f}$ emulator"),
    ]:
        climb += f'<text x="188" y="{y}" text-anchor="end" class="lm">{name}</text>'
    climb += (
        arrow(palette, p, 30, 160, 30, 460, "model")
        + '<text transform="translate(46 310) rotate(-90)" text-anchor="middle" class="lm">add physics</text>'
    )
    climb += f'<line x1="420" y1="256" x2="420" y2="650" stroke="{palette["flag"]}" stroke-width="2" stroke-dasharray="7 5"/><text x="420" y="672" text-anchor="middle" class="lw">① exact inference breaks</text>'
    climb += f'<line x1="200" y1="380" x2="880" y2="380" stroke="{palette["flag"]}" stroke-width="2" stroke-dasharray="7 5"/><text x="880" y="373" text-anchor="end" class="lw">② too slow to run and invert</text>'
    climb += box(
        palette,
        200,
        150,
        200,
        90,
        r"Start: simple $f_0$",
        "closed-form posterior",
        "seconds",
    )
    climb += box(
        palette,
        200,
        270,
        200,
        90,
        r"Richer $f_1$, still exact",
        "linear-Gaussian still holds",
        "seconds",
    )
    climb += box(
        palette,
        440,
        270,
        200,
        90,
        "Exact breaks",
        "sample or iterate",
        "minutes",
        kind="fit",
    )
    climb += f'<rect x="200" y="400" width="200" height="90" rx="6" fill="none" stroke="{palette["line"]}" stroke-dasharray="4 4"/><text x="300" y="450" text-anchor="middle" class="m">no closed form</text>'
    climb += box(
        palette,
        440,
        400,
        200,
        90,
        "The oracle",
        r"complex $f$, careful $q$",
        "hours to days",
        kind="oracle",
    )
    climb += (
        arrow(palette, p, 300, 240, 300, 266, "model")
        + arrow(palette, p, 400, 315, 436, 315, "flag")
        + arrow(palette, p, 540, 360, 540, 396, "model")
    )
    # --- the three moves away from the oracle ---
    moves = box(
        palette,
        680,
        400,
        200,
        90,
        "Cheapen the inference",
        r"local or low-rank $q$",
        "minutes",
        kind="fit",
    )
    moves += box(
        palette,
        200,
        550,
        200,
        90,
        "Exact again",
        r"$\hat{f}$ linear in $\gvect{\theta}$",
        "seconds",
        kind="model",
    )
    moves += box(
        palette,
        440,
        550,
        200,
        90,
        "Emulate the model",
        r"same $q$, with $\hat{f}$ for $f$",
        "minutes",
        kind="model",
    )
    moves += box(
        palette,
        680,
        550,
        200,
        90,
        "Both",
        r"$\hat{f}$ and a cheap $q$",
        "seconds",
        kind="model",
    )
    moves += (
        arrow(palette, p, 540, 490, 540, 546, "model", 2.5)
        + '<text x="548" y="523" class="lm">emulate $f$</text>'
    )
    moves += (
        arrow(palette, p, 640, 445, 676, 445, "fit", 2.5)
        + arrow(palette, p, 780, 490, 780, 546, "model")
        + arrow(palette, p, 640, 595, 676, 595, "fit")
    )
    moves += arrow(palette, p, 440, 595, 404, 595, "model", 2, "5 4")
    # --- the amortized bypass from y to z ---
    bypass = '<rect x="910" y="40" width="120" height="44" rx="6" fill="{panel}" stroke="{text}"/>'.format(
        **palette
    )
    bypass += '<text x="970" y="67" text-anchor="middle" class="t">prediction $\\vect{z}$</text>'
    bypass += arrow(palette, p, 130, 62, 906, 62, "fit", 4)
    bypass += '<text x="518" y="50" text-anchor="middle" class="li">amortized inference: one pass, milliseconds per query</text><text x="518" y="82" text-anchor="middle" class="m">$q(\\gvect{\\theta} \\mid \\vect{y}; \\gvect{\\nu})$, or a direct map $\\vect{y} \\to \\vect{z}$, trained once</text>'
    bypass += f'<line x1="880" y1="445" x2="900" y2="445" stroke="{palette["fit"]}" stroke-dasharray="4 4" stroke-width="2"/><line x1="880" y1="595" x2="900" y2="595" stroke="{palette["fit"]}" stroke-dasharray="4 4" stroke-width="2"/>'
    bypass += arrow(palette, p, 900, 595, 900, 68, "fit", 2, "4 4")
    bypass += f'<text transform="translate(916 330) rotate(-90)" text-anchor="middle" class="li">trained on simulations of {F_K} or $\\hat{{f}}$</text>'
    bypass += (
        f'<path d="M952 150H965V640H952" fill="none" stroke="{palette["muted"]}"/>'
        + arrow(palette, p, 965, 150, 965, 88, "muted", 1)
    )
    bypass += '<text transform="translate(985 395) rotate(-90)" text-anchor="middle" class="m">any cell: posterior → predict</text>'
    body = (
        defs(palette, p) + f"<g>{climb}</g><g{faded}>{moves}</g><g{faded}>{bypass}</g>"
    )
    if stage == "climb":
        label = "The climb on the plane of models against inference: down the exact column, across wall one into approximate inference, then down across wall two to the oracle."
    else:
        label = "The full plane: from the oracle, emulate the model, cheapen the inference, or both; an emulator linear in the unknowns gives exact inference back; amortized inference bypasses the plane from observations to predictions."
    return svg(palette, 1040, 690, label, body)


FIGURES = {
    "model_axis": model_axis,
    "inference_axis": inference_axis,
    "plane_climb": lambda palette: plane(palette, "climb"),
    "plane_full": lambda palette: plane(palette, "full"),
}


def main() -> None:
    """Write every figure in both themes next to this script."""
    for name, draw in FIGURES.items():
        for theme, palette in PALETTES.items():
            (HERE / f"{name}-{theme}.svg").write_text(draw(palette))


if __name__ == "__main__":
    main()
