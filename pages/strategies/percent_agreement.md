# percent_agreement

Also called: raw agreement, accuracy between raters.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The share of elements two raters label the same, with an interval from resampling the scenes.

## What the name hides

Chance: two raters who both mark almost everything as background agree on almost everything without looking.
It is agreement beyond chance only when no label dominates.

## In maths

```text
s⁽ᵇ⁾ = p_o⁽ᵇ⁾ = (1/n) Σ_{i ∈ ℛ⁽ᵇ⁾} [aᵢ⁽¹⁾ = aᵢ⁽²⁾], over B resamples of the scenes
```

## Contract

The contract `agreement_of_two_labellings`, shared with [`cohens_kappa`](cohens_kappa.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({sample}) | `1` |
| input | `second` | ({sample}) | `1` |
| output | `agreement` | (draw) | `1` |

Settings: `resample_by` = `scene`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `agreement_beyond_chance` | `chance_agreement_negligible` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*n` | illustrative |
| memory | `n + B` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives agreement_beyond_chance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives agreement_beyond_chance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives agreement_beyond_chance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (needs chance_agreement_negligible = True; declared False).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives agreement_beyond_chance).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives agreement_beyond_chance).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives agreement_beyond_chance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives agreement_beyond_chance).

## In GeoStack

Searched for and not found.
Searched: The same search as for Cohen's kappa; no agreement between two raters is computed anywhere in the stack.

## Other notations

```tex
\rEst{\mathcal{R}^{(b)}} \sim \text{the scenes drawn with replacement}, \text{ for } b = 1, \ldots, \rPar{B}
\rOut{s^{(b)}} = \frac{1}{\rEst{n}} \sum_{i \in \rEst{\mathcal{R}^{(b)}}} [\rIn{a_i^{(1)}} = \rIn{a_i^{(2)}}]
```

```numpy
agreement = np.mean(first == second)
```

```jax
def percent_agreement(
    first: Int[Array, "*sample"],
    second: Int[Array, "*sample"],
    *,
    resamples: int = 1000,
    key: PRNGKeyArray,
) -> Float[Array, "draw"]:
    num_scenes = first.shape[0]
    # ℛ⁽ᵇ⁾: the scenes, along the first axis, drawn with replacement B times
    picks = jax.random.randint(key, (resamples, num_scenes), 0, num_scenes)

    def agreement(pick):
        # p_o⁽ᵇ⁾ = (1/n) Σ_{i ∈ ℛ⁽ᵇ⁾} [aᵢ⁽¹⁾ = aᵢ⁽²⁾]
        return jnp.mean(first[pick] == second[pick])

    draws = jax.vmap(agreement)(picks)
    return draws
```

```rust
fn percent_agreement(
    first: ArrayViewD<i64>,
    second: ArrayViewD<i64>,
    resamples: usize,
    seed: u64,
) -> Array1<f64> {
    let mut rng = StdRng::seed_from_u64(seed);
    let num_scenes = first.shape()[0];
    Array1::from_shape_fn(resamples, |_| {
        // ℛ⁽ᵇ⁾: the scenes, along the first axis, drawn with replacement
        let (mut same, mut total) = (0usize, 0usize);
        for _ in 0..num_scenes {
            let scene = rng.gen_range(0..num_scenes);
            let (a, b) = (
                first.index_axis(Axis(0), scene),
                second.index_axis(Axis(0), scene),
            );
            // p_o⁽ᵇ⁾ = (1/n) Σ [aᵢ⁽¹⁾ = aᵢ⁽²⁾]
            same += Zip::from(&a)
                .and(&b)
                .fold(0, |count, x, y| count + (x == y) as usize);
            total += a.len();
        }
        same as f64 / total as f64
    })
}
```

## Principles it rests on

- `chance_agreement`: Two raters who label at random still agree often when one label is common, so agreement means something only beyond what chance gives.

## Sources

- Cohen (1960), A Coefficient of Agreement for Nominal Scales, Educational and Psychological Measurement 20, 37–46, [doi:10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) (agreement, and the part of it that is chance)
