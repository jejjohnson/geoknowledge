# elementwise_ratio

Also called: scaled variable.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Divide one collection by another, element by element, to get the ratio an outcome depends on.

## What the name hides

That the two are aligned on the same elements, and that the denominator is never near zero: a calm day with almost no wind sends the ratio to infinity.

## In maths

```text
r_i = a_i / b_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `numerator` | ({element}) | `{top}` |
| input | `denominator` | ({element}) | `{bottom}` |
| output | `ratio` | ({element}) | `{top} / ({bottom})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `ratio` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives ratio).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives ratio).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: admitted. It is in the plan selection chose.
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives ratio).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives ratio).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives ratio).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives ratio).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives ratio).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives ratio).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives ratio).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives ratio).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives ratio).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: admitted. It is in the plan selection chose.
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives ratio).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives ratio).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives ratio).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives ratio).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives ratio).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives ratio).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives ratio).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives ratio).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives ratio).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives ratio).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives ratio).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`log_flux_wind_ratio`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L154) in `src/plumax/population/_src/pod.py`

How the code differs from this entry:
It returns the logarithm of the rate over the wind, the predictor of the detection models, not the ratio itself.

## Other notations

```tex
\rOut{r_i} = \rIn{a_i} / \rIn{b_i}
```

```numpy
ratio = numerator / denominator
```

```jax
def elementwise_ratio(
    numerator: Float[Array, "element"], denominator: Float[Array, "element"]
) -> Float[Array, "element"]:
    # r_i = a_i / b_i
    ratio = numerator / denominator
    return ratio
```

```rust
fn elementwise_ratio(numerator: ArrayView1<f64>, denominator: ArrayView1<f64>) -> Array1<f64> {
    // r_i = a_i / b_i
    &numerator / &denominator
}
```

## Principles it rests on

- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

No published source: division is arithmetic.
