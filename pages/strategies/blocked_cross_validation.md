# blocked_cross_validation

Taught in: scientific ml (chapter 16), modelling (chapter 13).

Lives: in memory.

Sits at: evaluation condition (evaluation stack, spec tier), step blocked in time.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate how a model will do on new data by holding out whole blocks, in space, in time or by site, and never single samples.

## What the name hides

The blocks, which must be at least as large as the reach of the correlation in the data; hold out random pixels of one scene and the score measures memory.
That the score answers for the kind of newness the blocks imitate and no other.

## In maths

```text
score = (1 / B) Σ_b L(model fitted without block b; block b): each block held out in turn, the model fitted on the rest, its mean loss on the block, and the B losses averaged with equal weight; the fit and the loss given as functions of row weights (1 to use a row, 0 to leave it out)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `data` | (sample, feature) | `{value}` |
| input | `block` | (sample) | `1` |
| output | `score` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `error_on_unseen_blocks` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*K*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `spain_error_on_unseen_regions_v1` | real truth | blocked_cross_validation | skill 0.05 (baseline), 0.01 (as_large_as_the_region), 0.04 (small_squares) | `evidence/geobench/spain_error_on_unseen_regions_v1.json` |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives error_on_unseen_blocks).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_on_unseen_blocks).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives error_on_unseen_blocks).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives error_on_unseen_blocks).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: admitted. It is in the plan selection chose.
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives error_on_unseen_blocks).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_on_unseen_blocks).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives error_on_unseen_blocks).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives error_on_unseen_blocks).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives error_on_unseen_blocks).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_on_unseen_blocks).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives error_on_unseen_blocks).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives error_on_unseen_blocks).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives error_on_unseen_blocks).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives error_on_unseen_blocks).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives error_on_unseen_blocks).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives error_on_unseen_blocks).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives error_on_unseen_blocks).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives error_on_unseen_blocks).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives error_on_unseen_blocks).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: admitted. It is in the plan selection chose.
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives error_on_unseen_blocks).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cross validation, k-fold, GroupKFold, block split, spatial split, holdout.

## Other notations

```tex
\rEst{\hat{\gvect{\theta}}_{-b}} = \op{fit}(\{ \rIn{\vect{d}_n} : \rIn{b_n} \neq b \}), \text{ and } \rOut{s} = \frac{1}{\rPar{B}} \sum_{b=0}^{\rPar{B} - 1} \rPar{L}(\rEst{\hat{\gvect{\theta}}_{-b}}; \{ \rIn{\vect{d}_n} : \rIn{b_n} = b \})
```

```sklearn
scores = cross_val_score(model, features, targets, groups=block, cv=GroupKFold(n_splits=5))
```

```jax
def blocked_cross_validation(
    data: Float[Array, "sample feature"],
    block: Int[Array, "sample"],
    *,
    blocks: int,
    fit: Callable[[Float[Array, "sample feature"], Float[Array, "sample"]], PyTree],
    loss: Callable[[PyTree, Float[Array, "sample feature"], Float[Array, "sample"]], Float[Array, ""]],
) -> Float[Array, ""]:
    def held_out(b):
        # θ̂_{−b}, fitted on the rows outside block b, and its mean loss on block b
        inside = (block == b).astype(data.dtype)
        model = fit(data, 1 - inside)
        return loss(model, data, inside)

    # s = (1/B) Σ_b L(θ̂_{−b}; block b)
    score = jnp.mean(jax.vmap(held_out)(jnp.arange(blocks)))
    return score
```

```rust
fn blocked_cross_validation<M>(
    data: ArrayView2<f64>,
    block: &[usize],
    blocks: usize,
    fit: impl Fn(ArrayView2<f64>) -> M,
    loss: impl Fn(&M, ArrayView2<f64>) -> f64,
) -> f64 {
    let total: f64 = (0..blocks)
        .map(|b| {
            // θ̂_{−b}, fitted on the rows outside block b, and its mean loss on block b
            let outside: Vec<usize> = (0..block.len()).filter(|&n| block[n] != b).collect();
            let inside: Vec<usize> = (0..block.len()).filter(|&n| block[n] == b).collect();
            let model = fit(data.select(Axis(0), &outside).view());
            loss(&model, data.select(Axis(0), &inside).view())
        })
        .sum();
    // s = (1/B) Σ_b L(θ̂_{−b}; block b)
    total / blocks as f64
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `assimilated_data_not_independent`: Observations a reanalysis has assimilated are part of it, so a model trained on the reanalysis and scored against those observations is not tested on independent data.

## Sources

- Roberts et al. (2017), Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure, Ecography 40, 913–929, [doi:10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881)
