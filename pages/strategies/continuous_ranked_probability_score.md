# continuous_ranked_probability_score

Also called: CRPS.

Taught in: scientific ml (chapter 19).

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step proper scoring rule; inference score (inference stack, spec tier), step scoring rule.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Score a probabilistic forecast against what happened with one number that rewards being both sharp and right, in the units of the variable.

## What the name hides

That it is averaged over many cases before it means anything.
That it mixes sharpness and reliability into one number, so two forecasts with the same score can fail in opposite ways.
For an ensemble, the small-ensemble version must be used or small ensembles are penalised.

## In maths

```text
CRPS(F, y) = ∫ (F(x) − 1[x ≥ y])² dx = E|X − y| − ½ E|X − X′|, for an ensemble of k members F the members' empirical distribution: (1/k) Σ_e |x_e − y| − (1/(2k²)) Σ_e Σ_e′ |x_e − x_e′|, case by case
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | ({element}, member) | `{value}` |
| input | `observed` | ({element}) | `{value}` |
| output | `score` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `proper_score` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k**2` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives proper_score).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives proper_score).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives proper_score).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives proper_score).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives proper_score).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives proper_score).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives proper_score).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives proper_score).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives proper_score).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives proper_score).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives proper_score).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives proper_score).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives proper_score).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives proper_score).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives proper_score).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives proper_score).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives proper_score).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives proper_score).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives proper_score).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives proper_score).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives proper_score).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: admitted. It is in the plan selection chose.
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives proper_score).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives proper_score).

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`crps_ensemble`](https://github.com/jejjohnson/filterax/blob/306fc9279ef9a5e99de9ad739611e611b8d8b3cd/src/filterax/_diagnostics.py#L408) in `src/filterax/_diagnostics.py`

**jejjohnson/geotoolz** (GeoStack), read.
- [`crps_ensemble`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/distributional.py#L52) in `packages/xrtoolz-ops/src/xrops/metrics/_src/distributional.py`

## Other notations

```tex
\rOut{c_i} = \frac{1}{k} \sum_e \vert \rIn{x_i^{(e)}} - \rIn{y_i} \vert - \frac{1}{2 k^2} \sum_e \sum_{e'} \vert \rIn{x_i^{(e)}} - x_i^{(e')} \vert
```

```numpy
score = np.abs(members - observed[:, None]).mean(1) - 0.5 * np.abs(members[:, :, None] - members[:, None, :]).mean((1, 2))
```

```jax
def continuous_ranked_probability_score(members: Float[Array, "element member"], observed: Float[Array, "element"]) -> Float[Array, "element"]:
    # E|X − y|
    skill = einx.mean("element [member]", jnp.abs(einx.subtract("element member, element -> element member", members, observed)))
    # ½ E|X − X′|, over every pair of members
    pairs = jnp.abs(einx.subtract("element a, element b -> element a b", members, members))
    spread = 0.5 * einx.mean("element [a b]", pairs)
    # CRPS = E|X − y| − ½ E|X − X′|
    score = skill - spread
    return score
```

```rust
fn continuous_ranked_probability_score(members: ArrayView2<f64>, observed: ArrayView1<f64>) -> Array1<f64> {
    let size = members.ncols() as f64;
    Array1::from_shape_fn(members.nrows(), |i| {
        let row = members.row(i);
        // E|X − y|
        let skill = row.iter().map(|x| (x - observed[i]).abs()).sum::<f64>() / size;
        // ½ E|X − X′|, over every pair of members
        let pairs: f64 = row.iter().map(|a| row.iter().map(|b| (a - b).abs()).sum::<f64>()).sum();
        // CRPS = E|X − y| − ½ E|X − X′|
        skill - 0.5 * pairs / (size * size)
    })
}
```

## Sources

- Gneiting and Raftery (2007), J. Am. Stat. Assoc. 102, 359–378, [doi:10.1198/016214506000001437](https://doi.org/10.1198/016214506000001437)
