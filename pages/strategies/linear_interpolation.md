# linear_interpolation

Taught in: algorithms (chapter 21), numerical methods (chapter 3).

Lives: in memory.

Verb: `map`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Estimate a value between two known ones by drawing a straight line between them.

## What the name hides

That nothing happens between two samples that a straight line misses: a peak between them is cut off.
And what is done outside the range, where it either refuses or holds the end value.

## In maths

```text
i = the largest index with xᵢ ≤ q_j;  f̂_j = fᵢ + (f_{i+1} − fᵢ)(q_j − xᵢ) / (x_{i+1} − xᵢ), the end values held beyond the ends
```

## Contract

The contract `values_at_query_positions`, shared with [`cubic_spline_interpolation`](cubic_spline_interpolation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{coordinate}` |
| output | `estimate` | ({query}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `between_neighbours` | `well_sampled` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives between_neighbours).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives between_neighbours).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives between_neighbours).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (needs well_sampled = True; declared False).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives between_neighbours).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives between_neighbours).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives between_neighbours).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives between_neighbours).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: wrong answer (asked for calibrated_interval; it gives between_neighbours).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`Linear`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L302) in `src/functax/_src/interp/_schemes.py`

How the code differs from this entry:
A scheme object for any number of axes on a regular grid, applied through the interpolation machinery, not a function of positions and queries.

## Other notations

```tex
\rEst{i_j} = \max \{ i : \rIn{x_i} \le \rIn{q_j} \}
\rOut{\hat{f}_j} = \rIn{f_i} + (\rIn{f_{i+1}} - \rIn{f_i}) \frac{\rIn{q_j} - \rIn{x_i}}{\rIn{x_{i+1}} - \rIn{x_i}}, \text{ with } i = \rEst{i_j}, \text{ and the end values beyond the ends}
```

```numpy
np.interp(queries, positions, values)
```

```jax
def linear_interpolation(
    positions: Float[Array, "element"],
    values: Float[Array, "element"],
    queries: Float[Array, "query"],
) -> Float[Array, "query"]:
    # i_j, the interval each query falls in, the ends clamped
    interval = jnp.clip(jnp.searchsorted(positions, queries) - 1, 0, positions.size - 2)
    left, right = positions[interval], positions[interval + 1]
    # f̂_j = fᵢ + (f_{i+1} − fᵢ)(q_j − xᵢ) / (x_{i+1} − xᵢ), the share held in [0, 1]
    share = jnp.clip((queries - left) / (right - left), 0.0, 1.0)
    estimate = values[interval] + (values[interval + 1] - values[interval]) * share
    return estimate
```

```rust
fn linear_interpolation(
    positions: ArrayView1<f64>,
    values: ArrayView1<f64>,
    queries: ArrayView1<f64>,
) -> Array1<f64> {
    let last = positions.len() - 1;
    queries.mapv(|query| {
        // i_j, the interval the query falls in, the ends clamped
        let interval = positions
            .iter()
            .take(last)
            .rposition(|&x| x <= query)
            .unwrap_or(0);
        let (left, right) = (positions[interval], positions[interval + 1]);
        // f̂_j = fᵢ + (f_{i+1} − fᵢ)(q_j − xᵢ) / (x_{i+1} − xᵢ), the share held in [0, 1]
        let share = ((query - left) / (right - left)).clamp(0.0, 1.0);
        values[interval] + (values[interval + 1] - values[interval]) * share
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Meijering (2002), A chronology of interpolation: from ancient astronomy to modern signal and image processing, Proceedings of the IEEE 90, 319–342, [doi:10.1109/5.993400](https://doi.org/10.1109/5.993400)
