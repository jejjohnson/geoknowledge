"""The claims that decide between methods are grounded: cited, derived, measured, a code
default or honestly data-dependent; the rest are on a list that only shrinks."""

from __future__ import annotations

import copy
import json
import re
import statistics
from pathlib import Path

import pytest
import yaml

from geokb._src import entries, evidence, selection, validate


ROOT = Path(__file__).resolve().parent.parent
LIST = Path(__file__).with_name("ungrounded_claims.yaml")
UNGROUNDED = ("illustrative", "not said")


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


def _contested(knowledge_base) -> set[str]:
    """Strategies two or more of which a clause admits, or rules out only on cost."""
    found = set()
    for sentence in entries.by_part(knowledge_base, "sentence"):
        on_platforms = selection.select_on_platforms(knowledge_base, sentence)
        for verdicts, _ in on_platforms.values():
            for clauses in verdicts.values():
                for judged in clauses.values():
                    live = [
                        verdict.strategy
                        for verdict in judged
                        if verdict.verdict in ("admitted", "infeasible")
                    ]
                    if len(live) >= 2:
                        found.update(live)
    return found


def test_the_ungrounded_claims_of_contested_strategies_are_the_known_ones(
    knowledge_base,
):
    ungrounded = {
        f"{name}.{criterion}"
        for name in _contested(knowledge_base)
        for criterion, cost in knowledge_base[name]["costs"].items()
        if cost.get("basis", "not said") in UNGROUNDED
    }
    known = set(yaml.safe_load(LIST.read_text())["ungrounded"])
    # new ones must be grounded; grounded ones must leave the list
    assert ungrounded - known == set()
    assert known - ungrounded == set()


def test_measured_claims_fit_their_files(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    measured = evidence.measured_costs(knowledge_base)
    # the first batch: eight times (three of two terms) and fifteen memories; the
    # second batch: seven times (one of two terms) and fourteen memories
    assert len(measured) == 65
    assert evidence.check(knowledge_base, copies) == []


def test_a_constant_that_is_not_the_fit_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["run_length_encoding"]["costs"]["time"]["expr"] = "8*n"
    copies = evidence.load(ROOT / "evidence")
    problems = evidence.check(changed, copies)
    assert any(
        line.startswith("run_length_encoding: measured time: states 8")
        for line in problems
    )


def test_a_form_that_does_not_hold_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["run_length_encoding"]["costs"]["time"]
    # n² bends away from what a single pass costs over the timed sizes
    cost["form"] = "n**2"
    cost["expr"] = "1*(n**2)"
    copies = evidence.load(ROOT / "evidence")
    problems = evidence.check(changed, copies)
    name = "run_length_encoding"
    assert any("spreads" in line for line in problems if line.startswith(name))


def test_one_busy_round_does_not_take_a_time_back(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    metrics = copies["geobench/costs/first_batch.json"]["metrics"]
    # one size three times slower in round 1 of the latest run only: the form still
    # holds in most of the rounds of every run mirrored
    key = "run_length_encoding.size0.round1.operations"
    metrics[key] = 3 * metrics[key]
    problems = evidence.check(knowledge_base, copies)
    assert not any("run_length_encoding: measured time" in line for line in problems)


def test_a_form_that_fails_in_most_rounds_is_reported(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    runs = [
        copy["metrics"]
        for path, copy in copies.items()
        if path == "geobench/costs/first_batch.json"
        or path.startswith("geobench/costs/history/first_batch/")
    ]
    # the smallest size three times slower in every round of every run
    for metrics in runs:
        for key in list(metrics):
            if key.startswith("run_length_encoding.size0.round"):
                metrics[key] = 3 * metrics[key]
    problems = evidence.check(knowledge_base, copies)
    assert any(
        line.startswith(
            "run_length_encoding: measured time: the form n holds in 0 of 12"
        )
        for line in problems
    )


def test_the_rounds_of_every_run_are_pooled():
    copies = evidence.load(ROOT / "evidence")
    metrics = evidence.pooled(copies, "geobench/costs/first_batch.json")
    # four runs mirrored, each timed in three rounds
    rounds = evidence.round_spreads(metrics, "run_length_encoding", "n", "operations")
    assert len(rounds) == 12
    # q_k = median_r q_{k,r} over the twelve
    values = [
        metrics[f"run_length_encoding.size0.round{number}.operations"]
        for number in range(12)
    ]
    expected = statistics.median(values)
    assert metrics["run_length_encoding.size0.operations"] == expected


def test_a_new_run_keeps_the_last_one_in_the_history(tmp_path):
    costs = tmp_path / "costs"
    costs.mkdir()
    target = costs / "b.json"
    earlier = {"source": {"commit": "a" * 40}, "metrics": {"rounds": 3.0, "x": 1.0}}
    target.write_text(json.dumps(earlier))
    # the same run under a new commit replaces nothing
    evidence._keep_run(target, {"metrics": {"rounds": 3.0, "x": 1.0}})
    assert not (costs / "history").exists()
    # a new run moves the last one to history/<file>/<commit>.json
    evidence._keep_run(target, {"metrics": {"rounds": 3.0, "x": 2.0}})
    kept = costs / "history" / "b" / f"{'a' * 12}.json"
    assert json.loads(kept.read_text()) == earlier
    assert not target.exists()


def test_a_measured_cost_carries_its_form_source_file_and_notation(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    del changed["run_length_encoding"]["costs"]["time"]["source"]
    changed["sort_by_key"]["costs"]["memory"]["notation"] = "fortran"
    problems = validate.validate(changed)
    assert "run_length_encoding: a measured cost time needs 'source'" in problems
    assert any("'fortran' notation" in line for line in problems)


def test_a_measured_accuracy_needs_a_review(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["radix_sort"]["costs"]["accuracy"] = {
        "expr": "0.0*n",
        "basis": "measured",
        "form": "n",
        "source": "a bench run",
        "evidence": "geobench/costs/first_batch.json",
        "notation": "numpy",
    }
    problems = validate.validate(changed)
    assert any("needs 'reviewed'" in line for line in problems)


def test_a_measured_cost_is_a_constant_times_its_form(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["run_length_encoding"]["costs"]["time"]["expr"] = "1.12*n + 1"
    problems = validate.validate(changed)
    assert any("not a positive constant times each term" in line for line in problems)


def test_a_cost_of_two_terms_fits_both_constants(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    metrics = evidence.pooled(copies, "geobench/costs/first_batch.json")
    constants, spread = evidence.fit(
        metrics, "cholesky_solve", ["1", "n**3"], "operations"
    )
    # the committed claim, 22500 + 0.0163*(n**3), within the 0.5 % of the check
    assert constants == pytest.approx((22500, 0.0163), rel=0.005)
    assert spread < evidence.MAX_SPREAD
    # without the fixed cost the same file does not hold n³
    _, alone = evidence.fit(metrics, "cholesky_solve", "n**3", "operations")
    assert alone > evidence.MAX_SPREAD


def test_a_wrong_constant_of_two_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["cholesky_solve"]["costs"]["time"]["expr"] = "5000 + 0.0163*(n**3)"
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert any(
        line.startswith("cholesky_solve: measured time: states 5000 for 1")
        for line in problems
    )


def test_a_term_the_fit_does_not_need_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["sort_by_key"]["costs"]["time"]
    # a sort costs more per comparison as n grows, which no fixed cost lessens
    cost.update(
        basis="measured",
        form=["1", "n*log2(n)"],
        expr="1 + 4.28*(n*log2(n))",
        source="Knuth (1998)",
        evidence="geobench/costs/first_batch.json",
        notation="numpy",
    )
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert "sort_by_key: measured time: the fit does not need the term 1" in problems


def test_two_terms_need_two_more_timed_sizes(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["run_length_encoding"]["costs"]["time"]
    # run-length encoding was timed at three sizes, one too few for two terms
    cost["form"] = ["1", "n"]
    cost["expr"] = "1 + 1.12*n"
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert any("2 terms need 4 timed sizes" in line for line in problems)


@pytest.mark.parametrize(
    ("expr", "form"),
    [
        ("0.0164*(n**3) + 23300", ["1", "n**3"]),
        ("23300*1 + 0.0164*(n**3)", ["1", "n**3"]),
        ("-1 + 0.0164*(n**3)", ["1", "n**3"]),
        ("1 + 2*n + 3*(n**2)", ["1", "n", "n**2"]),
    ],
)
def test_a_cost_of_two_terms_is_written_as_its_form(knowledge_base, expr, form):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["cholesky_solve"]["costs"]["time"]
    cost["expr"], cost["form"] = expr, form
    problems = validate.validate(changed)
    name = "cholesky_solve: measured cost time"
    assert any(line.startswith(name) for line in problems)


def test_a_cited_cost_names_its_source(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sort_by_key"]["costs"]["time"]["basis"] = "cited"
    problems = validate.validate(changed)
    assert "sort_by_key: a cited cost time needs 'source'" in problems


# --- a measured cost used beyond the sizes it was timed at ---


@pytest.fixture(scope="module")
def bench() -> dict[str, entries.Entry]:
    return evidence.load(ROOT / "evidence")


def test_the_timed_range_is_the_smallest_and_largest_size_of_each_symbol(bench):
    metrics = bench["geobench/costs/fourth_batch.json"]["metrics"]
    timed = evidence.timed_range(
        metrics, "posterior_sampling", ["K*L*n", "K*L*n*p"], "operations"
    )
    # configs/costs/fourth_batch.yaml in geobench: K 250–500, L 40–80, n 40 000–80 000,
    # p 16–64
    assert timed == {
        "K": (250.0, 500.0),
        "L": (40.0, 80.0),
        "n": (40000.0, 80000.0),
        "p": (16.0, 64.0),
    }


def test_a_size_beyond_the_range_is_the_factor_past_its_edge():
    timed = {"n": (10.0, 1000.0), "m": (5.0, 50.0)}
    assert evidence.beyond_range(timed, {"n": 4000.0, "m": 1.0}) == {
        "n": 4.0,
        "m": 5.0,
    }
    assert evidence.beyond_range(timed, {"n": 10.0, "m": 50.0}) == {}


def test_a_plan_says_which_measured_cost_it_uses_beyond_its_sizes(
    knowledge_base, bench
):
    sentence = knowledge_base["fit_many_stations_together"]
    _, plans = selection.select_sentence(knowledge_base, sentence, bench)
    sampling = next(p for p in plans if p.strategies == ("posterior_sampling",))
    found = [c for c in sampling.caveats if "beyond the sizes timed" in c]
    assert len(found) == 1
    # 6000 parameters against at most 64 timed
    assert "p = 6 000 (timed up to 64, 94×)" in found[0]
    # without the mirror there is nothing to read the sizes from
    _, bare = selection.select_sentence(knowledge_base, sentence)
    assert all(not plan.caveats for plan in bare)


def test_a_clause_inside_the_timed_sizes_carries_no_caveat(knowledge_base, bench):
    sentence = knowledge_base["fit_many_stations_together"]
    clause = copy.deepcopy(knowledge_base["fit_hierarchical_gev"])
    clause["bindings"]["posterior_sampling"]["sizes"] = {
        "K": 400,
        "L": 40,
        "p": 32,
        "n": 50000,
    }
    found = selection.extrapolated(
        knowledge_base, sentence, clause, "posterior_sampling", bench
    )
    assert found == ()


def test_a_term_the_fit_does_not_need_can_be_the_second():
    # a flat cost with the form [1, n]: dropping n (c₂ = 0) spreads 101/99 = 1.0202,
    # less than any positive slope, so the fit keeps the fixed term alone
    sizes = [1.0, 2.0, 3.0, 4.0]
    measured = [100.0, 101.0, 99.0, 100.0]
    metrics = {f"k.size{k}.n": n for k, n in enumerate(sizes)}
    metrics |= {f"k.size{k}.operations": q for k, q in enumerate(measured)}
    constants, spread = evidence.fit(metrics, "k", ["1", "n"], "operations")
    assert constants == (100.0, 0.0)
    assert spread == pytest.approx(101.0 / 99.0)


def test_a_measured_cost_the_bench_cannot_measure_is_reported(knowledge_base):
    broken = copy.deepcopy(knowledge_base)
    strategy, _, cost = evidence.measured_costs(broken)[0]
    strategy["costs"]["storage"] = {**cost}
    copies = evidence.load(ROOT / "evidence")
    problems = evidence.check(broken, copies)
    assert any("records no quantity for storage" in p for p in problems)


def test_a_measured_cost_that_does_not_parse_is_reported():
    cost = {
        "expr": "13.6*(",
        "basis": "measured",
        "form": "n",
        "source": "s",
        "evidence": "e",
        "notation": "numpy",
    }
    problems = validate._check_basis("f", "time", cost, {"numpy": "x"})
    assert problems
    assert "cannot be read" in problems[0]


# --- a method that factors a matrix has to hold it ---


# A solve whose time grows as X³ factors an X by X matrix. These leave X² out of their
# memory, because what they do count is always larger.
SMALL_SQUARES = {
    "auxiliary_kalman_sampler": "D is the state of one time, far below the K paths",
    "linear_inverse_model": "E patterns are at most the N cells, so E² ≤ E N",
    "local_optimal_interpolation": "one m by m matrix at a time, below the N m indices",
}


def test_a_cubic_solve_counts_the_matrix_it_factors(knowledge_base):
    missing = set()
    for strategy in entries.by_part(knowledge_base, "strategy"):
        stated = strategy.get("costs", {})
        if "time" not in stated or "memory" not in stated:
            continue
        cubes = set(re.findall(r"(\w+)\*\*3", stated["time"]["expr"]))
        squares = set(re.findall(r"(\w+)\*\*2", stated["memory"]["expr"]))
        if cubes - squares:
            missing.add(strategy["id"])
    assert missing == set(SMALL_SQUARES)


def test_the_methane_map_cannot_hold_every_sounding_at_once(knowledge_base):
    sentence = knowledge_base["map_methane_column"]
    # with no limit on time, the memory alone has to rule the method out
    patient = {**sentence, "budgets": {**sentence["budgets"], "time_seconds": 1e12}}
    verdicts, plans = selection.select_sentence(knowledge_base, patient)
    judged = {v.strategy: v for v in verdicts["interpolate"]["map_xch4"]}
    whole = judged["optimal_interpolation"]
    assert (whole.verdict, whole.cause) == ("infeasible", ("budget", "memory"))
    # (2 M² + 7 N M) numbers of 8 bytes, for M = 60 000 soundings and N = 1849 cells
    assert whole.memory_bytes == pytest.approx(63.8e9, rel=0.001)
    assert plans[0].strategies[-1] == "local_optimal_interpolation"
