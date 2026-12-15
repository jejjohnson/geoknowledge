# gaussian_total_correlation

Also called: Gaussian multi-information, log-determinant of the correlation.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Fit one multivariate Gaussian and read the total correlation off its covariance: half the log of the product of the variances over the determinant.

## What the name hides

That a Gaussian sees only linear dependence: variables tied by a curve, or dependent only in their tails, look independent.
It is exact when the variables are jointly Gaussian and a lower bound on nothing otherwise.

## In maths

```text
TC = ½ (Σ_d log Σ_dd − log det Σ)
```

## Contract

The contract `total_correlation_of_features`, shared with [`histogram_total_correlation`](histogram_total_correlation.md), [`rbig_total_correlation`](rbig_total_correlation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `1` |
| output | `information` | scalar | `nat` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `information_shared_by_features` | `jointly_gaussian` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*D**2 + D**3` | derived: the sample covariance of N samples of D variables (N D²) and its log-determinant by a Cholesky factor (D³) |
| memory | `N*D + D**2` | derived: the samples and their D by D covariance |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives information_shared_by_features).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives information_shared_by_features).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives information_shared_by_features).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives information_shared_by_features).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_shared_by_features).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives information_shared_by_features).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives information_shared_by_features).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives information_shared_by_features).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_shared_by_features).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives information_shared_by_features).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives information_shared_by_features).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives information_shared_by_features).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives information_shared_by_features).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: undetermined (needs jointly_gaussian, which the sentence does not declare).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives information_shared_by_features).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives information_shared_by_features).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives information_shared_by_features).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives information_shared_by_features).

## In GeoStack

**jejjohnson/gauss_flows** (GeoML), read.
- [`gaussian_total_correlation`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py#L335) in `packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py`

How the code differs from this entry:
Takes the covariance, dense or a lineax operator, not the samples; the diagonal is read off structured operators without forming them.

## Other notations

```tex
T = \frac{1}{2} \left( \sum_{d} \log \Sigma_{dd} - \log \det \gmat{\Sigma} \right)
```

```numpy
tc = -0.5 * np.linalg.slogdet(np.corrcoef(x, rowvar=False))[1]
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cover and Thomas (2006), Elements of Information Theory, 2nd ed., Wiley (the entropy of a Gaussian)
