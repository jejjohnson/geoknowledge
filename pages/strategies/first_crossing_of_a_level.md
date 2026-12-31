# first_crossing_of_a_level

Also called: threshold crossing, first exceedance.

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

The first place a series reaches a level, as the position between the last sample below it and the first sample at or above it, found by a straight line between the two.

## What the name hides

That a series which crosses more than once has only its first crossing reported, so a series that wanders across the level reads as one crossing.
That the position between two samples is a straight line, which is wrong by half the curvature of whatever runs between them, so the answer is no better than the spacing of the samples where the series is turning.
And that a series which never reaches the level has no answer at all, which a caller has to handle and not read as the last sample.

## In maths

```text
i = min{ i : y_i ≥ c }, then x = x_{i-1} + (x_i − x_{i-1}) (c − y_{i-1}) / (y_i − y_{i-1})
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({sample}) | `{position}` |
| input | `values` | ({sample}) | `{value}` |
| input | `level` | scalar | `{value}` |
| output | `crossing` | scalar | `{position}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `first_crossing` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one comparison a sample until the first that passes, then one straight line between two |
| memory | `1` | derived: the index found and the two samples around it |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`hottest_oven_within_the_browning_limit`](hottest_oven_within_the_browning_limit.md).

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives first_crossing).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives first_crossing).
- `find_emission_change`, clause `detect_flux_change`: unbound (no binding from the clause's nouns to its contract).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: admitted. It is in the plan selection chose.
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: admitted. It is in the plan selection chose.
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives first_crossing).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives first_crossing).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives first_crossing).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: unbound (no binding from the clause's nouns to its contract).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: admitted. It is in the plan selection chose.
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: admitted. It is in the plan selection chose.
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/diagnostix** (GeoNumerics), read.
- [`first_crossing`](https://github.com/jejjohnson/diagnostix/blob/06ede5aa104cf12177f9607d3320343677e4d337/src/diagnostix/_src/columns/crossing.py#L19) in `src/diagnostix/_src/columns/crossing.py`

How the code differs from this entry:
It is the same formula, the straight line between the last sample below the level and the first at or above it, written for a profile: it searches along a chosen axis, from a chosen index on, and takes one level per column.
Where no sample reaches the level it answers NaN, which is the decision this entry makes too.
The entry is the bare crossing of one series, so the axis, the start and the per-column level are what the library adds around it.

## Other notations

```tex
\rOut{x_c} = \rIn{x_{i - 1}} + \left(\rIn{x_i} - \rIn{x_{i - 1}}\right) \frac{\rIn{c} - \rIn{y_{i - 1}}}{\rIn{y_i} - \rIn{y_{i - 1}}}
i = \min \{ k : \rIn{y_k} \geq \rIn{c} \}
```

```numpy
# the first sample at or above the level; none means the series never reaches it
past = np.flatnonzero(values >= level)
if past.size == 0 or past[0] == 0:
    crossing = positions[0] if past.size and past[0] == 0 else None
else:
    i = past[0]
    # a straight line between the sample below and the sample at or above
    share = (level - values[i - 1]) / (values[i] - values[i - 1])
    crossing = positions[i - 1] + share * (positions[i] - positions[i - 1])
```

```jax
def first_crossing_of_a_level(
    positions: Float[Array, "sample"],
    values: Float[Array, "sample"],
    level: Float[Array, ""],
) -> Float[Array, ""]:
    past = values >= level
    # the first index at or above the level; n if it never reaches it
    first = jnp.argmax(past)
    # the straight line between the sample below and the sample at or above it
    lower = jnp.maximum(first - 1, 0)
    gap = values[first] - values[lower]
    share = jnp.where(gap == 0.0, 0.0, (level - values[lower]) / jnp.where(gap == 0.0, 1.0, gap))
    crossed = positions[lower] + share * (positions[first] - positions[lower])
    # no sample reaches the level: there is no crossing to report
    return jnp.where(jnp.any(past), crossed, jnp.nan)
```

```rust
fn first_crossing_of_a_level(positions: ArrayView1<f64>, values: ArrayView1<f64>, level: f64) -> Option<f64> {
    // the first sample at or above the level
    let first = values.iter().position(|&y| y >= level)?;
    if first == 0 {
        return Some(positions[0]);
    }
    // a straight line between the sample below and the sample at or above it
    let share = (level - values[first - 1]) / (values[first] - values[first - 1]);
    Some(positions[first - 1] + share * (positions[first] - positions[first - 1]))
}
```

## Sources

- de Boyer Montégut, Madec, Fischer, Lazar and Iudicone (2004), Mixed layer depth over the global ocean: an examination of profile data and a profile-based climatology, J. Geophys. Res. Oceans 109, C12003, [doi:10.1029/2004jc002378](https://doi.org/10.1029/2004jc002378) (the first crossing of a threshold, read between the two samples around it)

Last looked up on 2026-12-29.
