"""Where the bench exercised a method, and what it found there.

The bench (jejjohnson/geobench) writes one metrics file per scenario, and one per
scenario it runs with the GeoStack backend (under ``geostack/``); what it finds by
scoring saved predictions again is under ``diagnostics/``. A copy of each,
with the commit it came from, lives in ``evidence/geobench/``: a mirror
of the bench's files, not an entry. An entry points at a file with an
``exercised_in`` record (the scenario, its realism and the file) and holds none of
its numbers. Whoever shows the record, selection's caveats, a strategy's page or
the Lexicon's encyclopedia, reads the numbers from the file, labelled with the
scenario and its realism.
"""

from __future__ import annotations

import ast
import json
import math
import statistics
import subprocess
from pathlib import Path
from typing import Any

from geokb._src import costs
from geokb._src.entries import Entry, KnowledgeBase, by_part
from geokb._src.errors import EntryError


BENCH = "jejjohnson/geobench"
METRICS = Path("results") / "metrics" / "kb"
# What the bench's scoring step finds in saved predictions, in a folder of its own there
# and in the mirror.
DIAGNOSTICS = "diagnostics"
# Rounding of a number the bench found, when it is shown: enough to tell two runs apart.
DIGITS = 4
# What a run that puts rival methods to the same variants measures of each, by the name
# in its metrics file: a number per variant that can span decades, so it keeps DIGITS
# significant digits and not decimals.
PER_VARIANT = {
    "largest_error": "largest error",
    "end_error": "error at the end of the run",
    "variance_gap": "largest gap to the exact variance",
    "draws_per_thousand_passes": "independent draws per 1000 passes",
}
# The scores that explain an error, by the strategy that computes each: the bench writes
# ``<variant>.<score>`` of a method and ``<variant>.baseline_<score>`` of its rival for
# the predictions a scenario saved. How each reads, with the unit of its values.
SCORES = {
    "front_displacement": ("front off by", " km"),
    "sharpness_ratio": ("share of the true slope kept", ""),
}
# A rule for a win that the bench put to made-up cases, by the strategy that states it:
# the rule's name in the file, and the rule it is held against.
RULES = {"gain_beyond_spread": ("one_score_with_a_margin", "one_score")}
# The folder of the cost files in the mirror, and the folder under it that keeps the
# earlier runs of each, timed in rounds, which a measured time is judged on together.
COSTS = "costs"
HISTORY = "history"
# The rungs of realism a bench result can sit on, lowest first.
REALISM = ("referee", "independent_model", "real_truth")


def _git(checkout: Path, *arguments: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(checkout), *arguments],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


def copy_metrics(geobench: str | Path, out: str | Path) -> list[Path]:
    """Copy every metrics file of a geobench checkout, with its commit.

    Only files committed and unchanged at the checkout's ``HEAD`` are copied, so
    the commit a copy names holds exactly that file.

    Args:
        geobench: A geobench checkout.
        out: The folder of the copies, ``evidence/geobench``.

    Returns:
        The copies written.

    Raises:
        EntryError: If the checkout has no metrics files, or one of them is not
            committed as it is.
    """
    geobench = Path(geobench)
    files = sorted((geobench / METRICS).rglob("*.json"))
    beside = geobench / METRICS.parent
    scored = sorted((beside / DIAGNOSTICS).rglob("*.json"))
    if not files:
        raise EntryError(f"no metrics files under {geobench / METRICS}")
    commit = _git(geobench, "rev-parse", "HEAD")
    written = []
    for path in files + scored:
        relative = path.relative_to(geobench).as_posix()
        if _git(geobench, "status", "--porcelain", "--", relative):
            raise EntryError(f"{relative} differs from the commit {commit[:7]}")
        copy = {
            "source": {"repo": BENCH, "commit": commit, "path": relative},
            "metrics": json.loads(path.read_text()),
        }
        folder = beside if path in scored else geobench / METRICS
        target = Path(out) / path.relative_to(folder)
        target.parent.mkdir(parents=True, exist_ok=True)
        _keep_run(target, copy)
        target.write_text(json.dumps(copy, indent=2) + "\n")
        written.append(target)
    return written


def _keep_run(target: Path, copy: Entry) -> None:
    """Move a cost file's earlier run, timed in rounds, to its history before a new
    run replaces it; the same run under a new commit replaces nothing."""
    if target.parent.name != COSTS or not target.is_file():
        return
    earlier = json.loads(target.read_text())
    timed_in_rounds = "rounds" in earlier["metrics"]
    if not timed_in_rounds or earlier["metrics"] == copy["metrics"]:
        return
    commit = earlier["source"]["commit"]
    kept = target.parent / HISTORY / target.stem / f"{commit[:12]}.json"
    kept.parent.mkdir(parents=True, exist_ok=True)
    target.replace(kept)


def load(folder: str | Path) -> dict[str, Entry]:
    """The copies under ``folder``, keyed by their path from the evidence root.

    Args:
        folder: ``evidence``.

    Returns:
        ``{"geobench/<scenario>.json": {"source": …, "metrics": …}}``.
    """
    folder = Path(folder)
    return {
        path.relative_to(folder).as_posix(): json.loads(path.read_text())
        for path in sorted(folder.rglob("*.json"))
    }


def _by_variant(metrics: dict[str, float], key: str) -> dict[str, float]:
    # the metrics whose name starts with the key, by what follows it
    return {name[len(key) :]: v for name, v in metrics.items() if name.startswith(key)}


def _scored(score: str, metrics: dict[str, float]) -> dict[str, object]:
    # the score of the method in each variant, and of its rival there
    numbers: dict[str, object] = {}
    for name, key in ((score, f".{score}"), ("of_the_rival", f".baseline_{score}")):
        values = {
            metric.removesuffix(key): round(value, DIGITS)
            for metric, value in metrics.items()
            if metric.endswith(key)
        }
        if values:
            numbers[name] = values
    return numbers


def _passed(strategy: str, metrics: dict[str, float]) -> dict[str, object]:
    # how often the rule passes a copy of the rival and the better of two answers
    rule, without = RULES[strategy]
    if f"{rule}.chance" not in metrics:
        return {}
    return {
        "a_copy_passes": round(metrics[f"{rule}.chance"], DIGITS),
        "a_copy_passes_without_it": round(metrics[f"{without}.chance"], DIGITS),
        "the_better_answer_passes": round(metrics[f"{rule}.right"], DIGITS),
    }


def found(strategy: str, metrics: dict[str, float]) -> dict[str, object]:
    """What a metrics file says of one strategy, as the bench measured it.

    A flux or emissions run holds the baseline's relative error over its seeds (and,
    when the plan gives an interval, how often the interval held the truth); an
    attribution run the error of its log ratio, with the same coverage; a detection
    run its detection rate per source rate and its false alarms; a curve run the
    largest gap between the fitted curve and the true one, over its years; a test run
    its power and false rejections over its studies; a skill or error-ratio run one
    number per variant, with the coverage when the plan gives an interval; a run of
    rival methods one of ``PER_VARIANT`` per variant. A file of diagnostics holds one
    of ``SCORES`` per variant, of the method and of its rival, or how often one of
    ``RULES`` passes. A file that measured nothing of the strategy says nothing of it.

    Args:
        strategy: The strategy the bench measured.
        metrics: The metrics of one file.

    Returns:
        The numbers, rounded to ``DIGITS``, or an empty dict.

    Examples:
        >>> metrics = {
        ...     "measure.f.relative_error.min": -0.20571,
        ...     "measure.f.relative_error.max": -0.13444,
        ...     "measure.f.relative_error.count": 8.0,
        ... }
        >>> found("f", metrics)
        {'relative_error': [-0.2057, -0.1344], 'seeds': 8}
        >>> found("g", metrics)
        {}
        >>> found("t", {"measure.t.power": 0.975, "measure.t.false_rate": 0.015,
        ...             "measure.t.studies": 200.0})
        {'power': 0.975, 'false_rate': 0.015, 'studies': 200}
        >>> found("s", {"measure.s.skill.baseline": 0.75806,
        ...             "measure.s.skill.across": -31.2134})
        {'skill': {'baseline': 0.7581, 'across': -31.2134}}
        >>> found("k", {"measure.k.skill.baseline": 0.04, "measure.k.coverage": 0.89,
        ...             "measure.k.interval": 0.9})
        {'skill': {'baseline': 0.04}, 'coverage': 0.89, 'interval': 0.9}
        >>> found("r", {"measure.r.largest_error.baseline": 1.23456e-6})
        {'largest_error': {'baseline': 1.235e-06}}
        >>> found("sharpness_ratio", {"baseline.sharpness_ratio": 0.70188,
        ...                           "baseline.sharpness_ratio_split_1": 0.6,
        ...                           "baseline.baseline_sharpness_ratio": 0.99957})
        {'sharpness_ratio': {'baseline': 0.7019}, 'of_the_rival': {'baseline': 0.9996}}
    """
    if strategy in SCORES:
        return _scored(strategy, metrics)
    if strategy in RULES:
        return _passed(strategy, metrics)
    prefix = f"measure.{strategy}."
    for name, count in (
        ("relative_error", "seeds"),
        ("log_error", "records"),
        ("curve_error", "years"),
    ):
        key = prefix + name
        if key + ".min" in metrics:
            low = round(metrics[key + ".min"], DIGITS)
            high = round(metrics[key + ".max"], DIGITS)
            numbers: dict[str, object] = {
                name: [low, high],
                count: int(metrics[key + ".count"]),
            }
            if prefix + "coverage" in metrics:
                numbers["coverage"] = round(metrics[prefix + "coverage"], DIGITS)
                numbers["interval"] = metrics[prefix + "interval"]
            return numbers
    if prefix + "power" in metrics:
        return {
            "power": round(metrics[prefix + "power"], DIGITS),
            "false_rate": round(metrics[prefix + "false_rate"], DIGITS),
            "studies": int(metrics[prefix + "studies"]),
        }
    for name in ("skill", "ratio"):
        per_variant = _by_variant(metrics, prefix + name + ".")
        values = {v: round(value, DIGITS) for v, value in per_variant.items()}
        if values:
            numbers = {name: values}
            if prefix + "coverage" in metrics:
                numbers["coverage"] = round(metrics[prefix + "coverage"], DIGITS)
                numbers["interval"] = metrics[prefix + "interval"]
            return numbers
    for name in PER_VARIANT:
        per_variant = _by_variant(metrics, prefix + name + ".")
        values = {v: float(f"{x:.{DIGITS}g}") for v, x in per_variant.items()}
        if values:
            return {name: values}
    key = prefix + "detection_rate."
    rates = {
        int(float(name[len(key) :])): round(value, DIGITS)
        for name, value in metrics.items()
        if name.startswith(key)
    }
    if not rates:
        return {}
    empty = int(metrics[prefix + "false_alarm_scenes"])
    alarms = round(metrics[prefix + "false_alarm_rate"] * empty)
    return {
        "scenes": int(metrics[prefix + "scenes"]),
        "detection_rate": dict(sorted(rates.items())),
        "false_alarms": f"{alarms} of {empty} empty scenes",
    }


def summary(numbers: dict[str, Any], units: str = "kg h⁻¹") -> str:
    """One line for what the bench found, as a caveat or a claim reads it.

    Examples:
        >>> summary({"relative_error": [-0.2057, -0.1344], "seeds": 8})
        'relative error -0.21 to -0.13 over 8 seeds'
        >>> summary({"relative_error": [-0.38, 0.37], "seeds": 30,
        ...          "coverage": 0.9667, "interval": 0.9})
        'relative error -0.38 to 0.37 over 30 seeds; the 90% interval held 97%'
        >>> summary({"detection_rate": {40: 0.46, 50: 0.89, 60: 1.0}})
        'sees 90% of sources from 60 kg h⁻¹'
        >>> summary({"power": 0.975, "false_rate": 0.015, "studies": 200})
        'power 97.5%, false rejections 1.5%, over 200 studies'
        >>> summary({"ratio": {"baseline": 1.4815, "cold": 0.5363}})
        'error ratio 1.48 (baseline), 0.54 (cold)'
        >>> summary({"skill": {"baseline": 0.04}, "coverage": 0.89, "interval": 0.9})
        'skill 0.04 (baseline); the 90% interval held 89%'
        >>> summary({"largest_error": {"baseline": 1.235e-06, "rough": 0.0154}})
        'largest error 1.2e-06 (baseline), 0.015 (rough)'
        >>> summary({"sharpness_ratio": {"baseline": 0.7019},
        ...          "of_the_rival": {"baseline": 0.9996}})
        'share of the true slope kept 0.70, its rival 1.00 (baseline)'
        >>> summary({"a_copy_passes": 0.067, "a_copy_passes_without_it": 0.514,
        ...          "the_better_answer_passes": 1.0})
        'passes a copy of the rival 7% of the time (51% without), the better one 100%'
        >>> summary({})
        'every variant as expected'
    """
    for name, (words, unit) in SCORES.items():
        if name in numbers:
            rivals = numbers["of_the_rival"]
            digits = 0 if unit else 2
            return f"{words} " + "; ".join(
                f"{value:.{digits}f}{unit}, its rival "
                f"{rivals[variant]:.{digits}f}{unit} ({variant})"
                for variant, value in numbers[name].items()
            )
    if "a_copy_passes" in numbers:
        return (
            f"passes a copy of the rival {numbers['a_copy_passes']:.0%} of the time "
            f"({numbers['a_copy_passes_without_it']:.0%} without), "
            f"the better one {numbers['the_better_answer_passes']:.0%}"
        )
    for name, words in (
        ("relative_error", "relative error"),
        ("log_error", "error of the log ratio"),
        ("curve_error", "largest gap to the true curve"),
    ):
        if name in numbers:
            low, high = numbers[name]
            count = next(key for key in ("seeds", "records", "years") if key in numbers)
            line = f"{words} {low:.2f} to {high:.2f} over {numbers[count]} {count}"
            if "coverage" in numbers:
                interval = numbers["interval"]
                coverage = numbers["coverage"]
                line += f"; the {interval:.0%} interval held {coverage:.0%}"
            return line
    if "power" in numbers:
        return (
            f"power {numbers['power']:.1%}, false rejections "
            f"{numbers['false_rate']:.1%}, over {numbers['studies']} studies"
        )
    for name, words in (("skill", "skill"), ("ratio", "error ratio")):
        if name in numbers:
            values = ", ".join(
                f"{value:.2f} ({variant})" for variant, value in numbers[name].items()
            )
            line = f"{words} {values}"
            if "coverage" in numbers:
                interval, coverage = numbers["interval"], numbers["coverage"]
                line += f"; the {interval:.0%} interval held {coverage:.0%}"
            return line
    for name, words in PER_VARIANT.items():
        if name in numbers:
            values = ", ".join(
                f"{value:.2g} ({variant})" for variant, value in numbers[name].items()
            )
            return f"{words} {values}"
    if "detection_rate" in numbers:
        for rate, detected in sorted(numbers["detection_rate"].items()):
            if detected >= 0.9:
                return f"sees 90% of sources from {rate} {units}"
        return "never sees 90% of sources in the measured range"
    return "every variant as expected"


def smallest_detected(
    metrics: dict[str, float], strategy: str, at_least: float
) -> float | None:
    """The smallest source rate a detection test finds in at least a share of scenes.

    Args:
        metrics: The metrics of one file.
        strategy: The test the bench measured.
        at_least: The share of scenes, between 0 and 1.

    Returns:
        The smallest measured rate whose detection rate reaches ``at_least``, or
        ``None`` when the file measured none that does.

    Examples:
        >>> metrics = {"measure.t.detection_rate.40": 0.46,
        ...            "measure.t.detection_rate.50": 0.89,
        ...            "measure.t.detection_rate.60": 1.0}
        >>> smallest_detected(metrics, "t", 0.9), smallest_detected(metrics, "t", 0.4)
        (60.0, 40.0)
        >>> smallest_detected(metrics, "u", 0.9) is None
        True
    """
    key = f"measure.{strategy}.detection_rate."
    rates = sorted(
        float(name[len(key) :])
        for name, value in metrics.items()
        if name.startswith(key) and value >= at_least
    )
    return rates[0] if rates else None


def reading(
    pointer: Entry, strategy: str, copies: dict[str, Entry]
) -> dict[str, object] | None:
    """What the file a pointer names says of a strategy, or ``None`` without it.

    A method whose predictions were scored again is told by the score at the end of the
    pointer's plan, one of ``SCORES``.
    """
    copy = copies.get(pointer["evidence"])
    if copy is None:
        return None
    last = pointer.get("plan", [strategy])[-1]
    return found(last if last in SCORES else strategy, copy["metrics"])


def pointers(knowledge_base: KnowledgeBase) -> list[tuple[Entry, Entry]]:
    """Every ``exercised_in`` record, with the strategy or link that holds it."""
    holders = by_part(knowledge_base, "strategy") + by_part(
        knowledge_base, "implementation"
    )
    return [
        (holder, pointer)
        for holder in holders
        for pointer in holder.get("exercised_in", [])
    ]


# A fitted constant holds only if the form describes the measurements: the largest
# ratio cost / f(n) over the sizes may be at most this many times the smallest.
MAX_SPREAD = 2.0
# What a measured criterion is read from in a cost file.
QUANTITY = {"time": "operations", "memory": "numbers"}
# A form has one or two terms, and the bench timed at least this many sizes more
# than it has terms, so that the spread still tests the form once it is fitted.
MAX_TERMS = 2
SPARE_SIZES = 2


def terms_of(form: str | list[str]) -> list[str]:
    """The terms of a measured form: a string is one term, a list one per entry.

    Examples:
        >>> terms_of("nl + nr")
        ['nl + nr']
        >>> terms_of(["1", "n**3"])
        ['1', 'n**3']
    """
    return [form] if isinstance(form, str) else list(form)


def timed_sizes(
    metrics: dict[str, float], strategy: str, quantity: str
) -> list[dict[str, float]]:
    """The sizes a cost file timed a strategy at, each with what it recorded there."""
    timed = []
    index = 0
    while f"{strategy}.size{index}.{quantity}" in metrics:
        prefix = f"{strategy}.size{index}."
        timed.append(
            {
                name[len(prefix) :]: value
                for name, value in metrics.items()
                if name.startswith(prefix)
            }
        )
        index += 1
    return timed


def timed_range(
    metrics: dict[str, float], strategy: str, form: str | list[str], quantity: str
) -> dict[str, tuple[float, float]]:
    """The smallest and the largest value of each symbol of a form a file timed.

    A constant fitted to these sizes says what the cost is between them; outside
    them it is the form's guess, and the memory a size needs or the overhead of a
    small one can change it (a sampler's cost per step tripled where its data left
    the cache).

    Args:
        metrics: A cost file's metrics.
        strategy: The strategy's id.
        form: The measured cost's form, one term or a list of them.
        quantity: ``operations`` or ``numbers``, as ``QUANTITY`` names them.

    Returns:
        For each symbol of the form, its smallest and largest timed value.

    Examples:
        >>> metrics = {"f.size0.n": 10.0, "f.size0.operations": 1.0,
        ...            "f.size1.n": 1000.0, "f.size1.operations": 9.0}
        >>> timed_range(metrics, "f", "n*log2(n)", "operations")
        {'n': (10.0, 1000.0)}
    """
    names = sorted(set().union(*(costs.symbols(term) for term in terms_of(form))))
    timed = timed_sizes(metrics, strategy, quantity)
    return {
        name: (min(size[name] for size in timed), max(size[name] for size in timed))
        for name in names
    }


def beyond_range(
    timed: dict[str, tuple[float, float]], sizes: dict[str, float]
) -> dict[str, float]:
    """How far each size lies outside the range it was timed over, where it does.

    f = s / s_max above the range, f = s_min / s below it, for s the size asked.

    Args:
        timed: The timed range of each symbol, from ``timed_range``.
        sizes: The sizes a clause binds.

    Returns:
        The factor f > 1 of each symbol outside its range; empty when every size
        lies inside.

    Examples:
        >>> beyond_range({"n": (10.0, 1000.0)}, {"n": 4000.0})
        {'n': 4.0}
        >>> beyond_range({"n": (10.0, 1000.0)}, {"n": 500.0})
        {}
        >>> beyond_range({"n": (10.0, 1000.0)}, {"n": 0.0})
        {'n': inf}
    """
    factors = {}
    for name, (lowest, highest) in timed.items():
        asked = sizes[name]
        if asked > highest:
            factors[name] = asked / highest
        elif asked < lowest:
            # an empty input lies infinitely far below any timed size
            factors[name] = lowest / asked if asked > 0 else math.inf
    return factors


def _spread_at(
    shape: float, measured: list[float], first: list[float], last: list[float]
) -> list[float]:
    # r_k = q_k / (t g(n_k) + f(n_k))
    return [
        quantity / (shape * low + high)
        for quantity, low, high in zip(measured, first, last, strict=True)
    ]


def _best_shape(measured: list[float], first: list[float], last: list[float]) -> float:
    """The ratio t = c₁ / c₂ ≥ 0 under which q ≈ c₁ g + c₂ f spreads least.

    Each log ratio log q_k − log(t g_k + f_k) is monotone in t, and so is the
    difference of any two, so the largest over the smallest is least at t = 0 or
    where two ratios are equal: t = (q_j f_i − q_i f_j) / (q_i g_j − q_j g_i).
    """
    shapes = [0.0]
    for i in range(len(measured)):
        for j in range(i + 1, len(measured)):
            denominator = measured[i] * first[j] - measured[j] * first[i]
            if denominator == 0:
                continue
            shape = (measured[j] * last[i] - measured[i] * last[j]) / denominator
            if shape > 0:
                shapes.append(shape)

    def spread(shape: float) -> float:
        ratios = _spread_at(shape, measured, first, last)
        return max(ratios) / min(ratios)

    return min(shapes, key=spread)


def fit(
    metrics: dict[str, float],
    strategy: str,
    form: str | list[str],
    quantity: str,
) -> tuple[tuple[float, ...], float] | None:
    """The constants of a cost c₁ g(n) + c₂ f(n), and the spread of the fit.

    With one term f, c = median_k (q_k / f(n_k)) over the sizes k the bench timed,
    for q the ``quantity`` (``operations`` or ``numbers``), and the spread is the
    largest of those ratios over the smallest. With two terms, the ratio
    t = c₁ / c₂ is the one under which that spread is least (``_best_shape``), and
    c₂ = median_k (q_k / (t g(n_k) + f(n_k))). A term the fit does not need gets
    the constant 0.

    Args:
        metrics: The metrics of one cost file.
        strategy: The strategy timed.
        form: f, or [g, f], cost expressions in the size symbols the file records.
        quantity: ``operations`` for time, ``numbers`` for memory.

    Returns:
        (constants, spread), one constant per term, or ``None`` if the file did not
        time the strategy.

    Examples:
        >>> metrics = {
        ...     "f.size0.n": 10.0, "f.size0.operations": 20.0,
        ...     "f.size1.n": 20.0, "f.size1.operations": 60.0,
        ... }
        >>> fit(metrics, "f", "n", "operations")
        ((2.5,), 1.5)
        >>> fit(metrics, "g", "n", "operations") is None
        True

        A fixed cost of 100 and 2 per element, measured exactly:

        >>> exact = {f"h.size{k}.n": n for k, n in enumerate([10.0, 100.0, 1000.0])}
        >>> exact |= {f"h.size{k}.operations": 100 + 2 * n for k, n in enumerate(
        ...     [10.0, 100.0, 1000.0])}
        >>> fit(exact, "h", ["1", "n"], "operations")
        ((100.0, 2.0), 1.0)

        A cost that does not grow keeps its fixed term alone:

        >>> flat = {f"k.size{k}.n": float(k + 1) for k in range(4)}
        >>> flat |= {f"k.size{k}.operations": q for k, q in enumerate(
        ...     [100.0, 101.0, 99.0, 100.0])}
        >>> fit(flat, "k", ["1", "n"], "operations")
        ((100.0, 0.0), 1.02020202020202)
    """
    terms = terms_of(form)
    timed = timed_sizes(metrics, strategy, quantity)
    if not timed:
        return None
    measured = [sizes[quantity] for sizes in timed]
    last = [costs.evaluate(terms[-1], sizes) for sizes in timed]
    first = [0.0] * len(timed)
    if len(terms) == 2:
        first = [costs.evaluate(terms[0], sizes) for sizes in timed]
    shape = _best_shape(measured, first, last) if len(terms) == 2 else 0.0
    ratios = _spread_at(shape, measured, first, last)
    # c₂ = median_k q_k / (t g_k + f_k)
    constant = statistics.median(ratios)
    spread = max(ratios) / min(ratios)
    if len(terms) == 1:
        return (constant,), spread
    # the other boundary, t → ∞: c₂ = 0 and c₁ = median_k q_k / g_k, when g is
    # positive at every timed size
    if min(first) > 0:
        first_only = [q / g for q, g in zip(measured, first, strict=True)]
        first_spread = max(first_only) / min(first_only)
        if first_spread < spread:
            return (statistics.median(first_only), 0.0), first_spread
    return (shape * constant, constant), spread


def pooled(copies: dict[str, Entry], key: str) -> dict[str, float]:
    """A cost file's metrics with the rounds of its earlier runs pooled in.

    The machine's noise moves a time from one run to the next, so a time is judged on
    every run the mirror holds: the rounds of each earlier run of the file (under
    ``history/<file>/``) that timed a strategy at the same sizes are numbered after
    the file's own, and each size's quantity is their median,
    q_k = median_r q_{k,r}. Memories are measured once and keep the file's numbers.

    Args:
        copies: The mirror, from ``load``.
        key: The cost file, ``geobench/costs/<batch>.json``.

    Returns:
        The file's metrics, with the pooled rounds and medians of each strategy.

    Examples:
        >>> now = {"f.size0.n": 1.0, "f.size0.round0.operations": 2.0,
        ...        "f.size0.operations": 2.0, "rounds": 1.0}
        >>> before = {"f.size0.n": 1.0, "f.size0.operations": 5.0,
        ...           "f.size0.round0.operations": 4.0,
        ...           "f.size0.round1.operations": 6.0}
        >>> copies = {"geobench/costs/b.json": {"metrics": now},
        ...           "geobench/costs/history/b/1.json": {"metrics": before}}
        >>> metrics = pooled(copies, "geobench/costs/b.json")
        >>> metrics["f.size0.operations"], metrics["f.size0.round2.operations"]
        (4.0, 6.0)
    """
    metrics = dict(copies[key]["metrics"])
    folder, _, name = key.rpartition("/")
    prefix = f"{folder}/{HISTORY}/{name.removesuffix('.json')}/"
    earlier = [
        copy["metrics"] for path, copy in copies.items() if path.startswith(prefix)
    ]
    if not earlier:
        return metrics
    quantity = QUANTITY["time"]
    strategies = {name.split(".size")[0] for name in metrics if ".size0." in name}
    for strategy in strategies:
        sizes = _sizes_only(timed_sizes(metrics, strategy, quantity), quantity)
        rounds = _rounds(metrics, strategy, quantity)
        for run in earlier:
            same = _sizes_only(timed_sizes(run, strategy, quantity), quantity) == sizes
            if same:
                rounds += _rounds(run, strategy, quantity)
        for number, values in enumerate(rounds):
            for index, value in enumerate(values):
                metrics[f"{strategy}.size{index}.round{number}.{quantity}"] = value
        for index in range(len(sizes)):
            # q_k = median_r q_{k,r}
            values = [values[index] for values in rounds]
            metrics[f"{strategy}.size{index}.{quantity}"] = statistics.median(values)
    return metrics


def _sizes_only(timed: list[dict[str, float]], quantity: str) -> list[dict[str, float]]:
    # the size symbols of each timed size, without what was recorded there
    recorded = (quantity, "seconds", "rate", "numbers", "round")
    return [
        {name: value for name, value in sizes.items() if not name.startswith(recorded)}
        for sizes in timed
    ]


def _rounds(
    metrics: dict[str, float], strategy: str, quantity: str
) -> list[list[float]]:
    # each round's quantity at every size, round by round
    found = []
    number = 0
    while f"{strategy}.size0.round{number}.{quantity}" in metrics:
        index = 0
        values = []
        while f"{strategy}.size{index}.round{number}.{quantity}" in metrics:
            values.append(metrics[f"{strategy}.size{index}.round{number}.{quantity}"])
            index += 1
        found.append(values)
        number += 1
    return found


def round_spreads(
    metrics: dict[str, float],
    strategy: str,
    form: str | list[str],
    quantity: str,
) -> list[float]:
    """The spread of the fit in each round of a file timed in rounds.

    A file timed in rounds holds ``<strategy>.size<k>.round<r>.<quantity>`` beside
    the median ``<strategy>.size<k>.<quantity>``; a file without rounds gives none.

    Examples:
        >>> metrics = {
        ...     "f.size0.n": 10.0, "f.size0.round0.operations": 20.0,
        ...     "f.size1.n": 20.0, "f.size1.round0.operations": 40.0,
        ...     "f.size0.round1.operations": 20.0, "f.size1.round1.operations": 120.0,
        ... }
        >>> round_spreads(metrics, "f", "n", "operations")
        [1.0, 3.0]
        >>> round_spreads({"f.size0.operations": 1.0}, "f", "n", "operations")
        []
    """
    spreads = []
    number = 0
    while f"{strategy}.size0.round{number}.{quantity}" in metrics:
        fitted = fit(metrics, strategy, form, f"round{number}.{quantity}")
        if fitted is not None:
            spreads.append(fitted[1])
        number += 1
    return spreads


def stated_constants(expr: str) -> list[float]:
    """The constants of a measured cost, one per term, as its ``expr`` states them.

    Examples:
        >>> stated_constants("13.6*n")
        [13.6]
        >>> stated_constants("23300 + 0.0164*(n**3)")
        [23300, 0.0164]
    """
    expression = ast.parse(str(expr), mode="eval").body
    parts = []
    while isinstance(expression, ast.BinOp) and isinstance(expression.op, ast.Add):
        parts.insert(0, expression.right)
        expression = expression.left
    parts.insert(0, expression)
    return [
        part.value if isinstance(part, ast.Constant) else part.left.value
        for part in parts
    ]


def measured_costs(knowledge_base: KnowledgeBase) -> list[tuple[Entry, str, Entry]]:
    """Every cost a strategy states as measured: (strategy, criterion, cost)."""
    return [
        (strategy, criterion, cost)
        for strategy in by_part(knowledge_base, "strategy")
        for criterion, cost in strategy.get("costs", {}).items()
        if cost.get("basis") == "measured"
    ]


def _check_read(knowledge_base: KnowledgeBase, copies: dict[str, Entry]) -> list[str]:
    """A read cost is the number its rule takes from its file, never a typed one."""
    problems = []
    for strategy in by_part(knowledge_base, "strategy"):
        for criterion, cost in strategy.get("costs", {}).items():
            if cost.get("basis") != "read":
                continue
            name = f"{strategy['id']}: read {criterion}"
            copy = copies.get(cost["evidence"])
            if copy is None:
                problems.append(f"{name}: no evidence file {cost['evidence']}")
                continue
            share = cost["reading"].get("smallest_detected")
            if share is None:
                problems.append(f"{name}: no rule this tool knows in {cost['reading']}")
                continue
            value = smallest_detected(copy["metrics"], strategy["id"], share)
            if value is None or float(cost["expr"]) != value:
                problems.append(
                    f"{name}: states {cost['expr']} but the file gives {value}"
                )
    return problems


def _check_measured(
    knowledge_base: KnowledgeBase, copies: dict[str, Entry]
) -> list[str]:
    """A measured cost's constant is the fit of its form to its file, which holds."""
    problems = []
    for strategy, criterion, cost in measured_costs(knowledge_base):
        name = f"{strategy['id']}: measured {criterion}"
        copy = copies.get(cost["evidence"])
        if copy is None:
            problems.append(f"{name}: no evidence file {cost['evidence']}")
            continue
        quantity = QUANTITY.get(criterion)
        if quantity is None:
            problems.append(
                f"{name}: the bench records no quantity for {criterion} "
                f"(it records {', '.join(sorted(QUANTITY))})"
            )
            continue
        # every run of the file the mirror holds, judged together
        metrics = pooled(copies, cost["evidence"])
        fitted = fit(metrics, strategy["id"], cost["form"], quantity)
        if fitted is None:
            problems.append(f"{name}: {cost['evidence']} did not time it")
            continue
        terms = terms_of(cost["form"])
        timed = len(timed_sizes(metrics, strategy["id"], quantity))
        if timed < len(terms) + SPARE_SIZES:
            problems.append(
                f"{name}: {len(terms)} terms need {len(terms) + SPARE_SIZES} timed "
                f"sizes, and {cost['evidence']} has {timed}"
            )
        constants, spread = fitted
        if spread > MAX_SPREAD:
            problems.append(
                f"{name}: the form {cost['form']} spreads {spread:.2f} over the "
                f"timed sizes, more than {MAX_SPREAD}"
            )
        # a file timed in rounds: the form must hold in most rounds of all the runs,
        # so that it is a property neither of one busy minute nor of one quiet run
        spreads = round_spreads(metrics, strategy["id"], cost["form"], quantity)
        holding = sum(round_spread <= MAX_SPREAD for round_spread in spreads)
        if spreads and holding <= len(spreads) / 2:
            problems.append(
                f"{name}: the form {cost['form']} holds in {holding} of "
                f"{len(spreads)} rounds, not in most"
            )
        for term, stated, constant in zip(
            terms, stated_constants(cost["expr"]), constants, strict=True
        ):
            if constant == 0:
                problems.append(f"{name}: the fit does not need the term {term}")
            elif abs(stated - constant) > 0.005 * constant:
                problems.append(
                    f"{name}: states {stated:g} for {term}, and its file fits "
                    f"{constant:.3g}"
                )
    return problems


def check(knowledge_base: KnowledgeBase, copies: dict[str, Entry]) -> list[str]:
    """Every pointer names a file that is there, of its scenario, at a known rung.

    A pointer of a strategy names the plan it ran, and its file must hold a
    measurement of that plan's last strategy, or of the strategy that holds the
    pointer when the bench tested a step inside the plan. A pointer of a code link
    names a file in which every variant behaved as expected, or the link did not run
    as claimed. A measured cost's constant must be the fit of its form to its file,
    and the form must hold there (``fit``).

    Args:
        knowledge_base: The entries.
        copies: The mirror, from ``load``.

    Returns:
        One line per pointer that is wrong.
    """
    problems = []
    for holder, pointer in pointers(knowledge_base):
        name = holder["id"]
        target = pointer.get("evidence")
        if pointer.get("realism") not in REALISM:
            problems.append(f"{name}: realism {pointer.get('realism')!r} is not a rung")
        if target not in copies:
            problems.append(f"{name}: no evidence file {target}")
            continue
        scenario = pointer.get("scenario")
        if Path(target).stem != scenario:
            problems.append(
                f"{name}: exercised in {scenario}, its evidence is {target}"
            )
            continue
        metrics = copies[target]["metrics"]
        if holder["part"] == "implementation":
            if metrics["as_expected"] != metrics["variants"]:
                problems.append(
                    f"{name}: not every variant in {target} behaved as expected"
                )
        elif not found(pointer["plan"][-1], metrics) and not (
            name in pointer["plan"] and found(name, metrics)
        ):
            problems.append(
                f"{name}: {target} holds no measurement of {pointer['plan'][-1]}"
            )
    measured = _check_measured(knowledge_base, copies)
    return problems + measured + _check_read(knowledge_base, copies)
