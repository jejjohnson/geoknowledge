"""Pack the Gallery's pictures into the archive that a release of this repository holds.

    pixi run pack-figures ../geobench --tag figures-2

reads every figure's record, copies its page and its still from a geobench checkout that
has them (``pixi run data-pull`` there), makes a small preview, and writes
``gallery/<tag>.zip`` and ``gallery/release.yaml``. Attach the archive to a release with
that tag; the docs build downloads it from there and checks its sum.
"""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path

import cyclopts
import numpy as np
import yaml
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


def main(geobench: Path, tag: str, out: Path = ROOT / "gallery") -> None:
    """Write the archive and the record of what is in it."""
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
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            # a fixed date, so the same pictures always give the same bytes
            archive.writestr(
                zipfile.ZipInfo(name, (2000, 1, 1, 0, 0, 0)),
                files[name],
                compress_type=zipfile.ZIP_DEFLATED,
            )
    packed = buffer.getvalue()
    release = {
        "repo": "jejjohnson/geoknowledge",
        "tag": tag,
        "file": f"{tag}.zip",
        "sha256": hashlib.sha256(packed).hexdigest(),
        "pictures": sorted({Path(name).stem for name in files}),
    }
    # what the docs build does with the archive, so a bad one is refused here
    figures.unpack(packed, release, out / "published")
    (out / f"{tag}.zip").write_bytes(packed)
    header = (
        "# The archive that holds the Gallery's pictures, attached to a release of\n"
        "# this repository. Written by scripts/pack_figures.py, never by hand.\n"
    )
    (out / "release.yaml").write_text(
        header + yaml.safe_dump(release, sort_keys=False), encoding="utf-8"
    )
    logger.info(f"{len(files)} files, {len(packed) / 1e6:.1f} MB: {out / tag}.zip")


if __name__ == "__main__":
    cyclopts.run(main)
