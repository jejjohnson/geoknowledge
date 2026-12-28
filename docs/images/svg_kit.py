# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Boxes, arrows, bars and labels for the figure scripts, in the site's two palettes.

A figure script builds a ``Figure``, draws on it in palette names (``"fit"``, ``"flag"``),
and calls ``save``, which writes ``<name>-light.svg`` and ``<name>-dark.svg``. The colours
follow docs/assets/geostack.css. Labels are typeset by ``svg_tex``, so maths
goes in ``$...$`` and the widths are Inter's; a label wider than its box is an error.
"""

from __future__ import annotations

import base64
import html
import re
import struct
import zlib
from dataclasses import dataclass, field
from pathlib import Path

from svg_tex import FONT_STACK, TextStyle, prose_width, typeset_labels


PALETTES = {
    "light": {
        "ink": "#1d2b33",
        "muted": "#5b6b74",
        "line": "#d5dde1",
        "ghost": "#b9c5cb",
        "surface": "#ffffff",
        "describe": "#2f4b5d",
        "describe_band": "#e2e9ee",
        "fit": "#74569f",
        "fit_band": "#ece6f4",
        "physics": "#23796d",
        "physics_band": "#ddeeea",
        "data": "#9c6318",
        "data_band": "#f3e8d6",
        "orch": "#5d6a72",
        "orch_band": "#e8ecee",
        "decide": "#8a3b6e",
        "decide_band": "#f4e3ee",
        "flag": "#b4442f",
    },
    "dark": {
        "ink": "#e3eaee",
        "muted": "#94a4ac",
        "line": "#2a363d",
        "ghost": "#43525b",
        "surface": "#172026",
        "describe": "#7ea2b9",
        "describe_band": "#19252d",
        "fit": "#ae92d9",
        "fit_band": "#231d2e",
        "physics": "#55b9aa",
        "physics_band": "#142d29",
        "data": "#d79f50",
        "data_band": "#2f2618",
        "orch": "#a3b1b9",
        "orch_band": "#191f23",
        "decide": "#d98cc0",
        "decide_band": "#2e1626",
        "flag": "#e07a62",
    },
}

# a label's kind: size in px, weight, colour
LABELS = {
    "name": (15.0, 600, "ink"),
    "text": (13.5, 400, "ink"),
    "note": (13.0, 400, "muted"),
    "strong": (13.5, 600, "ink"),
}
COLOUR = re.compile(r"\{(\w+)\}")


class LabelTooWideError(Exception):
    """A label does not fit in the box it was drawn in."""


@dataclass
class Figure:
    """One figure: its size, and the marks drawn on it so far."""

    width: float
    height: float
    marks: list[str] = field(default_factory=list)
    styles: list[str] = field(default_factory=list)

    def _label_class(self, kind: str, colour: str) -> str:
        """The class of a kind of label in a colour, added to the style sheet once."""
        name = f"{kind}-{colour or LABELS[kind][2]}"
        if name not in self.styles:
            self.styles.append(name)
        return name

    def text(
        self,
        x: float,
        y: float,
        content: str,
        kind: str = "text",
        *,
        colour: str = "",
        anchor: str = "start",
        turn: int = 0,
    ) -> None:
        """A label at (x, y), turned by ``turn`` degrees about that point."""
        attrs = f'x="{x:.1f}" y="{y:.1f}" class="{self._label_class(kind, colour)}" text-anchor="{anchor}"'
        if turn:
            # svg_tex lays a label out around its own x and y, then applies the transform
            attrs += f' transform="rotate({turn} {x:.1f} {y:.1f})"'
        self.marks.append(f"<text {attrs}>{html.escape(content, quote=False)}</text>")

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        *,
        fill: str,
        stroke: str = "",
        rx: float = 0,
    ) -> None:
        """A filled rectangle."""
        edge = f' stroke="{{{stroke}}}" stroke-width="1.5"' if stroke else ""
        self.marks.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{{{fill}}}"{edge}/>'
        )

    def box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        lines: tuple[str, ...] = (),
        *,
        tone: str = "",
        over: str = "",
    ) -> None:
        """A rounded box in a tone: a small line on top, a title, then lines of text."""
        fill, stroke = (f"{tone}_band", tone) if tone else ("surface", "muted")
        self.rect(x, y, w, h, fill=fill, stroke=stroke, rx=9)
        cursor = y + 9.0
        for kind, content in [
            ("note", over),
            ("name", title),
            *[("text", line) for line in lines],
        ]:
            if not content:
                continue
            size, weight, _ = LABELS[kind]
            if prose_width(content, TextStyle(size, weight)) > w - 26:
                raise LabelTooWideError(content)
            cursor += 21 if kind == "name" else 18.5
            colour = tone if kind == "note" and tone else ""
            self.text(x + 14, cursor - 3, content, kind, colour=colour)

    def path(
        self,
        d: str,
        colour: str = "muted",
        *,
        width: float = 1.8,
        dash: bool = False,
        head: bool = True,
        tail: bool = False,
    ) -> None:
        """A line along ``d``, with an arrowhead at its end (and its start)."""
        attrs = f'fill="none" stroke="{{{colour}}}" stroke-width="{width}" stroke-linejoin="round"'
        if dash:
            attrs += ' stroke-dasharray="6 5"'
        if head:
            attrs += f' marker-end="url(#head-{colour})"'
        if tail:
            attrs += f' marker-start="url(#head-{colour})"'
        self.marks.append(f'<path d="{d}" {attrs}/>')

    def dot(
        self,
        x: float,
        y: float,
        r: float,
        colour: str,
        *,
        hollow: bool = False,
    ) -> None:
        """A filled circle, or a ring."""
        fill = "surface" if hollow else colour
        self.marks.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{{{fill}}}" stroke="{{{colour}}}" stroke-width="2"/>'
        )

    def raster(
        self,
        x: float,
        y: float,
        size: float,
        cells: bytes,
        ramp: list[tuple[int, int, int]],
    ) -> None:
        """A square map, one byte a cell from its top left corner, coloured by a ramp of 256."""
        n = int(len(cells) ** 0.5)
        rows = b"".join(b"\0" + cells[i : i + n] for i in range(0, n * n, n))
        png = b"\x89PNG\r\n\x1a\n" + b"".join(
            struct.pack(">I", len(data))
            + kind
            + data
            + struct.pack(">I", zlib.crc32(kind + data))
            for kind, data in [
                (b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 3, 0, 0, 0)),
                (b"PLTE", b"".join(bytes(c) for c in ramp)),
                (b"IDAT", zlib.compress(rows, 9)),
                (b"IEND", b""),
            ]
        )
        self.marks.append(
            f'<image x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" style="image-rendering:pixelated" href="data:image/png;base64,{base64.b64encode(png).decode()}"/>'
        )

    def badge(self, x: float, y: float, number: int, colour: str = "ink") -> None:
        """A number in a filled circle."""
        self.dot(x, y, 12, colour)
        self.text(x, y + 5, str(number), "strong", colour="surface", anchor="middle")

    def paint(self, palette: dict[str, str]) -> str:
        """The figure as an SVG document in one palette."""
        body = "".join(self.marks)
        heads = "".join(
            f'<marker id="head-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{{{c}}}"/></marker>'
            for c in sorted(set(re.findall(r"#head-(\w+)\)", body)))
        )
        rules = f"text{{font-family:{FONT_STACK};font-kerning:none}}"
        styles: dict[str, TextStyle] = {}
        for name in self.styles:
            kind, colour = name.split("-")
            size, weight, _ = LABELS[kind]
            styles[name] = TextStyle(size, weight, palette[colour])
            rules += f".{name}{{font-size:{size}px;font-weight:{weight};fill:{palette[colour]}}}"
        body = COLOUR.sub(
            lambda m: palette[m.group(1)] if m.group(1) in palette else m.group(0),
            f"<defs>{heads}</defs>{body}",
        )
        document = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}"><style>{rules}</style>{body}</svg>'
        return typeset_labels(document, lambda attrs: styles[attrs["class"]])

    def save(self, folder: Path, name: str) -> None:
        """Write the figure in both palettes."""
        for theme, palette in PALETTES.items():
            (folder / f"{name}-{theme}.svg").write_text(self.paint(palette) + "\n")
