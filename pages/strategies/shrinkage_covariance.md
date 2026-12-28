# shrinkage_covariance

Also called: Ledoit–Wolf, shrunk covariance.

Taught in: operators (chapter 8).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate a covariance from few samples by pulling the sample covariance part of the way towards a scaled identity, by an amount estimated from the same samples.

## What the name hides

The target it shrinks towards, which is an assumption: a scaled identity treats every feature as equally noisy and uncorrelated.
That the amount is chosen to make the covariance close in a squared error, not to make its inverse good.
And that it biases the largest variances down and the smallest up.

## In maths

```text
Σ_y = (1 − λ) S + λ s̄² I,  S the sample covariance over N,  s̄² = tr S / D_y,  λ = min(b̄², d²) / d²
```

## Contract

The contract `mean_and_covariance_of_samples`, shared with [`sample_mean_covariance`](sample_mean_covariance.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `{signal}` |
| output | `mean` | ({feature}) | `{signal}` |
| output | `covariance` | ({feature}, {feature}) | `{signal}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `invertible_covariance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P*C**2` | illustrative |
| memory | `P*C + 2*C**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: admitted. It is in the plan selection chose.
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives invertible_covariance).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives invertible_covariance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: admitted. It is in the plan selection chose.
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives invertible_covariance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives invertible_covariance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives invertible_covariance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives invertible_covariance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives invertible_covariance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives invertible_covariance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives invertible_covariance).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives invertible_covariance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives invertible_covariance).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives invertible_covariance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives invertible_covariance).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives invertible_covariance).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives invertible_covariance).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives invertible_covariance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives invertible_covariance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives invertible_covariance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives invertible_covariance).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives invertible_covariance).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`estimate_cov_shrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L169) in `src/radtrax/retrieval/matched_filter/background.py`
- [`shrink_covariance`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L204) in `src/radtrax/retrieval/matched_filter/background.py`

How the code differs from this entry:
Ledoit–Wolf through scikit-learn or the oracle approximating shrinkage, inside the matched filter's background; the shrinkage itself is not in a lower layer.

## Other notations

```tex
\rOut{\gvect{\mu}_y} = \frac{1}{N} \sum_{n=1}^{N} \rIn{\vect{y}_n}
\rEst{\tilde{\vect{y}}_n} = \rIn{\vect{y}_n} - \rOut{\gvect{\mu}_y}
\rEst{\mat{S}} = \frac{1}{N} \sum_{n=1}^{N} \rEst{\tilde{\vect{y}}_n} \rEst{\tilde{\vect{y}}_n}^\top
\rEst{\bar{s}^2} = \frac{\op{tr} \rEst{\mat{S}}}{D_y}
\rEst{d^2} = \Vert \rEst{\mat{S}} - \rEst{\bar{s}^2} \mat{I} \Vert_F^2
\rEst{\bar{b}^2} = \frac{1}{N^2} \sum_{n=1}^{N} \Vert \rEst{\tilde{\vect{y}}_n} \rEst{\tilde{\vect{y}}_n}^\top - \rEst{\mat{S}} \Vert_F^2
\rEst{\lambda} = \frac{\min(\rEst{\bar{b}^2}, \rEst{d^2})}{\rEst{d^2}}
\rOut{\gmat{\Sigma}_y} = (1 - \rEst{\lambda}) \rEst{\mat{S}} + \rEst{\lambda} \rEst{\bar{s}^2} \mat{I}
```

```sklearn
covariance = LedoitWolf().fit(samples).covariance_
```

```jax
def shrinkage_covariance(
    samples: Float[Array, "sample feature"],
) -> tuple[Float[Array, "feature"], Float[Array, "feature feature"]]:
    num_samples, num_features = samples.shape
    # μ_y = (1/N) ∑ₙ yₙ
    mean = einx.mean("[sample] feature", samples)
    # ỹₙ = yₙ − μ_y
    centred = einx.subtract("sample feature, feature -> sample feature", samples, mean)
    # S = (1/N) ∑ₙ ỹₙ ỹₙᵀ
    scatter = einx.dot("sample row, sample col -> row col", centred, centred)
    sample_covariance = scatter / num_samples
    # s̄² = tr S / D_y
    mean_variance = jnp.trace(sample_covariance) / num_features
    identity = jnp.eye(num_features, dtype=samples.dtype)
    # d² = ‖S − s̄² I‖²_F
    target_distance = jnp.sum((sample_covariance - mean_variance * identity) ** 2)
    # ∑ₙ ‖ỹₙ ỹₙᵀ − S‖²_F = ∑ₙ ‖ỹₙ‖⁴ − N ‖S‖²_F
    squared_norms = einx.sum("sample [feature]", centred**2)
    spread = jnp.sum(squared_norms**2) - num_samples * jnp.sum(sample_covariance**2)
    # b̄² = spread / N²
    sampling_distance = spread / num_samples**2
    # λ = min(b̄², d²) / d², and 0 when S is already the scaled identity
    has_distance = target_distance > 0
    safe_distance = jnp.where(has_distance, target_distance, 1.0)
    ratio = jnp.minimum(sampling_distance, target_distance) / safe_distance
    shrinkage = jnp.where(has_distance, ratio, 0.0)
    # Σ_y = (1 − λ) S + λ s̄² I
    shrunk = (1 - shrinkage) * sample_covariance
    covariance = shrunk + shrinkage * mean_variance * identity
    return mean, covariance
```

```rust
fn shrinkage_covariance(samples: ArrayView2<f64>) -> (Array1<f64>, Array2<f64>) {
    let (num_samples, num_features) = (samples.nrows() as f64, samples.ncols());
    // μ_y = (1/N) ∑ₙ yₙ
    let mean = samples.mean_axis(Axis(0)).unwrap();
    // ỹₙ = yₙ − μ_y
    let centred = &samples - &mean;
    // S = (1/N) ∑ₙ ỹₙ ỹₙᵀ
    let sample_covariance = centred.t().dot(&centred) / num_samples;
    // s̄² = tr S / D_y
    let mean_variance = sample_covariance.diag().sum() / num_features as f64;
    let identity = Array2::<f64>::eye(num_features);
    // d² = ‖S − s̄² I‖²_F
    let target_distance = (&sample_covariance - &(&identity * mean_variance))
        .mapv(|v| v * v)
        .sum();
    // ∑ₙ ‖ỹₙ ỹₙᵀ − S‖²_F = ∑ₙ ‖ỹₙ‖⁴ − N ‖S‖²_F
    let fourth: f64 = centred
        .rows()
        .into_iter()
        .map(|row| row.dot(&row).powi(2))
        .sum();
    let spread = fourth - num_samples * sample_covariance.mapv(|v| v * v).sum();
    // b̄² = spread / N²
    let sampling_distance = spread / (num_samples * num_samples);
    // λ = min(b̄², d²) / d², and 0 when S is already the scaled identity
    let shrinkage = if target_distance > 0.0 {
        sampling_distance.min(target_distance) / target_distance
    } else {
        0.0
    };
    // Σ_y = (1 − λ) S + λ s̄² I
    let covariance =
        &sample_covariance * (1.0 - shrinkage) + &identity * (shrinkage * mean_variance);
    (mean, covariance)
}
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.

## Sources

- Ledoit and Wolf (2004), J. Multivariate Anal. 88(2), 365–411, [doi:10.1016/s0047-259x(03)00096-4](https://doi.org/10.1016/s0047-259x%2803%2900096-4)
