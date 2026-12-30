# structural_similarity_index

Also called: SSIM.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How alike two maps are in local mean, local contrast and local pattern, compared in a sliding window and averaged over the map, one number per map from −1 to 1.

## What the name hides

The window, which sets the scale the patterns are compared at, and the constants that keep it finite in flat regions, which depend on the range of the data.
That it was built for images seen by an eye, not for a physical field: it has no units, weighs every window alike, and needs the gaps filled or masked first.

## In maths

```text
SSIM(x, y) = (2 μ_x μ_y + c₁)(2 σ_xy + c₂) / ((μ_x² + μ_y² + c₁)(σ_x² + σ_y² + c₂)) in every w × w window wholly inside the map, means and (co)variances of the window with w² − 1, c₁ = (0.01 R)², c₂ = (0.03 R)², R the observed map's range; the score of a day the mean over its windows (as scikit-image)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `{value}` |
| output | `score` | (time) | `1` |

Settings: `window` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `pattern_similarity` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*n*w**2` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives pattern_similarity).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives pattern_similarity).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives pattern_similarity).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives pattern_similarity).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives pattern_similarity).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives pattern_similarity).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives pattern_similarity).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives pattern_similarity).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives pattern_similarity).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives pattern_similarity).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives pattern_similarity).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives pattern_similarity).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives pattern_similarity).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives pattern_similarity).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives pattern_similarity).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives pattern_similarity).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives pattern_similarity).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives pattern_similarity).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives pattern_similarity).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives pattern_similarity).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives pattern_similarity).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives pattern_similarity).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives pattern_similarity).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ssim`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/structural.py#L55) in `packages/xrtoolz-ops/src/xrops/metrics/_src/structural.py`

How the code differs from this entry:
Calls scikit-image's structural_similarity on each slice over the named image dims; the window is scikit-image's default unless given.

## Other notations

```tex
\text{SSIM} = \frac{(2 \rEst{\mu_x} \mu_y + c_1)(2 \rEst{\sigma_{xy}} + c_2)}{(\rEst{\mu_x}^2 + \mu_y^2 + c_1)(\sigma_x^2 + \sigma_y^2 + c_2)}, \ c_1 = (0.01 \rEst{R})^2, \ c_2 = (0.03 \rEst{R})^2, \text{ in each } \rPar{w} \times \rPar{w} \text{ window of } \rIn{\mat{X}} \text{ and } \rIn{\mat{Y}}
\rOut{s_t} = \text{the mean SSIM over the windows of day } t
```

```numpy
score = np.array([skimage.metrics.structural_similarity(p, o, win_size=7, data_range=np.ptp(o)) for p, o in zip(predicted, observed)])
```

```jax
def structural_similarity_index(
    predicted: Float[Array, "time cell"], observed: Float[Array, "time cell"], *, shape: tuple[int, int], window: int = 7
) -> Float[Array, "time"]:
    def day(x, y):
        x = einx.rearrange("(row column) -> row column", x, row=shape[0])
        y = einx.rearrange("(row column) -> row column", y, row=shape[0])

        def mean(field):
            # the mean of every w × w window wholly inside the map
            total = jax.lax.reduce_window(field, 0.0, jax.lax.add, (window, window), (1, 1), "VALID")
            return total / window**2

        # μ_x, μ_y, and the (co)variances with w² − 1
        mu_x, mu_y = mean(x), mean(y)
        unbiased = window**2 / (window**2 - 1)
        var_x = unbiased * (mean(x * x) - mu_x**2)
        var_y = unbiased * (mean(y * y) - mu_y**2)
        cov = unbiased * (mean(x * y) - mu_x * mu_y)
        # c₁ = (0.01 R)², c₂ = (0.03 R)², R the observed map's range
        spread = jnp.max(y) - jnp.min(y)
        c1, c2 = (0.01 * spread) ** 2, (0.03 * spread) ** 2
        ssim = (2 * mu_x * mu_y + c1) * (2 * cov + c2) / ((mu_x**2 + mu_y**2 + c1) * (var_x + var_y + c2))
        # s_t, the mean over the windows
        return jnp.mean(ssim)

    score = jax.vmap(day)(predicted, observed)
    return score
```

```rust
fn structural_similarity_index(
    predicted: ArrayView2<f64>,
    observed: ArrayView2<f64>,
    shape: (usize, usize),
    window: usize,
) -> Array1<f64> {
    let (rows, columns) = shape;
    let area = (window * window) as f64;
    Array1::from_shape_fn(predicted.nrows(), |t| {
        let (x, y) = (predicted.row(t), observed.row(t));
        // c₁ = (0.01 R)², c₂ = (0.03 R)², R the observed map's range
        let spread = y.fold(f64::NEG_INFINITY, |a, &b| a.max(b)) - y.fold(f64::INFINITY, |a, &b| a.min(b));
        let (c1, c2) = ((0.01 * spread).powi(2), (0.03 * spread).powi(2));
        let mut total = 0.0;
        for r in 0..=rows - window {
            for c in 0..=columns - window {
                // μ_x, μ_y, and the (co)variances with w² − 1, in the window at (r, c)
                let (mut sx, mut sy, mut sxx, mut syy, mut sxy) = (0.0, 0.0, 0.0, 0.0, 0.0);
                for i in r..r + window {
                    for j in c..c + window {
                        let (a, b) = (x[i * columns + j], y[i * columns + j]);
                        sx += a;
                        sy += b;
                        sxx += a * a;
                        syy += b * b;
                        sxy += a * b;
                    }
                }
                let (mx, my) = (sx / area, sy / area);
                let unbiased = area / (area - 1.0);
                let vx = unbiased * (sxx / area - mx * mx);
                let vy = unbiased * (syy / area - my * my);
                let cov = unbiased * (sxy / area - mx * my);
                total += (2.0 * mx * my + c1) * (2.0 * cov + c2) / ((mx * mx + my * my + c1) * (vx + vy + c2));
            }
        }
        // s_t, the mean over the windows
        total / ((rows - window + 1) * (columns - window + 1)) as f64
    })
}
```

## Principles it rests on

- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Wang et al. (2004), IEEE Trans. Image Process. 13, 600–612, [doi:10.1109/TIP.2003.819861](https://doi.org/10.1109/TIP.2003.819861)
- Alvera-Azcárate et al. (2026), EGUsphere, [doi:10.5194/egusphere-2026-7469](https://doi.org/10.5194/egusphere-2026-7469)
