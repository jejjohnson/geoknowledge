# sinking_carbon_left_at_a_depth

Also called: Martin curve, power law of particle flux, flux attenuation.

Taught in: chemistry biology (chapter 21).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

What is left of a rain of sinking carbon at some depth below the lit water: it thins as a power of the depth, fast at first, because what is easy to eat is eaten near the top.

## What the name hides

That the power is one number for a water column and not for the sea: 0.858 is the mean of a few stations in the North Pacific, and traps set at two other stations gave about 1.3 in warm water and 0.5 in cold, which changes what reaches a kilometre several times over.
That a power law is a shape that fits, with no mechanism in it.
That the depth it starts from has to be the depth the rain was measured or worked out at, or the whole curve is shifted.
And that deep enough to be kept is a choice: a kilometre down in one sea is shut away for centuries, and in another for a few decades.

## In maths

```text
F(z) = F_e (z / z_e)^(-b) for z below z_e
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `flux_at_the_top` | ({sample}) | `{mass} m-2 {time}-1` |
| input | `top_depth` | ({sample}) | `m` |
| input | `depth` | scalar | `m` |
| input | `exponent` | scalar | `1` |
| output | `flux` | ({sample}) | `{mass} m-2 {time}-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `carbon_reaching_a_depth` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a power and a product per sample |
| memory | `n` | derived: one flux per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives carbon_reaching_a_depth).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives carbon_reaching_a_depth).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives carbon_reaching_a_depth).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives carbon_reaching_a_depth).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives carbon_reaching_a_depth).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives carbon_reaching_a_depth).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_reaching_a_depth).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives carbon_reaching_a_depth).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_reaching_a_depth). It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives carbon_reaching_a_depth). It is in the plan selection chose.
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: admitted. It is in the plan selection chose.
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives carbon_reaching_a_depth).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives carbon_reaching_a_depth).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives carbon_reaching_a_depth).

## In GeoStack

Searched for and not found.
Searched: the same grep as for the carbon leaving the lit column, with the same one match, which is no flux of particles through water.

## Other notations

```tex
\rOut{F_n} = \rIn{F^e_n} \left( \frac{\rIn{z}}{\rIn{z^e_n}} \right)^{-\rPar{b}}
```

```numpy
flux = flux_at_the_top * (depth / top_depth) ** (-exponent)
```

```jax
def sinking_carbon_left_at_a_depth(
    flux_at_the_top: Float[Array, "sample"],
    top_depth: Float[Array, "sample"],
    depth: Float[Array, ""],
    exponent: Float[Array, ""],
) -> Float[Array, "sample"]:
    # F(z) = F_e (z / z_e)^(−b)
    return flux_at_the_top * (depth / top_depth) ** (-exponent)
```

```rust
fn sinking_carbon_left_at_a_depth(
    flux_at_the_top: ArrayView1<f64>,
    top_depth: ArrayView1<f64>,
    depth: f64,
    exponent: f64,
) -> Array1<f64> {
    // F(z) = F_e (z / z_e)^(−b)
    Zip::from(&flux_at_the_top)
        .and(&top_depth)
        .map_collect(|&f, &top| f * (depth / top).powf(-exponent))
}
```

## Sources

- Martin, Knauer, Karl and Broenkow (1987), VERTEX: carbon cycling in the northeast Pacific, Deep-Sea Research Part A 34, 267-285, [doi:10.1016/0198-0149(87)90086-0](https://doi.org/10.1016/0198-0149%2887%2990086-0) (the power law and its 0.858)
- Buesseler, Lamborg, Boyd, Lam, Trull and others (2007), Revisiting carbon flux through the ocean's twilight zone, Science 316, 567-570, [doi:10.1126/science.1137959](https://doi.org/10.1126/science.1137959) (how far the power moves between two stations)

Last looked up on 2026-12-30.
