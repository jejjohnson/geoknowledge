# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the figures of the five pages on the method loop, as light and dark SVGs.

Run from anywhere, with Node on the path:
pixi exec --spec python --spec fonttools --spec brotli python docs/images/method_loop/make_svgs.py
The convergence figure draws ``results.json``, which notebooks/background/method_loop.py
writes, and the guesses figure counts ``predictions.json``; the others hold no
computed number except the counts named in COUNTS.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path


HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from svg_kit import Figure


# read from geoknowledge 7d82cd0 and geobench ae44c5e, 22 December 2026
COUNTS = {
    "questions": 162,
    "questions without an exam": 134,
    "methods": 253,
    "methods never benched": 219,
    "real records": 5,
}

# (its key in predictions.json, what we tried, an example), page how_the_loop_improves
KINDS = [
    ("break", "Break a setting on purpose", "a memory ten times too long"),
    ("weak", "Ask where the method should be weak", "along the Gulf Stream front"),
    ("pass", "Will the method pass?", "clouds in the Gulf Stream, rain over Spain"),
    ("thin", "Learn from thin or lopsided data", "winter days only, no station nearby"),
]

# what arrived, and the parts it touches in order, page how_each_part_grows
PARTS = [
    ("Categories", "GeoKnowledge", "describe"),
    ("Methods", "GeoKnowledge", "describe"),
    ("Data", "GeoBench", "fit"),
    ("Benches", "GeoBench", "fit"),
    ("Software", "GeoStack", "physics"),
]
ARRIVALS = [
    ("A paper with a new method", "Methods Benches Software"),
    ("A dataset", "Data Benches"),
    (
        "A question we can\N{RIGHT SINGLE QUOTATION MARK}t answer",
        "Methods Data Benches",
    ),
    ("A word that is missing", "Categories Methods"),
    ("A gap in a library", "Software Benches"),
]


def loop() -> Figure:
    """The six steps, coloured by the project that does them."""
    f = Figure(880, 486)
    left, middle, right, top, bottom, w, h = 10, 325, 640, 44, 276, 230, 122
    f.box(
        left,
        top,
        w,
        h,
        "1 · Take it apart",
        (
            "Which pieces do we have?",
            "Which one is new?",
            "Which question does it answer?",
        ),
        tone="describe",
        over="GeoKnowledge",
    )
    f.box(
        middle,
        top,
        w,
        h,
        "2 · Set the exam",
        (
            "A known answer, a rival and",
            "the pass mark, all fixed",
            "before anything runs",
        ),
        tone="fit",
        over="GeoBench",
    )
    f.box(
        right,
        top,
        w,
        h,
        "3 · Build it cheaply",
        (
            "Join the parts we have. Write",
            "only the missing one, plainly,",
            "in GeoBench",
        ),
        tone="data",
        over="GeoStack parts, or from scratch",
    )
    f.box(
        right,
        bottom,
        w,
        h,
        "4 · Run it against a rival",
        (
            "Gate 1: is it worth keeping?",
            "Better than today\N{RIGHT SINGLE QUOTATION MARK}s method, or",
            "the same for much less time?",
        ),
        tone="fit",
        over="GeoBench",
    )
    f.box(
        middle,
        bottom,
        w,
        h,
        "5 · Build it properly",
        (
            "Gate 2: is it built right?",
            "Only the new piece, in the",
            "library that owns it, tested",
        ),
        tone="physics",
        over="GeoStack",
    )
    f.box(
        left,
        bottom,
        w,
        h,
        "6 · Write it down",
        ("What it is good for, how we", "know, and where it lost"),
        tone="describe",
        over="GeoKnowledge",
    )
    f.path("M242 105H321")
    f.text(282, 80, "a claim", "note", anchor="middle")
    f.text(282, 96, "to test", "note", anchor="middle")
    f.path("M557 105H636")
    f.text(597, 96, "the exam", "note", anchor="middle")
    f.path("M755 168V272")
    f.text(745, 224, "a first version", "note", anchor="end")
    f.path("M638 312H559")
    f.text(599, 287, "earns", "note", anchor="middle")
    f.text(599, 303, "its place", "note", anchor="middle")
    f.path("M557 362H636", dash=True)
    f.text(597, 381, "rerun:", "note", anchor="middle")
    f.text(597, 397, "must match", "note", anchor="middle")
    f.path("M323 337H244")
    f.text(284, 312, "built", "note", anchor="middle")
    f.text(284, 328, "and tested", "note", anchor="middle")
    f.path("M755 400V446H125V402", "flag")
    f.text(
        440,
        468,
        "loses, or needs no new code: straight to the record, with the reason",
        "note",
        colour="flag",
        anchor="middle",
    )
    f.path("M125 274V170")
    f.text(137, 219, "the winner is", "note")
    f.text(137, 235, "the next rival", "note")
    f.text(125, 14, "papers, methods, questions", "note", anchor="middle")
    f.path("M125 20V40")
    f.text(440, 14, "datasets", "note", anchor="middle")
    f.path("M440 20V40")
    return f


def evaluation() -> Figure:
    """The evaluation track: from what would be wrong to the verdict, and back."""
    f = Figure(880, 486)
    left, middle, right, top, bottom, w, h = 10, 325, 640, 44, 276, 230, 122
    f.box(
        left,
        top,
        w,
        h,
        "A · Name the mistakes",
        (
            "What would make this answer",
            "wrong for this question?",
            "Beside step 1 of the loop",
        ),
        tone="describe",
        over="GeoKnowledge",
    )
    f.box(
        middle,
        top,
        w,
        h,
        "B · Choose the scores",
        (
            "One decides, a few explain,",
            "all named before the run",
            "Beside step 2",
        ),
        tone="fit",
        over="GeoBench",
    )
    f.box(
        right,
        top,
        w,
        h,
        "C · Save the predictions",
        (
            "The method\N{RIGHT SINGLE QUOTATION MARK}s, the rival\N{RIGHT SINGLE QUOTATION MARK}s,",
            "and the truth",
            "Beside step 4",
        ),
        tone="fit",
        over="GeoBench",
    )
    f.box(
        right,
        bottom,
        w,
        h,
        "D · Score them",
        (
            "A step of its own, so a new",
            "score needs no new run",
            "After step 4",
        ),
        tone="physics",
        over="GeoBench, with diagnostix",
    )
    f.box(
        middle,
        bottom,
        w,
        h,
        "E · Give the verdict",
        (
            "Win, tie or lose, by a rule",
            "fixed in advance",
            "Gate 1 of the loop",
        ),
        tone="fit",
        over="GeoBench",
    )
    f.box(
        left,
        bottom,
        w,
        h,
        "F · Write down what it saw",
        (
            "Which mistakes each score",
            "caught, and which it missed",
            "Beside step 6",
        ),
        tone="describe",
        over="GeoKnowledge",
    )
    f.path("M242 105H321")
    f.path("M557 105H636")
    f.path("M755 168V272")
    f.path("M638 337H559")
    f.path("M323 337H244")
    f.path("M125 274V170", "flag", dash=True)
    f.text(137, 208, "a mistake no score saw", "note", colour="flag")
    f.text(137, 225, "asks for a new score", "note", colour="flag")
    f.path("M125 400V446H440V402", "flag", dash=True)
    f.text(
        282,
        468,
        "a rule that picks the wrong winner has to change",
        "note",
        colour="flag",
        anchor="middle",
    )
    return f


def feeds() -> Figure:
    """A question, a method and a truth, the three things an exam needs."""
    f = Figure(880, 330)
    n = COUNTS
    doors = [
        ("A question", "“Map sea level between tracks”", f"{n['questions']} held, {n['questions without an exam']} with no exam", "describe", "GeoKnowledge", "requests, campaigns, reviews"),
        ("A method", "Optimal interpolation, a sampler", f"{n['methods']} held, {n['methods never benched']} never benched", "describe", "GeoKnowledge", "papers, code, our own ideas"),
        ("A truth", "Stations kept out of the map", f"{n['real records']} real records, the rest simulated", "fit", "GeoBench", "archives, data papers"),
    ]  # fmt: skip
    for i, (title, example, count, tone, over, source) in enumerate(doors):
        x = 26 + i * 290
        f.box(x, 44, 264, 98, title, (example, count), tone=tone, over=over)
        f.text(x + 132, 14, source, "note", anchor="middle")
        f.path(f"M{x + 132} 20V40")
    f.box(316, 226, 264, 58, "An exam", ("needs all three at once",), tone="fit")
    f.path("M158 144V186H388V222")
    f.path("M448 144V222")
    f.path("M738 144V186H508V222")
    f.path("M314 255H10V92H22", "flag", dash=True)
    f.text(24, 276, "whatever is missing is what to look", "note", colour="flag")
    f.text(24, 293, "for next, at any of the three doors", "note", colour="flag")
    return f


def gaps() -> Figure:
    """Code, formula, equation, world, and the test for each gap between them."""
    f = Figure(880, 262)
    boxes = [
        ("The code", ("a function", "in gridax"), "physics"),
        ("The formula", ("what crosses", "each cell face"), "describe"),
        ("The equation", ("∂c/∂t = −∇·(u c),", "with no grid"), "describe"),
        ("The world", ("real dye, in a", "real current"), "data"),
    ]
    for i, (title, lines, tone) in enumerate(boxes):
        f.box(6 + i * 242, 20, 142, 82, title, lines, tone=tone)
    tests = [
        ("Correctness", "Did we code what", "we wrote?", "Known answers,", "Lean proofs", "Every version of the code"),
        ("Convergence", "Does a finer grid", "get closer?", "Halve the cell,", "watch the error", "Once for the formula"),
        ("The bench", "Is this the right", "equation here?", "A known truth,", "and a rival", "Every new kind of world"),
    ]  # fmt: skip
    for i, (name, *lines) in enumerate(tests):
        x = 198 + i * 242
        f.path(f"M{x - 46} 61H{x + 46}", head=True, tail=True)
        f.text(x, 134, name, "name", anchor="middle")
        for k, line in enumerate(lines):
            y = 156 + 18 * k + 6 * (k > 1) + 6 * (k > 3)
            f.text(x, y, line, "note" if k == 4 else "text", anchor="middle")
    return f


def convergence() -> Figure:
    """Error against the number of cells for the four versions, on log axes."""
    data = json.loads((HERE / "results.json").read_text())
    f = Figure(760, 380)
    left, right, top, bottom = 62, 560, 16, 322

    def across(n: float) -> float:
        return left + (math.log2(n) - 5) / 3 * (right - left)

    def up(v: float) -> float:
        return top + (1.5 - math.log10(v)) / 3.8 * (bottom - top)

    for v, label in [(10, "10 %"), (1, "1 %"), (0.1, "0.1 %"), (0.01, "0.01 %")]:
        f.path(f"M{left} {up(v):.1f}H{right}", "line", width=1, head=False)
        f.text(left - 8, up(v) + 4, label, "note", anchor="end")
    for n in data["cells"]:
        f.text(across(n), bottom + 22, str(n), "note", anchor="middle")
    f.text((left + right) / 2, bottom + 46, "number of cells", "note", anchor="middle")
    series = [
        ("flux 10 % too small", "Bug: flux 10 % too small", "flag"),
        ("current one face off", "Bug: current one face off", "flag"),
        ("advective form", "Advective form", "physics"),
        ("right", "Right", "physics"),
    ]
    for key, label, colour in series:
        errors = data["versions"][key]["error_percent"]
        points = [
            (across(n), up(v)) for n, v in zip(data["cells"], errors, strict=True)
        ]
        f.path(
            "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points),
            colour,
            width=2.5,
            head=False,
            dash=key == "advective form",
        )
        for x, y in points:
            f.dot(x, y, 3.5, colour)
        dy = {"advective form": 14, "current one face off": -2}.get(key, 5)
        f.text(right + 14, points[-1][1] + dy, label, "strong", colour=colour)
    return f


def routes() -> Figure:
    """Which parts each kind of arrival touches, and in what order."""
    f = Figure(880, 360)
    column = {}
    for i, (name, home, tone) in enumerate(PARTS):
        x = 232 + i * 130
        column[name] = x + 60
        f.rect(x, 6, 120, 346, fill=f"{tone}_band", rx=9)
        f.text(x + 60, 28, home, "note", colour=tone, anchor="middle")
        f.text(x + 60, 48, name, "name", anchor="middle")
    for i, (arrival, parts) in enumerate(ARRIVALS):
        y = 90 + i * 57
        f.text(6, y + 5, arrival, "strong")
        stops = parts.split()
        for k in range(len(stops) - 1):
            a, b = column[stops[k]], column[stops[k + 1]]
            side = 1 if b > a else -1
            f.path(f"M{a + 14 * side} {y}H{b - 16 * side}", "ink")
        for k, part in enumerate(stops):
            f.badge(column[part], y, k + 1)
    return f


def products() -> Figure:
    """The parts make products for people, and the people send things back."""
    f = Figure(880, 258)
    for i, (name, home, tone) in enumerate(PARTS):
        f.rect(6, 6 + i * 50, 196, 44, fill=f"{tone}_band", stroke=tone, rx=9)
        f.text(18, 33 + i * 50, name, "strong")
        f.text(192, 33 + i * 50, home, "note", colour=tone, anchor="end")
        f.path(
            f"M204 {28 + i * 50}H234" + ("V128" if i != 2 else ""),
            head=False,
        )
    f.path("M234 128H262")
    f.box(
        266,
        59,
        250,
        138,
        "A product",
        (
            "a course, a contents sketch,",
            "advice, a paper, an open",
            "benchmark, software,",
            "an agent skill, an app",
        ),
        tone="data",
        over="made from what the loop holds",
    )
    f.path("M518 128H588")
    f.box(
        592,
        72,
        280,
        112,
        "Someone uses it",
        (
            "a student gets stuck, a client",
            "asks something new, a reviewer",
            "names a rival we missed",
        ),
    )
    f.path("M732 186V246H206", "flag", dash=True)
    f.text(548, 238, "back to step 1 of the loop", "note", colour="flag")
    return f


def levels() -> Figure:
    """What a result changes: the record, or the way the next test is chosen."""
    f = Figure(880, 520)
    f.box(
        170,
        10,
        540,
        66,
        "Choose",
        ("which gap, which method, which exam comes next",),
        tone="describe",
    )
    f.box(
        170,
        124,
        540,
        66,
        "Run",
        ("take it apart, set the exam, build it cheaply, put it to a rival",),
        tone="fit",
    )
    f.box(
        170,
        238,
        540,
        66,
        "Compare",
        ("what we predicted, against what we got",),
        tone="fit",
    )
    f.box(
        170,
        392,
        255,
        84,
        "Keep the result",
        ("win or lose, beside the", "method it tested"),
        tone="physics",
    )
    f.box(
        455,
        392,
        255,
        84,
        "Change a rule",
        ("the protocol, a skill, or what", "the ranking trusts"),
        tone="data",
    )
    f.path("M440 78V120")
    f.path("M440 192V234")
    f.path("M440 306V342H298V388")
    f.path("M440 342H582V388", "flag", dash=True)
    f.text(286, 372, "every result", "note", anchor="end")
    f.text(594, 356, "the same", "note", colour="flag")
    f.text(594, 373, "surprise twice", "note", colour="flag")
    f.path("M168 434H134V157H166")
    f.path("M712 434H746V43H714", "flag", dash=True)
    f.text(122, 270, "Level 2", "name", anchor="end")
    f.text(122, 291, "the winner is", "note", anchor="end")
    f.text(122, 308, "the next rival", "note", anchor="end")
    f.text(758, 218, "Level 3", "name", colour="flag")
    f.text(758, 239, "a better way", "note", colour="flag")
    f.text(758, 256, "to choose", "note", colour="flag")
    f.text(170, 508, "Solid: happens today, mostly by hand. Dashed: missing.", "note")
    return f


def guesses() -> Figure:
    """One dot per prediction, filled when right and a ring when wrong, by kind of test."""
    f = Figure(880, 292)
    f.dot(332, 16, 6.5, "physics")
    f.text(346, 21, "we were right", "note")
    f.dot(462, 16, 6.5, "flag", hollow=True)
    f.text(476, 21, "we were wrong", "note")
    evidence = json.loads((HERE / "predictions.json").read_text())
    rows = [
        r
        for r in evidence["predictions"]
        if r["before_first_run"] and not r["scenario"].startswith("argo_")
    ]
    for i, (key, kind, example) in enumerate(KINDS):
        guesses = [r["predicted"] == r["found"] for r in rows if r["kind"] == key]
        right, made = sum(guesses), len(guesses)
        y = 68 + i * 60
        f.path(f"M6 {y - 28}H874", "line", width=1, head=False)
        f.text(6, y, kind, "strong")
        f.text(6, y + 19, example, "note")
        for k in range(made):
            f.dot(
                332 + 22.5 * k,
                y + 3,
                6.5,
                "physics" if k < right else "flag",
                hollow=k >= right,
            )
        f.text(874, y + 8, f"{right} of {made}", "name", anchor="end")
    return f


FIGURES = {
    "loop": loop,
    "evaluation": evaluation,
    "feeds": feeds,
    "gaps": gaps,
    "convergence": convergence,
    "routes": routes,
    "products": products,
    "levels": levels,
    "guesses": guesses,
}


if __name__ == "__main__":
    for name, draw in FIGURES.items():
        draw().save(HERE, name)
