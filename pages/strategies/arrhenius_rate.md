# arrhenius_rate

Also called: Arrhenius equation.

Taught in: chemistry biology (chapter 8).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The rate constant of a reaction at a temperature, from the height of its energy barrier: a prefactor times the fraction of collisions energetic enough to cross it.

## What the name hides

That the prefactor and the activation energy are fitted over a range of temperatures and may themselves depend on temperature.
That reactions with a pressure-dependent third body, as many in the atmosphere, need the Troe form instead.

## In maths

```text
k(T) = A exp(−E_a / (R T)), R = 8.314462618 J mol⁻¹ K⁻¹ (exact from the 2019 SI); A and E_a are the entry's settings
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature` | ({sample}) | `K` |
| output | `rate_constant` | ({sample}) | `{rate}` |

Settings: `prefactor` = `1.0`, `activation_energy` = `50000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `rate_constant_at_a_temperature` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`hottest_oven_within_the_browning_limit`](hottest_oven_within_the_browning_limit.md).

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives rate_constant_at_a_temperature).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives rate_constant_at_a_temperature).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives rate_constant_at_a_temperature).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives rate_constant_at_a_temperature).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives rate_constant_at_a_temperature).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives rate_constant_at_a_temperature).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives rate_constant_at_a_temperature).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives rate_constant_at_a_temperature).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives rate_constant_at_a_temperature).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives rate_constant_at_a_temperature).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives rate_constant_at_a_temperature).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives rate_constant_at_a_temperature).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives rate_constant_at_a_temperature).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives rate_constant_at_a_temperature).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives rate_constant_at_a_temperature).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives rate_constant_at_a_temperature).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives rate_constant_at_a_temperature).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives rate_constant_at_a_temperature).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives rate_constant_at_a_temperature).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives rate_constant_at_a_temperature).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives rate_constant_at_a_temperature).

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "arrhenius", "activation_energy" and "rate_constant".
No library has chemical kinetics.

## Other notations

```tex
\rOut{k_i} = \rPar{A} \exp\left(-\frac{\rPar{E_a}}{\rCon{R} \rIn{T_i}}\right)
```

```numpy
rate_constant = prefactor * np.exp(-activation_energy / (8.314462618 * temperature))
```

```jax
def arrhenius_rate(
    temperature: Float[Array, "sample"], *, prefactor: float = 1.0, activation_energy: float = 50000.0
) -> Float[Array, "sample"]:
    # R, the molar gas constant (J mol⁻¹ K⁻¹)
    gas_constant = 8.314462618
    # k = A exp(−E_a / (R T))
    rate_constant = prefactor * jnp.exp(-activation_energy / (gas_constant * temperature))
    return rate_constant
```

```rust
fn arrhenius_rate(temperature: ArrayView1<f64>, prefactor: f64, activation_energy: f64) -> Array1<f64> {
    // R, the molar gas constant (J mol⁻¹ K⁻¹)
    let gas_constant = 8.314462618;
    // k = A exp(−E_a / (R T))
    temperature.mapv(|t| prefactor * (-activation_energy / (gas_constant * t)).exp())
}
```

## Sources

- Atkins and de Paula (2010), Physical Chemistry, 9th ed., Oxford University Press
