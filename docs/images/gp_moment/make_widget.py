"""Pack the finished Moment page's figures into a module for MyST's ``{anywidget}``.

The data and the drawing code live in ``docs/courses/pages/gp/moment.html``, so the
MyST pages (``gp_moment*.md``) and the HTML page show the same figures. This puts them
into ``template.mjs`` and ``template.css``. After a change to a figure, run it again:

    pixi run python docs/images/gp_moment/make_widget.py

A page asks for a map with ``{"figure": "sp-data", "alt": "..."}``, or for line plots
with ``{"plots": [{"name": "p-rain", "alt": "..."}], "legend": [["f2", "NUTS"]]}``.
"""

from __future__ import annotations

import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "courses/pages/gp/moment.html"
NOTE = "Written by make_widget.py from the figures of moment.html: do not edit."


def swap(text: str, old: str, new: str) -> str:
    """Replace ``old``, and stop if the page no longer has it."""
    if old not in text:
        raise SystemExit(f"{SOURCE.name} has changed, this is gone: {old[:60]}")
    return text.replace(old, new)


def widget() -> tuple[str, str]:
    """The module and its stylesheet, as text."""
    html = SOURCE.read_text(encoding="utf-8")
    # The last three scripts, each from the end of its opening tag to its closing one.
    data, viewer, plots = (
        part.partition(">")[2].partition("</script>")[0]
        for part in html.split("<script")[-3:]
    )
    css = html[html.index("<style>") : html.index("</style>")]

    # The maps: the body of the viewer's (() => { ... })(), up to its loader.
    start = viewer.index("(() => {") + len("(() => {")
    viewer = viewer[start : viewer.index('load(document.getElementById("gb-data")')]
    # A widget lives in a shadow root, and the theme marks dark mode with html.dark.
    focus = "activeElement === top"
    viewer = swap(viewer, f"document.{focus}", f"top.getRootNode().{focus}")
    watch = 'attributeFilter: ["%s"]'
    viewer = swap(viewer, watch % "data-theme", watch % "class")

    # The line plots: the same, and they wait until they are laid out.
    plots = plots.strip()[1:-1]
    find = "el=i=>document.getElementById(i)"
    plots = swap(plots, find, "el=i=>root.querySelector('#'+i)")
    plots = swap(plots, "observe(document.querySelector('.ex-b'))", "observe(root)")
    wait = "if(!root.querySelector('svg').clientWidth)return;"
    plots = swap(plots, "const post=()=>{", "const post=()=>{" + wait)

    module = (HERE / "template.mjs").read_text(encoding="utf-8")
    parts = {"DATA": data.strip(), "VIEWER": viewer.rstrip(), "PLOTS": plots}
    for name, part in parts.items():
        module = swap(module, f"@@{name}@@", part)
    module = re.sub(r"[ \t]+$", "", module, flags=re.M)

    rules = "\n".join(re.findall(r"^(?:\.gb|\.two|\.probe).*$", css, re.M))
    styles = swap(
        (HERE / "template.css").read_text(encoding="utf-8"), "@@RULES@@", rules
    )
    return f"// {NOTE}\n{module}", f"/* {NOTE} */\n{styles}"


if __name__ == "__main__":
    module, styles = widget()
    (HERE / "gp-figures.mjs").write_text(module, encoding="utf-8")
    (HERE / "gp-figures.css").write_text(styles, encoding="utf-8")
