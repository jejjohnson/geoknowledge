# eof_reconstruction

Also called: DINEOF, data interpolating empirical orthogonal functions.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out.

## What the name hides

That a few patterns hold most of the variation, so small features that no pattern carries are smoothed away.
The number of patterns, chosen by cross-validation, which is only as good as the held-out values are like the gaps.
A stack with gaps that last the whole record at some cells has nothing to fill them from.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
X⁽⁰⁾ = M ⊙ X, the gaps at zero (the values are anomalies);  X⁽ᵏ⁺¹⁾ = M ⊙ X + (1 − M) ⊙ U_r S_r V_rᵀ, U_r S_r V_rᵀ the rank-r SVD of X⁽ᵏ⁾, for K iterations
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `1` |
| output | `filled` | (time, cell) | `{value}` |

Settings: `max_modes` = `20`, `tolerance` = `0.001`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*r*T*N` | illustrative |
| memory | `2*T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_cloud_gaps_v1` | real truth | eof_reconstruction | skill -1.21 (baseline), -0.86 (along_the_front), -1.21 (slope_of_the_front), -6.94 (hidden_two_days_at_most), -0.88 (hidden_ten_days_or_more), -0.84 (one_pattern), -0.47 (season_taken_out), -0.69 (days_with_something_to_see), -0.65 (satellite_readings) | `evidence/geobench/gulf_stream_cloud_gaps_v1.json` |
| `height_helped_by_temperature_v1` | real truth | eof_reconstruction | skill 0.02 (baseline), 0.01 (temperature_of_another_day), 0.00 (temperature_counts_a_third), 0.00 (july_to_september), -0.87 (against_a_line_in_time), -0.32 (holes_of_sixty_days), 0.01 (against_the_temperature_of_another_day), -0.17 (patterns_chosen_on_the_day_before) | `evidence/geobench/height_helped_by_temperature_v1.json` |

## Where it is used

A step of [`cloud_shaped_holdout`](cloud_shaped_holdout.md), [`random_holdout`](random_holdout.md).

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_estimate).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: admitted. It is in the plan selection chose.
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: admitted. It is in the plan selection chose.
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_estimate).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_estimate).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: admitted. It is in the plan selection chose.
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives best_estimate).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives best_estimate).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: wrong answer (asked for calibrated_interval; it gives best_estimate).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`eof`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L10) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`
- [`eof_reconstruct`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L118) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`

How the code differs from this entry:
A decomposition and a reconstruction of a field, which are the steps of DINEOF, without the loop that fills the gaps and the choice of the number of modes by held-out values.

## Other notations

```tex
\rEst{\mat{X}^{(0)}} = \rIn{\mat{M}} \odot \rIn{\mat{X}}, \text{ the gaps at zero}
\rEst{\mat{U}_r \mat{S}_r \mat{V}_r^\top} = \text{the rank-} \rPar{r} \text{ SVD of } \rEst{\mat{X}^{(k)}}
\rEst{\mat{X}^{(k+1)}} = \rIn{\mat{M}} \odot \rIn{\mat{X}} + (1 - \rIn{\mat{M}}) \odot \rEst{\mat{U}_r \mat{S}_r \mat{V}_r^\top}, \text{ and } \rOut{\hat{\mat{X}}} = \rEst{\mat{X}^{(K)}} \text{ for } K = \rPar{K}
```

```numpy
u, s, vt = np.linalg.svd(filled, full_matrices=False)
filled = np.where(observed, values, (u[:, :r] * s[:r]) @ vt[:r])
```

```jax
def eof_reconstruction(
    values: Float[Array, "time cell"],
    observed: Bool[Array, "time cell"],
    *,
    rank: int,
    iterations: int,
) -> Float[Array, "time cell"]:
    # X⁽⁰⁾ = M ⊙ X: the gaps start at zero, the mean of anomalies
    start = jnp.where(observed, values, 0.0)

    def refill(_, current):
        # U_r S_r V_rᵀ, the rank-r SVD of X⁽ᵏ⁾
        left, stretch, right = jnp.linalg.svd(current, full_matrices=False)
        scaled = einx.multiply("time r, r -> time r", left[:, :rank], stretch[:rank])
        truncated = einx.dot("time r, r cell -> time cell", scaled, right[:rank])
        # X⁽ᵏ⁺¹⁾ = M ⊙ X + (1 − M) ⊙ U_r S_r V_rᵀ
        return jnp.where(observed, values, truncated)

    filled = jax.lax.fori_loop(0, iterations, refill, start)
    return filled
```

```rust
fn eof_reconstruction(
    values: ArrayView2<f64>,
    observed: ArrayView2<bool>,
    rank: usize,
    iterations: usize,
) -> Array2<f64> {
    // X⁽⁰⁾ = M ⊙ X: the gaps start at zero, the mean of anomalies
    let mut filled =
        Array2::from_shape_fn(
            values.dim(),
            |at| if observed[at] { values[at] } else { 0.0 },
        );
    for _ in 0..iterations {
        // U_r S_r V_rᵀ, the rank-r SVD of X⁽ᵏ⁾
        let (left, stretch, right) = filled.svd(true, true).unwrap();
        let (left, right) = (left.unwrap(), right.unwrap());
        let scaled =
            Array2::from_shape_fn((values.nrows(), rank), |(t, r)| left[[t, r]] * stretch[r]);
        let truncated = scaled.dot(&right.slice(s![..rank, ..]));
        // X⁽ᵏ⁺¹⁾ = M ⊙ X + (1 − M) ⊙ U_r S_r V_rᵀ
        filled = Array2::from_shape_fn(values.dim(), |at| {
            if observed[at] {
                values[at]
            } else {
                truncated[at]
            }
        });
    }
    filled
}
```

## Principles it rests on

- `missing_not_at_random`: When whether a value is missing depends on the value itself or on what causes it, the observed values are not a sample of the missing ones, and errors measured where data exist understate those where they do not.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Beckers and Rixen (2003), J. Atmos. Oceanic Technol. 20(12), 1839–1856, [doi:10.1175/1520-0426(2003)020<1839:ECADFF>2.0.CO;2](https://doi.org/10.1175/1520-0426%282003%29020%3C1839%3AECADFF%3E2.0.CO%3B2)
