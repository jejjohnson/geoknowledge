"""The economy's three questions, their entries, and the numbers behind them.

Each test runs the maths of an entry as its notations write it, on a record small enough
to work out by hand, so a wrong sign or a wrong denominator fails here.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries
from tests.helpers import clause_verdicts, first_feasible


ROOT = Path(__file__).resolve().parent.parent / "kb"

SENTENCES = (
    "where_does_unemployment_stand_now",
    "what_will_unemployment_be_in_six_months",
    "how_many_jobs_did_the_wage_rise_cost",
)


@pytest.fixture(scope="module")
def knowledge_base():
    return entries.load(ROOT)


def test_the_economy_has_one_application_with_a_card_and_three_questions(
    knowledge_base,
):
    system = knowledge_base["system.economy"]
    assert list(system["applications"]) == ["prices_and_jobs"]
    # the first application whose rates are nobody's law of nature
    assert system["applications"]["prices_and_jobs"]["obeys"] == [
        "rule.behaviour",
        "rule.made",
    ]
    assert knowledge_base["card.prices_and_jobs"]["part"] == "card"
    for name in SENTENCES:
        assert knowledge_base[name]["part"] == "sentence"


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        (
            "where_does_unemployment_stand_now",
            ("as_of_join", "take_at_positions", "nowcast_from_a_local_level"),
        ),
        ("what_will_unemployment_be_in_six_months", ("linear_inverse_model",)),
        ("how_many_jobs_did_the_wage_rise_cost", ("difference_in_differences",)),
    ],
)
def test_every_question_is_answered_by_the_methods_its_clauses_bind(
    knowledge_base, name, expected
):
    assert first_feasible(knowledge_base, knowledge_base[name]) == expected


@pytest.mark.parametrize(
    ("clause", "strategy"),
    [
        ("which_reading_was_out_on_the_day", "as_of_join"),
        ("take_the_readings_that_were_out", "take_at_positions"),
        ("fold_the_late_figures_in", "nowcast_from_a_local_level"),
        ("jobs_either_side_of_the_line", "difference_in_differences"),
    ],
)
def test_only_one_method_is_admitted_for_each_clause(knowledge_base, clause, strategy):
    sentence = next(
        knowledge_base[name]
        for name in SENTENCES
        if clause
        in {c for parse in knowledge_base[name]["parses"] for c in parse["clauses"]}
    )
    verdicts = clause_verdicts(knowledge_base, sentence, clause)
    assert [s for s, verdict in verdicts.items() if verdict == "admitted"] == [strategy]


def test_the_lever_is_asked_in_no_question(knowledge_base):
    # The plan asked what a higher interest rate would have done. A national rate has no
    # comparison group, so the economy's lever is the one lever in the base that no
    # question of its own chooses: the card says so by leaving asked_in empty.
    lever = knowledge_base["card.prices_and_jobs"]["decision"]["interest_rate"]
    assert lever["asked_in"] == []
    assert lever["touches"] == "rates"


# ---------------------------------------------------------------- the vintage rule


def as_of_read(wanted_months, reading_months, published_on, figures, asked_on):
    """The first two clauses, run together: for each month wanted, the latest figure
    about it published on or before the day the question is asked."""
    taken = []
    for month in wanted_months:
        about_it = (reading_months == month) & (published_on <= asked_on)
        places = np.flatnonzero(about_it)
        # take_at_positions: a place that is not there is a gap, not the last value
        taken.append(figures[places[-1]] if places.size else np.nan)
    return np.array(taken)


def test_a_revision_is_invisible_before_the_day_it_is_published():
    # one month, read twice: 5.0 published on day 30, revised to 5.3 on day 60
    reading_months = np.array([1, 1])
    published_on = np.array([30, 60])
    figures = np.array([5.0, 5.3])
    on_day_45 = as_of_read(np.array([1]), reading_months, published_on, figures, 45)
    on_day_90 = as_of_read(np.array([1]), reading_months, published_on, figures, 90)
    assert on_day_45 == pytest.approx(5.0)
    assert on_day_90 == pytest.approx(5.3)


def test_a_month_with_nothing_published_yet_is_a_gap_not_the_month_before():
    # the trap take_at_positions names: a search that found nothing must not read as the
    # last value, which here would hand January's figure out as February's
    reading_months = np.array([1])
    published_on = np.array([30])
    figures = np.array([5.0])
    answer = as_of_read(np.array([1, 2]), reading_months, published_on, figures, 45)
    assert answer[0] == pytest.approx(5.0)
    assert np.isnan(answer[1])


# ---------------------------------------------------------------- the local level


def local_level(figures, level_variance, reading_variance):
    """The nowcast entry's notation, step by step."""
    level, spread = figures[0], reading_variance
    for reading in figures[1:]:
        spread = spread + level_variance
        gain = spread / (spread + reading_variance)
        level = level + gain * (reading - level)
        spread = (1.0 - gain) * spread
    return level, spread


def steady_gain(level_variance, reading_variance):
    """The share of a surprise the filter takes once its spread has settled."""
    q, r = level_variance, reading_variance
    spread = (-q + np.sqrt(q * q + 4.0 * q * r)) / 2.0
    return (spread + q) / (spread + q + r)


@pytest.mark.parametrize(
    ("level_variance", "reading_variance"),
    [(1.0, 0.01), (0.01, 0.04), (0.01, 1.0)],
)
def test_a_surprise_moves_the_level_by_the_gain_the_two_variances_fix(
    level_variance, reading_variance
):
    # a long flat run, so the spread has settled, then one reading a point higher
    figures = np.append(np.full(200, 5.0), 6.0)
    level, _ = local_level(figures, level_variance, reading_variance)
    assert level == pytest.approx(
        5.0 + steady_gain(level_variance, reading_variance), rel=1e-6
    )


def test_the_filter_leans_on_the_reading_or_on_the_past_as_the_ratio_says():
    figures = np.append(np.full(200, 5.0), 6.0)
    trusting, _ = local_level(figures, level_variance=1.0, reading_variance=0.01)
    doubting, _ = local_level(figures, level_variance=0.01, reading_variance=1.0)
    assert trusting > doubting
    # trusting the reading, the level all but is it; doubting it, it moves a tenth
    # of the way
    assert trusting == pytest.approx(5.990, abs=5e-4)
    assert doubting == pytest.approx(5.095, abs=5e-4)


def test_the_spread_settles_at_the_value_the_two_variances_fix():
    settings = knowledge_settings()
    q, r = settings["level_variance"], settings["reading_variance"]
    _, spread = local_level(np.full(400, 5.0), q, r)
    # the steady spread p solves p = (p + q) r / (p + q + r), the positive root of
    # p² + q p − q r = 0
    steady = (-q + np.sqrt(q * q + 4.0 * q * r)) / 2.0
    assert spread == pytest.approx(steady, rel=1e-9)
    assert steady == pytest.approx(0.0156, abs=5e-5)


def knowledge_settings():
    return entries.load(ROOT)["nowcast_from_a_local_level"]["settings"]


def test_the_filter_never_leaves_the_range_of_the_readings():
    rng = np.random.default_rng(0)
    figures = 5.0 + 0.2 * rng.standard_normal(60)
    level, spread = local_level(figures, 0.01, 0.04)
    assert figures.min() <= level <= figures.max()
    assert spread > 0.0


# ---------------------------------------------------------------- the two differences


def difference_in_differences(values, reached, after):
    """The entry's notation: each unit's change, then the difference of the averages."""
    change = values[after].mean(axis=0) - values[~after].mean(axis=0)
    one, nil = change[reached], change[~reached]
    effect = one.mean() - nil.mean()
    spread = np.sqrt(one.var(ddof=1) / one.size + nil.var(ddof=1) / nil.size)
    return effect, spread


def panel(before_one, after_one, before_nil, after_nil, units=5, jitter=0.0, seed=0):
    rng = np.random.default_rng(seed)
    months = 8
    after = np.arange(months) >= 4
    reached = np.array([True] * units + [False] * units)
    values = np.empty((months, 2 * units))
    for unit in range(2 * units):
        low, high = (
            (before_one, after_one) if reached[unit] else (before_nil, after_nil)
        )
        values[:, unit] = np.where(after, high, low) + jitter * rng.standard_normal(
            months
        )
    return values, reached, after


def test_the_effect_is_the_change_here_less_the_change_there():
    # jobs rise by 1 where the law reached and by 3 where it did not: the law cost 2
    values, reached, after = panel(100.0, 101.0, 100.0, 103.0)
    effect, spread = difference_in_differences(values, reached, after)
    assert effect == pytest.approx(-2.0)
    assert spread == pytest.approx(0.0)


def test_a_rise_on_both_sides_is_not_the_law_s_doing():
    # both sides rise by 3, which a before-and-after on one side alone would call the
    # law's doing
    values, reached, after = panel(100.0, 103.0, 100.0, 103.0)
    effect, _ = difference_in_differences(values, reached, after)
    assert effect == pytest.approx(0.0)


def test_the_sign_follows_the_side_the_law_reached():
    values, reached, after = panel(100.0, 104.0, 100.0, 101.0)
    effect, _ = difference_in_differences(values, reached, after)
    assert effect == pytest.approx(3.0)


def test_it_matches_a_regression_on_unit_and_month_dummies():
    # on a balanced panel the two differences are the coefficient on reached × after of
    # a
    # two-way fixed-effect fit, which is the form the papers write it in
    values, reached, after = panel(
        100.0, 101.0, 100.0, 103.0, units=6, jitter=0.4, seed=3
    )
    months, units = values.shape
    rows = []
    targets = []
    for t in range(months):
        for i in range(units):
            unit_dummies = np.zeros(units)
            unit_dummies[i] = 1.0
            month_dummies = np.zeros(months - 1)
            if t > 0:
                month_dummies[t - 1] = 1.0
            rows.append(
                np.concatenate([unit_dummies, month_dummies, [reached[i] * after[t]]])
            )
            targets.append(values[t, i])
    weights = np.linalg.lstsq(np.array(rows), np.array(targets), rcond=None)[0]
    effect, _ = difference_in_differences(values, reached, after)
    assert weights[-1] == pytest.approx(effect, abs=1e-9)


def test_paths_that_were_already_diverging_are_read_as_the_law_s_doing():
    # the principle parallel_paths_without_the_change, failing: the reached side was
    # already
    # falling a point a month before the law, and the method reports that as the effect
    months = 8
    after = np.arange(months) >= 4
    reached = np.array([True] * 4 + [False] * 4)
    trend = np.arange(months, dtype=float)
    values = np.empty((months, 8))
    for unit in range(8):
        values[:, unit] = 100.0 - (trend if reached[unit] else 0.0)
    effect, _ = difference_in_differences(values, reached, after)
    # nothing happened in month four, and the answer is not zero
    assert effect == pytest.approx(-4.0)


def test_the_spread_grows_when_the_counties_of_one_state_move_together():
    # Bertrand, Duflo and Mullainathan: what makes a spread over unit-months too small
    # is that the units of one group move together. Here each county is given an offset
    # of its own, which no month-by-month spread sees, and the spread over units does.
    rng = np.random.default_rng(11)
    months, units = 8, 20
    after = np.arange(months) >= 4
    reached = np.array([True] * units + [False] * units)
    flat = np.tile(np.where(after, 101.0, 100.0)[:, None], (1, 2 * units))
    offsets = 2.0 * rng.standard_normal(2 * units)
    together = flat + offsets * after[:, None]
    _, with_offsets = difference_in_differences(together, reached, after)
    _, without = difference_in_differences(flat, reached, after)
    assert without == pytest.approx(0.0)
    assert with_offsets > 0.3
    # counting each unit-month as its own evidence divides by the root of four times as
    # many numbers, and hands back a standard error about half the size
    late = together[after]
    naive = np.sqrt(
        late[:, reached].var(ddof=1) / late[:, reached].size
        + late[:, ~reached].var(ddof=1) / late[:, ~reached].size
    )
    assert naive == pytest.approx(with_offsets / 2.0, rel=0.05)
