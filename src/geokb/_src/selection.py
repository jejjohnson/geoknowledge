"""Selection: one verdict per strategy for each clause, then joint plans for the
sentence."""

from __future__ import annotations

import dataclasses
import itertools
import math
from collections.abc import Callable
from typing import Any

from geokb._src import costs, evidence
from geokb._src.entries import (
    SEED,
    Entry,
    KnowledgeBase,
    by_part,
    flatten,
    may_build_on,
    verb_matches,
)


def _root_sum_square(values: list[float]) -> float:
    # √(Σ v²): independent errors in a multiplicative chain
    return math.sqrt(sum(value**2 for value in values))


# How the costs of chained steps combine. A criterion names its rule under `then`,
# and a sentence may name another one under `compose` when the default does not
# hold for its chain (correlated errors, say). A new rule is one line here.
CHAIN_RULES: dict[str, Callable[[list[float]], float]] = {
    "add": sum,
    "max": max,
    "root_sum_square": _root_sum_square,
}


def chain_rule(knowledge_base: KnowledgeBase, sentence: Entry, criterion: str) -> str:
    """Name the rule that combines one criterion over ``then`` for this sentence.

    The sentence's ``compose`` entry wins over the criterion's own ``then`` rule.
    """
    override = sentence.get("compose", {}).get(criterion)
    return override or knowledge_base[criterion]["then"]


@dataclasses.dataclass(frozen=True)
class Verdict:
    """What selection decided about one strategy for one clause.

    Args:
        clause: The clause the strategy was judged for.
        strategy: The strategy judged.
        verdict: ``admitted``, ``wrong_answer``, ``undetermined``, ``unbound`` or
            ``infeasible``.
        reason: One line a reader can act on.
        time_seconds: Declared run time on this platform, repeats included.
        memory_bytes: Declared peak memory.
        accuracy: Declared relative error, or ``None`` when it depends on the data.
        resources: The other budgeted resources (storage, requests, latency, human
            effort), each in its criterion's unit, or ``None`` when it depends on
            the data.
        undeclared: For an ``undetermined`` verdict, the property the sentence
            would have to declare.
        cause: What decided a verdict other than ``admitted``, as a kind and a
            subject: ``("mood", requirement)`` when the strategy does not give what
            was asked, ``("precondition", property)`` when a declared fact rules it
            out, ``("undeclared", property)`` when the fact is not declared,
            ``("binding", clause)`` when the clause does not bind it, and
            ``("budget", criterion)`` when it is over a budget on its own (``time``,
            ``memory`` or a criterion's id).
    """

    clause: str
    strategy: str
    verdict: str
    reason: str
    time_seconds: float | None = None
    memory_bytes: float | None = None
    accuracy: float | None = None
    resources: dict[str, float | None] = dataclasses.field(default_factory=dict)
    undeclared: str | None = None
    cause: tuple[str, str] | None = None


@dataclasses.dataclass(frozen=True)
class Plan:
    """One strategy per clause of one parse, with the costs of the whole chain.

    Args:
        parse: The parse the plan belongs to.
        strategies: The chosen strategy for each clause, in order.
        time_seconds: Time of the chain under the sentence's rule (Σ by default).
        memory_bytes: Memory of the chain (max by default).
        accuracy: Relative error of the chain, or ``None`` when any step's error
            depends on the data and has to be measured.
        feasible: Whether every cost that could be evaluated is within its budget.
        reason: Which budget failed, or an empty string.
        caveats: What the bench found when it ran exactly this chain on a scenario
            of this sentence, one line per run, each naming the scenario and its
            rung of realism. A caveat is shown beside the plan; it never changes
            the plan's costs or whether it is feasible.
        resources: The other budgeted resources of the chain, each under its
            criterion's rule, or ``None`` when a step's depends on the data.
    """

    parse: str
    strategies: tuple[str, ...]
    time_seconds: float
    memory_bytes: float
    accuracy: float | None
    feasible: bool
    reason: str
    caveats: tuple[str, ...] = ()
    resources: dict[str, float | None] = dataclasses.field(default_factory=dict)


def caveats(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    strategies: tuple[str, ...],
    bench: dict[str, Entry],
) -> tuple[str, ...]:
    """What the bench found for exactly this chain on a scenario of this sentence.

    A bench run is of a whole plan, not of a step: the bench compares the end of
    the chain with the truth. So a run counts only when its ``plan`` is this chain,
    strategy for strategy, and it ran on this sentence. A run can test one step
    inside the plan, by the plan's score with and without it: its line then names
    the step. Its numbers are read from
    the bench's file, and each line names the scenario and its rung of realism,
    since a result is only as true as the world that produced it.

    Args:
        knowledge_base: All entries.
        sentence: The sentence.
        strategies: The chain, one strategy per clause.
        bench: The mirror of the bench's files, from ``evidence.load``.

    Returns:
        One line per run, or nothing when the bench has not run this chain.
    """
    lines = []
    for name in strategies:
        for pointer in knowledge_base[name].get("exercised_in", []):
            same_sentence = pointer.get("sentence") == sentence["id"]
            same_chain = tuple(pointer.get("plan", ())) == strategies
            if not (same_sentence and same_chain):
                continue
            numbers = evidence.reading(pointer, strategies[-1], bench)
            tested = ""
            if numbers == {}:
                numbers = evidence.reading(pointer, name, bench)
                tested = f", testing {name}"
            if numbers is None:
                continue
            where = (
                f"{pointer['scenario']} "
                f"({pointer['realism'].replace('_', ' ')} rung){tested}"
            )
            lines.append(f"bench, {where}: {evidence.summary(numbers)}")
    return tuple(dict.fromkeys(lines))


def extrapolated(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    clause: Entry,
    name: str,
    bench: dict[str, Entry],
) -> tuple[str, ...]:
    """Which measured costs of a strategy a clause uses beyond the sizes timed.

    A measured constant is a fit between the smallest and the largest size the
    bench timed; a clause that binds a size outside them uses the form's guess
    there, so the plan carries it as a caveat beside the declared numbers.

    Args:
        knowledge_base: All entries.
        sentence: The sentence, for the sizes it states.
        clause: The clause, for the sizes its binding of the strategy states.
        name: The strategy's id.
        bench: The mirror of the bench's files, from ``evidence.load``.

    Returns:
        One line per measured criterion used outside its timed sizes.

    Examples:
        >>> from pathlib import Path
        >>> from geokb._src.entries import load
        >>> root = Path(__file__).parents[3]
        >>> knowledge_base = load(root / "kb")
        >>> bench = evidence.load(root / "evidence")
        >>> sentence = knowledge_base["fit_many_stations_together"]
        >>> clause = knowledge_base["fit_hierarchical_gev"]
        >>> line = extrapolated(
        ...     knowledge_base, sentence, clause, "posterior_sampling", bench
        ... )[0]
        >>> line.split(":")[0]
        'time of posterior_sampling used beyond the sizes timed'
        >>> "p = 6\u2009000 (timed up to 64, 94×)" in line
        True
    """
    binding = clause.get("bindings", {}).get(name)
    if binding is None:
        return ()
    sizes = {**sentence["sizes"], **binding.get("sizes", {})}
    lines = []
    for criterion, cost in knowledge_base[name]["costs"].items():
        if cost.get("basis") != "measured" or cost["evidence"] not in bench:
            continue
        metrics = bench[cost["evidence"]]["metrics"]
        quantity = evidence.QUANTITY[criterion]
        timed = evidence.timed_range(metrics, name, cost["form"], quantity)
        factors = evidence.beyond_range(timed, sizes)
        if not factors:
            continue
        used = ", ".join(
            _beyond_words(symbol, sizes[symbol], timed[symbol], factor)
            for symbol, factor in factors.items()
        )
        lines.append(f"{criterion} of {name} used beyond the sizes timed: {used}")
    return tuple(lines)


def _beyond_words(
    symbol: str, asked: float, timed: tuple[float, float], factor: float
) -> str:
    lowest, highest = timed
    edge = (
        f"up to {_number(highest)}" if asked > highest else f"down to {_number(lowest)}"
    )
    times = "an empty input" if math.isinf(factor) else f"{_number(factor, 2)}×"
    return f"{symbol} = {_number(asked)} (timed {edge}, {times})"


def _number(value: float, digits: int = 3) -> str:
    # below a million in full, with a thin space between thousands; above, m·10ⁿ
    if abs(value) < 1e6:
        rounded = float(f"{value:.{digits}g}")
        if rounded == int(rounded):
            return f"{int(rounded):,}".replace(",", "\u2009")
        return f"{rounded:g}"
    mantissa, exponent = f"{value:.{digits}e}".split("e")
    mantissa = mantissa.rstrip("0").rstrip(".")
    superscript = str(int(exponent)).translate(SUPERSCRIPTS)
    return f"{mantissa}·10{superscript}"


SUPERSCRIPTS = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def budgeted(knowledge_base: KnowledgeBase) -> list[Entry]:
    """The criteria a sentence may budget besides time, memory and accuracy.

    They are the criteria whose budget comes from the sentence: the resources
    storage, requests, latency and human effort, and the qualities sensitivity and
    approximation. Each says under ``undeclared`` what a step that declares no cost
    on it counts: ``zero``, or its own ``time``.

    Examples:
        >>> from pathlib import Path
        >>> from geokb._src.entries import load
        >>> knowledge_base = load(Path(__file__).parents[3] / "kb")
        >>> [criterion["id"] for criterion in budgeted(knowledge_base)]
        ['approximation', 'human_effort', 'io', 'latency', 'sensitivity', 'storage']
    """
    found = []
    for criterion in by_part(knowledge_base, "criterion"):
        from_sentence = criterion.get("budget", {}).get("from") == "sentence"
        if from_sentence and criterion["id"] not in ("time", "accuracy"):
            found.append(criterion)
    return sorted(found, key=lambda criterion: criterion["id"])


# The dim a sample of draws runs along, and the two moods lifting over it connects.
DRAW = "draw"
INTERVAL = ("distribution", "calibrated_interval")
BEST_ESTIMATE = ("point_value", "best_estimate")


def candidates(knowledge_base: KnowledgeBase, verb: str) -> list[Entry]:
    """The strategies a clause of this verb is judged against.

    A strategy is a candidate when it answers something (a step with no
    ``satisfies`` cannot answer a clause on its own), is not a seed, and has the
    clause's verb, the same narrower verb or a core verb that covers it.

    Examples:
        >>> kb = {"v": {"id": "v", "part": "verb"},
        ...       "s": {"id": "s", "part": "strategy", "verb": "v",
        ...             "satisfies": [{"question": "q", "requirement": "r"}]},
        ...       "t": {"id": "t", "part": "strategy", "verb": "v"}}
        >>> [s["id"] for s in candidates(kb, "v")]
        ['s']
    """
    return [
        strategy
        for strategy in by_part(knowledge_base, "strategy")
        if strategy.get("satisfies")
        and strategy.get("status") != SEED
        and verb_matches(knowledge_base, verb, strategy["verb"])
    ]


def select_clause(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    clause: Entry,
    repeat: str | None = None,
) -> list[Verdict]:
    """Give every strategy of the clause's verb it may build on exactly one verdict.

    Algorithm:
        1. Candidates are the strategies whose verb matches the clause's verb:
           the same narrower verb, or a core verb that covers it. A seed, which a
           course teaches and no sentence has used, is not a candidate, and
           neither is a method of another system or application, or of a rule its
           application does not obey, which the clause may not build on.
        2. Wrong answer: the strategy has no mood with the clause's question kind and
           requirement.
        3. Undetermined: a precondition of that mood reads a property the sentence
           left unknown.
        4. Wrong answer: a precondition of that mood is violated.
        5. Unbound: the clause has no binding from its nouns to the strategy's
           contract.
        6. Infeasible: the declared time or memory exceeds the budget or the platform.
        7. Otherwise admitted.

    Args:
        knowledge_base: All entries.
        sentence: The sentence the clause belongs to.
        clause: The clause to select for.
        repeat: Size symbol the clause repeats over inside a ``for each``, if any.

    Returns:
        One verdict per candidate, admitted ones first and fastest first.
    """
    platform = knowledge_base[sentence["platform"]]
    criteria = budgeted(knowledge_base)
    verdicts = [
        _judge(strategy, clause, sentence, platform, repeat, criteria)
        for strategy in candidates(knowledge_base, clause["verb"])
        if may_build_on(knowledge_base, clause, strategy)
    ]
    order = {"admitted": 0}
    verdicts.sort(
        key=lambda v: (order.get(v.verdict, 1), v.time_seconds or math.inf, v.strategy)
    )
    return verdicts


def select_parse(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    parse: Entry,
    bench: dict[str, Entry] | None = None,
) -> tuple[dict[str, list[Verdict]], list[Plan]]:
    """Choose one strategy per clause so that the whole chain meets the budgets.

    Per-clause selection alone is not enough: a chain can break a budget that every
    step meets on its own. So the admitted strategies are combined and each
    combination is costed through the chain rules of the criteria.

    time = Σ_i n_i time_i,  memory = max_i memory_i,  ε = √(Σ_i ε_i² + Σ_g ε_g²),

    where n_i is the number of times clause i repeats inside a ``for each``,
    ε_i is the relative error of clause i and ε_g that of a given noun. Storage,
    requests, latency and human effort add over the chain, r = Σ_i r_i, and are
    checked only against the budgets the sentence states.
    These are the default rules of the criteria. A sentence can replace any of them
    by naming another rule from ``CHAIN_RULES`` under ``compose``.

    Plans are costed and ranked on what the entries declare, and only on that. A
    chain the bench has run on a scenario of this sentence carries what it found as
    caveats beside the plan: a bench number is true of the world that produced it,
    and never overrules a declared claim on its own.

    Args:
        knowledge_base: All entries.
        sentence: The sentence.
        parse: One of its parses.
        bench: The mirror of the bench's files, from ``evidence.load``; without
            it, plans carry no caveats.

    Returns:
        The verdicts per clause, and every combination as a plan, feasible ones
        first and fastest first. The list of plans is empty when some clause
        admits no strategy.
    """
    steps = [(knowledge_base[name], repeat) for name, repeat in flatten(parse)]
    verdicts = {
        clause["id"]: select_clause(knowledge_base, sentence, clause, repeat)
        for clause, repeat in steps
    }
    admitted = [
        [v for v in verdicts[clause["id"]] if v.verdict == "admitted"]
        for clause, _ in steps
    ]
    given = [noun for clause, _ in steps for noun in clause.get("given", [])]
    given_errors = [
        sentence["given"][noun].get("relative_uncertainty", 0.0) for noun in given
    ]
    budgets = sentence["budgets"]
    platform = knowledge_base[sentence["platform"]]
    combine = {
        criterion: CHAIN_RULES[chain_rule(knowledge_base, sentence, criterion)]
        for criterion in ("time", "memory", "accuracy")
    }
    criteria = budgeted(knowledge_base)
    for criterion in criteria:
        rule = chain_rule(knowledge_base, sentence, criterion["id"])
        combine[criterion["id"]] = CHAIN_RULES[rule]
    plans = []
    for combination in itertools.product(*admitted):
        # time = Σ_i n_i time_i, unless the sentence names another rule
        times = [v.time_seconds for v in combination]
        time_seconds = combine["time"](times)
        # memory = max_i memory_i
        memories = [v.memory_bytes for v in combination]
        memory_bytes = combine["memory"](memories)
        # ε = √(Σ_i ε_i² + Σ_g ε_g²), known only if every ε_i is declared
        errors = [v.accuracy for v in combination] + given_errors
        strategies = tuple(v.strategy for v in combination)
        found = caveats(knowledge_base, sentence, strategies, bench or {})
        # a measured cost used beyond the sizes the bench timed is the form's guess
        for (clause, _), verdict in zip(steps, combination, strict=True):
            found += extrapolated(
                knowledge_base, sentence, clause, verdict.strategy, bench or {}
            )
        known = all(error is not None for error in errors)
        accuracy = combine["accuracy"](errors) if known else None
        tolerance = budgets.get("relative_tolerance")
        # The chain has every worker's memory only if every step spreads over them.
        spread = all(
            _spreads(knowledge_base[v.strategy], steps[i][0], v.strategy)
            for i, v in enumerate(combination)
        )
        memory_limit = platform["memory_bytes"] * (
            platform.get("workers", 1) if spread else 1
        )
        # r = Σ_i r_i for storage, requests, latency and human effort
        resources = {}
        for criterion in criteria:
            name = criterion["id"]
            spent = [v.resources.get(name) for v in combination]
            resources[name] = None if None in spent else combine[name](spent)
        reason = ""
        if time_seconds > budgets["time_seconds"]:
            reason = f"time {time_seconds:.0f} s over {budgets['time_seconds']} s"
        elif memory_bytes > memory_limit:
            reason = "memory over the platform's capacity"
        elif known and tolerance is not None and accuracy > tolerance:
            reason = f"error {accuracy:.2f} over {tolerance}"
        else:
            reason = _over_budget(criteria, resources, budgets)
        plan = Plan(
            parse["id"],
            strategies,
            time_seconds,
            memory_bytes,
            accuracy,
            not reason,
            reason,
            found,
            resources,
        )
        plans.append(plan)
    plans.sort(key=_rank)
    return verdicts, plans


def chosen_methods(plan: Plan | None, parse: Entry) -> dict[str, str]:
    """The method a plan chose for each clause of its parse, keyed by clause id.

    Examples:
        >>> plan = Plan("p", ("a", "b"), 0.0, 0.0, None, True, "")
        >>> phrase = {"for_each": "x", "count": "X", "clauses": ["d"]}
        >>> parse = {"clauses": ["c", phrase]}
        >>> chosen_methods(plan, parse), chosen_methods(None, parse)
        ({'c': 'a', 'd': 'b'}, {})
    """
    if plan is None:
        return {}
    names = [name for name, _ in flatten(parse)]
    return dict(zip(names, plan.strategies, strict=False))


def select_sentence(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    bench: dict[str, Entry] | None = None,
) -> tuple[dict[str, dict[str, list[Verdict]]], list[Plan]]:
    """Select over every accepted parse of a sentence and rank the plans together.

    Two readings of one sentence can use different verbs, and a strategy has one
    verb, so "which method is best" is answered across parses, not inside a clause.

    Returns:
        The verdicts per parse and per clause, and the plans of all parses in one
        list, feasible ones first and fastest first.
    """
    verdicts = {}
    plans: list[Plan] = []
    for parse in sentence["parses"]:
        if parse["status"] != "accepted":
            continue
        parse_verdicts, parse_plans = select_parse(
            knowledge_base, sentence, parse, bench
        )
        verdicts[parse["id"]] = parse_verdicts
        plans += parse_plans
    plans.sort(key=_rank)
    return verdicts, plans


def select_on_platforms(
    knowledge_base: KnowledgeBase,
    sentence: Entry,
    bench: dict[str, Entry] | None = None,
) -> dict[str, tuple[dict[str, dict[str, list[Verdict]]], list[Plan]]]:
    """Select a sentence on its own platform and on each it is also asked on.

    The answer, the bindings and the budgets stay the sentence's; only the platform
    changes, so a plan that memory or time rules out on one machine can be the
    chosen one on another.

    Returns:
        The verdicts and plans of ``select_sentence``, for each platform by name,
        the sentence's own first.
    """
    names = [sentence["platform"], *sentence.get("also_on", [])]
    found = {}
    for name in names:
        moved = {**sentence, "platform": name}
        found[name] = select_sentence(knowledge_base, moved, bench)
    return found


def _rank(plan: Plan) -> tuple[bool, float, str, tuple[str, ...]]:
    """Feasible first, then fastest, then by parse and strategy ids, so plans of equal
    time keep one order whatever order the entries were loaded in."""
    return (not plan.feasible, plan.time_seconds, plan.parse, plan.strategies)


def _spreads(strategy: Entry, clause: Entry, name: str) -> bool:
    """Whether a strategy can spread over a platform's workers in this clause.

    It can if it declares a dim it splits over, or if the clause runs it once per
    element of a lifted dim: either way the pieces are independent.
    """
    binding = clause.get("bindings", {}).get(name, {})
    splits = strategy.get("guarantees", {}).get("splittability", [])
    return bool(splits) or bool(binding.get("lifted_over"))


def _over_budget(
    criteria: list[Entry],
    resources: dict[str, float | None],
    budgets: dict[str, Any],
) -> str:
    """Name the first budgeted resource over the sentence's budget, or nothing.

    A resource that depends on the data cannot be checked, so it never rules a
    plan out; the plan shows it as unknown.
    """
    for criterion in criteria:
        limit = budgets.get(criterion["budget"]["key"])
        spent = resources.get(criterion["id"])
        if limit is not None and spent is not None and spent > limit:
            unit = criterion["unit"]
            return f"{criterion['id']} {spent:.3g} {unit} over {limit:.3g} {unit}"
    return ""


def holds(required: Any, declared: Any) -> bool:
    """Whether a declared value meets what a precondition requires.

    Examples:
        >>> holds(True, True), holds({"min": 10}, 12), holds({"min": 10}, 3)
        (True, True, False)
    """
    if isinstance(required, dict) and "min" in required:
        return declared >= required["min"]
    return declared == required


def first_failed_fact(
    mood: Entry, declared: dict[str, Any]
) -> tuple[str, str, Any, Any] | None:
    """The first fact of a mood a sentence leaves unknown or does not meet.

    The facts are judged in the mood's order: the first one not declared (or
    declared ``unknown``) is ``undeclared``, the first one not met is
    ``precondition``. ``None`` when every fact holds.

    Returns:
        ``(status, fact, required, declared value)``, or ``None``.

    Examples:
        >>> mood = {"preconditions": {"a": True, "b": {"min": 3}}}
        >>> first_failed_fact(mood, {"a": True, "b": 1})
        ('precondition', 'b', {'min': 3}, 1)
        >>> first_failed_fact(mood, {"b": 1})
        ('undeclared', 'a', True, 'unknown')
        >>> first_failed_fact(mood, {"a": True, "b": 5}) is None
        True
    """
    for key, required in mood.get("preconditions", {}).items():
        value = declared.get(key, "unknown")
        if value == "unknown":
            return "undeclared", key, required, value
        if not holds(required, value):
            return "precondition", key, required, value
    return None


def answering_moods(strategy: Entry, clause: Entry) -> list[Entry]:
    """The moods of a strategy that answer what a clause asks, first the one judged.

    A point method applied to every draw of a sample (a binding lifted over
    ``draw``) answers an interval question with its best estimate per draw.

    Examples:
        >>> strategy = {"id": "s", "satisfies": [
        ...     {"question": "point_value", "requirement": "best_estimate"}]}
        >>> clause = {"question": {"kind": "point_value",
        ...                        "requirement": "best_estimate"}}
        >>> len(answering_moods(strategy, clause))
        1
    """
    asked = clause["question"]
    binding = clause.get("bindings", {}).get(strategy["id"])
    wanted = (asked["kind"], asked["requirement"])
    over_draws = binding is not None and DRAW in binding.get("lifted_over", [])
    if over_draws and wanted == INTERVAL:
        wanted = BEST_ESTIMATE
    return [
        mood
        for mood in strategy.get("satisfies", [])
        if (mood["question"], mood["requirement"]) == wanted
    ]


def _judge(
    strategy: Entry,
    clause: Entry,
    sentence: Entry,
    platform: Entry,
    repeat: str | None,
    criteria: list[Entry],
) -> Verdict:
    name = strategy["id"]
    asked = clause["question"]
    binding = clause.get("bindings", {}).get(name)
    moods = answering_moods(strategy, clause)
    if not moods:
        offered = ", ".join(
            mood["requirement"] for mood in strategy.get("satisfies", [])
        )
        reason = f"asked for {asked['requirement']}; it gives {offered}"
        cause = ("mood", asked["requirement"])
        return Verdict(clause["id"], name, "wrong_answer", reason, cause=cause)
    failed = first_failed_fact(moods[0], sentence.get("declares", {}))
    if failed is not None:
        status, key, required, value = failed
        if status == "undeclared":
            reason = f"needs {key}, which the sentence does not declare"
            cause = ("undeclared", key)
            return Verdict(
                clause["id"], name, "undetermined", reason, undeclared=key, cause=cause
            )
        reason = f"needs {key} = {required}; declared {value}"
        cause = ("precondition", key)
        return Verdict(clause["id"], name, "wrong_answer", reason, cause=cause)
    if binding is None:
        reason = "no binding from the clause's nouns to its contract"
        cause = ("binding", clause["id"])
        return Verdict(clause["id"], name, "unbound", reason, cause=cause)
    sizes = {**sentence["sizes"], **binding.get("sizes", {})}
    repeats = sizes[repeat] if repeat is not None else 1
    # A strategy lifted over dims runs once for every element along them.
    lifted = math.prod(sizes[dim] for dim in binding.get("lifted_over", []))
    # A binding may state a cost of its own: the error of a factor it sets, say.
    declared_costs = {**strategy["costs"], **binding.get("costs", {})}
    # A platform's rate and memory are per worker; a method that spreads uses all W.
    workers = platform.get("workers", 1) if _spreads(strategy, clause, name) else 1
    # seconds = n · lifted · flops / (W · flops per second)
    flops = costs.evaluate(declared_costs["time"]["expr"], sizes)
    rate = workers * platform["flops_per_second"]
    time_seconds = repeats * lifted * flops / rate
    # bytes = lifted · floats · (bytes per float): the lifted dims are held whole
    floats = costs.evaluate(declared_costs["memory"]["expr"], sizes)
    memory_bytes = lifted * floats * platform["bytes_per_float"]
    capacity = workers * platform["memory_bytes"]
    accuracy_expression = declared_costs["accuracy"]["expr"]
    accuracy = None
    if accuracy_expression != costs.DATA_DEPENDENT:
        accuracy = costs.evaluate(accuracy_expression, sizes)
    # --- storage, requests, latency and human effort ---
    resources: dict[str, float | None] = {}
    for criterion in criteria:
        cost = declared_costs.get(criterion["id"])
        if cost is None or cost["expr"] == costs.DATA_DEPENDENT:
            resources[criterion["id"]] = None if cost else 0.0
            continue
        spent = costs.evaluate(cost["expr"], sizes)
        # a quality of one step (sensitivity, approximation) does not grow with repeats
        if criterion.get("for_each") == "unchanged":
            resources[criterion["id"]] = spent
            continue
        # r = n · lifted · cost
        resources[criterion["id"]] = repeats * lifted * spent
    # A request takes the platform's time for one, shared by the workers.
    for criterion in criteria:
        per_unit = criterion.get("adds_time")
        spent = resources[criterion["id"]]
        if per_unit and spent:
            time_seconds += spent * platform.get(per_unit["key"], 0.0) / workers
    # A step that declares no wait is ready when it has run.
    for criterion in criteria:
        undeclared = criterion["id"] not in declared_costs
        if undeclared and criterion["undeclared"] == "time":
            resources[criterion["id"]] = time_seconds
    measured = (time_seconds, memory_bytes, accuracy)
    budgets = sentence["budgets"]
    if time_seconds > budgets["time_seconds"]:
        reason = f"declared time {time_seconds:.0f} s is over the budget on its own"
        cause = ("budget", "time")
        return Verdict(
            clause["id"], name, "infeasible", reason, *measured, resources, cause=cause
        )
    if memory_bytes > capacity:
        reason = f"declared memory {memory_bytes / 1e9:.1f} GB is over the platform"
        cause = ("budget", "memory")
        return Verdict(
            clause["id"], name, "infeasible", reason, *measured, resources, cause=cause
        )
    over = _over_budget(criteria, resources, budgets)
    if over:
        reason = f"declared {over} on its own"
        # the line opens with the criterion's id, which has no spaces
        cause = ("budget", over.split(" ", 1)[0])
        return Verdict(
            clause["id"], name, "infeasible", reason, *measured, resources, cause=cause
        )
    return Verdict(clause["id"], name, "admitted", "", *measured, resources)
