# exponential_smoothing

Taught in: algorithms (chapter 12).

Lives: in memory.

Verb: `smooth`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Follow a series with an average that gives each older value a fixed fraction less weight.

## What the name hides

The fraction, which sets a memory of about one over it in steps.
That it lags any trend by that length.
And the start value, which is remembered for as long.

## In maths

```text
s_t = α x_t + (1 − α) s_{t−1}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| output | `smoothed` | (time) | `{value}` |

Settings: `alpha` = `0.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `recency_weighted_mean` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `florida_current_days_ahead_v1` | real truth | exponential_smoothing | skill 0.08 (baseline), 0.00 (tomorrow), 0.20 (in_ten_days), 0.31 (in_thirty_days), -0.23 (against_a_fading_departure), -0.22 (season_apart), -0.00 (season_apart_and_fading), 0.20 (against_the_season), 0.06 (memory_of_ten_days), -0.18 (memory_of_a_hundred_days) | `evidence/geobench/florida_current_days_ahead_v1.json` |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: wrong answer (asked for robust_local_value; it gives recency_weighted_mean).
- `florida_current_in_the_days_ahead`, clause `follow_transport`: admitted. It is in the plan selection chose.
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: admitted. It is in the plan selection chose.
- `hidden_bloom_from_cell_counts`, clause `draw_log_concentration`: wrong answer (asked for approximate_posterior; it gives recency_weighted_mean).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: exponential smoothing, exponential moving, ewm, ema.

## Other notations

```tex
\rOut{s_t} = \rPar{\alpha} \rIn{x_t} + (1 - \rPar{\alpha}) \rOut{s_{t-1}}, \text{ from } \rOut{s_0} = \rIn{x_0}
```

```pandas
series.ewm(alpha=alpha, adjust=False).mean()
```

```jax
def exponential_smoothing(
    series: Float[Array, "time"], *, alpha: float
) -> Float[Array, "time"]:
    def blend(previous, value):
        # s_t = α x_t + (1 − α) s_{t−1}
        current = alpha * value + (1 - alpha) * previous
        return current, current

    # nothing to smooth
    if series.size == 0:
        return series
    # s_0 = x_0
    _, rest = jax.lax.scan(blend, series[0], series[1:])
    smoothed = jnp.concatenate([series[:1], rest])
    return smoothed
```

```rust
fn exponential_smoothing(series: ArrayView1<f64>, alpha: f64) -> Array1<f64> {
    // nothing to smooth
    if series.is_empty() {
        return series.to_owned();
    }
    // s_0 = x_0
    let mut previous = series[0];
    series.mapv(|value| {
        // s_t = α x_t + (1 − α) s_{t−1}
        previous = alpha * value + (1.0 - alpha) * previous;
        previous
    })
}
```

## Sources

- Holt (2004), Forecasting seasonals and trends by exponentially weighted moving averages, International Journal of Forecasting 20, 5–10, [doi:10.1016/j.ijforecast.2003.09.015](https://doi.org/10.1016/j.ijforecast.2003.09.015)
- Gardner (2006), Exponential smoothing: The state of the art—Part II, International Journal of Forecasting 22, 637–666, [doi:10.1016/j.ijforecast.2006.03.005](https://doi.org/10.1016/j.ijforecast.2006.03.005)
