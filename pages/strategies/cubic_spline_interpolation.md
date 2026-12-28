# cubic_spline_interpolation

Taught in: numerical methods (chapter 3), algorithms (chapter 21).

Lives: in memory.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw a smooth curve through known values with a cubic piece between each pair, joined so that slope and curvature have no jumps.

## What the name hides

That it overshoots near a jump, and can go negative between positive values.
The conditions at the two ends, which change the curve near them.
And that it passes through every value, noise included.

## In maths

```text
hᵢ = x_{i+1} − xᵢ;  h_{i−1} M_{i−1} + 2 (h_{i−1} + hᵢ) Mᵢ + hᵢ M_{i+1} = 6 ((f_{i+1} − fᵢ)/hᵢ − (fᵢ − f_{i−1})/h_{i−1}), M at the ends 0 (natural);  s(q) = M_i (x_{i+1} − q)³/6hᵢ + M_{i+1} (q − xᵢ)³/6hᵢ + (fᵢ/hᵢ − Mᵢ hᵢ/6)(x_{i+1} − q) + (f_{i+1}/hᵢ − M_{i+1} hᵢ/6)(q − xᵢ)
```

## Contract

The contract `values_at_query_positions`, shared with [`linear_interpolation`](linear_interpolation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{coordinate}` |
| output | `estimate` | ({query}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smooth_through_every_value` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `4*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `argo_missing_depths_v1` | real truth | cubic_spline_interpolation | skill 0.03 (baseline), 0.03 (invented_extremes), 0.04 (upper_200), -0.01 (below_200), 0.23 (ten_levels), -0.12 (coarse_thermometer), -0.02 (against_a_monotone_curve) | `evidence/geobench/argo_missing_depths_v1.json` |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: admitted. It is in the plan selection chose.
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives smooth_through_every_value).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives smooth_through_every_value).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: wrong answer (asked for calibrated_interval; it gives smooth_through_every_value).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: wrong answer (asked for calibrated_interval; it gives smooth_through_every_value).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives smooth_through_every_value).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: admitted. It is in the plan selection chose.
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives smooth_through_every_value).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval; it gives smooth_through_every_value).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval; it gives smooth_through_every_value).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives smooth_through_every_value).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives smooth_through_every_value).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: wrong answer (asked for calibrated_interval; it gives smooth_through_every_value).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`Cubic`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L438) in `src/functax/_src/interp/_schemes.py`
- [`BSpline`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L474) in `src/functax/_src/interp/_schemes.py`

How the code differs from this entry:
Scheme objects on a regular grid: a local cubic and a B-spline with a prefilter, not a spline through unevenly spaced knots.

## Other notations

```tex
\rEst{h_{i-1}} \rEst{M_{i-1}} + 2 (\rEst{h_{i-1}} + \rEst{h_i}) \rEst{M_i} + \rEst{h_i} \rEst{M_{i+1}} = 6 \left( \frac{\rIn{f_{i+1}} - \rIn{f_i}}{\rEst{h_i}} - \frac{\rIn{f_i} - \rIn{f_{i-1}}}{\rEst{h_{i-1}}} \right), \text{ with } \rEst{h_i} = \rIn{x_{i+1}} - \rIn{x_i} \text{ and } \rEst{M_1} = \rEst{M_N} = 0
\rOut{\hat{f}_j} = \rEst{M_i} \frac{(\rIn{x_{i+1}} - \rIn{q_j})^3}{6 \rEst{h_i}} + \rEst{M_{i+1}} \frac{(\rIn{q_j} - \rIn{x_i})^3}{6 \rEst{h_i}} + \left( \frac{\rIn{f_i}}{\rEst{h_i}} - \frac{\rEst{M_i} \rEst{h_i}}{6} \right) (\rIn{x_{i+1}} - \rIn{q_j}) + \left( \frac{\rIn{f_{i+1}}}{\rEst{h_i}} - \frac{\rEst{M_{i+1}} \rEst{h_i}}{6} \right) (\rIn{q_j} - \rIn{x_i})
i = \rEst{i_j}
```

```jax
def cubic_spline_interpolation(
    positions: Float[Array, "element"],
    values: Float[Array, "element"],
    queries: Float[Array, "query"],
) -> Float[Array, "query"]:
    # hᵢ = x_{i+1} − xᵢ, and the slopes of the chords
    widths = jnp.diff(positions)
    slopes = jnp.diff(values) / widths
    # the tridiagonal system for the inner Mᵢ, with M at both ends 0 (natural)
    diagonal = 2 * (widths[:-1] + widths[1:])
    off = widths[1:-1]
    operator = lx.TridiagonalLinearOperator(diagonal, off, off)
    jumps = 6 * jnp.diff(slopes)
    inner = lx.linear_solve(operator, jumps, lx.Tridiagonal()).value
    second = jnp.concatenate([jnp.zeros(1), inner, jnp.zeros(1)])
    # i_j, the interval of each query, the end intervals carried on beyond the ends
    interval = jnp.clip(jnp.searchsorted(positions, queries) - 1, 0, positions.size - 2)
    width = widths[interval]
    after = positions[interval + 1] - queries
    before = queries - positions[interval]
    # s(q) from the two Mᵢ and the two fᵢ of its interval
    curve = second[interval] * after**3 + second[interval + 1] * before**3
    left = (values[interval] / width - second[interval] * width / 6) * after
    right = (values[interval + 1] / width - second[interval + 1] * width / 6) * before
    estimate = curve / (6 * width) + left + right
    return estimate
```

```rust
fn cubic_spline_interpolation(
    positions: ArrayView1<f64>,
    values: ArrayView1<f64>,
    queries: ArrayView1<f64>,
) -> Array1<f64> {
    let count = positions.len();
    // hᵢ = x_{i+1} − xᵢ, and the slopes of the chords
    let widths: Vec<f64> = (0..count - 1)
        .map(|i| positions[i + 1] - positions[i])
        .collect();
    let slopes: Vec<f64> = (0..count - 1)
        .map(|i| (values[i + 1] - values[i]) / widths[i])
        .collect();
    // the tridiagonal system for the inner Mᵢ by the Thomas algorithm, M at the ends 0
    let inner = count - 2;
    let mut diagonal: Vec<f64> = (0..inner)
        .map(|i| 2.0 * (widths[i] + widths[i + 1]))
        .collect();
    let mut rhs: Vec<f64> = (0..inner)
        .map(|i| 6.0 * (slopes[i + 1] - slopes[i]))
        .collect();
    for i in 1..inner {
        let factor = widths[i] / diagonal[i - 1];
        diagonal[i] -= factor * widths[i];
        rhs[i] -= factor * rhs[i - 1];
    }
    let mut second = vec![0.0; count];
    for i in (0..inner).rev() {
        let next = if i + 1 < inner {
            widths[i + 1] * second[i + 2]
        } else {
            0.0
        };
        second[i + 1] = (rhs[i] - next) / diagonal[i];
    }
    queries.mapv(|query| {
        // i_j, the interval of the query, the end intervals carried on beyond the ends
        let i = positions
            .iter()
            .take(count - 1)
            .rposition(|&x| x <= query)
            .unwrap_or(0);
        let (width, after, before) = (widths[i], positions[i + 1] - query, query - positions[i]);
        // s(q) from the two Mᵢ and the two fᵢ of its interval
        (second[i] * after.powi(3) + second[i + 1] * before.powi(3)) / (6.0 * width)
            + (values[i] / width - second[i] * width / 6.0) * after
            + (values[i + 1] / width - second[i + 1] * width / 6.0) * before
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Holladay (1957), A smoothest curve approximation, Mathematics of Computation 11, 233–243, [doi:10.1090/S0025-5718-1957-0093894-6](https://doi.org/10.1090/S0025-5718-1957-0093894-6)
