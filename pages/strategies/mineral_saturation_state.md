# mineral_saturation_state

Also called: omega aragonite, aragonite saturation state, calcite saturation state, saturation index.

Taught in: chemistry biology (chapter 5).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How far a water is from dissolving a carbonate mineral: the calcium it holds times the carbonate its carbon leaves at this acidity, divided by the product of the two at which the mineral neither grows nor dissolves.

## What the name hides

That above one the mineral can last, not that it will form: sea water stands several times over the line and drops no crystals by itself, because nothing starts them.
That the product belongs to one mineral in water of one temperature, saltiness and pressure: aragonite, the corals' form, dissolves half as easily again as calcite, and either dissolves more easily the deeper it sinks, so a number for the surface says nothing of the sea floor.
And that an animal builds in a fluid of its own, which it makes less acid at a cost, so many slow down well above one and some manage below it.

## In maths

```text
c = C k1 k2 / (h^2 + k1 h + k1 k2) is the carbonate, and Omega = Ca c / Ksp
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `dissolved_carbon` | ({sample}) | `mol kg-1` |
| input | `acidity` | ({sample}) | `mol kg-1` |
| input | `calcium` | scalar | `mol kg-1` |
| input | `first_constant` | scalar | `mol kg-1` |
| input | `second_constant` | scalar | `mol kg-1` |
| input | `solubility_product` | scalar | `mol2 kg-2` |
| output | `saturation` | ({sample}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `saturation_with_a_mineral` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a quadratic, a division and two products per sample |
| memory | `n` | derived: one ratio per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: admitted. It is in the plan selection chose.
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives saturation_with_a_mineral).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives saturation_with_a_mineral).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives saturation_with_a_mineral).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives saturation_with_a_mineral).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives saturation_with_a_mineral).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives saturation_with_a_mineral).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives saturation_with_a_mineral).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives saturation_with_a_mineral).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives saturation_with_a_mineral).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives saturation_with_a_mineral).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives saturation_with_a_mineral).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives saturation_with_a_mineral).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives saturation_with_a_mineral).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives saturation_with_a_mineral).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives saturation_with_a_mineral).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives saturation_with_a_mineral).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives saturation_with_a_mineral).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives saturation_with_a_mineral).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives saturation_with_a_mineral).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives saturation_with_a_mineral).

## In GeoStack

Searched for and not found.
Searched: grep -rilEw "aragonite|calcite|solubility_product|saturation_state" --include=*.py over every /home/user/*/src/ and /home/user/*/packages/*/src/ of the libraries cloned here returns nothing.

## Other notations

```tex
\rEst{c_n} = \rIn{C_n} \frac{\rPar{k_1} \rPar{k_2}}{\rIn{h_n}^2 + \rPar{k_1} \rIn{h_n} + \rPar{k_1} \rPar{k_2}}
\rOut{\Omega_n} = \frac{\rPar{Ca} \rEst{c_n}}{\rPar{K_{sp}}}
```

```numpy
both = first_constant * second_constant
carbonate = dissolved_carbon * both / (acidity**2 + first_constant * acidity + both)
saturation = calcium * carbonate / solubility_product
```

```jax
def mineral_saturation_state(
    dissolved_carbon: Float[Array, "sample"],
    acidity: Float[Array, "sample"],
    calcium: Float[Array, ""],
    first_constant: Float[Array, ""],
    second_constant: Float[Array, ""],
    solubility_product: Float[Array, ""],
) -> Float[Array, "sample"]:
    # divided through by k₁k₂, whose squares are too small for single precision
    given_up = 1.0 + acidity / second_constant * (1.0 + acidity / first_constant)
    carbonate = dissolved_carbon / given_up
    # Ω = Ca c / Ksp
    return calcium * (carbonate / solubility_product)
```

```rust
fn mineral_saturation_state(
    dissolved_carbon: ArrayView1<f64>,
    acidity: ArrayView1<f64>,
    calcium: f64,
    first_constant: f64,
    second_constant: f64,
    solubility_product: f64,
) -> Array1<f64> {
    let both = first_constant * second_constant;
    Zip::from(&dissolved_carbon)
        .and(&acidity)
        .map_collect(|&c, &h| {
            let carbonate = c * both / (h * h + first_constant * h + both);
            // Ω = Ca c / Ksp
            calcium * carbonate / solubility_product
        })
}
```

## Sources

- Mucci (1983), The solubility of calcite and aragonite in seawater at various salinities, temperatures, and one atmosphere total pressure, American Journal of Science 283, 780-799, [doi:10.2475/ajs.283.7.780](https://doi.org/10.2475/ajs.283.7.780) (the solubility products, and that aragonite's is half as large again as calcite's)
- Feely, Sabine, Lee, Berelson, Kleypas, Fabry and Millero (2004), Impact of anthropogenic CO2 on the CaCO3 system in the oceans, Science 305, 362-366, [doi:10.1126/science.1097329](https://doi.org/10.1126/science.1097329) (the saturation state as the measure of what shells and reefs can last in)

Last looked up on 2026-12-30.
