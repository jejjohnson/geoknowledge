# elementwise_difference

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Subtract one collection from another, element by element.

## What the name hides

That the two are aligned on the same elements and in the same units.

## In maths

```text
d_i = a_i − b_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `minuend` | ({element}) | `{value}` |
| input | `subtrahend` | ({element}) | `{value}` |
| output | `difference` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `difference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives difference).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives difference).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives difference).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives difference).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives difference).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives difference).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives difference).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives difference).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives difference).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives difference).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives difference).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives difference).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives difference).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives difference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives difference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives difference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives difference).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives difference).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives difference).
- `map_flood_extent`, clause `difference_backscatter`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: admitted. It is in the plan selection chose.
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives difference).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives difference).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives difference).

## In GeoStack

Searched for and not found.
Searched: Not searched for as a function: it is the subtraction of two arrays, which NumPy, JAX and xarray provide and no library of the stack wraps.

## Other notations

```tex
\rOut{d_i} = \rIn{a_i} - \rIn{b_i}
```

```numpy
minuend - subtrahend
```

```jax
def elementwise_difference(
    minuend: Float[Array, "element"], subtrahend: Float[Array, "element"]
) -> Float[Array, "element"]:
    # d_i = a_i − b_i
    difference = minuend - subtrahend
    return difference
```

```rust
fn elementwise_difference(minuend: ArrayView1<f64>, subtrahend: ArrayView1<f64>) -> Array1<f64> {
    // d_i = a_i − b_i
    &minuend - &subtrahend
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

No published source: subtraction is arithmetic.
