"""Check a tutorial split over several MyST pages.

The rules catch what can be seen in the Markdown and what the site build lets through:
blanks, repeated labels, links and embeds without a target, words without a definition,
figures without alt text, code that is not folded, a page that the contents leave out.
Whether the page is true still needs a reader.

Usage, with the folder of the pages and the label that they all start with::

    cd docs/templates/myst-tutorial
    pixi run python check_tutorial.py ../../../../pyrox/docs/gp gp-moment

The folder can be in any repository: the site is the nearest ``myst.yml`` above it.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import cyclopts
from loguru import logger


# A heading's, a directive's, a page's and an equation's label.
LABELS = re.compile(
    r"^(?:\(([\w-]+)\)=|:label: ([\w-]+)|label: \"([\w-]+)\"|\$\$ \(([\w-]+)\))$", re.M
)
START = ["problem", "idea", "model", "map", "which"]
REFERENCE = [
    "glossary",
    "symbols",
    "assumptions",
    "check",
    "budget",
    "contract",
    "pieces",
    "every-piece",
]


def pages(folder: Path, prefix: str) -> dict[str, str]:
    """The text of every page of one tutorial, by file name, the start page first."""
    found = sorted(folder.glob(f"{prefix.replace('-', '_')}*.md"))
    return {path.name: path.read_text(encoding="utf-8") for path in found}


def site(folder: Path) -> list[Path]:
    """Every Markdown page in the contents of the site that ``folder`` is part of."""
    root = next(up for up in folder.resolve().parents if (up / "myst.yml").is_file())
    toc = (root / "myst.yml").read_text(encoding="utf-8")
    return [root / name for name in re.findall(r"file: (\S+\.md)$", toc, re.M)]


def labels(text: str) -> list[str]:
    """Every label that ``text`` sets, in order."""
    return ["".join(found) for found in LABELS.findall(text)]


def without_code(text: str) -> str:
    """``text`` without its code blocks and comments."""
    return re.sub(r"^```.*?^```$|<!--.*?-->", "", text, flags=re.S | re.M)


def figures(text: str) -> list[dict]:
    """What each live figure of ``text`` asks for."""
    blocks = re.findall(r"\{anywidget\}.*?\n\n(\{.*?\n\})\n:::", text, re.S)
    return [json.loads(block) for block in blocks]


def one_page(text: str) -> list[str]:
    """The complaints that need only one page."""
    prose = without_code(text)
    bad = []
    blanks = re.findall(r"\{\{[^}\n]*\}\}|<!--|\bTODO\b", text)
    # Maths may open two braces in a row, and a blank page is not valid JSON.
    if "<!--" in blanks or "TODO" in blanks or re.search(r"(?<![\\\w^_}{])\{\{", prose):
        return [f"blanks or comments left: {len(blanks)}"]
    for model in figures(text):
        for shown in model.get("plots", [model]):
            if not shown.get("alt"):
                bad.append(f"no alt text: {shown.get('name', shown.get('figure'))}")
    for block in re.findall(r"^:::\{prf:algorithm\}.*?^:::$", text, re.S | re.M):
        if "**Input:**" not in block or "**Output:**" not in block:
            bad.append(f"no input or output: {block.splitlines()[0]}")
    for number in re.findall(r"^:enumerator: (A\d+)$", text, re.M):
        if f"**{number} breaks**" not in text:
            bad.append(f"{number} does not say when it breaks")
    # A folded block ends at the first line that closes it with as many colons.
    folded = re.sub(r"^(:{3,})\{dropdown\}.*?^\1$", "", text, flags=re.S | re.M)
    if "```python" in folded:
        bad.append("a code block is not folded")
    steps = re.findall(r"^(.*)\n### Steps? (\d+)", prose, re.M)
    bad += [
        f"Step {number} has no label of its own"
        for above, number in steps
        if not above.endswith(f"-step-{number})=")
    ]
    return bad


def check(folder: Path, prefix: str) -> dict[str, list[str]]:
    """Every complaint about one tutorial, by page."""
    found = pages(folder, prefix)
    if not found:
        return {prefix: [f"no pages with this prefix in {folder}"]}
    bad = {name: one_page(text) for name, text in found.items()}

    # Links may go to any page of the site, so look at all that its contents list.
    listed = [path for path in site(folder) if path.is_file()]
    for name in found:
        if (folder / name).resolve() not in listed:
            bad[name].append("not in the contents of myst.yml")
    texts = [path.read_text(encoding="utf-8") for path in listed]
    every = Counter(label for text in texts for label in labels(without_code(text)))
    words = {
        word.strip()
        for text in texts
        for block in re.findall(r"^:::+\{glossary\}$(.*?)^:::+$", text, re.S | re.M)
        for word in re.findall(r"^(.+)\n: ", block, re.M)
    }
    for name, text in found.items():
        prose = without_code(text)
        for label in labels(prose):
            if not label.removeprefix("fig-").startswith(prefix):
                bad[name].append(f"the label does not start with {prefix}: {label}")
            if every[label] > 1:
                bad[name].append(f"the label is set twice: {label}")
        targets = re.findall(r"\]\(#([\w-]+)\)|\{embed\} #([\w-]+)", prose)
        for target in {"".join(pair) for pair in targets}:
            if target not in every:
                bad[name].append(f"no such label: {target}")
        for word in set(re.findall(r"\{term\}`(?:[^`<]*<)?([^`<>]+)>?`", prose)):
            if word not in words:
                bad[name].append(f"no glossary defines: {word}")

    first = f"{prefix.replace('-', '_')}.md"
    for page, wanted in {first: START, first[:-3] + "_reference.md": REFERENCE}.items():
        have = labels(found.get(page, ""))
        missing = [part for part in wanted if f"{prefix}-{part}" not in have]
        if missing:
            bad.setdefault(page, []).append(f"sections missing: {', '.join(missing)}")
    return {page: complaints for page, complaints in bad.items() if complaints}


def main(folder: Path, prefix: str) -> None:
    """Print what is wrong with the pages in ``folder`` that start with ``prefix``."""
    bad = check(folder, prefix)
    for page, complaints in bad.items():
        for complaint in complaints:
            logger.error(f"{page}: {complaint}")
    if bad:
        raise SystemExit(1)
    logger.info(f"ok: {len(pages(folder, prefix))} pages")


if __name__ == "__main__":
    cyclopts.run(main)
