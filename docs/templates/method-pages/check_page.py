"""Check a finished method page: overview, component or walkthrough.

Every rule returns the complaints it has, in words. The rules catch what can be seen
in the HTML: blanks, blocks that are missing or out of order, code comments, figures
without data. Whether the page is true still needs a reader.

Usage::

    pixi run python docs/templates/method-pages/check_page.py page.html
"""

from __future__ import annotations

import base64
import gzip
import html
import json
import re
from dataclasses import dataclass, field
from functools import cached_property
from itertools import pairwise
from pathlib import Path

import cyclopts
from figures import SECRET
from loguru import logger


CONTRACT = ["Types", "Input", "Parameters", "Output", "Function", "Use"]
BLOCKS = ["contract", "terms", "usage", "budget", "pieces"]
TUTORIAL_BLOCKS = ["eli5", "tldr", "ex", "uc", "uc-row ok"]
WORD_LIMIT = {"overview": 1800, "component": 3000, "walkthrough": None}
FOLDED = r"<details.*?</details>|<figcaption.*?</figcaption>|<nav.*?</nav>"
NOT_PROSE = r"<footer.*?</footer>|<pre.*?</pre>|<table.*?</table>|<!--.*?-->"
CONTEST = re.compile(
    r"cross-validat|held.out|leave-one-out"
    r"|hidden (?:stations|readings|data|days|points)"
    r"|test set|\bRMSE\b|\bNLPD\b|\bscore\b.*test",
    re.I,
)


def plain(text: str) -> str:
    """Return ``text`` without its tags."""
    return re.sub(r"<[^>]+>", "", text)


@dataclass
class Page:
    """A page's HTML, and the parts of it that more than one rule reads."""

    text: str
    notes: list[str] = field(default_factory=list)

    @cached_property
    def body(self) -> str:
        return self.text[self.text.index("<body") :].split("<script")[0]

    @cached_property
    def kind(self) -> str:
        """The kind of page, from the heading that opens its inside."""
        inside = re.search(r'<h2 class="inside"[^>]*>(.*?)</h2>', self.body)
        if not inside:
            return "overview"
        return "walkthrough" if "tutorial" in inside[1].lower() else "component"

    @cached_property
    def without_maths(self) -> str:
        return re.sub(r"\\\[.*?\\\]|\\\(.*?\\\)", "", self.body, flags=re.S)

    @cached_property
    def top(self) -> str:
        return self.body.split('<h2 class="inside"')[0]

    @cached_property
    def inside(self) -> str:
        return self.body[len(self.top) :]

    @cached_property
    def code(self) -> list[str]:
        blocks = re.findall(r"<pre[^>]*>(.*?)</pre>", self.body, re.S)
        return [html.unescape(plain(block)) for block in blocks]

    @cached_property
    def pieces(self) -> str:
        table = re.search(r'<table class="pieces">.*?</table>', self.body, re.S)
        return table[0] if table else ""

    @cached_property
    def rows(self) -> list[str]:
        """The rows of the pieces table."""
        rows = self.pieces.split("<tbody>")[-1]
        return re.findall(r"<tr.*?</tr>", rows, re.S)

    @cached_property
    def words(self) -> int:
        """How many words of prose a reader sees with every dropdown closed."""
        prose = rf"<figure.*?</figure>|{FOLDED}|{NOT_PROSE}"
        text = re.sub(prose, " ", self.without_maths, flags=re.S)
        return len(re.sub(r"<[^>]+>", " ", text).split())

    @cached_property
    def figures(self) -> dict:
        packed = re.search(r'id="gb-data">([^<]+)<', self.text)
        if not packed:
            return {}
        raw = gzip.decompress(base64.b64decode(packed[1]))
        # The layout figures.py writes: the head's length in four bytes, then the head.
        end = 4 + int.from_bytes(raw[:4], "little")
        return json.loads(raw[4:end])


def finished(page: Page) -> list[str]:
    """No blank, instruction or open dropdown is left."""
    bad = []
    if "{{" in page.without_maths or r"\text{ {{" in page.body:
        bad.append("blanks left")
    if 'class="howto"' in page.body or "HOW TO FILL" in page.body:
        bad.append("template instructions left")
    if re.search(r"<details[^>]*\bopen\b", page.body):
        bad.append("a dropdown starts open")
    return bad


def headed(page: Page) -> list[str]:
    """The title carries its number, and the trail leads back up."""
    if page.kind == "overview":
        return []
    bad = []
    trail = re.search(r'<nav class="series".*?</nav>', page.body, re.S)
    links = trail[0].count("<a href=") if trail else 0
    if not links:
        bad.append("no link back to the page above")
    if page.kind == "component":
        if not re.search(r"<h1>\d+(\.\d+)+ · ", page.body):
            bad.append("h1 is not 'parent.number · short title', as in 0.1 · Score")
        depth = re.search(r"<h1>\d+((?:\.\d+)*)", page.body)
        if links and depth and links < depth[1].count("."):
            bad.append("the trail does not link every page above this one")
        return bad
    if not re.search(r"<h1>\d+ · ", page.body):
        bad.append("h1 is not 'number · short title', as in 1 · Moment form")
    if not re.search(r'<nav class="toc".*?</nav>', page.body, re.S):
        bad.append("no 'On this page' list: a long page needs one")
    return bad


def links_resolve(page: Page) -> list[str]:
    """Every link to a place on the page has that place."""
    targets = dict.fromkeys(re.findall(r'href="#([^"]+)"', page.body))
    lost = [target for target in targets if f'id="{target}"' not in page.body]
    return [f"a link on the page goes nowhere: #{target}" for target in lost]


def outer_shape(page: Page) -> list[str]:
    """The sentence, the rungs and the named blocks are there, in order."""
    bad = []
    overview = page.kind == "overview"
    pattern = r'<section class="sentence".*?<p>(.*?)</p>'
    sentence = re.search(pattern, page.body, re.S)
    if not sentence:
        bad.append("no one-sentence statement")
    else:
        roles = "nvam" if overview else "nv"
        missing = [role for role in roles if f'class="{role}"' not in sentence[1]]
        bad += [f"no '{role}' word in the sentence" for role in missing]
    rungs = re.findall(r'<section class="rung (\w)"', page.body)
    # A component may have an empty rung; an overview has all four.
    expected = [role for role in "nvam" if overview or role in rungs]
    if rungs != expected or not rungs:
        bad.append("pieces are not in the order nouns, verbs, adverbs, noun phrases")
    blocks = BLOCKS if overview else BLOCKS + TUTORIAL_BLOCKS
    lost = [name for name in blocks if f'class="{name}"' not in page.body]
    bad += [f"no {name} block" for name in lost]
    for name in ("ceiling", "floor"):
        if f"<b>The {name}.</b>" not in page.body:
            bad.append(f"the budget does not state its {name}")
    if overview:
        if re.search(r'class="(step|asm1|result)\b', page.body):
            bad.append("steps, assumptions or results: move them to a component page")
        equations = page.body.count(r"\[")
        if equations > 3:
            bad.append(f"{equations} displayed equations, at most 3")
        return bad
    if not re.search(r'class="flow where".*?class="\w here"', page.body, re.S):
        bad.append("no 'where it sits' flow with this move marked here")
    if '<details class="sym">' not in page.body:
        bad.append("symbols table missing, or not collapsed")
    return bad


def contract(page: Page) -> list[str]:
    """The contract has its six headings, and an equation above every line."""
    bad = []
    found = re.search(r'<pre class="contract">(.*?)</pre>', page.body, re.S)
    text = found[1] if found else ""
    if re.findall(r'class="sec"># (\w+)<', text) != CONTRACT:
        bad.append(f"the contract is not in the order {', '.join(CONTRACT).lower()}")
    headings = {f"# {part}" for part in CONTRACT}
    lines = plain(text).split("\n")
    for above, line in pairwise(lines):
        explained = above.lstrip().startswith("#") and above not in headings
        if re.match(r"\s*\w+(: | = )", line) and not explained:
            bad.append(f"no equation above: {line.strip()}")
    return bad


def code_style(page: Page) -> list[str]:
    """Every code block follows the part of ``code-sketch`` a script can see."""
    bad = []
    by_hand = r"axis=|\.T\b|\.reshape\(|jnp\.(dot|einsum|matmul)|\w @ \w"
    for code in page.code:
        if "# Shapes:" not in code:
            bad.append("a code block has no '# Shapes:' header")
        for line in code.split("\n"):
            if len(line) > 88:
                bad.append(f"longer than 88 columns: {line.strip()[:50]}")
            if not line.lstrip().startswith("#"):
                if re.search(by_hand, line):
                    advice = "use einx (or the operator's own method)"
                    bad.append(f"{advice}: {line.strip()}")
                continue
            if "|" in line:
                bad.append(f"conditioning is written ∣ (U+2223): {line.strip()}")
            if re.search("[ₐₑₒₓₔₕₖₗₘₙₚₛₜᵤᵥ]", line):
                bad.append(f"letter subscripts are plain, as in θ_s: {line.strip()}")
    return bad


def steps(page: Page) -> list[str]:
    """Assumptions, steps and folded code of the inside hang together."""
    if page.kind == "overview":
        return []
    bad = []
    inside = page.inside
    folded = re.findall(r'<details class="code">.*?<pre>', inside)
    if inside.count("<pre>") != len(folded):
        bad.append("a code block in the inside is not folded")
    defined = set(re.findall(r'class="aid">(A\d+)<', inside))
    uses = " ".join(re.findall(r'class="uses">(.*?)<', inside))
    cited = set(re.findall(r"A\d+", uses))
    bad += [f"{name} is never used by a step" for name in sorted(defined - cited)]
    bad += [f"{name} is used but never stated" for name in sorted(cited - defined)]
    for block in re.findall(r'<div class="asm1">.*?</div>', inside, re.S):
        if not re.search(r"Breaks (when|for|if)", block):
            bad.append(
                f"an assumption does not say when it breaks: {plain(block)[:40]}"
            )
    for start in re.split(r'(?=<div class="step)', inside)[1:]:
        step = re.split(r'</section>|<div class="asm1"|<h2', start)[0]
        title = re.search(r"<h3>(.*?)</h3>", step)
        name = plain(title[1]) if title else "a step without a title"
        text = step.split("</div>", 1)[1]
        if r"\[" not in text:
            continue
        before, after = text[: text.index(r"\[")], text[text.rindex(r"\]") :]
        if "<p>" not in before and 'class="step start"' not in step:
            bad.append(f"no sentence before the equations: {name}")
        if "<p>" not in after:
            bad.append(f"no paragraph after the equations: {name}")
    numbers = [int(n) for n in re.findall(r'class="sn">Step (\d+)<', inside)]
    if numbers != list(range(1, len(numbers) + 1)):
        bad.append(f"step numbers do not run on: {numbers}")
    return bad


def pieces(page: Page) -> list[str]:
    """The table holds names from the code, and every name above it is placed."""
    bad = []
    overview = page.kind == "overview"
    for row in page.rows:
        cells = re.findall(r"<td>(.*?)</td>", row, re.S)
        name = plain(cells[0])
        if re.sub(r"<code>.*?</code>|[\s,]", "", cells[0]):
            bad.append(f"a piece is not a name from the code: {name}")
        if 'class="rg ' not in row:
            bad.append(f"a row has no coloured rung: {name}")
        opens = re.search(r'class="(op|fl)"|this page|<a ', cells[-1])
        if not overview and not opens:
            bad.append(f"a row does not say if it opens or is the floor: {name}")
    if page.kind == "component" and page.rows and "this page" not in page.rows[-1]:
        bad.append("the last row is not this component")
    table = page.pieces.replace("<wbr>", "")
    placed = set(re.findall(r"<code>(.*?)</code>", table))
    placed |= {name.split(".")[-1] for name in placed}
    above = page.top.split('class="pieces"')[0]
    written = "\n".join(page.code)
    # A walkthrough names many objects in passing: there, being in the code is enough.
    walkthrough = page.kind == "walkthrough"
    named = r"\w[\w.]*" if walkthrough else r".*?"
    declared = r"\b" if walkthrough else r"\b[:=]"
    for name in dict.fromkeys(re.findall(rf"<code>({named})</code>", above)):
        in_code = re.search(rf"\b{re.escape(name)}{declared}", written)
        # "main" is the library's branch in the lede, not a piece.
        if name not in placed and name != "main" and not in_code:
            bad.append(f"named but has no rung in the table: {name}")
    return bad


def budget(page: Page) -> list[str]:
    """Every form (overview) or adverb (the others) the page names has its cost."""
    tables = re.findall(r'<table class="budget">.*?</table>', page.body, re.S)
    costs = " ".join(tables)
    if page.kind == "overview":
        ways = r"<h2>One method, .*?<tbody>(.*?)</tbody>"
        variants = re.search(ways, page.body, re.S)
        rows = variants[1] if variants else ""
        forms = re.findall(r"<tr><td>(?:<a[^>]*>)?\d+ ([^<]+)<", rows)
        lost = [form for form in forms if form.lower() not in costs.lower()]
        return [f"the budget leaves out a form: {form}" for form in lost]
    section = page.body.split('id="budget"')[-1].split("<h2")[0]
    lost = []
    for row in page.rows:
        cell = re.search(r"<td>(.*?)</td>", row, re.S)
        if '<tr class="a"' not in row or not cell:
            continue
        names = re.findall(r"<code>(.*?)</code>", cell[1])
        if page.kind == "component":
            lost += [name for name in names if name not in costs]
        elif names and not any(plain(name) in section for name in names):
            page.notes.append(f"not in the budget, so say why there: {plain(cell[1])}")
    return [f"the budget leaves out an adverb: {name}" for name in lost]


def figures(page: Page) -> list[str]:
    """Every figure has real data, a unit, and answers a pointer."""
    drawn = re.findall(r'data-gb="([^"{]+)"', page.body)
    lost = [name for name in drawn if name not in page.figures]
    spare = [name for name in page.figures if name not in drawn]
    bad = [f"no data for the figure: {name}" for name in lost]
    bad += [f"data for a figure that is not on the page: {name}" for name in spare]
    for name, figure in page.figures.items():
        if figure.get("placeholder"):
            bad.append(f"a figure still shows the made-up placeholder: {name}")
        for panel in figure["panels"]:
            if not (panel.get("unit") or panel.get("scale", {}).get("unit")):
                page.notes.append(f"a figure names no unit: {name}, {panel['title']}")
    script = page.text.split("</main>")[-1]
    pointer = r"onpointer|onmousemove|addEventListener\('pointer"
    if "<svg" in page.body and not re.search(pointer, script):
        bad.append("the drawings can't be read by pointing or tapping: use data-gb")
    if SECRET.search(page.text):
        bad.append("the page holds a storage address or a token")
    return bad


def data_before_results(page: Page) -> list[str]:
    """The readings come before the maths, and the solved picture after it."""
    bad = []
    shown = []
    first = ""
    for found in re.finditer(r'<div class="ex"[^>]*>', page.body):
        rest = page.body[found.end() :]
        text = re.split(r'<h2|<div class="step|<div class="ex"', rest)[0]
        first = first or text
        if 'data-gb="' in text or "<svg" in text:
            shown.append(found.start())
    if not re.search(r'data-gb="|<svg', first) or "<table" not in first:
        bad.append("the first running example needs a figure and a table of facts")
    mark = "contract" if page.kind == "overview" else "step"
    maths = page.body.find(f'<{"pre" if mark == "contract" else "div"} class="{mark}')
    if maths >= 0 and shown and shown[0] > maths:
        bad.append("the data come after the maths: show the readings first")
    if maths < 0 or not any(at > maths for at in shown):
        after = "contract" if mark == "contract" else "steps"
        bad.append(f"no solved example after the {after}")
    title = r"<h[23][^>]*>What (?:these numbers|the settings) .*?</h[23]>"
    settings = re.search(rf"{title}.*?<ul>(.*?)</ul>", page.body, re.S)
    if not settings and "fits no settings" not in page.body:
        bad.append("no 'What these numbers say about …', in km, days or °C")
    for row in re.findall(r"<li>(.*?)</li>", settings[1] if settings else "", re.S):
        if not re.search(r"\d", re.sub(r"\\\(.*?\\\)", "", row)):
            bad.append(f"a fitted setting has no value: {plain(row)[:50]}")
    return bad


def length_and_scope(page: Page) -> list[str]:
    """The prose keeps to its limit, and a walkthrough holds no contest."""
    limit = WORD_LIMIT[page.kind]
    if limit and page.words > limit:
        return [f"{page.words} words of prose, at most {limit}"]
    if page.kind != "walkthrough":
        return []
    headings = r"<(h2|h3|th|strong)[^>]*>(.*?)</\1>"
    titles = [plain(text) for _, text in re.findall(headings, page.body, re.S)]
    contests = [title for title in titles if CONTEST.search(title)]
    where = "a contest on hidden data belongs on another page"
    return [f"{where}: {title[:60]}" for title in contests]


RULES = [
    finished,
    headed,
    links_resolve,
    outer_shape,
    contract,
    code_style,
    steps,
    pieces,
    budget,
    figures,
    data_before_results,
    length_and_scope,
]


def check(text: str) -> tuple[list[str], list[str]]:
    """Run every rule on a page.

    Args:
        text: The page's HTML.

    Returns:
        The complaints, which have to be fixed, and the notes, which have to be
        dealt with or explained on the page.
    """
    page = Page(text)
    bad = [complaint for rule in RULES for complaint in rule(page)]
    return bad, page.notes


app = cyclopts.App(help=__doc__.splitlines()[0], result_action="return_value")


@app.default
def main(path: Path) -> int:
    """Print what is wrong with a page.

    Args:
        path: The finished page.

    Returns:
        ``0`` when no rule complains, ``1`` otherwise.
    """
    text = path.read_text(encoding="utf-8")
    bad, notes = check(text)
    for note in notes:
        logger.info("{}", note)
    for complaint in bad:
        logger.error("{}", complaint)
    if bad:
        return 1
    page = Page(text)
    logger.success("ok: {}, {} words, {} pieces", page.kind, page.words, len(page.rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(app())
