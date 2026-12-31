# methane_from_what_a_herd_eats

Also called: enteric fermentation, Tier 2 enteric methane, methane yield.

Taught in: chemistry biology (chapter 16).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The methane a herd of ruminants gives off, from what its animals eat: a share of the energy they take in leaves as methane, and that share of energy divided by the energy a unit of methane carries is the mass they give off.

## What the name hides

That the share lost as methane is a fit to chambers and tracers, about six and a half parts in a hundred for a dairy cow and lower on grain, and that it moves with the feed, the intake and any additive.
That the animals are taken as alike: one number for the energy eaten stands for a herd whose animals differ by lactation and size.
And that this is what leaves the animals, not what leaves the farm: the manure that follows them gives off methane of its own, often more than the animals, and this says nothing of it.

## In maths

```text
Q = N G f / e, with N animals each taking in energy G a day, losing the share f of it as methane, and e the energy a unit of methane carries
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `animals` | ({herd}) | `1` |
| input | `energy_eaten` | ({herd}) | `{energy} {time}-1` |
| input | `share_lost` | scalar | `1` |
| input | `energy_per_mass` | scalar | `{energy} {mass}-1` |
| output | `given_off` | ({herd}) | `{mass} {time}-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gas_a_herd_gives_off` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: two products and a division per herd |
| memory | `n` | derived: one answer per herd |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives gas_a_herd_gives_off).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives gas_a_herd_gives_off).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives gas_a_herd_gives_off).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives gas_a_herd_gives_off).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives gas_a_herd_gives_off).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives gas_a_herd_gives_off).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives gas_a_herd_gives_off).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_herd_gives_off).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives gas_a_herd_gives_off).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: admitted. It is in the plan selection chose.
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives gas_a_herd_gives_off).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives gas_a_herd_gives_off).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives gas_a_herd_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_herd_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives gas_a_herd_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives gas_a_herd_gives_off).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives gas_a_herd_gives_off).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives gas_a_herd_gives_off).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives gas_a_herd_gives_off).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives gas_a_herd_gives_off).

## In GeoStack

Searched for and not found.
Searched: the same two greps over every /home/user/*/src/.
Nothing turns an animal's energy intake into gas; geobench's kb/backends/libraries/emissions.py is a plume detector's runner over a scenario, not a source model.

## Other notations

```tex
\rOut{Q_j} = \frac{\rIn{N_j} \rIn{G_j} \rPar{f}}{\rPar{e}}
```

```numpy
given_off = animals * energy_eaten * share_lost / energy_per_mass
```

```jax
def methane_from_what_a_herd_eats(
    animals: Float[Array, "herd"],
    energy_eaten: Float[Array, "herd"],
    share_lost: Float[Array, ""],
    energy_per_mass: Float[Array, ""],
) -> Float[Array, "herd"]:
    # the share of the intake that leaves as methane, as a mass
    return animals * energy_eaten * share_lost / energy_per_mass
```

```rust
fn methane_from_what_a_herd_eats(
    animals: ArrayView1<f64>,
    energy_eaten: ArrayView1<f64>,
    share_lost: f64,
    energy_per_mass: f64,
) -> Array1<f64> {
    // the share of the intake that leaves as methane, as a mass
    Zip::from(&animals)
        .and(&energy_eaten)
        .map_collect(|&n, &g| n * g * share_lost / energy_per_mass)
}
```

## Sources

- Johnson and Johnson (1995), Methane emissions from cattle, Journal of Animal Science 73, 2483-2492, [doi:10.2527/1995.7382483x](https://doi.org/10.2527/1995.7382483x) (the share of the intake lost as methane, and the energy a kilogram of methane carries)
- Niu, Kebreab, Hristov, Oh, Arndt, Bannink and others (2018), Prediction of enteric methane production, yield, and intensity in dairy cattle using an intercontinental database, Global Change Biology 24, 3368-3389, [doi:10.1111/gcb.14094](https://doi.org/10.1111/gcb.14094) (that intake is the one predictor that holds across herds and continents)
