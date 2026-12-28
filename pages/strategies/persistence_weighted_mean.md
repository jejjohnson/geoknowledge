# persistence_weighted_mean

Also called: persistence times mean detected rate.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Multiply the mean of the rates seen by the share of overpasses that saw the source: how often it is on, times how strongly.

## What the name hides

That an overpass with no plume counts as a zero, though the source may have been on and below what the instrument sees.
So the share of time on is too low for weak sources, and the mean of the rates seen too high, and the two errors do not cancel.
No interval.

## In maths

```text
Q̄ = (n_d / N) (1 / n_d) Σ_{i : dᵢ = 1} qᵢ = (1 / N) Σᵢ dᵢ qᵢ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `detected` | ({sample}) | `1` |
| input | `rates` | ({sample}) | `{rate}` |
| output | `total` | scalar | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives best_estimate).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives best_estimate).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives best_estimate).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives best_estimate).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives best_estimate).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives best_estimate).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives best_estimate).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives best_estimate).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives best_estimate).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives best_estimate).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives best_estimate).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: plumax's population package, for "persistence" and "persistency". persistency.py holds expected counts, occurrence probabilities and waiting times of a point process, not the product of the share of overpasses seen and the mean rate seen.

## Other notations

```tex
\rEst{n_d} = \sum_{i=1}^{N} \rIn{d_i}
\rOut{\bar{Q}} = \frac{\rEst{n_d}}{N} \frac{1}{\rEst{n_d}} \sum_{i : \rIn{d_i} = 1} \rIn{q_i}
```

```numpy
total = detected.mean() * rates[detected == 1].mean()
```

```jax
def persistence_weighted_mean(
    detected: Bool[Array, "sample"], rates: Float[Array, "sample"]
) -> Float[Array, ""]:
    # (n_d / N) (1 / n_d) Σ_{dᵢ = 1} qᵢ = (1 / N) Σᵢ dᵢ qᵢ, which is 0 when nothing was
    # seen; a rate where nothing was seen is left out, whatever it holds
    seen = jnp.where(detected, rates, 0.0)
    total = jnp.mean(seen)
    return total
```

```rust
fn persistence_weighted_mean(detected: ArrayView1<bool>, rates: ArrayView1<f64>) -> f64 {
    // Q̄ = (1 / N) Σᵢ dᵢ qᵢ, a rate where nothing was seen left out
    let seen: f64 = Zip::from(&detected)
        .and(&rates)
        .fold(0.0, |sum, &hit, &rate| if hit { sum + rate } else { sum });
    seen / detected.len() as f64
}
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.
- `detection_bias`: An observation that saw nothing is not an observation of zero when the instrument misses weak signals, so the detected values are a biased sample of the true ones.

## Sources

- Cusworth et al. (2022), PNAS 119(38), e2202338119, [doi:10.1073/pnas.2202338119](https://doi.org/10.1073/pnas.2202338119) (persistence from repeated overpasses)
