# carbon_sinking_out_of_the_lit_column

Also called: particle export ratio, pe-ratio, export production, biological pump.

Taught in: chemistry biology (chapter 21).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The carbon that sinks out of the lit water in a day, from what the water fixes, how warm it is and how deep the light reaches: cold, fast-growing water lets go of up to half of what it makes, and warm, slow water keeps nearly all of it going round.

## What the name hides

That the share is a line drawn through the stations where export and production were both measured, and single stations lie well off it.
That what sinks today was made days or weeks ago, so a bloom at its peak has not let go yet and a bloom that is over is still letting go.
That only sinking particles are counted: what animals carry down at night and what the water itself carries down as it mixes are left out, and in some seas are as large.
And that production is read here in millimoles, as the line was fitted, so the milligrams are divided by carbon's own mass.

## In maths

```text
e = -0.0101 T + 0.0582 ln(P / (12.011 Z)) + 0.419, held between 0.04 and 0.72, and the carbon that sinks is X = e P
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `production` | ({sample}) | `mg m-2 d-1` |
| input | `temperature` | ({sample}) | `degC` |
| input | `lit_depth` | ({sample}) | `m` |
| output | `export` | ({sample}) | `mg m-2 d-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `carbon_leaving_the_lit_column` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a logarithm, a line and a product per sample |
| memory | `n` | derived: one share per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives carbon_leaving_the_lit_column).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives carbon_leaving_the_lit_column).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives carbon_leaving_the_lit_column).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives carbon_leaving_the_lit_column).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives carbon_leaving_the_lit_column).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives carbon_leaving_the_lit_column).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_leaving_the_lit_column).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives carbon_leaving_the_lit_column).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_leaving_the_lit_column). It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: admitted. It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives carbon_leaving_the_lit_column). It is in the plan selection chose.
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives carbon_leaving_the_lit_column).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives carbon_leaving_the_lit_column).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives carbon_leaving_the_lit_column).

## In GeoStack

Searched for and not found.
Searched: grep -rilEw "export_ratio|pe_ratio|export_production|particle_flux|martin_curve|sinking" over the same sources returns one file, plumax gauss_plume/_src/plume_rise.py, where what sinks is a heavy plume.

## Other notations

```tex
\rEst{v_n} = \max \left( \frac{\rIn{P_n}}{12.011 \rIn{Z_n}}, 10^{-6} \right)
\rEst{e_n} = \min \left( \max \left( -0.0101 \rIn{T_n} + 0.0582 \ln \rEst{v_n} + 0.419, 0.04 \right), 0.72 \right)
\rOut{X_n} = \rEst{e_n} \rIn{P_n}
```

```numpy
# mg of carbon a square metre to mmol a cubic metre, as the line was fitted
per_volume = np.maximum(production / (12.011 * lit_depth), 1e-6)
share = -0.0101 * temperature + 0.0582 * np.log(per_volume) + 0.419
export = np.clip(share, 0.04, 0.72) * production
```

```jax
def carbon_sinking_out_of_the_lit_column(
    production: Float[Array, "sample"],
    temperature: Float[Array, "sample"],
    lit_depth: Float[Array, "sample"],
) -> Float[Array, "sample"]:
    # mg of carbon a square metre to mmol a cubic metre, as the line was fitted
    per_volume = jnp.maximum(production / (12.011 * lit_depth), 1e-6)
    share = -0.0101 * temperature + 0.0582 * jnp.log(per_volume) + 0.419
    return jnp.clip(share, 0.04, 0.72) * production
```

```rust
fn carbon_sinking_out_of_the_lit_column(
    production: ArrayView1<f64>,
    temperature: ArrayView1<f64>,
    lit_depth: ArrayView1<f64>,
) -> Array1<f64> {
    Zip::from(&production)
        .and(&temperature)
        .and(&lit_depth)
        .map_collect(|&p, &t, &z| {
            // mg of carbon a square metre to mmol a cubic metre, as the line was fitted
            let per_volume = (p / (12.011 * z)).max(1e-6);
            let share = -0.0101 * t + 0.0582 * per_volume.ln() + 0.419;
            share.clamp(0.04, 0.72) * p
        })
}
```

## Sources

- Dunne, Armstrong, Gnanadesikan and Sarmiento (2005), Empirical and mechanistic models for the particle export ratio, Global Biogeochemical Cycles 19, GB4026, [doi:10.1029/2004GB002390](https://doi.org/10.1029/2004GB002390) (equation 1a, and the range it holds in)

Last looked up on 2026-12-30.
