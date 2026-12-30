# methane_from_a_wetland

Also called: WetCHARTs, Q10 wetland model, wetland methane emission.

Taught in: chemistry biology (chapter 16).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The methane flooded ground gives off: a share of the carbon that microbes breathe out of the soil, over the part of the ground that is under water, growing by a constant factor for every ten degrees the ground warms.

## What the name hides

That the share is not measured on the ground: it is set so that the whole globe's wetlands add up to a total taken from elsewhere, so it carries that total's error and moves with the factor for warming, and one pair of them may not be mixed with another.
That how much ground is under water is the least known of the inputs, and maps of it disagree widely.
That the factor for warming hides what warmth changes on the way, the microbes that make the gas and those that eat it.
And that plants that pipe the gas up through their stems, and bubbles, are both inside the one share.

## In maths

```text
F = s A R q^(T / 10), with A the share of the ground under water, R the carbon the soil breathes out, T in degrees Celsius, and s the share leaving as methane at nought degrees
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `flooded_share` | ({cell}) | `1` |
| input | `respiration` | ({cell}) | `mg m-2 d-1` |
| input | `temperature` | ({cell}) | `degC` |
| input | `share_as_methane` | scalar | `mg mg-1` |
| input | `warming_factor` | scalar | `1` |
| output | `flux` | ({cell}) | `mg m-2 d-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gas_flooded_ground_gives_off` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a power and three products per cell |
| memory | `n` | derived: one flux per cell |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives gas_flooded_ground_gives_off).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives gas_flooded_ground_gives_off).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives gas_flooded_ground_gives_off).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives gas_flooded_ground_gives_off).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives gas_flooded_ground_gives_off).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives gas_flooded_ground_gives_off).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives gas_flooded_ground_gives_off).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_flooded_ground_gives_off).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives gas_flooded_ground_gives_off).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives gas_flooded_ground_gives_off).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: admitted. It is in the plan selection chose.
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives gas_flooded_ground_gives_off).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives gas_flooded_ground_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_flooded_ground_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives gas_flooded_ground_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives gas_flooded_ground_gives_off).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives gas_flooded_ground_gives_off).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives gas_flooded_ground_gives_off).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives gas_flooded_ground_gives_off).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives gas_flooded_ground_gives_off).

## In GeoStack

Searched for and not found.
Searched: grep -rilEw "wetland|wetcharts|q10" over the same sources returns plumax population/_src/intensity.py, again in prose, and geotoolz packages/geotoolz-ops/src/geoops/mask/_src/operators.py, where wetland is a land-cover class to mask by.
Neither gives off any gas.

## Other notations

```tex
\rOut{F_i} = \rPar{s} \rIn{A_i} \rIn{R_i} \rPar{q}^{\rIn{T_i} / 10}
```

```numpy
warmth = warming_factor ** (temperature / 10.0)
flux = share_as_methane * flooded_share * respiration * warmth
```

```jax
def methane_from_a_wetland(
    flooded_share: Float[Array, "cell"],
    respiration: Float[Array, "cell"],
    temperature: Float[Array, "cell"],
    share_as_methane: Float[Array, ""],
    warming_factor: Float[Array, ""],
) -> Float[Array, "cell"]:
    # q^(T / 10), a constant factor for every ten degrees
    warmth = warming_factor ** (temperature / 10.0)
    return share_as_methane * flooded_share * respiration * warmth
```

```rust
fn methane_from_a_wetland(
    flooded_share: ArrayView1<f64>,
    respiration: ArrayView1<f64>,
    temperature: ArrayView1<f64>,
    share_as_methane: f64,
    warming_factor: f64,
) -> Array1<f64> {
    Zip::from(&flooded_share)
        .and(&respiration)
        .and(&temperature)
        // q^(T / 10), a constant factor for every ten degrees
        .map_collect(|&a, &r, &t| share_as_methane * a * r * warming_factor.powf(t / 10.0))
}
```

## Sources

- Bloom, Bowman, Lee, Turner, Schroeder, Worden, Weidner, McDonald and Jacob (2017), A global wetland methane emissions and uncertainty dataset for atmospheric chemical transport models (WetCHARTs version 1.0), Geoscientific Model Development 10, 2141-2156, [doi:10.5194/gmd-10-2141-2017](https://doi.org/10.5194/gmd-10-2141-2017) (equation 1, the factors for warming of 1, 2 and 3, and the share set by the global total)

Last looked up on 2026-12-30.
