# spread_skill_ratio

Also called: spread–error ratio, dispersion ratio.

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step calibration.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The spread of an ensemble over the error of its mean, both as root mean squares over many cases, corrected for the size of the ensemble so that a reliable one scores 1.

## What the name hides

That it is an average: an ensemble too wide in calm water and too narrow at the fronts can score 1.
That the reference has errors of its own, which add to the error and make an honest ensemble look under-dispersed unless they are added to the spread.

## In maths

```text
SSR = √((E + 1)/E) · √(mean_i s_i²) / √(mean_i (x̄_i − y_i)²), s_i² the members' variance with E − 1, x̄_i their mean
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | ({element}, member) | `{value}` |
| input | `observed` | ({element}) | `{value}` |
| output | `ratio` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `spread_matches_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives spread_matches_error).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives spread_matches_error).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives spread_matches_error).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives spread_matches_error).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives spread_matches_error).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives spread_matches_error).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives spread_matches_error).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives spread_matches_error).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives spread_matches_error).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives spread_matches_error).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives spread_matches_error).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives spread_matches_error).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives spread_matches_error).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives spread_matches_error).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives spread_matches_error).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives spread_matches_error).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives spread_matches_error).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives spread_matches_error).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives spread_matches_error).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives spread_matches_error).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives spread_matches_error).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives spread_matches_error).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: admitted. It is in the plan selection chose.
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives spread_matches_error).

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`spread_skill_ratio`](https://github.com/jejjohnson/filterax/blob/306fc9279ef9a5e99de9ad739611e611b8d8b3cd/src/filterax/_diagnostics.py#L215) in `src/filterax/_diagnostics.py`

**jejjohnson/geotoolz** (GeoStack), read.
- [`spread_skill_ratio`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py#L82) in `packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py`

## Other notations

```tex
\rEst{\bar{x}_i} = \frac{1}{E} \sum_e \rIn{x_i^{(e)}}, \ \rEst{s_i^2} = \frac{1}{E - 1} \sum_e (\rIn{x_i^{(e)}} - \rEst{\bar{x}_i})^2
\rOut{SSR} = \sqrt{\frac{E + 1}{E}} \frac{\sqrt{\frac{1}{n} \sum_i \rEst{s_i^2}}}{\sqrt{\frac{1}{n} \sum_i (\rEst{\bar{x}_i} - \rIn{y_i})^2}}
```

```numpy
ratio = np.sqrt((k + 1) / k) * np.sqrt(members.var(1, ddof=1).mean()) / np.sqrt(((members.mean(1) - observed) ** 2).mean())
```

```jax
def spread_skill_ratio(members: Float[Array, "element member"], observed: Float[Array, "element"]) -> Float[Array, ""]:
    size = members.shape[1]
    # x̄_i and s_i², with E − 1
    mean = einx.mean("element [member]", members)
    anomaly = einx.subtract("element member, element -> element member", members, mean)
    variance = einx.sum("element [member]", anomaly**2) / (size - 1)
    # SSR = √((E + 1)/E) √(mean s²) / √(mean (x̄ − y)²)
    spread = jnp.sqrt(jnp.mean(variance))
    error = jnp.sqrt(jnp.mean((mean - observed) ** 2))
    ratio = jnp.sqrt((size + 1) / size) * spread / error
    return ratio
```

```rust
fn spread_skill_ratio(members: ArrayView2<f64>, observed: ArrayView1<f64>) -> f64 {
    let size = members.ncols() as f64;
    // x̄_i and s_i², with E − 1
    let mean = members.mean_axis(Axis(1)).unwrap();
    let variance = members.var_axis(Axis(1), 1.0);
    // SSR = √((E + 1)/E) √(mean s²) / √(mean (x̄ − y)²)
    let error = (&mean - &observed).mapv(|d| d * d).mean().unwrap();
    ((size + 1.0) / size).sqrt() * variance.mean().unwrap().sqrt() / error.sqrt()
}
```

## Principles it rests on

- `under_dispersion`: An ensemble that leaves out sources of error spreads less than its error, so intervals read from it are too narrow.

## Sources

- Fortin et al. (2014), J. Hydrometeorol. 15, 1708–1713, [doi:10.1175/jhm-d-14-0008.1](https://doi.org/10.1175/jhm-d-14-0008.1)
- Alvera-Azcárate et al. (2026), EGUsphere, [doi:10.5194/egusphere-2026-7469](https://doi.org/10.5194/egusphere-2026-7469)
