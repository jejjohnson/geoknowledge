# methane_from_flooded_rice_fields

Also called: rice paddy emission factor, IPCC Tier 1 rice cultivation.

Taught in: chemistry biology (chapter 16).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The methane a flooded rice field gives off in a season: a daily rate measured on fields kept flooded and given no straw, multiplied by what the farmer does with the water and by what was ploughed in, over the area and the days the crop stands.

## What the name hides

That the daily rate is a mean over field trials, known no better than 0.8 to 1.8 kilograms a hectare, and differs between regions, so one field can be far from it.
That draining a field once or several times through the season lets oxygen in and takes three tenths to nearly a half off, which makes the water the largest thing a farmer can change, and is also what nobody records.
That straw ploughed in just before flooding counts five times what the same straw counts a month earlier, because by then it has rotted in air.
And that a drained field gives off more nitrous oxide, which this says nothing of.

## In maths

```text
E = A t e_0 s_w s_p s_o, with s_o = (1 + sum over k of r_k c_k)^0.59 for the r_k tonnes a hectare of each thing ploughed in, each worth c_k of its weight in fresh straw
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `area` | ({field}) | `ha` |
| input | `days_grown` | ({field}) | `d` |
| input | `water_factor` | ({field}) | `1` |
| input | `before_factor` | ({field}) | `1` |
| input | `ploughed_in` | ({field}, {amendment}) | `t ha-1` |
| input | `baseline` | scalar | `kg ha-1 d-1` |
| input | `worth_in_straw` | ({amendment}) | `1` |
| output | `given_off` | ({field}) | `kg` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gas_a_flooded_field_gives_off` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | derived: one weighted sum over the amendments per field, then a power and five products |
| memory | `n*k` | derived: the table of what was ploughed into each field |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives gas_a_flooded_field_gives_off).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives gas_a_flooded_field_gives_off).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives gas_a_flooded_field_gives_off).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives gas_a_flooded_field_gives_off).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives gas_a_flooded_field_gives_off).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives gas_a_flooded_field_gives_off).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives gas_a_flooded_field_gives_off).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_flooded_field_gives_off).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: admitted. It is in the plan selection chose.
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives gas_a_flooded_field_gives_off).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives gas_a_flooded_field_gives_off).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives gas_a_flooded_field_gives_off).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives gas_a_flooded_field_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_flooded_field_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives gas_a_flooded_field_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives gas_a_flooded_field_gives_off).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives gas_a_flooded_field_gives_off).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives gas_a_flooded_field_gives_off).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives gas_a_flooded_field_gives_off).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives gas_a_flooded_field_gives_off).

## In GeoStack

Searched for and not found.
Searched: grep -rilEw "rice|paddy|paddies" over the same sources returns plumax population/_src/intensity.py, where the word is in the prose of a point process, and rbig _src/densities.py, where Rice is a probability distribution.

## Other notations

```tex
\rEst{s^o_i} = \left( 1 + \sum_k \rIn{R_{ik}} \rPar{c_k} \right)^{0.59}
\rOut{E_i} = \rIn{A_i} \rIn{t_i} \rPar{e_0} \rIn{s^w_i} \rIn{s^p_i} \rEst{s^o_i}
```

```numpy
straw_factor = (1.0 + ploughed_in @ worth_in_straw) ** 0.59
given_off = area * days_grown * baseline * water_factor * before_factor * straw_factor
```

```jax
def methane_from_flooded_rice_fields(
    area: Float[Array, "field"],
    days_grown: Float[Array, "field"],
    water_factor: Float[Array, "field"],
    before_factor: Float[Array, "field"],
    ploughed_in: Float[Array, "field amendment"],
    baseline: Float[Array, ""],
    worth_in_straw: Float[Array, "amendment"],
) -> Float[Array, "field"]:
    # everything ploughed in, as tonnes a hectare of fresh straw
    straw_factor = (1.0 + ploughed_in @ worth_in_straw) ** 0.59
    return area * days_grown * baseline * water_factor * before_factor * straw_factor
```

```rust
fn methane_from_flooded_rice_fields(
    area: ArrayView1<f64>,
    days_grown: ArrayView1<f64>,
    water_factor: ArrayView1<f64>,
    before_factor: ArrayView1<f64>,
    ploughed_in: ArrayView2<f64>,
    baseline: f64,
    worth_in_straw: ArrayView1<f64>,
) -> Array1<f64> {
    // everything ploughed in, as tonnes a hectare of fresh straw
    let straw_factor = ploughed_in.dot(&worth_in_straw).mapv(|s| (1.0 + s).powf(0.59));
    straw_factor * &area * &days_grown * &water_factor * &before_factor * baseline
}
```

## Sources

- Yan, Yagi, Akiyama and Akimoto (2005), Statistical analysis of the major variables controlling methane emission from rice fields, Global Change Biology 11, 1131-1141, [doi:10.1111/j.1365-2486.2005.00976.x](https://doi.org/10.1111/j.1365-2486.2005.00976.x) (the fit to field trials that the factors for water and straw come from)
- Wang, Akiyama, Yagi and Yan (2018), Controlling variables and emission factors of methane from global rice fields, Atmospheric Chemistry and Physics 18, 10419-10431, [doi:10.5194/acp-18-10419-2018](https://doi.org/10.5194/acp-18-10419-2018) (the daily rate and the factors as they stand now)

Last looked up on 2026-12-30.
