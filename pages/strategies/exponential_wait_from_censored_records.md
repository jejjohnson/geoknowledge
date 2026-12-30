# exponential_wait_from_censored_records

Also called: censored exponential fit, time-to-event rate, survival by a deadline.

Taught in: maths (chapter 15).

Lives: in memory.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The share of a set of waits that will have ended by a deadline, from a record in which some have ended and the rest are still running: the rate is how many ended divided by all the waiting there has been, ended or not, and the share by the deadline follows from it.

## What the name hides

That the waits still running carry as much of the answer as the ones that ended, and that leaving them out is the usual way to get this wrong: a record of waits that ended is a record of the short ones.
That one rate is fitted for every wait, so nothing here says some wait longer than others, and nothing lets the rate change as the wait goes on, which is what a Weibull or a hazard with covariates would.
And that the rate is fitted to a record of what happened, so it holds only while whatever set it stays as it was.

## In maths

```text
lambda = sum_j (1 - c_j) / sum_j w_j, the number of waits that ended over all the waiting in the record, with c_j marking a wait still running; then s = 1 - exp(-lambda D) is the share ended by the deadline D, and 1 / lambda the mean wait
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `waits` | ({record}) | `{time}` |
| input | `still_running` | ({record}) | `1` |
| input | `deadline` | scalar | `{time}` |
| output | `share_by_the_deadline` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_acted_on_by_a_deadline` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: two sums over the record |
| memory | `n` | derived: the record itself |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives share_acted_on_by_a_deadline).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives share_acted_on_by_a_deadline).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives share_acted_on_by_a_deadline).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives share_acted_on_by_a_deadline).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (asked for best_estimate; it gives share_acted_on_by_a_deadline).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives share_acted_on_by_a_deadline).
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: wrong answer (asked for best_estimate; it gives share_acted_on_by_a_deadline).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: admitted. It is in the plan selection chose.
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives share_acted_on_by_a_deadline).

## In GeoStack

Searched for and not found.
Searched: grep -rilE "censor|survival|time_to_event" --include=*.py over every /home/user/*/src/ returns diagnostix _src/climate/events.py (run lengths, no censoring), plumax population/_src/marks.py and fitting_iw.py (marked point processes), and plumax population/_src/persistency.py, which is the nearest thing in the stack: expected_wait_time, occurrence_probability and their conditional forms carry a survival function forward from an already fitted intermittency process over a log-spaced grid.
None of them fits a rate from records in which some waits are still running, which is what this method does.

## Other notations

```tex
\rEst{\lambda} = \frac{\sum_j \left( 1 - \rIn{c_j} \right)}{\sum_j \rIn{w_j}} \text{ so } \rOut{s} = 1 - e^{-\rEst{\lambda} \rIn{D}}
```

```numpy
ended = (1.0 - still_running).sum()
waiting = waits.sum()
# no waiting at all is no record, and no answer; the guard keeps the gradient finite
safe = np.where(waiting > 0.0, waiting, 1.0)
rate = np.where(waiting > 0.0, ended / safe, np.nan)
share_by_the_deadline = 1.0 - np.exp(-rate * deadline)
```

```jax
def exponential_wait_from_censored_records(
    waits: Float[Array, "record"],
    still_running: Float[Array, "record"],
    deadline: Float[Array, ""],
) -> Float[Array, ""]:
    # every wait counts its time, whether it ended or is still running; only the ones
    # that ended count as events
    ended = jnp.sum(1.0 - still_running)
    waiting = jnp.sum(waits)
    safe = jnp.where(waiting > 0.0, waiting, 1.0)
    rate = jnp.where(waiting > 0.0, ended / safe, jnp.nan)
    return 1.0 - jnp.exp(-rate * deadline)
```

```rust
fn exponential_wait_from_censored_records(
    waits: ArrayView1<f64>,
    still_running: ArrayView1<f64>,
    deadline: f64,
) -> f64 {
    // every wait counts its time; only the ones that ended count as events
    let ended: f64 = still_running.iter().map(|&c| 1.0 - c).sum();
    let waiting: f64 = waits.iter().sum();
    if waiting <= 0.0 {
        return f64::NAN;
    }
    let rate = ended / waiting;
    1.0 - (-rate * deadline).exp()
}
```

## Sources

- Kalbfleisch and Prentice (2002), The Statistical Analysis of Failure Time Data, 2nd edition, Wiley, [doi:10.1002/9781118032985](https://doi.org/10.1002/9781118032985) (the likelihood of a record with waits still running, and the rate it gives for an exponential wait)
