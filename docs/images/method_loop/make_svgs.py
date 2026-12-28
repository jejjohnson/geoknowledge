# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the figures of the pages on the method loop, as light and dark SVGs.

Run from anywhere, with Node on the path:
pixi exec --spec python --spec fonttools --spec brotli python docs/images/method_loop/make_svgs.py
The convergence figure draws ``results.json``, which notebooks/background/method_loop.py
writes, and the guesses figure counts ``predictions.json``. The gains, fails and
holds figures read the bench's results in evidence/geobench, and the slopes and
temperatures figures draw ``gulf_stream_maps.json``. The others hold no computed
number except the counts named in COUNTS.
"""

from __future__ import annotations

import base64
import json
import math
import statistics
import sys
from pathlib import Path


HERE = Path(__file__).parent
EVIDENCE = HERE.parents[2] / "evidence" / "geobench"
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


# (scenario, variant, what it asks), page margin_verdicts: gains of tens of per cent,
# then gains of a few per cent, which need a finer scale
FAILS_WIDE = [
    (
        "madrid_hottest_day_v1",
        "baseline",
        "Madrid\N{RIGHT SINGLE QUOTATION MARK}s hottest day, moving with global warming",
    ),
    ("madrid_hottest_day_v1", "last_fifteen_years", "The same, from the last 15 years"),
    (
        "el_nino_and_global_temperature_v1",
        "no_delay",
        "Global temperature from El Niño of the same month",
    ),
    (
        "el_nino_and_global_temperature_v1",
        "a_year_late",
        "The same, from El Niño a year before",
    ),
    (
        "el_nino_and_global_temperature_v1",
        "without_pinatubo",
        "The same, without the Pinatubo years",
    ),
]
FAILS_FINE = [
    ("argo_missing_depths_v1", "baseline", "Argo profile, a spline between readings"),
    ("argo_missing_depths_v1", "upper_200", "The same, in the upper 200 dbar"),
    (
        "same_leak_from_position_v1",
        "a_radius_for_crowded_places",
        "Permian plumes, a radius of their own where crowded",
    ),
]
# the closest win of each question that keeps its pass, and how many wins it has
HOLDS = [
    (
        "el_nino_and_global_temperature_v1",
        "baseline",
        "Global temperature from El Niño, three months before",
        1,
    ),
    (
        "large_leak_sizes_v1",
        "against_a_light_tail",
        "Sizes of large leaks, a heavy tail against a light one",
        1,
    ),
    (
        "madrid_next_day_network_v1",
        "baseline",
        "Madrid tomorrow, a small network against a line",
        1,
    ),
    (
        "florida_current_days_ahead_v1",
        "memory_of_ten_days",
        "Florida Current, days ahead",
        5,
    ),
    ("argo_lost_salinity_v1", "below_200", "Argo salinity below 200 dbar", 1),
    (
        "climate_indices_forecast_v1",
        "baseline",
        "Five climate indices, against no change",
        1,
    ),
    (
        "gulf_stream_temperature_forecast_v1",
        "baseline",
        "Gulf Stream temperature, ten days ahead",
        1,
    ),
    (
        "temperature_carried_three_days_v1",
        "a_share_of_the_move",
        "Temperature carried by the currents",
        2,
    ),
    (
        "argo_missing_depths_v1",
        "ten_levels",
        "Argo profile, ten depths kept instead of sixty",
        1,
    ),
    (
        "same_leak_from_position_v1",
        "sparse_places",
        "Permian plumes, grouped by distance",
        4,
    ),
    ("madrid_rain_tomorrow_v1", "baseline", "Rain in Madrid tomorrow", 3),
    (
        "currents_seen_by_buoys_v1",
        "without_the_mean_current",
        "Currents from sea surface height, against buoys",
        7,
    ),
]

# the forecasts of the maps, page scoring_pilot
FORECASTS = [
    ("truth", "What happened"),
    ("kept", "Today\N{RIGHT SINGLE QUOTATION MARK}s, kept"),
    ("patterns", "Thirty patterns"),
    ("fading", "Fading"),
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


def scoring_step() -> Figure:
    """The proposal's design: scoring as a step of its own, fed by saved maps."""
    f = Figure(880, 400)
    left, middle, right, w, h = 10, 315, 620, 250, 92
    top, centre, bottom = 10, 150, 298
    f.box(
        left,
        top,
        w,
        h,
        "Scenario file",
        ("Data, hold-out, rival, and the", "one deciding score"),
    )
    f.box(
        right,
        top,
        w,
        h,
        "Scores file",
        ("Up to three diagnostics, each", "with a prediction"),
        tone="fit",
    )
    f.box(
        left,
        centre,
        w,
        h,
        "Run stage",
        ("Runs the method and its rival,", "and decides pass or fail"),
    )
    f.box(
        middle,
        centre,
        w,
        h,
        "Saved fields",
        ("Prediction, rival, reference:", "kept by DVC, not by git"),
        tone="fit",
    )
    f.box(
        right,
        centre,
        w,
        h,
        "Scoring stage",
        ("Calls diagnostix on both the", "method and the rival"),
        tone="fit",
    )
    f.box(
        left,
        bottom,
        w,
        h,
        "Verdict",
        ("results/metrics/kb/, copied by", "GeoKnowledge"),
    )
    f.box(
        right,
        bottom,
        w,
        h,
        "Diagnostics",
        ("results/metrics/diagnostics/,", "shown on the results page"),
        tone="fit",
    )
    for x in (left + w / 2, right + w / 2):
        f.path(f"M{x} {top + h + 3}V{centre - 3}")
        f.path(f"M{x} {centre + h + 3}V{bottom - 3}")
    for x in (left, middle):
        f.path(f"M{x + w + 3} {centre + h / 2}H{x + 305 - 3}")
    return f


def split_gains(scenario: str, variant: str) -> list[float]:
    """The gain over the rival in each held-out part, in per cent."""
    metrics = json.loads((EVIDENCE / f"{scenario}.json").read_text())["metrics"]
    gains = []
    while (key := f"{variant}.skill_split_{len(gains) + 1}") in metrics:
        gains.append(100 * metrics[key])
    return gains


def draw_gains(
    f: Figure, y: float, label: str, gains: list[float], low: float, high: float
) -> None:
    """One row: the parts as dots, their average as a line, one spread either side as a band."""

    def at(gain: float) -> float:
        return 14 + (min(high, max(low, gain)) - low) / (high - low) * (f.width - 28)

    mean, spread = statistics.mean(gains), statistics.stdev(gains)
    colour = "physics" if mean > spread else "flag"
    # a minus sign, as in the text of the pages
    average = f"{mean:.0f}" if spread >= 10 else f"{mean:.1f}"
    width = f"{spread:.0f}" if spread >= 10 else f"{spread:.1f}"
    f.text(8, y, label, "strong")
    f.text(
        f.width - 8,
        y,
        f"{average} ± {width} %".replace("-", "\N{MINUS SIGN}"),
        "note",
        anchor="end",
    )
    middle = y + 21
    left, right = at(mean - spread), at(mean + spread)
    f.rect(
        left,
        middle - 8,
        right - left,
        16,
        fill="physics_band" if mean > spread else "line",
        rx=3,
    )
    f.path(f"M{at(0):.1f} {middle - 13}V{middle + 13}", "ink", width=1.2, head=False)
    f.path(f"M{at(mean):.1f} {middle - 11}V{middle + 11}", colour, width=3, head=False)
    for gain in gains:
        if gain < low:
            f.path(f"M22 {middle}H9", "ink", width=1.8)
            f.text(
                28,
                middle + 5,
                f"{gain:.0f} %".replace("-", "\N{MINUS SIGN}"),
                "note",
                colour="ink",
            )
        else:
            f.dot(at(gain), middle, 3.8, "ink")


def draw_scale(
    f: Figure, y: float, ticks: tuple[int, ...], low: float, high: float
) -> None:
    """The numbers under a group of rows."""
    for tick in ticks:
        x = 14 + (tick - low) / (high - low) * (f.width - 28)
        sign = "+" if tick > 0 else "\N{MINUS SIGN}"
        f.text(
            x,
            y,
            f"{sign}{abs(tick)} %" if tick else "no gain",
            "note",
            anchor="end" if tick == high else "middle",
        )


def gains() -> Figure:
    """The pass that holds the margin beside the one that does not."""
    f = Figure(560, 142)
    rows = [
        (
            "gulf_stream_temperature_forecast_v1",
            "baseline",
            "Gulf Stream, thirty patterns: passes",
        ),
        (
            "madrid_hottest_day_v1",
            "baseline",
            "Madrid, hottest day of the year: fails",
        ),
    ]
    for i, (scenario, variant, label) in enumerate(rows):
        draw_gains(f, 18 + i * 58, label, split_gains(scenario, variant), -30, 80)
    draw_scale(f, 134, (-20, 0, 20, 40, 60, 80), -30, 80)
    return f


def fails() -> Figure:
    """The eight wins that are within the margin, in two groups with a scale each."""
    f = Figure(560, 526)
    for i, (scenario, variant, label) in enumerate(FAILS_WIDE):
        draw_gains(f, 18 + i * 58, label, split_gains(scenario, variant), -60, 100)
    draw_scale(f, 308, (-50, 0, 50, 100), -60, 100)
    f.path("M0 326H560", "line", width=1, head=False)
    for i, (scenario, variant, label) in enumerate(FAILS_FINE):
        draw_gains(f, 350 + i * 58, label, split_gains(scenario, variant), -6, 10)
    draw_scale(f, 518, (-5, 0, 5, 10), -6, 10)
    return f


def holds() -> Figure:
    """The closest win of each question that keeps its pass."""
    f = Figure(560, 722)
    for i, (scenario, variant, label, wins) in enumerate(HOLDS):
        count = "1 win" if wins == 1 else f"{wins} wins"
        draw_gains(
            f,
            18 + i * 58,
            f"{label} ({count})",
            split_gains(scenario, variant),
            -20,
            100,
        )
    draw_scale(f, 714, (0, 25, 50, 75, 100), -20, 100)
    return f


def colour_ramp(stops: tuple[str, ...]) -> list[tuple[int, int, int]]:
    """256 colours through the stops, evenly spaced."""
    points = [[int(c[i : i + 2], 16) for i in (1, 3, 5)] for c in stops]
    ramp = []
    for k in range(256):
        t = k / 255 * (len(points) - 1)
        i = min(int(t), len(points) - 2)
        r, g, b = (
            round(low + (high - low) * (t - i))
            for low, high in zip(points[i], points[i + 1], strict=True)
        )
        ramp.append((r, g, b))
    return ramp


def draw_maps(
    kind: str, stops: tuple[str, ...], low: int, high: int, unit: str
) -> Figure:
    """Four years of one field: what happened, then the three forecasts."""
    f = Figure(560, 700)
    ramp = colour_ramp(stops)
    side, gap, left, top = 122, 7, 44, 26
    # a byte of the file in the field's unit
    scale, offset = (1 / 15, 0) if kind == "slope" else (1 / 7.5, -2)
    for j, (_, name) in enumerate(FORECASTS):
        x = left + j * (side + gap)
        f.text(x + side / 2, 16, name, "strong", anchor="middle")
    days = json.loads((HERE / "gulf_stream_maps.json").read_text())["days"]
    for i, day in enumerate(days):
        y = top + i * (side + 31)
        f.text(0, y + side / 2 + 5, day["for_day"][:4], "strong")
        for j, (key, _) in enumerate(FORECASTS):
            x = left + j * (side + gap)
            south_up = base64.b64decode(day[kind][key])
            cells = bytes(
                max(
                    0,
                    min(255, round(255 * (b * scale + offset - low) / (high - low))),
                )
                for r in range(39, -1, -1)
                for b in south_up[40 * r : 40 * r + 40]
            )
            f.raster(x, y, side, cells, ramp)
            if key == "truth":
                note = "slope kept: 1"
            else:
                note = (
                    f"{day['error_celsius'][key]:.2f} °C, {day['sharpness'][key]:.2f}"
                )
            f.text(x + side / 2, y + side + 16, note, "note", anchor="middle")
    width = 200 / 32
    for k in range(32):
        r, g, b = ramp[round(k * 255 / 31)]
        f.marks.append(
            f'<rect x="{left + 24 + k * width:.2f}" y="654" width="{width + 0.5:.2f}" height="12" fill="#{r:02x}{g:02x}{b:02x}"/>'
        )
    f.text(left + 18, 665, str(low), "note", anchor="end")
    f.text(left + 232, 665, f"{high} {unit}", "note")
    f.text(
        left,
        690,
        "Under a forecast: its error, and the share of the true slope it keeps.",
        "note",
    )
    return f


def slopes() -> Figure:
    """How steep the temperature is, where the front shows as a bright line."""
    stops = ("#0b2f3a", "#0f4a96", "#257de0", "#84b9f3", "#eaf4ff")
    return draw_maps("slope", stops, 0, 9, "°C per 100 km")


def temperatures() -> Figure:
    """The same days, as temperature."""
    stops = ("#2b1207", "#8a3208", "#e0642a", "#f8b48c", "#fff1e8")
    return draw_maps("temperature", stops, 2, 28, "°C")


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
    "scoring_step": scoring_step,
    "gains": gains,
    "fails": fails,
    "holds": holds,
    "slopes": slopes,
    "temperatures": temperatures,
}


if __name__ == "__main__":
    for name, draw in FIGURES.items():
        draw().save(HERE, name)
