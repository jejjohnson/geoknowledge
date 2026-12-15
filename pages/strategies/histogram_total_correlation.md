# histogram_total_correlation

Also called: plug-in entropy, binned total correlation.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Count the samples in a grid of bins over the joint space and over each variable alone, and take the difference of the plug-in entropies.

## What the name hides

The bins: B per variable make B^D cells in D dimensions, so past a few variables almost every cell is empty and the joint entropy is the log of the sample size, whatever the data.
The bias of the plug-in estimate, which grows with the number of cells.

## In maths

```text
Ĥ = −Σ_c p̂_c log p̂_c;  TC = Σ_d Ĥ(x_d) − Ĥ(x), with p̂_c the share of samples in cell c
```

## Contract

The contract `total_correlation_of_features`, shared with [`gaussian_total_correlation`](gaussian_total_correlation.md), [`rbig_total_correlation`](rbig_total_correlation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `1` |
| output | `information` | scalar | `nat` |

Settings: `bins` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `information_shared_by_features` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*D + B**D` | derived: one pass to bin the N samples of D variables, and one over the B^D joint cells |
| memory | `B**D` | derived: one count for each of the B^D joint cells |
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
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: infeasible (declared time 100000000000 s is over the budget on its own).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives information_shared_by_features).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives information_shared_by_features).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives information_shared_by_features).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives information_shared_by_features).

## In GeoStack

Searched for and not found.
Searched: gauss_flows at the commit above, for "histogram", "histogramdd" and "plug-in": its histogram estimators are of one variable at a time (_marginal_entropy_hist), and the joint entropy is always the Gaussian one.
No GeoStack library bins the joint space.

## Other notations

```tex
\hat{H} = - \sum_{c} \hat{p}_{c} \log \hat{p}_{c}
T = \sum_{d} \hat{H}(x_{d}) - \hat{H}(\vect{x})
```

```numpy
counts = np.histogramdd(x, bins=B)[0]
p = counts[counts > 0] / len(x)
h_joint = -np.sum(p * np.log(p))
```

## Principles it rests on

- `curse_of_dimensionality`: The samples needed to fill a space grow exponentially with its dimension, so a method that bins or counts in the joint space starves long before one that works on one dimension at a time.
