# sample_mean_covariance

Taught in: maths (chapter 8).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Mean and covariance of a set of samples, taken as an estimate of the population they come from.

## What the name hides

That the covariance of p channels needs many more than p samples to be estimated well, and that a few samples holding the signal itself, a plume, bias the background they are meant to describe.

## In maths

```text
μ_y = (1/N) Σₙ yₙ,  Σ_y = (1/(N − 1)) Σₙ (yₙ − μ_y)(yₙ − μ_y)ᵀ
```

## Contract

The contract `mean_and_covariance_of_samples`, shared with [`shrinkage_covariance`](shrinkage_covariance.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `{signal}` |
| output | `mean` | ({feature}) | `{signal}` |
| output | `covariance` | ({feature}, {feature}) | `{signal}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sample_statistics` | `background_fraction` = {'min': 0.5} |
| `point_value` | `invertible_covariance` | `samples_per_feature` = {'min': 10} |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P*C**2` | illustrative |
| memory | `P*C + C**2` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`matched_filter`](matched_filter.md).

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (needs samples_per_feature = {'min': 10}; declared 4.7).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives sample_statistics, invertible_covariance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (needs samples_per_feature = {'min': 10}; declared 0.25).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives sample_statistics, invertible_covariance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives sample_statistics, invertible_covariance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives sample_statistics, invertible_covariance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives sample_statistics, invertible_covariance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives sample_statistics, invertible_covariance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives sample_statistics, invertible_covariance).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives sample_statistics, invertible_covariance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives sample_statistics, invertible_covariance).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives sample_statistics, invertible_covariance).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives sample_statistics, invertible_covariance).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives sample_statistics, invertible_covariance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives sample_statistics, invertible_covariance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives sample_statistics, invertible_covariance).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives sample_statistics, invertible_covariance).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), run.
- [`estimate_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L62) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_empirical`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L139) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_shrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L169) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_lowrank`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L299) in `src/radtrax/retrieval/matched_filter/background.py`
- [`EstimateMean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L614) in `src/radtrax/geo/matched_filter.py`
- [`EstimateCovShrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L684) in `src/radtrax/geo/matched_filter.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling estimate_mean, estimate_cov_empirical; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The code offers more than the entry describes.
The mean can be a median, a trimmed mean or a Huber estimate, and the covariance can be shrunk (Ledoit–Wolf, OAS) or low-rank plus a floor.
Each of those is a strategy of its own that the knowledge base does not have yet.
The geo operators EstimateMean and EstimateCovShrunk declare `backends = ("numpy",)`: they take NumPy carriers only and call the JAX functions above.

## Other notations

```tex
\rOut{\gvect{\mu}_y} = \frac{1}{N} \sum_{n=1}^{N} \rIn{\vect{y}_n}
\rOut{\gmat{\Sigma}_y} = \frac{1}{N - 1} \sum_{n=1}^{N} (\rIn{\vect{y}_n} - \rOut{\gvect{\mu}_y})(\rIn{\vect{y}_n} - \rOut{\gvect{\mu}_y})^\top
```

```numpy
mu = y.mean(axis=0)
Sigma = np.cov(y, rowvar=False)
```

```jax
def sample_mean_covariance(
    samples: Float[Array, "sample feature"],
) -> tuple[Float[Array, "feature"], Float[Array, "feature feature"]]:
    num_samples = samples.shape[0]
    # μ_y = (1/N) ∑ₙ yₙ
    mean = einx.mean("[sample] feature", samples)
    # yₙ − μ_y
    residual = einx.subtract("sample feature, feature -> sample feature", samples, mean)
    # ∑ₙ (yₙ − μ_y)(yₙ − μ_y)ᵀ
    scatter = einx.dot("sample row, sample col -> row col", residual, residual)
    # Σ_y = scatter / (N − 1)
    covariance = scatter / (num_samples - 1)
    return mean, covariance
```

```rust
fn sample_mean_covariance(samples: ArrayView2<f64>) -> (Array1<f64>, Array2<f64>) {
    let num_samples = samples.nrows() as f64;
    // μ_y = (1/N) ∑ₙ yₙ
    let mean = samples.mean_axis(Axis(0)).unwrap();
    // yₙ − μ_y
    let residual = &samples - &mean;
    // Σ_y = (1/(N − 1)) ∑ₙ (yₙ − μ_y)(yₙ − μ_y)ᵀ
    let covariance = residual.t().dot(&residual) / (num_samples - 1.0);
    (mean, covariance)
}
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.

## Sources

- Ledoit and Wolf (2004), A well-conditioned estimator for large-dimensional covariance matrices, Journal of Multivariate Analysis 88, 365–411, [doi:10.1016/S0047-259X(03)00096-4](https://doi.org/10.1016/S0047-259X%2803%2900096-4) (the sample covariance and why it is poor when there are many channels)
