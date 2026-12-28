"""Gather the Gallery's pictures into ``gallery/published/``, which DVC tracks.

    pixi run pack-figures ../geobench

reads every figure's record, copies its page and its still from a geobench checkout that
has them (``pixi run data-pull`` there), and makes a small preview. Then
``pixi run data-add`` tracks the folder and ``pixi run data-push`` uploads it.
"""

from __future__ import annotations

import io
import shutil
from pathlib import Path

import cyclopts
import numpy as np
from loguru import logger
from PIL import Image

from geokb._src import entries, figures


ROOT = Path(__file__).resolve().parent.parent
# Twice the width of a card, for a sharp preview on a phone.
WIDTH, HEIGHT = 640, 420


def _first_panel(image: Image.Image) -> int:
    """The width of the panel on the left: up to the first empty strip of columns."""
    inked = (np.asarray(image.convert("L")) < 250).any(axis=0)
    empty = 0
    for column in range(image.width // 4, image.width):
        empty = 0 if inked[column] else empty + 1
        if empty >= 0.004 * image.width:
            return column
    return image.width


def preview(image: Image.Image) -> bytes:
    """The top of a figure's first panel as a small WebP, on white."""
    width = _first_panel(image)
    top = image.crop((0, 0, width, min(image.height, width * HEIGHT // WIDTH)))
    top.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    card = Image.new("RGB", (WIDTH, HEIGHT), "white")
    card.paste(top, ((WIDTH - top.width) // 2, (HEIGHT - top.height) // 2))
    buffer = io.BytesIO()
    card.save(buffer, "WEBP", quality=82, method=6)
    return buffer.getvalue()


def main(geobench: Path, out: Path = ROOT / "gallery" / "published") -> None:
    """Write the three files of every picture, and nothing else, into ``out``."""
    knowledge_base = entries.load(ROOT / "kb")
    files: dict[str, bytes] = {}
    for entry in entries.by_part(knowledge_base, "figure"):
        for name, where in figures.pictures(entry).items():
            still = (geobench / where["png"]).read_bytes()
            files[f"{name}.html"] = (geobench / where["html"]).read_bytes()
            files[f"{name}.png"] = still
            files[f"{name}.webp"] = preview(
                Image.open(io.BytesIO(still)).convert("RGB")
            )
    # every source was read, so the old folder can go, and a removed figure with it
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for name, content in files.items():
        (out / name).write_bytes(content)
    size = sum(map(len, files.values())) / 1e6
    logger.info(f"{len(files)} files, {size:.1f} MB, in {out}")


if __name__ == "__main__":
    cyclopts.run(main)
