"""Typeset the maths in a figure's SVG labels with MathJax, and embed the label font.

The lens figures are static SVG files, shown with ``{image}``, so they cannot run the
site's KaTeX. This module gives them the same maths: a label's ``$...$`` runs are
typeset by MathJax (``tex2svg.mjs``) with the site's macros from ``myst.yml`` and drawn
as paths, and the prose around them is laid out with Inter's metrics. Inter is
embedded in each SVG as a subset, so the prose is as wide in every browser as it was
when the maths was placed beside it.

It needs Node with ``mathjax-full`` (installed into a cache on first use) and
fontTools with brotli; the figure scripts are run as
``pixi exec --spec python --spec fonttools --spec brotli python <script>``.
"""

from __future__ import annotations

import base64
import html
import io
import json
import os
import re
import subprocess
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont


HERE = Path(__file__).parent
ROOT = HERE.parent.parent
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "geoknowledge"

# Inter 4 (SIL Open Font License), one static file per weight the figures use
INTER_URLS = {
    400: "https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuLyfMZg.ttf",
    600: "https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuGKYMZg.ttf",
    700: "https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuFuYMZg.ttf",
}
FAMILY = "GS Inter"
FONT_STACK = f"'{FAMILY}', Inter, system-ui, -apple-system, sans-serif"
MATHJAX_VERSION = "3.2.2"

# maths is set a touch larger than the prose, as KaTeX sets it on the pages
MATH_SCALE = 1.1
# the space between a prose run and a maths run, in em of the label's size
GAP_EM = 0.28

TEXT = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.S)
ATTR = re.compile(r'([\w:-]+)="([^"]*)"')
MATH_RUN = re.compile(r"\$([^$]+)\$")
VIEWBOX = re.compile(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"')


class FigureTexError(Exception):
    """A label's TeX did not typeset, or a font could not be fetched."""


@dataclass(frozen=True)
class TextStyle:
    """How a class of label is drawn: size in px, weight and fill colour."""

    size: float = 13.0
    weight: int = 400
    fill: str = "#000"


# --- the site's macros -------------------------------------------------------


@cache
def site_macros() -> dict[str, list[str | int] | str]:
    """The maths macros of ``myst.yml`` (``\\vect`` and friends), in MathJax's form."""
    text = (ROOT / "myst.yml").read_text()
    block = re.search(r"^\s+math:\n((?:\s{4,}\\.*\n)+)", text, re.M)
    if block is None:
        raise FigureTexError("no math: block in myst.yml")
    macros: dict[str, list[str | int] | str] = {}
    for line in block.group(1).splitlines():
        name, body = line.strip().split(": ", 1)
        # "##" is a literal "#" (a colour) in both KaTeX and MathJax, not an argument
        args = max((int(n) for n in re.findall(r"(?<!#)#(\d)", body)), default=0)
        macros[name.lstrip("\\")] = [body, args] if args else body
    return macros


# --- MathJax -----------------------------------------------------------------


def _mathjax_prefix() -> Path:
    """A directory holding ``node_modules/mathjax-full``, installed on first use."""
    prefix = CACHE / f"mathjax-{MATHJAX_VERSION}"
    if not (prefix / "node_modules" / "mathjax-full").exists():
        prefix.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "npm",
                "install",
                "--prefix",
                str(prefix),
                f"mathjax-full@{MATHJAX_VERSION}",
            ],
            check=True,
            capture_output=True,
        )
    return prefix


def typeset(exprs: list[str]) -> dict[str, str]:
    """Each TeX expression as a standalone SVG string, typeset by MathJax."""
    unique = sorted(set(exprs))
    if not unique:
        return {}
    request = json.dumps({"macros": site_macros(), "exprs": unique})
    env = {**os.environ, "MATHJAX_PREFIX": str(_mathjax_prefix())}
    result = subprocess.run(
        ["node", str(HERE / "tex2svg.mjs")],
        input=request,
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    if result.returncode != 0:
        raise FigureTexError(result.stderr)
    out = dict(zip(unique, json.loads(result.stdout), strict=True))
    for expr, svg in out.items():
        if "data-mjx-error" in svg or "merror" in svg:
            raise FigureTexError(f"MathJax could not typeset {expr!r}")
    return out


# --- Inter -------------------------------------------------------------------


@cache
def inter(weight: int) -> TTFont:
    """Inter at one weight, downloaded into the cache on first use."""
    path = CACHE / f"inter-{weight}.ttf"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(INTER_URLS[weight]) as response:
            path.write_bytes(response.read())
    return TTFont(path)


def _nearest_weight(weight: int) -> int:
    return min(INTER_URLS, key=lambda w: abs(w - weight))


def prose_width(text: str, style: TextStyle) -> float:
    """Width in px of a prose run in Inter, without kerning (the SVG turns it off)."""
    font = inter(_nearest_weight(style.weight))
    cmap = font.getBestCmap()
    metrics = font["hmtx"].metrics
    units = font["head"].unitsPerEm
    notdef = metrics[".notdef"][0]
    advance = sum(metrics[cmap[ord(c)]][0] if ord(c) in cmap else notdef for c in text)
    return advance * style.size / units


def font_faces(chars: str) -> str:
    """``@font-face`` rules embedding Inter, subset to the characters a figure uses."""
    rules = []
    for weight in INTER_URLS:
        options = subset.Options()
        options.flavor = "woff2"
        options.layout_features = []
        subsetter = subset.Subsetter(options)
        subsetter.populate(text=chars)
        inter(weight)
        font = TTFont(CACHE / f"inter-{weight}.ttf")
        subsetter.subset(font)
        buffer = io.BytesIO()
        font.flavor = "woff2"
        font.save(buffer)
        data = base64.b64encode(buffer.getvalue()).decode()
        rules.append(
            f"@font-face{{font-family:'{FAMILY}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return "".join(rules)


# --- labels ------------------------------------------------------------------


def _math_box(svg: str, size: float) -> tuple[str, float, float, float]:
    """A MathJax SVG as a nested ``<svg>``, with its width, ascent and descent in px."""
    match = VIEWBOX.search(svg)
    if match is None:
        raise FigureTexError("MathJax output has no viewBox")
    _, min_y, width, height = (float(v) for v in match.groups())
    # MathJax's viewBox is in thousandths of an em
    em = size * MATH_SCALE / 1000
    inner = svg[svg.index(">") + 1 : svg.rindex("</svg>")]
    inner = re.sub(r'\sdata-[\w-]+="[^"]*"', "", inner)
    nested = (
        f'<svg width="{width * em:.1f}" height="{height * em:.1f}" '
        f'viewBox="{match.group(1)} {min_y} {width} {height}" overflow="visible"'
        ' color="FILL">' + inner + "</svg>"
    )
    return nested, width * em, -min_y * em, (height + min_y) * em


def _runs(content: str) -> list[tuple[str, str]]:
    """A label's content split into ("prose", text) and ("math", tex) runs."""
    runs: list[tuple[str, str]] = []
    position = 0
    for match in MATH_RUN.finditer(content):
        prose = html.unescape(content[position : match.start()])
        if prose:
            runs.append(("prose", prose))
        runs.append(("math", match.group(1)))
        position = match.end()
    tail = html.unescape(content[position:])
    if tail:
        runs.append(("prose", tail))
    return runs


def _gap_before(
    index: int, pieces: list[tuple[str, str, float, float]], gap: float
) -> float:
    """The space before a piece: a gap between prose and maths, unless one is there."""
    if index == 0:
        return 0.0
    kind, value = pieces[index][:2]
    before_kind, before_value = pieces[index - 1][:2]
    if kind == "math" and before_kind == "prose" and before_value[-1:] not in " ([":
        return gap
    if kind == "prose" and before_kind == "math" and value[:1] not in " ,;:.)]":
        return gap
    if kind == "math" and before_kind == "math":
        return gap
    return 0.0


def _label(
    attrs: dict[str, str],
    runs: list[tuple[str, str]],
    style: TextStyle,
    maths: dict[str, str],
) -> str:
    """One label as a group of prose ``<text>`` runs and maths ``<svg>`` runs."""
    gap = GAP_EM * style.size
    pieces: list[tuple[str, str, float, float]] = []
    for kind, value in runs:
        if kind == "prose":
            pieces.append((kind, value, prose_width(value, style), 0.0))
        else:
            nested, width, ascent, _ = _math_box(maths[value], style.size)
            pieces.append(
                (
                    kind,
                    nested.replace('color="FILL"', f'color="{style.fill}"'),
                    width,
                    ascent,
                )
            )
    total = sum(
        width + _gap_before(i, pieces, gap) for i, (_, _, width, _) in enumerate(pieces)
    )
    x = float(attrs.get("x", 0))
    y = float(attrs.get("y", 0))
    anchor = attrs.get("text-anchor", "start")
    start = {"start": x, "middle": x - total / 2, "end": x - total}[anchor]
    keep = {
        k: v
        for k, v in attrs.items()
        if k not in {"x", "y", "text-anchor", "transform"}
    }
    common = "".join(f' {k}="{v}"' for k, v in keep.items())
    body = ""
    cursor = start
    for index, (kind, value, width, ascent) in enumerate(pieces):
        cursor += _gap_before(index, pieces, gap)
        if kind == "prose":
            text = html.escape(value, quote=False)
            position = f'x="{cursor:.1f}" y="{y:.1f}"'
            body += f'<text {position}{common} xml:space="preserve">{text}</text>'
        else:
            body += value.replace(
                "<svg ", f'<svg x="{cursor:.1f}" y="{y - ascent:.1f}" ', 1
            )
        cursor += width
    transform = attrs.get("transform")
    return f'<g transform="{transform}">{body}</g>' if transform else f"<g>{body}</g>"


def typeset_labels(svg: str, style_of: Callable[[dict[str, str]], TextStyle]) -> str:
    """Typeset every ``$...$`` run in the figure's labels and embed the label font.

    ``style_of(attrs)`` gives the TextStyle of a ``<text>`` element from its
    attributes (its class and inline style), with the colours already resolved.
    """
    labels = [
        (match, dict(ATTR.findall(match.group(1))))
        for match in TEXT.finditer(svg)
        if "$" in match.group(2)
    ]
    exprs = [
        tex
        for match, _ in labels
        for kind, tex in _runs(match.group(2))
        if kind == "math"
    ]
    maths = typeset(exprs)
    out = svg
    for match, attrs in reversed(labels):
        replacement = _label(attrs, _runs(match.group(2)), style_of(attrs), maths)
        out = out[: match.start()] + replacement + out[match.end() :]
    chars = "".join(
        html.unescape(re.sub(r"<[^>]+>", "", m.group(2))) for m in TEXT.finditer(out)
    )
    faces = font_faces("".join(sorted(set(chars + " "))))
    return out.replace("<style>", f"<style>{faces}", 1)
