# depth_integrated_production

Also called: VGPM, vertically generalised production model, satellite primary production.

Taught in: chemistry biology (chapter 21).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The carbon a column of sea fixes in a day, from the chlorophyll at its surface, how warm it is, how much light falls on it and how deep the light reaches: a rate per unit of chlorophyll that depends on temperature alone, spread over the lit column.

## What the name hides

That the rate per unit of chlorophyll peaks near twenty degrees and falls above it, which is a fit to a few thousand measured profiles and not a law: the warmest water is not the most productive.
That the surface chlorophyll is read as the whole lit column's, so a subsurface maximum, which is where much of the growth in clear water happens, is counted only as far as the surface shows it.
That chlorophyll per cell changes with light and nutrients, so the same chlorophyll is not the same carbon.
And that this is production gross of the respiration of everything else in the water, which is what a carbon budget needs instead.

## In maths

```text
P = 0.66125 p(T) [E / (E + 4.1)] Z C D, with p(T) = 1.2956 + 2.749e-1 T + 6.17e-2 T^2 - 2.05e-2 T^3 + 2.462e-3 T^4 - 1.348e-4 T^5 + 3.4132e-6 T^6 - 3.27e-8 T^7, held at 4.0 above 28.5 degrees and 1.13 below -1
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `chlorophyll` | ({sample}) | `mg m-3` |
| input | `temperature` | ({sample}) | `degC` |
| input | `surface_light` | ({sample}) | `mol m-2 d-1` |
| input | `lit_depth` | ({sample}) | `m` |
| input | `daylength` | ({sample}) | `h` |
| output | `production` | ({sample}) | `mg m-2 d-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `carbon_fixed_in_the_column` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a seventh-order polynomial and a product per sample |
| memory | `n` | derived: one rate per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives carbon_fixed_in_the_column).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives carbon_fixed_in_the_column).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives carbon_fixed_in_the_column).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives carbon_fixed_in_the_column).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives carbon_fixed_in_the_column).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives carbon_fixed_in_the_column).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: admitted. It is in the plan selection chose.
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives carbon_fixed_in_the_column).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: admitted. It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives carbon_fixed_in_the_column). It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives carbon_fixed_in_the_column). It is in the plan selection chose.
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives carbon_fixed_in_the_column).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives carbon_fixed_in_the_column).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives carbon_fixed_in_the_column).

## In GeoStack

Searched for and not found.
Searched: grep -rinE "chlorophyll|\bchl\b|euphotic|primary_production|\bnpp\b" over the same sources finds radiomax's band_ratio_chlorophyll (src/radiomax/_src/retrievals/ocean_colour.py, line 26, at 213db296a860c7ffb3329ecef3e22a9262190e9a), the band-ratio polynomial that turns a ratio of reflectances into chlorophyll, and nothing about production.
That retrieval gives this method its first input and stops there: it says how much chlorophyll the surface holds, not what the column below it fixes.
The knowledge base's own band_ratio_index is the generic two-channel ratio used for methane plumes, and is not that polynomial either.

## Other notations

```tex
\rEst{q_n} = 1.2956 + 0.2749 \rIn{T_n} + 0.0617 \rIn{T_n}^2 - 0.0205 \rIn{T_n}^3 + 2.462 \times 10^{-3} \rIn{T_n}^4 - 1.348 \times 10^{-4} \rIn{T_n}^5 + 3.4132 \times 10^{-6} \rIn{T_n}^6 - 3.27 \times 10^{-8} \rIn{T_n}^7
\rEst{p_n} = 1.13 \text{ where } \rIn{T_n} < -1 \text{, } \rEst{q_n} \text{ where } -1 \leq \rIn{T_n} \leq 28.5 \text{, and } 4.0 \text{ where } \rIn{T_n} > 28.5
\rOut{P_n} = 0.66125 \rEst{p_n} \frac{\rIn{E_n}}{\rIn{E_n} + 4.1} \rIn{Z_n} \rIn{C_n} \rIn{D_n}
```

```numpy
warmth = np.clip(temperature, -1.0, 28.5)
best = (
    1.2956
    + 2.749e-1 * warmth
    + 6.17e-2 * warmth**2
    - 2.05e-2 * warmth**3
    + 2.462e-3 * warmth**4
    - 1.348e-4 * warmth**5
    + 3.4132e-6 * warmth**6
    - 3.27e-8 * warmth**7
)
best = np.where(temperature > 28.5, 4.0, np.where(temperature < -1.0, 1.13, best))
light = surface_light / (surface_light + 4.1)
production = 0.66125 * best * light * lit_depth * chlorophyll * daylength
```

```jax
def depth_integrated_production(
    chlorophyll: Float[Array, "sample"],
    temperature: Float[Array, "sample"],
    surface_light: Float[Array, "sample"],
    lit_depth: Float[Array, "sample"],
    daylength: Float[Array, "sample"],
) -> Float[Array, "sample"]:
    # the polynomial is fitted between -1 and 28.5 degrees and held flat outside it,
    # and it is evaluated on the clipped temperature so the gradient stays finite there
    warmth = jnp.clip(temperature, -1.0, 28.5)
    best = (
        1.2956
        + 2.749e-1 * warmth
        + 6.17e-2 * warmth**2
        - 2.05e-2 * warmth**3
        + 2.462e-3 * warmth**4
        - 1.348e-4 * warmth**5
        + 3.4132e-6 * warmth**6
        - 3.27e-8 * warmth**7
    )
    best = jnp.where(
        temperature > 28.5, 4.0, jnp.where(temperature < -1.0, 1.13, best)
    )
    light = surface_light / (surface_light + 4.1)
    return 0.66125 * best * light * lit_depth * chlorophyll * daylength
```

```rust
fn depth_integrated_production(
    chlorophyll: ArrayView1<f64>,
    temperature: ArrayView1<f64>,
    surface_light: ArrayView1<f64>,
    lit_depth: ArrayView1<f64>,
    daylength: ArrayView1<f64>,
) -> Array1<f64> {
    let mut production = Array1::zeros(chlorophyll.len());
    Zip::from(&mut production)
        .and(&chlorophyll)
        .and(&temperature)
        .and(&surface_light)
        .and(&lit_depth)
        .and(&daylength)
        .for_each(|p, &c, &t, &e, &z, &d| {
            // held flat outside the range the polynomial was fitted in
            let best = if t > 28.5 {
                4.0
            } else if t < -1.0 {
                1.13
            } else {
                1.2956 + 2.749e-1 * t + 6.17e-2 * t * t - 2.05e-2 * t.powi(3)
                    + 2.462e-3 * t.powi(4)
                    - 1.348e-4 * t.powi(5)
                    + 3.4132e-6 * t.powi(6)
                    - 3.27e-8 * t.powi(7)
            };
            *p = 0.66125 * best * (e / (e + 4.1)) * z * c * d;
        });
    production
}
```

## Sources

- Behrenfeld and Falkowski (1997), Photosynthetic rates derived from satellite-based chlorophyll concentration, Limnology and Oceanography 42, 1-20, [doi:10.4319/lo.1997.42.1.0001](https://doi.org/10.4319/lo.1997.42.1.0001) (the model, the polynomial in temperature, and the light term)
