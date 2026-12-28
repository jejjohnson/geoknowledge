"""Pack the live figures of a finished HTML page for MyST's ``{anywidget}``.

A walkthrough page made from ``docs/templates/method-pages/`` holds its figures as
packed data, the viewer that draws the maps and curves, and often one more script with
small line plots. This puts them into ``figures.mjs`` and ``figures.css``, as one module
for the whole tutorial and its stylesheet::

    pixi run python docs/templates/myst-tutorial/pack_figures.py PAGE.html FOLDER

It writes ``FOLDER/<page>.mjs`` and ``FOLDER/figures.css``. A MyST page then asks for a
map with ``{"figure": "sp-data", "alt": "..."}``, or for line plots with
``{"plots": [{"name": "p-rain", "alt": "..."}], "legend": [["f2", "NUTS"]]}``.
"""

from __future__ import annotations

import re
from pathlib import Path

import cyclopts
from loguru import logger


HERE = Path(__file__).resolve().parent
NOTE = "Packed by geoknowledge's myst-tutorial/pack_figures.py: do not edit."


def swap(text: str, old: str, new: str) -> str:
    """Replace ``old``, and stop if the page does not have it."""
    if old not in text:
        raise ValueError(f"the page has no {old[:60]!r}")
    return text.replace(old, new)


def maps(viewer: str) -> str:
    """The viewer's code without its wrapper and its loader, for a widget."""
    # The body of the viewer's (() => { ... })(), up to where it loads the page's data.
    start = viewer.index("(() => {") + len("(() => {")
    viewer = viewer[start : viewer.index('load(document.getElementById("gb-data")')]
    # A widget lives in a shadow root, and the theme marks dark mode with html.dark.
    focus = "activeElement === top"
    viewer = swap(viewer, f"document.{focus}", f"top.getRootNode().{focus}")
    watch = 'attributeFilter: ["%s"]'
    return swap(viewer, watch % "data-theme", watch % "class").rstrip()


def line_plots(script: str) -> str:
    """The script of the line plots, for a widget that shows only some of them."""
    script = script.strip()[1:-1]
    find = "el=i=>document.getElementById(i)"
    script = swap(script, find, "el=i=>root.querySelector('#'+i)")
    script = swap(script, "observe(document.querySelector('.ex-b'))", "observe(root)")
    # Wait until the plots are laid out, and skip the ones this widget does not show.
    wait = "if(!root.querySelector('svg').clientWidth)return;"
    draw = r"(const (?:post|all|draw)=\(\)=>\{)(?=(?:(?!const (?:post|all|draw)=).)*$)"
    script, found = re.subn(draw, lambda start: start[0] + wait, script, flags=re.S)
    if found != 1:
        raise ValueError("the page has no single function that draws its line plots")
    script = script.replace("s=el(id),W=", "s=el(id);if(!s)return;const W=")
    return script.replace("attributeFilter:['data-theme']", "attributeFilter:['class']")


def pack(html: str) -> tuple[str, str]:
    """The module and the stylesheet with every figure of ``html``."""
    if 'id="gb-data"' not in html:
        raise ValueError("the page has no packed figures (no script with id gb-data)")
    # The data, then the viewer, then the line plots if the page has any.
    scripts = [
        part.partition(">")[2].partition("</script>")[0]
        for part in html[html.index('id="gb-data"') :].split("<script")
    ]
    parts = {
        "DATA": scripts[0].strip(),
        "VIEWER": maps(scripts[1]),
        "PLOTS": line_plots(scripts[2]) if len(scripts) > 2 else "",
    }
    module = (HERE / "figures.mjs").read_text(encoding="utf-8")
    for name, part in parts.items():
        module = swap(module, f"@@{name}@@", part)
    module = re.sub(r"[ \t]+$", "", module, flags=re.M)

    css = html[html.index("<style>") : html.index("</style>")]
    rules = "\n".join(re.findall(r"^(?:\.gb|\.two|\.probe).*$", css, re.M))
    styles = (HERE / "figures.css").read_text(encoding="utf-8")
    return f"// {NOTE}\n{module}", f"/* {NOTE} */\n{swap(styles, '@@RULES@@', rules)}"


def main(page: Path, folder: Path) -> None:
    """Write the module and the stylesheet of ``page`` into ``folder``."""
    module, styles = pack(page.read_text(encoding="utf-8"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{page.stem}.mjs").write_text(module, encoding="utf-8")
    (folder / "figures.css").write_text(styles, encoding="utf-8")
    logger.success(f"wrote {folder / page.stem}.mjs and figures.css")


if __name__ == "__main__":
    cyclopts.run(main)
