# sharpness_ratio

Also called: front sharpness, gradient ratio, share of the true slope.

Lives: in memory.

Sits at: evaluation quantity (evaluation stack, spec tier), step statistic.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How steep a predicted front is beside the true one: the slope that only one cell in ten exceeds in the predicted maps, over the same slope in the true maps. 1 is right, 0.7 means the forecast kept 70 % of the slope, and more than 1 means too rough.

## What the name hides

That it can't tell you where the front is: a front as sharp as the true one and 80 km away scores 1.
That noise is steep too, so a rough map can score 1 for the wrong reason.
And that the truth sets the scale: held against a satellite product that is itself smooth, 1 means as sharp as the product and not as sharp as the sea.

## In maths

```text
r = Q_q(|∇x̂|) / Q_q(|∇y|), Q_q the q-quantile over every cell and day, with q = 0.9
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `{value}` |
| output | `ratio` | scalar | `1` |

Settings: `quantile` = `0.9`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_the_true_slope` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T*n*log2(T*n)` | derived: two sorts of the T n slopes, which cost more than taking the slopes |
| memory | `4*T*n` | derived: the two sets of maps and the slopes of each |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_temperature_forecast_v1` | real truth | sharpness_ratio | share of the true slope kept 0.70, its rival 1.00 (baseline); 0.70, its rival 0.70 (against_a_fading_departure); 0.81, its rival 1.00 (one_day_ahead); 0.87, its rival 1.00 (three_months_to_learn_from); 0.67, its rival 0.70 (ten_patterns); 0.72, its rival 0.70 (sixty_patterns) | `evidence/geobench/diagnostics/gulf_stream_temperature_forecast_v1.json` |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives share_of_the_true_slope).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives share_of_the_true_slope).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives share_of_the_true_slope).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives share_of_the_true_slope).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives share_of_the_true_slope).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: admitted. It is in the plan selection chose.
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives share_of_the_true_slope).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives share_of_the_true_slope).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives share_of_the_true_slope).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives share_of_the_true_slope).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives share_of_the_true_slope).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives share_of_the_true_slope).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives share_of_the_true_slope).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives share_of_the_true_slope).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives share_of_the_true_slope).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives share_of_the_true_slope).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives share_of_the_true_slope).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives share_of_the_true_slope).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives share_of_the_true_slope).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives share_of_the_true_slope).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives share_of_the_true_slope).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives share_of_the_true_slope).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives share_of_the_true_slope).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives share_of_the_true_slope).

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack 15a49f3, for "sharpness", "gradient_ratio" and "front_position". diagnostix's gradient_difference is the error of the slopes cell by cell, which punishes a displaced front twice.
The two quantiles are in geobench (src/geobench/scores/fronts.py, sharpness_ratio), which is not a library.

## Other notations

```tex
\rOut{r} = \frac{Q_q(\vert \nabla \rIn{\mat{X}} \vert)}{Q_q(\vert \nabla \rIn{\mat{Y}} \vert)}, \ Q_q \text{ the } \rPar{q} \text{-quantile over every cell and day}
```

```numpy
ratio = np.quantile(np.hypot(*np.gradient(predicted, *cell_km, axis=(1, 2))), 0.9) / np.quantile(np.hypot(*np.gradient(observed, *cell_km, axis=(1, 2))), 0.9)
```

```jax
def sharpness_ratio(
    predicted: Float[Array, "time cell"],
    observed: Float[Array, "time cell"],
    *,
    shape: tuple[int, int],
    cell_km: tuple[float, float],
    quantile: float = 0.9,
) -> Float[Array, ""]:
    def steep(maps):
        # Q_q(|∇y|), over every cell and day
        north, east = jnp.gradient(maps.reshape(-1, *shape), *cell_km, axis=(1, 2))
        return jnp.quantile(jnp.hypot(north, east), quantile)

    # r = Q_q(|∇x̂|) / Q_q(|∇y|)
    ratio = steep(predicted) / steep(observed)
    return ratio
```

```rust
fn sharpness_ratio(
    predicted: ArrayView2<f64>,
    observed: ArrayView2<f64>,
    shape: (usize, usize),
    cell_km: (f64, f64),
    quantile: f64,
) -> f64 {
    // |∇y| of one map, by centred differences, one-sided at the edges
    let (rows, columns) = shape;
    let slopes = |map: ArrayView1<f64>| -> Vec<f64> {
        let at = |r: usize, c: usize| map[r * columns + c];
        let mut found = Vec::with_capacity(rows * columns);
        for r in 0..rows {
            for c in 0..columns {
                let (south, north) = (r.saturating_sub(1), (r + 1).min(rows - 1));
                let (west, east) = (c.saturating_sub(1), (c + 1).min(columns - 1));
                let along_y = (at(north, c) - at(south, c)) / ((north - south) as f64 * cell_km.0);
                let along_x = (at(r, east) - at(r, west)) / ((east - west) as f64 * cell_km.1);
                found.push(along_y.hypot(along_x));
            }
        }
        found
    };
    // Q_q(|∇y|), over every cell and day, between the two nearest ranks
    let steep = |maps: ArrayView2<f64>| -> f64 {
        let mut all: Vec<f64> = maps.rows().into_iter().flat_map(slopes).collect();
        all.sort_by(f64::total_cmp);
        let rank = quantile * (all.len() - 1) as f64;
        let below = all[rank.floor() as usize];
        below + rank.fract() * (all[rank.ceil() as usize] - below)
    };
    // r = Q_q(|∇x̂|) / Q_q(|∇y|)
    steep(predicted) / steep(observed)
}
```

## Principles it rests on

- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Ebert-Uphoff et al. (2025), Measuring Sharpness of AI-Generated Meteorological Imagery, Artificial Intelligence for the Earth Systems 4, e240083, [doi:10.1175/AIES-D-24-0083.1](https://doi.org/10.1175/AIES-D-24-0083.1) (a review of sharpness measures for predicted weather maps; the ratio of two 90th-percentile slopes is this project's own choice)
