# cusum_change_point

Also called: CUSUM.

Taught in: algorithms (chapter 11).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit.

## What the name hides

The reference level and spread, and the limit, which trade late alarms against false ones.
The slack and the limit are counted in reference standard deviations.
That it assumes one level before and one after: a slow drift or a seasonal cycle raises alarms with no change behind them.
That the sum pays for a small shift that lasts, not for a steep one.
On 13 rises of a river in Tanzania, read once an hour and half of them at the crest within four hours, it lost 12.9 hours a rise to late, missed and false alarms, and an alarm at a fixed level 12.0.
An alarm at a set height above the last day's level lost 10.5.

## In maths

```text
z_t = (x_t − μ₀) / σ₀;  S_t = max(0, S_{t−1} + z_t − k), S_{−1} = 0;  alarm_t = [S_t > h]: the first alarm is the change
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| input | `mean` | scalar | `{value}` |
| input | `variance` | scalar | `{value}2` |
| output | `alarm` | (time) | `1` |

Settings: `slack` = `0.5`, `limit` = `5.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `first_crossing` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `river_begins_to_rise_v1` | real truth | cusum_change_point | skill -0.08 (baseline), -0.23 (against_a_set_rise), -0.23 (one_usual_level), -0.36 (textbook_limit), -0.38 (other_gauge), -0.24 (usual_of_two_days), 0.13 (cheap_false_alarms), -0.80 (dear_false_alarms), -0.33 (rises_of_half_a_metre), -0.08 (against_silence), 0.14 (confirmed_readings), -0.40 (cheap_against_a_set_rise) | `evidence/geobench/river_begins_to_rise_v1.json` |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives first_crossing).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives first_crossing).
- `find_emission_change`, clause `detect_flux_change`: admitted. It is in the plan selection chose.
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: unbound (no binding from the clause's nouns to its contract).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: unbound (no binding from the clause's nouns to its contract).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives first_crossing).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives first_crossing).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives first_crossing).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: admitted. It is in the plan selection chose.
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: unbound (no binding from the clause's nouns to its contract).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: unbound (no binding from the clause's nouns to its contract).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cusum, change point.

## Other notations

```tex
\rEst{z_t} = (\rIn{x_t} - \rIn{\mu_0}) / \sqrt{\rIn{\sigma_0^2}}
\rEst{S_t} = \max(0, \rEst{S_{t-1}} + \rEst{z_t} - \rPar{k}), \text{ from } \rEst{S_{-1}} = 0, \text{ and } \rOut{a_t} = [\rEst{S_t} > \rPar{h}]
```

```numpy
z = (series[t] - mean) / np.sqrt(variance)
s = max(0.0, s + z - slack)
```

```jax
def cusum_change_point(
    series: Float[Array, "time"],
    mean: Float[Array, ""],
    variance: Float[Array, ""],
    *,
    slack: float,
    limit: float,
) -> Bool[Array, "time"]:
    # z_t = (x_t − μ₀) / σ₀
    standardised = (series - mean) / jnp.sqrt(variance)

    def accumulate(total, z):
        # S_t = max(0, S_{t−1} + z_t − k)
        total = jnp.maximum(0.0, total + z - slack)
        return total, total

    _, totals = jax.lax.scan(
        accumulate, jnp.zeros((), dtype=series.dtype), standardised
    )
    # a_t = [S_t > h]
    alarm = totals > limit
    return alarm
```

```rust
fn cusum_change_point(
    series: ArrayView1<f64>,
    mean: f64,
    variance: f64,
    slack: f64,
    limit: f64,
) -> Array1<bool> {
    let spread = variance.sqrt();
    let mut total = 0.0;
    series.mapv(|value| {
        // S_t = max(0, S_{t−1} + z_t − k), z_t = (x_t − μ₀) / σ₀
        total = f64::max(0.0, total + (value - mean) / spread - slack);
        // a_t = [S_t > h]
        total > limit
    })
}
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Page (1954), Biometrika 41, 100–115, [doi:10.1093/biomet/41.1-2.100](https://doi.org/10.1093/biomet/41.1-2.100)
