---
title: "Extremes"
subtitle: "Knowledge base · literature · 30 sentences"
short_title: "Extremes"
label: "literature-extremes"
description: "The 30 sentences of the extremes application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 30 sentences filed under `extremes`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-align-2022-with-2003)=
## Align 2022 with 2003

> Match each day of the 2022 heatwave at a station to the day of the 2003 heatwave at the same stage, though 2003 rose more slowly.

```{include} parses/align_2022_with_2003.md
```

**The chosen plan.** `dynamic_time_warping`: 4.2e-06 s, 11 200 bytes at most, an error that depends on the data.

**Set aside by the parse:** `different_peak_temperatures`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `warp` | `align_two_heatwaves` | `dynamic_time_warping` | admitted |  |
| `warp` | `align_two_heatwaves` | `as_of_join` | wrong_answer | asked for least_total_difference; it gives latest_at_or_before |
| `warp` | `align_two_heatwaves` | `ball_tree_radius_query` | wrong_answer | asked for least_total_difference; it gives within_radius |
| `warp` | `align_two_heatwaves` | `binary_search` | wrong_answer | asked for least_total_difference; it gives insertion_position |
| `warp` | `align_two_heatwaves` | `containment_join` | wrong_answer | asked for least_total_difference; it gives one_partner_or_none |
| `warp` | `align_two_heatwaves` | `content_addressed_cache` | wrong_answer | asked for least_total_difference; it gives same_inputs_same_result |
| `warp` | `align_two_heatwaves` | `grid_index_search` | wrong_answer | asked for least_total_difference; it gives within_radius |
| `warp` | `align_two_heatwaves` | `hash_lookup` | wrong_answer | asked for least_total_difference; it gives exact_key_match |
| `warp` | `align_two_heatwaves` | `interval_tree_query` | wrong_answer | asked for least_total_difference; it gives overlaps_the_query |
| `warp` | `align_two_heatwaves` | `kd_tree_search` | wrong_answer | asked for least_total_difference; it gives nearest_stored_point |
| `warp` | `align_two_heatwaves` | `nearest_centroid_tracking` | wrong_answer | asked for least_total_difference; it gives same_label_for_the_same_feature |
| `warp` | `align_two_heatwaves` | `nearest_neighbour_match` | wrong_answer | asked for least_total_difference; it gives one_partner_or_none |
| `warp` | `align_two_heatwaves` | `overlap_tracking` | wrong_answer | asked for least_total_difference; it gives same_label_for_the_same_feature |
| `warp` | `align_two_heatwaves` | `predecessor_search` | wrong_answer | asked for least_total_difference; it gives latest_at_or_before |
| `warp` | `align_two_heatwaves` | `r_tree_search` | wrong_answer | asked for least_total_difference; it gives overlaps_the_query |
| `warp` | `align_two_heatwaves` | `recompute_on_request` | wrong_answer | asked for least_total_difference; it gives same_inputs_same_result |
| `warp` | `align_two_heatwaves` | `sort_merge_join` | wrong_answer | asked for least_total_difference; it gives exact_key_match |
| `warp` | `align_two_heatwaves` | `upwind_weighted_match` | wrong_answer | asked for least_total_difference; it gives one_partner_or_none |
:::

(sentence-attribute-heatwave-to-warming)=
## Attribute heatwave to warming

> From 70 years of a region's hottest day each year and the global mean temperature, say how much more likely last summer's hottest day has become than in a climate 1.2 °C cooler, with an interval.

```{include} parses/attribute_heatwave_to_warming.md
```

**The chosen plan.** `posterior_sampling` → `gev_probability_ratio`: 0.0574 s, 130 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, heatwave_attribution_v1 (referee rung): error of the log ratio -1.24 to 3.90 over 60 records; the 90% interval held 85%
- time of posterior_sampling used beyond the sizes timed: K = 4 000 (timed up to 500, 8×), L = 20 (timed down to 40, 2×), n = 70 (timed down to 40 000, 570×), p = 4 (timed down to 16, 4×)


**Set aside by the parse:** `climate_model_ensemble`, `land_use_change`, `aerosol_forcing`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `posterior_sampling` | admitted |  |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `bootstrap_interval` | wrong_answer | needs stationary = True; declared False |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `exponential_wait_from_censored_records` | wrong_answer | asked for calibrated_interval; it gives share_acted_on_by_a_deadline |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `l_moments_fit` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `maximum_likelihood` | wrong_answer | needs asymptotic_regime = True; declared False |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `noise_from_misfits` | wrong_answer | asked for calibrated_interval; it gives noise_that_explains_the_misfits |
| `fit_then_compare_climates` | `fit_maxima_against_warming` | `variational_inference` | wrong_answer | asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior |
| `fit_then_compare_climates` | `read_probability_ratio` | `gev_probability_ratio` | admitted |  |
| `fit_then_compare_climates` | `read_probability_ratio` | `gev_return_period` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `fit_then_compare_climates` | `read_probability_ratio` | `gpd_poisson_return_period` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
:::

(sentence-chance-of-a-hot-year)=
## Chance of a hot year

> From 80 years of daily maximum temperature at a station, mark the days above a high threshold, keep the hottest day of each run so that a hot spell counts once, fit how often such peaks occur and how far they pass the threshold, and say how many years pass between two peaks that reach a given temperature, in each later year.

```{include} parses/chance_of_a_hot_year.md
```

**The chosen plan.** `empirical_quantile` → `exceeds_reference` → `runs_declustering` → `maximum_likelihood` → `gpd_poisson_return_period`: 0.0035 s, 464 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, madrid_hot_years_v1 (real truth rung), testing runs_declustering: skill -0.30 (baseline), -0.72 (five_cooler_days), -2.00 (low_threshold)

1 more plan is feasible.

**Set aside by the parse:** `season`, `global_mean_temperature`, `soil_moisture`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `peaks_over_threshold` | `set_high_threshold` | `empirical_quantile` | admitted |  |
| `peaks_over_threshold` | `set_high_threshold` | `blocked_cross_validation` | wrong_answer | asked for quantile_of_a_sample; it gives error_on_unseen_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `cloud_shaped_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `peaks_over_threshold` | `set_high_threshold` | `cohens_kappa` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `peaks_over_threshold` | `set_high_threshold` | `critical_success_index` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `peaks_over_threshold` | `set_high_threshold` | `effective_resolution_from_spectra` | wrong_answer | asked for quantile_of_a_sample; it gives smallest_resolved_scale |
| `peaks_over_threshold` | `set_high_threshold` | `empirical_variogram` | wrong_answer | asked for quantile_of_a_sample; it gives spatial_dependence |
| `peaks_over_threshold` | `set_high_threshold` | `equitable_threat_score` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `peaks_over_threshold` | `set_high_threshold` | `gaussian_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `gaussian_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `histogram_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `median_and_mad` | wrong_answer | asked for quantile_of_a_sample; it gives usual_level_and_spread |
| `peaks_over_threshold` | `set_high_threshold` | `percent_agreement` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `peaks_over_threshold` | `set_high_threshold` | `periodogram` | wrong_answer | asked for quantile_of_a_sample; it gives variance |
| `peaks_over_threshold` | `set_high_threshold` | `persistence_weighted_mean` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate |
| `peaks_over_threshold` | `set_high_threshold` | `random_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `peaks_over_threshold` | `set_high_threshold` | `rank_histogram` | wrong_answer | asked for quantile_of_a_sample; it gives rank_of_truth_uniform |
| `peaks_over_threshold` | `set_high_threshold` | `rbig_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `rbig_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `running_statistics` | wrong_answer | asked for quantile_of_a_sample; it gives mean_and_variance_so_far, usual_level_and_spread |
| `peaks_over_threshold` | `set_high_threshold` | `sample_mean_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance |
| `peaks_over_threshold` | `set_high_threshold` | `shrinkage_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives invertible_covariance |
| `peaks_over_threshold` | `set_high_threshold` | `split_conformal_interval` | wrong_answer | asked for quantile_of_a_sample; it gives calibrated_interval |
| `peaks_over_threshold` | `set_high_threshold` | `thinned_marked_point_process` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval |
| `peaks_over_threshold` | `mark_exceedances` | `exceeds_reference` | admitted |  |
| `peaks_over_threshold` | `mark_exceedances` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `peaks_over_threshold` | `mark_exceedances` | `learned_segmentation` | wrong_answer | needs trained_model_available = True; declared False |
| `peaks_over_threshold` | `mark_exceedances` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `peaks_over_threshold` | `mark_exceedances` | `threshold_mask` | unbound | no binding from the clause's nouns to its contract |
| `peaks_over_threshold` | `keep_cluster_peaks` | `runs_declustering` | admitted |  |
| `peaks_over_threshold` | `keep_cluster_peaks` | `bloom_filter_membership` | wrong_answer | asked for one_per_cluster; it gives no_false_negatives |
| `peaks_over_threshold` | `keep_cluster_peaks` | `deduplicate_by_key` | wrong_answer | asked for one_per_cluster; it gives one_row_per_key |
| `peaks_over_threshold` | `keep_cluster_peaks` | `distance_anti_join` | wrong_answer | asked for one_per_cluster; it gives none_within_radius |
| `peaks_over_threshold` | `keep_cluster_peaks` | `exact_membership` | wrong_answer | asked for one_per_cluster; it gives no_false_negatives |
| `peaks_over_threshold` | `keep_cluster_peaks` | `flag_predicate` | wrong_answer | asked for one_per_cluster; it gives all_that_pass |
| `peaks_over_threshold` | `keep_cluster_peaks` | `index_range_scan` | wrong_answer | asked for one_per_cluster; it gives key_in_range |
| `peaks_over_threshold` | `keep_cluster_peaks` | `minimum_run_length` | wrong_answer | asked for one_per_cluster; it gives all_that_pass |
| `peaks_over_threshold` | `keep_cluster_peaks` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for one_per_cluster; it gives depth_of_mixed_layer |
| `peaks_over_threshold` | `keep_cluster_peaks` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for one_per_cluster; it gives depth_of_mixed_layer |
| `peaks_over_threshold` | `keep_cluster_peaks` | `morphological_opening` | wrong_answer | asked for one_per_cluster; it gives pieces_that_hold_the_shape |
| `peaks_over_threshold` | `keep_cluster_peaks` | `pruned_scan` | wrong_answer | asked for one_per_cluster; it gives key_in_range |
| `peaks_over_threshold` | `keep_cluster_peaks` | `range_pruning` | wrong_answer | asked for one_per_cluster; it gives may_hold_a_match |
| `peaks_over_threshold` | `keep_cluster_peaks` | `reservoir_sampling` | wrong_answer | asked for one_per_cluster; it gives uniform_sample |
| `peaks_over_threshold` | `keep_cluster_peaks` | `take_at_positions` | wrong_answer | asked for one_per_cluster; it gives one_value_per_row |
| `peaks_over_threshold` | `keep_cluster_peaks` | `uncertainty_sampling` | wrong_answer | asked for one_per_cluster; it gives most_informative_within_budget |
| `peaks_over_threshold` | `keep_cluster_peaks` | `visits_that_shrink_the_error` | wrong_answer | asked for one_per_cluster; it gives most_error_removed_by_the_visits |
| `peaks_over_threshold` | `fit_threshold_excesses` | `maximum_likelihood` | admitted |  |
| `peaks_over_threshold` | `fit_threshold_excesses` | `posterior_sampling` | admitted |  |
| `peaks_over_threshold` | `fit_threshold_excesses` | `bootstrap_interval` | wrong_answer | needs stationary = True; declared False |
| `peaks_over_threshold` | `fit_threshold_excesses` | `exponential_wait_from_censored_records` | wrong_answer | asked for calibrated_interval; it gives share_acted_on_by_a_deadline |
| `peaks_over_threshold` | `fit_threshold_excesses` | `l_moments_fit` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `peaks_over_threshold` | `fit_threshold_excesses` | `noise_from_misfits` | wrong_answer | asked for calibrated_interval; it gives noise_that_explains_the_misfits |
| `peaks_over_threshold` | `fit_threshold_excesses` | `variational_inference` | wrong_answer | asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gpd_poisson_return_period` | admitted |  |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gev_probability_ratio` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gev_return_period` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
:::

(sentence-chance-of-rain-between-the-stations)=
## Chance of rain between the stations

> From which of 145 Spanish stations were wet and which were dry on 25 April 2017, map the chance of rain between them, as log odds with their variance, given how alike two places are at each distance and height.

```{include} parses/chance_of_rain_between_the_stations.md
```

**The chosen plan.** `laplace_latent_field`: 0.512 s, 2.337·10⁷ bytes at most, an error that depends on the data.
1 more plan is feasible.

**Set aside by the parse:** `covariance_fit`, `stations_crowded_in_one_region`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `map_odds` | `map_the_odds_of_rain` | `laplace_latent_field` | admitted |  |
| `map_odds` | `map_the_odds_of_rain` | `expectation_propagation` | admitted |  |
| `map_odds` | `map_the_odds_of_rain` | `binned_detection_fraction` | wrong_answer | asked for approximate_posterior; it gives probability_of_an_outcome |
| `map_odds` | `map_the_odds_of_rain` | `difference_in_differences` | wrong_answer | asked for approximate_posterior; it gives effect_against_a_comparison_group |
| `map_odds` | `map_the_odds_of_rain` | `error_propagated_gaussian_process` | wrong_answer | asked for approximate_posterior; it gives calibrated_interval |
| `map_odds` | `map_the_odds_of_rain` | `gaussian_process_regression` | wrong_answer | asked for approximate_posterior; it gives calibrated_interval |
| `map_odds` | `map_the_odds_of_rain` | `logistic_regression` | wrong_answer | asked for approximate_posterior; it gives probability_of_an_outcome |
| `map_odds` | `map_the_odds_of_rain` | `multilayer_perceptron_regression` | wrong_answer | asked for approximate_posterior; it gives best_estimate |
| `map_odds` | `map_the_odds_of_rain` | `ordinary_least_squares` | wrong_answer | asked for approximate_posterior; it gives least_squared_misfit, calibrated_interval |
| `map_odds` | `map_the_odds_of_rain` | `population_prior_fit` | wrong_answer | asked for approximate_posterior; it gives penalised_least_squares |
| `map_odds` | `map_the_odds_of_rain` | `residual_block_bootstrap` | wrong_answer | asked for approximate_posterior; it gives calibrated_interval |
| `map_odds` | `map_the_odds_of_rain` | `stochastic_gradient_descent` | wrong_answer | asked for approximate_posterior; it gives low_loss_on_held_out_data, least_squared_misfit |
| `map_odds` | `map_the_odds_of_rain` | `two_state_markov_chain` | wrong_answer | asked for approximate_posterior; it gives probability_of_an_outcome |
:::

(sentence-chance-of-rain-tomorrow)=
## Chance of rain tomorrow

> From 80 years of days at a station, give the probability that it rains tomorrow as a function of how far apart today's highest and lowest temperatures are.

```{include} parses/chance_of_rain_tomorrow.md
```

**The chosen plan.** `binned_detection_fraction`: 0.00036 s, 725 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, madrid_rain_tomorrow_v1 (real truth rung): skill 0.04 (binned)

1 more plan is feasible.

**Set aside by the parse:** `season`, `rain_today`, `pressure`, `dependence_between_consecutive_days`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `chance` | `rain_chance_by_temperature_range` | `binned_detection_fraction` | admitted |  |
| `chance` | `rain_chance_by_temperature_range` | `logistic_regression` | admitted |  |
| `chance` | `rain_chance_by_temperature_range` | `difference_in_differences` | wrong_answer | asked for probability_of_an_outcome; it gives effect_against_a_comparison_group |
| `chance` | `rain_chance_by_temperature_range` | `error_propagated_gaussian_process` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `rain_chance_by_temperature_range` | `expectation_propagation` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `rain_chance_by_temperature_range` | `gaussian_process_regression` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `rain_chance_by_temperature_range` | `laplace_latent_field` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `rain_chance_by_temperature_range` | `multilayer_perceptron_regression` | wrong_answer | asked for probability_of_an_outcome; it gives best_estimate |
| `chance` | `rain_chance_by_temperature_range` | `ordinary_least_squares` | wrong_answer | asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval |
| `chance` | `rain_chance_by_temperature_range` | `population_prior_fit` | wrong_answer | asked for probability_of_an_outcome; it gives penalised_least_squares |
| `chance` | `rain_chance_by_temperature_range` | `residual_block_bootstrap` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `rain_chance_by_temperature_range` | `stochastic_gradient_descent` | wrong_answer | asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit |
| `chance` | `rain_chance_by_temperature_range` | `two_state_markov_chain` | undetermined | needs waits_from_a_yes, which the sentence does not declare |
:::

(sentence-climate-regions-of-stations)=
## Climate regions of stations

> Split 2000 stations into eight climate regions by six summer statistics, each station in the region whose centre it is nearest.

```{include} parses/climate_regions_of_stations.md
```

**The chosen plan.** `k_means`: 0.00032 s, 32 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `regions_that_are_not_round`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `cluster` | `cluster_stations_by_climate` | `k_means` | admitted |  |
| `cluster` | `cluster_stations_by_climate` | `density_clustering` | wrong_answer | asked for nearest_centre; it gives density_connected |
| `cluster` | `cluster_stations_by_climate` | `union_find` | wrong_answer | asked for nearest_centre; it gives same_group |
:::

(sentence-count-summer-maxima-by-bin)=
## Count summer maxima by bin

> Count the summer maxima of every station and year in each 1 K bin from 25 to 50 °C.

```{include} parses/count_summer_maxima_by_bin.md
```

**The chosen plan.** `histogram`: 0.0028 s, 1.12·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `bins_of_unequal_width`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `histogram` | `histogram_of_summer_maxima` | `histogram` | admitted |  |
| `histogram` | `histogram_of_summer_maxima` | `count_distinct_sketch` | wrong_answer | asked for exact_count; it gives approximate_count |
| `histogram` | `histogram_of_summer_maxima` | `distributed_mean` | wrong_answer | asked for exact_count; it gives mean_of_a_sample |
| `histogram` | `histogram_of_summer_maxima` | `exact_distinct_count` | unbound | no binding from the clause's nouns to its contract |
| `histogram` | `histogram_of_summer_maxima` | `group_by_aggregate` | wrong_answer | asked for exact_count; it gives one_value_per_group |
| `histogram` | `histogram_of_summer_maxima` | `map_reduce` | wrong_answer | asked for exact_count; it gives same_in_any_order |
| `histogram` | `histogram_of_summer_maxima` | `prefix_sum` | wrong_answer | asked for exact_count; it gives total_so_far |
| `histogram` | `histogram_of_summer_maxima` | `region_summary` | wrong_answer | asked for exact_count; it gives records_with_attributes |
| `histogram` | `histogram_of_summer_maxima` | `running_window_by_prefix_sums` | wrong_answer | asked for exact_count; it gives one_value_per_row |
| `histogram` | `histogram_of_summer_maxima` | `sample_maximum` | wrong_answer | asked for exact_count; it gives extreme_of_a_sample |
| `histogram` | `histogram_of_summer_maxima` | `sample_mean` | wrong_answer | asked for exact_count; it gives mean_of_a_sample |
| `histogram` | `histogram_of_summer_maxima` | `stitch_patches` | wrong_answer | asked for exact_count; it gives weighted_blend |
| `histogram` | `histogram_of_summer_maxima` | `window_aggregate` | wrong_answer | asked for exact_count; it gives one_value_per_row |
:::

(sentence-decide-heat-warnings)=
## Decide heat warnings

> For each of 50 Spanish provinces, issue a heat warning level from the forecast probability of an extreme, a moderate and no heatwave in three days, and the civil protection's costs of each level for each outcome.

```{include} parses/decide_heat_warnings.md
```

**The chosen plan.** `expected_loss_decision`: 4.5e-07 s, 400 bytes at most, a relative error of 0.

**Set aside by the parse:** `calibration_of_the_forecast`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `decide` | `choose_heat_warnings` | `expected_loss_decision` | admitted |  |
| `decide` | `choose_heat_warnings` | `fixed_threshold_decision` | wrong_answer | needs losses_symmetric = True; declared False |
:::

(sentence-drought-at-each-heatwave-onset)=
## Drought at each heatwave onset

> Give each of 400 Iberian heatwaves the weekly drought map in force when it began.

```{include} parses/drought_at_each_heatwave_onset.md
```

**The chosen plan.** `as_of_join`: 3.46e-05 s, 104 000 bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of as_of_join used beyond the sizes timed: nl = 400 (timed down to 5 000, 12×), nr = 2 090 (timed down to 8 760, 4.2×)
- memory of as_of_join used beyond the sizes timed: nl = 400 (timed down to 5 000, 12×), nr = 2 090 (timed down to 8 760, 4.2×)


**Set aside by the parse:** `drought_maps_issued_late`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `as_of` | `drought_in_force_at_onset` | `as_of_join` | admitted |  |
| `as_of` | `drought_in_force_at_onset` | `ball_tree_radius_query` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `as_of` | `drought_in_force_at_onset` | `binary_search` | wrong_answer | asked for latest_at_or_before; it gives insertion_position |
| `as_of` | `drought_in_force_at_onset` | `containment_join` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `as_of` | `drought_in_force_at_onset` | `content_addressed_cache` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `as_of` | `drought_in_force_at_onset` | `dynamic_time_warping` | wrong_answer | asked for latest_at_or_before; it gives least_total_difference |
| `as_of` | `drought_in_force_at_onset` | `grid_index_search` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `as_of` | `drought_in_force_at_onset` | `hash_lookup` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `as_of` | `drought_in_force_at_onset` | `interval_tree_query` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `as_of` | `drought_in_force_at_onset` | `kd_tree_search` | wrong_answer | asked for latest_at_or_before; it gives nearest_stored_point |
| `as_of` | `drought_in_force_at_onset` | `nearest_centroid_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `as_of` | `drought_in_force_at_onset` | `nearest_neighbour_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `as_of` | `drought_in_force_at_onset` | `overlap_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `as_of` | `drought_in_force_at_onset` | `predecessor_search` | undetermined | needs sorted_input, which the sentence does not declare |
| `as_of` | `drought_in_force_at_onset` | `r_tree_search` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `as_of` | `drought_in_force_at_onset` | `recompute_on_request` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `as_of` | `drought_in_force_at_onset` | `sort_merge_join` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `as_of` | `drought_in_force_at_onset` | `upwind_weighted_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
:::

(sentence-error-of-a-map-where-no-station-stands)=
## Error of a map where no station stands

> Estimate how far off the map of the mean daytime high is in a part of Spain with no station, from 149 stations of which half stand in one corner of the country.

```{include} parses/error_of_a_map_where_no_station_stands.md
```

**The chosen plan.** `blocked_cross_validation`: 0.081 s, 1 200 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, spain_error_on_unseen_regions_v1 (real truth rung): skill 0.05 (baseline), 0.01 (as_large_as_the_region), 0.04 (small_squares)


**Set aside by the parse:** `other_countries_and_climates`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `blocked_cross_validation` | admitted |  |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `cloud_shaped_holdout` | wrong_answer | asked for error_on_unseen_blocks; it gives error_where_missing |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `cohens_kappa` | wrong_answer | asked for error_on_unseen_blocks; it gives agreement_beyond_chance |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `critical_success_index` | wrong_answer | asked for error_on_unseen_blocks; it gives event_detection_skill |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `effective_resolution_from_spectra` | wrong_answer | asked for error_on_unseen_blocks; it gives smallest_resolved_scale |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `empirical_quantile` | wrong_answer | asked for error_on_unseen_blocks; it gives quantile_of_a_sample |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `empirical_variogram` | wrong_answer | asked for error_on_unseen_blocks; it gives spatial_dependence |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `equitable_threat_score` | wrong_answer | asked for error_on_unseen_blocks; it gives event_detection_skill |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `gaussian_mutual_information` | wrong_answer | asked for error_on_unseen_blocks; it gives information_between_blocks |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `gaussian_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `histogram_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `median_and_mad` | wrong_answer | asked for error_on_unseen_blocks; it gives usual_level_and_spread |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `percent_agreement` | wrong_answer | asked for error_on_unseen_blocks; it gives agreement_beyond_chance |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `periodogram` | wrong_answer | asked for error_on_unseen_blocks; it gives variance |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `persistence_weighted_mean` | wrong_answer | asked for error_on_unseen_blocks; it gives best_estimate |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `random_holdout` | wrong_answer | asked for error_on_unseen_blocks; it gives error_where_missing |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `rank_histogram` | wrong_answer | asked for error_on_unseen_blocks; it gives rank_of_truth_uniform |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `rbig_mutual_information` | wrong_answer | asked for error_on_unseen_blocks; it gives information_between_blocks |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `rbig_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `running_statistics` | wrong_answer | asked for error_on_unseen_blocks; it gives mean_and_variance_so_far, usual_level_and_spread |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `sample_mean_covariance` | wrong_answer | asked for error_on_unseen_blocks; it gives sample_statistics, invertible_covariance |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `shrinkage_covariance` | wrong_answer | asked for error_on_unseen_blocks; it gives invertible_covariance |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `split_conformal_interval` | wrong_answer | asked for error_on_unseen_blocks; it gives calibrated_interval |
| `blocked` | `score_mean_high_map_on_unseen_blocks` | `thinned_marked_point_process` | wrong_answer | asked for error_on_unseen_blocks; it gives best_estimate, calibrated_interval |
:::

(sentence-estimate-heat-return-period)=
## Estimate heat return period

> From 40 years of daily maximum temperature averaged over a region, say how often a given temperature is reached, at the start of the record and now, with an interval.

```{include} parses/estimate_heat_return_period.md
```

**The chosen plan.** `sample_maximum` → `posterior_sampling` → `gev_return_period`: 0.0335 s, 129 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of posterior_sampling used beyond the sizes timed: K = 4 000 (timed up to 500, 8×), L = 20 (timed down to 40, 2×), n = 40 (timed down to 40 000, 1 000×), p = 4 (timed down to 16, 4×)

1 more plan is feasible.

**Set aside by the parse:** `season`, `global_mean_temperature`, `humidity`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `block_maxima` | `take_annual_maximum` | `sample_maximum` | admitted |  |
| `block_maxima` | `take_annual_maximum` | `count_distinct_sketch` | wrong_answer | asked for extreme_of_a_sample; it gives approximate_count |
| `block_maxima` | `take_annual_maximum` | `distributed_mean` | wrong_answer | asked for extreme_of_a_sample; it gives mean_of_a_sample |
| `block_maxima` | `take_annual_maximum` | `exact_distinct_count` | wrong_answer | asked for extreme_of_a_sample; it gives approximate_count, exact_count |
| `block_maxima` | `take_annual_maximum` | `group_by_aggregate` | wrong_answer | asked for extreme_of_a_sample; it gives one_value_per_group |
| `block_maxima` | `take_annual_maximum` | `histogram` | wrong_answer | asked for extreme_of_a_sample; it gives exact_count |
| `block_maxima` | `take_annual_maximum` | `map_reduce` | wrong_answer | asked for extreme_of_a_sample; it gives same_in_any_order |
| `block_maxima` | `take_annual_maximum` | `prefix_sum` | wrong_answer | asked for extreme_of_a_sample; it gives total_so_far |
| `block_maxima` | `take_annual_maximum` | `region_summary` | wrong_answer | asked for extreme_of_a_sample; it gives records_with_attributes |
| `block_maxima` | `take_annual_maximum` | `running_window_by_prefix_sums` | wrong_answer | asked for extreme_of_a_sample; it gives one_value_per_row |
| `block_maxima` | `take_annual_maximum` | `sample_mean` | wrong_answer | asked for extreme_of_a_sample; it gives mean_of_a_sample |
| `block_maxima` | `take_annual_maximum` | `stitch_patches` | wrong_answer | asked for extreme_of_a_sample; it gives weighted_blend |
| `block_maxima` | `take_annual_maximum` | `window_aggregate` | wrong_answer | asked for extreme_of_a_sample; it gives one_value_per_row |
| `block_maxima` | `fit_annual_maxima` | `posterior_sampling` | admitted |  |
| `block_maxima` | `fit_annual_maxima` | `bootstrap_interval` | wrong_answer | needs stationary = True; declared False |
| `block_maxima` | `fit_annual_maxima` | `exponential_wait_from_censored_records` | wrong_answer | asked for calibrated_interval; it gives share_acted_on_by_a_deadline |
| `block_maxima` | `fit_annual_maxima` | `l_moments_fit` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `block_maxima` | `fit_annual_maxima` | `maximum_likelihood` | wrong_answer | needs asymptotic_regime = True; declared False |
| `block_maxima` | `fit_annual_maxima` | `noise_from_misfits` | wrong_answer | asked for calibrated_interval; it gives noise_that_explains_the_misfits |
| `block_maxima` | `fit_annual_maxima` | `variational_inference` | wrong_answer | asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior |
| `block_maxima` | `read_block_return_period` | `gev_return_period` | admitted |  |
| `block_maxima` | `read_block_return_period` | `gev_probability_ratio` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `block_maxima` | `read_block_return_period` | `gpd_poisson_return_period` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `peaks_over_threshold` | `set_high_threshold` | `empirical_quantile` | admitted |  |
| `peaks_over_threshold` | `set_high_threshold` | `blocked_cross_validation` | wrong_answer | asked for quantile_of_a_sample; it gives error_on_unseen_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `cloud_shaped_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `peaks_over_threshold` | `set_high_threshold` | `cohens_kappa` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `peaks_over_threshold` | `set_high_threshold` | `critical_success_index` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `peaks_over_threshold` | `set_high_threshold` | `effective_resolution_from_spectra` | wrong_answer | asked for quantile_of_a_sample; it gives smallest_resolved_scale |
| `peaks_over_threshold` | `set_high_threshold` | `empirical_variogram` | wrong_answer | asked for quantile_of_a_sample; it gives spatial_dependence |
| `peaks_over_threshold` | `set_high_threshold` | `equitable_threat_score` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `peaks_over_threshold` | `set_high_threshold` | `gaussian_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `gaussian_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `histogram_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `median_and_mad` | wrong_answer | asked for quantile_of_a_sample; it gives usual_level_and_spread |
| `peaks_over_threshold` | `set_high_threshold` | `percent_agreement` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `peaks_over_threshold` | `set_high_threshold` | `periodogram` | wrong_answer | asked for quantile_of_a_sample; it gives variance |
| `peaks_over_threshold` | `set_high_threshold` | `persistence_weighted_mean` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate |
| `peaks_over_threshold` | `set_high_threshold` | `random_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `peaks_over_threshold` | `set_high_threshold` | `rank_histogram` | wrong_answer | asked for quantile_of_a_sample; it gives rank_of_truth_uniform |
| `peaks_over_threshold` | `set_high_threshold` | `rbig_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `peaks_over_threshold` | `set_high_threshold` | `rbig_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `peaks_over_threshold` | `set_high_threshold` | `running_statistics` | wrong_answer | asked for quantile_of_a_sample; it gives mean_and_variance_so_far, usual_level_and_spread |
| `peaks_over_threshold` | `set_high_threshold` | `sample_mean_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance |
| `peaks_over_threshold` | `set_high_threshold` | `shrinkage_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives invertible_covariance |
| `peaks_over_threshold` | `set_high_threshold` | `split_conformal_interval` | wrong_answer | asked for quantile_of_a_sample; it gives calibrated_interval |
| `peaks_over_threshold` | `set_high_threshold` | `thinned_marked_point_process` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval |
| `peaks_over_threshold` | `mark_exceedances` | `exceeds_reference` | admitted |  |
| `peaks_over_threshold` | `mark_exceedances` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `peaks_over_threshold` | `mark_exceedances` | `learned_segmentation` | wrong_answer | needs trained_model_available = True; declared False |
| `peaks_over_threshold` | `mark_exceedances` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `peaks_over_threshold` | `mark_exceedances` | `threshold_mask` | unbound | no binding from the clause's nouns to its contract |
| `peaks_over_threshold` | `keep_cluster_peaks` | `runs_declustering` | admitted |  |
| `peaks_over_threshold` | `keep_cluster_peaks` | `bloom_filter_membership` | wrong_answer | asked for one_per_cluster; it gives no_false_negatives |
| `peaks_over_threshold` | `keep_cluster_peaks` | `deduplicate_by_key` | wrong_answer | asked for one_per_cluster; it gives one_row_per_key |
| `peaks_over_threshold` | `keep_cluster_peaks` | `distance_anti_join` | wrong_answer | asked for one_per_cluster; it gives none_within_radius |
| `peaks_over_threshold` | `keep_cluster_peaks` | `exact_membership` | wrong_answer | asked for one_per_cluster; it gives no_false_negatives |
| `peaks_over_threshold` | `keep_cluster_peaks` | `flag_predicate` | wrong_answer | asked for one_per_cluster; it gives all_that_pass |
| `peaks_over_threshold` | `keep_cluster_peaks` | `index_range_scan` | wrong_answer | asked for one_per_cluster; it gives key_in_range |
| `peaks_over_threshold` | `keep_cluster_peaks` | `minimum_run_length` | wrong_answer | asked for one_per_cluster; it gives all_that_pass |
| `peaks_over_threshold` | `keep_cluster_peaks` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for one_per_cluster; it gives depth_of_mixed_layer |
| `peaks_over_threshold` | `keep_cluster_peaks` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for one_per_cluster; it gives depth_of_mixed_layer |
| `peaks_over_threshold` | `keep_cluster_peaks` | `morphological_opening` | wrong_answer | asked for one_per_cluster; it gives pieces_that_hold_the_shape |
| `peaks_over_threshold` | `keep_cluster_peaks` | `pruned_scan` | wrong_answer | asked for one_per_cluster; it gives key_in_range |
| `peaks_over_threshold` | `keep_cluster_peaks` | `range_pruning` | wrong_answer | asked for one_per_cluster; it gives may_hold_a_match |
| `peaks_over_threshold` | `keep_cluster_peaks` | `reservoir_sampling` | wrong_answer | asked for one_per_cluster; it gives uniform_sample |
| `peaks_over_threshold` | `keep_cluster_peaks` | `take_at_positions` | wrong_answer | asked for one_per_cluster; it gives one_value_per_row |
| `peaks_over_threshold` | `keep_cluster_peaks` | `uncertainty_sampling` | wrong_answer | asked for one_per_cluster; it gives most_informative_within_budget |
| `peaks_over_threshold` | `keep_cluster_peaks` | `visits_that_shrink_the_error` | wrong_answer | asked for one_per_cluster; it gives most_error_removed_by_the_visits |
| `peaks_over_threshold` | `fit_threshold_excesses` | `posterior_sampling` | admitted |  |
| `peaks_over_threshold` | `fit_threshold_excesses` | `bootstrap_interval` | wrong_answer | needs stationary = True; declared False |
| `peaks_over_threshold` | `fit_threshold_excesses` | `exponential_wait_from_censored_records` | wrong_answer | asked for calibrated_interval; it gives share_acted_on_by_a_deadline |
| `peaks_over_threshold` | `fit_threshold_excesses` | `l_moments_fit` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `peaks_over_threshold` | `fit_threshold_excesses` | `maximum_likelihood` | wrong_answer | needs asymptotic_regime = True; declared False |
| `peaks_over_threshold` | `fit_threshold_excesses` | `noise_from_misfits` | wrong_answer | asked for calibrated_interval; it gives noise_that_explains_the_misfits |
| `peaks_over_threshold` | `fit_threshold_excesses` | `variational_inference` | wrong_answer | asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gpd_poisson_return_period` | admitted |  |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gev_probability_ratio` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `peaks_over_threshold` | `read_exceedance_return_period` | `gev_return_period` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
:::

(sentence-find-heatwave-events)=
## Find heatwave events

> From 40 years of daily maximum temperature on a regional grid, find every heatwave: when it started, how long it lasted, how far it reached and how hot it got.

```{include} parses/find_heatwave_events.md
```

**The chosen plan.** `empirical_quantile` → `exceeds_reference` → `minimum_run_length` → `connected_components` → `region_summary`: 92.8 s, 2.338·10⁹ bytes at most, an error that depends on the data.

**Set aside by the parse:** `humidity`, `night_temperature`, `population`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `empirical_quantile` | admitted |  |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `blocked_cross_validation` | wrong_answer | asked for quantile_of_a_sample; it gives error_on_unseen_blocks |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `cloud_shaped_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `cohens_kappa` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `critical_success_index` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `effective_resolution_from_spectra` | wrong_answer | asked for quantile_of_a_sample; it gives smallest_resolved_scale |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `empirical_variogram` | wrong_answer | asked for quantile_of_a_sample; it gives spatial_dependence |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `equitable_threat_score` | wrong_answer | asked for quantile_of_a_sample; it gives event_detection_skill |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `gaussian_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `gaussian_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `histogram_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `median_and_mad` | wrong_answer | asked for quantile_of_a_sample; it gives usual_level_and_spread |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `percent_agreement` | wrong_answer | asked for quantile_of_a_sample; it gives agreement_beyond_chance |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `periodogram` | wrong_answer | asked for quantile_of_a_sample; it gives variance |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `persistence_weighted_mean` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `random_holdout` | wrong_answer | asked for quantile_of_a_sample; it gives error_where_missing |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `rank_histogram` | wrong_answer | asked for quantile_of_a_sample; it gives rank_of_truth_uniform |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `rbig_mutual_information` | wrong_answer | asked for quantile_of_a_sample; it gives information_between_blocks |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `rbig_total_correlation` | wrong_answer | asked for quantile_of_a_sample; it gives information_shared_by_features |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `running_statistics` | wrong_answer | asked for quantile_of_a_sample; it gives mean_and_variance_so_far, usual_level_and_spread |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `sample_mean_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `shrinkage_covariance` | wrong_answer | asked for quantile_of_a_sample; it gives invertible_covariance |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `split_conformal_interval` | wrong_answer | asked for quantile_of_a_sample; it gives calibrated_interval |
| `threshold_persist_join_summarise` | `estimate_heat_threshold` | `thinned_marked_point_process` | wrong_answer | asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval |
| `threshold_persist_join_summarise` | `mark_hot_days` | `exceeds_reference` | admitted |  |
| `threshold_persist_join_summarise` | `mark_hot_days` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `threshold_persist_join_summarise` | `mark_hot_days` | `learned_segmentation` | wrong_answer | needs trained_model_available = True; declared False |
| `threshold_persist_join_summarise` | `mark_hot_days` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `threshold_persist_join_summarise` | `mark_hot_days` | `threshold_mask` | unbound | no binding from the clause's nouns to its contract |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `minimum_run_length` | admitted |  |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `bloom_filter_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `deduplicate_by_key` | wrong_answer | asked for all_that_pass; it gives one_row_per_key |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `distance_anti_join` | wrong_answer | asked for all_that_pass; it gives none_within_radius |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `exact_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `flag_predicate` | unbound | no binding from the clause's nouns to its contract |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `index_range_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `morphological_opening` | wrong_answer | asked for all_that_pass; it gives pieces_that_hold_the_shape |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `pruned_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `range_pruning` | wrong_answer | asked for all_that_pass; it gives may_hold_a_match |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `reservoir_sampling` | wrong_answer | asked for all_that_pass; it gives uniform_sample |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `runs_declustering` | wrong_answer | asked for all_that_pass; it gives one_per_cluster |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `take_at_positions` | wrong_answer | asked for all_that_pass; it gives one_value_per_row |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `uncertainty_sampling` | wrong_answer | asked for all_that_pass; it gives most_informative_within_budget |
| `threshold_persist_join_summarise` | `keep_persistent_heat` | `visits_that_shrink_the_error` | wrong_answer | asked for all_that_pass; it gives most_error_removed_by_the_visits |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `connected_components` | admitted |  |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `breadth_first_search` | wrong_answer | asked for one_group_per_connected_region; it gives by_hops_from_start |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `depth_first_search` | wrong_answer | asked for one_group_per_connected_region; it gives by_discovery |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `dijkstra_shortest_path` | wrong_answer | asked for one_group_per_connected_region; it gives cheapest_path_cost |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `distance_transform` | wrong_answer | asked for one_group_per_connected_region; it gives distance_to_nearest |
| `threshold_persist_join_summarise` | `join_into_heatwaves` | `incremental_recompute` | wrong_answer | asked for one_group_per_connected_region; it gives downstream_of_a_change |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `region_summary` | admitted |  |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `count_distinct_sketch` | wrong_answer | asked for records_with_attributes; it gives approximate_count |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `distributed_mean` | wrong_answer | asked for records_with_attributes; it gives mean_of_a_sample |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `exact_distinct_count` | wrong_answer | asked for records_with_attributes; it gives approximate_count, exact_count |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `group_by_aggregate` | wrong_answer | asked for records_with_attributes; it gives one_value_per_group |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `histogram` | wrong_answer | asked for records_with_attributes; it gives exact_count |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `map_reduce` | wrong_answer | asked for records_with_attributes; it gives same_in_any_order |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `prefix_sum` | wrong_answer | asked for records_with_attributes; it gives total_so_far |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `running_window_by_prefix_sums` | wrong_answer | asked for records_with_attributes; it gives one_value_per_row |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `sample_maximum` | wrong_answer | asked for records_with_attributes; it gives extreme_of_a_sample |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `sample_mean` | wrong_answer | asked for records_with_attributes; it gives mean_of_a_sample |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `stitch_patches` | wrong_answer | asked for records_with_attributes; it gives weighted_blend |
| `threshold_persist_join_summarise` | `summarise_heatwave` | `window_aggregate` | wrong_answer | asked for records_with_attributes; it gives one_value_per_row |
:::

(sentence-fit-hottest-day-of-the-year)=
## Fit hottest day of the year

> From 70 to 100 years of a station's hottest day each year and the global mean temperature, find the distribution of the hottest day of a year that fits them best, its centre moving with the warming, so that it can be read at a later year's warming.

```{include} parses/fit_hottest_day_of_the_year.md
```

**The chosen plan.** `maximum_likelihood`: 0.0008 s, 3 200 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, madrid_hottest_day_v1 (real truth rung): skill 0.36 (baseline), 0.17 (last_fifteen_years)


**Set aside by the parse:** `warming_of_the_later_years`, `error_of_the_fitted_parameters`, `soil_moisture`, `station_moves`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit` | `fit_hottest_day_against_warming` | `maximum_likelihood` | admitted |  |
| `fit` | `fit_hottest_day_against_warming` | `bootstrap_interval` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fit` | `fit_hottest_day_against_warming` | `exponential_wait_from_censored_records` | wrong_answer | asked for best_estimate; it gives share_acted_on_by_a_deadline |
| `fit` | `fit_hottest_day_against_warming` | `l_moments_fit` | wrong_answer | needs stationary = True; declared False |
| `fit` | `fit_hottest_day_against_warming` | `noise_from_misfits` | wrong_answer | asked for best_estimate; it gives noise_that_explains_the_misfits |
| `fit` | `fit_hottest_day_against_warming` | `posterior_sampling` | wrong_answer | asked for best_estimate; it gives calibrated_interval, approximate_posterior |
| `fit` | `fit_hottest_day_against_warming` | `variational_inference` | wrong_answer | asked for best_estimate; it gives closest_in_the_family, approximate_posterior |
:::

(sentence-fit-many-stations-together)=
## Fit many stations together

> Fit the distribution of annual maximum temperature at 2000 European stations together, with a location that moves with warming and regional parameters they share, and give an approximate posterior of all 6000 parameters within three hours.

```{include} parses/fit_many_stations_together.md
```

**The chosen plan.** `variational_inference`: 70 s, 1.12·10⁶ bytes at most, an error that depends on the data.
1 more plan is feasible.

**Set aside by the parse:** `dependence_between_neighbouring_stations`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `hierarchical` | `fit_hierarchical_gev` | `variational_inference` | admitted |  |
| `hierarchical` | `fit_hierarchical_gev` | `posterior_sampling` | admitted |  |
| `hierarchical` | `fit_hierarchical_gev` | `bootstrap_interval` | wrong_answer | asked for approximate_posterior; it gives calibrated_interval |
| `hierarchical` | `fit_hierarchical_gev` | `exponential_wait_from_censored_records` | wrong_answer | asked for approximate_posterior; it gives share_acted_on_by_a_deadline |
| `hierarchical` | `fit_hierarchical_gev` | `l_moments_fit` | wrong_answer | asked for approximate_posterior; it gives best_estimate |
| `hierarchical` | `fit_hierarchical_gev` | `maximum_likelihood` | wrong_answer | asked for approximate_posterior; it gives best_estimate, calibrated_interval |
| `hierarchical` | `fit_hierarchical_gev` | `noise_from_misfits` | wrong_answer | asked for approximate_posterior; it gives noise_that_explains_the_misfits |
:::

(sentence-forecast-next-day-temperature)=
## Forecast next day temperature

> From 80 years of daily highest temperatures at a station, forecast tomorrow's from the last seven days, on every day of ten later years.

```{include} parses/forecast_next_day_temperature.md
```

**The chosen plan.** `multilayer_perceptron_regression`: 16.5 s, 1.894·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, madrid_next_day_network_v1 (real truth rung): skill 0.01 (baseline), -0.04 (never_saw_heat)


**Set aside by the parse:** `warming_since_the_training_years`, `day_of_the_year`, `weather_elsewhere`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `network` | `learn_next_day_from_past_week` | `multilayer_perceptron_regression` | admitted |  |
| `network` | `learn_next_day_from_past_week` | `binned_detection_fraction` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
| `network` | `learn_next_day_from_past_week` | `difference_in_differences` | wrong_answer | asked for best_estimate; it gives effect_against_a_comparison_group |
| `network` | `learn_next_day_from_past_week` | `error_propagated_gaussian_process` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `network` | `learn_next_day_from_past_week` | `expectation_propagation` | wrong_answer | asked for best_estimate; it gives approximate_posterior |
| `network` | `learn_next_day_from_past_week` | `gaussian_process_regression` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `network` | `learn_next_day_from_past_week` | `laplace_latent_field` | wrong_answer | asked for best_estimate; it gives approximate_posterior |
| `network` | `learn_next_day_from_past_week` | `logistic_regression` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
| `network` | `learn_next_day_from_past_week` | `ordinary_least_squares` | wrong_answer | asked for best_estimate; it gives least_squared_misfit, calibrated_interval |
| `network` | `learn_next_day_from_past_week` | `population_prior_fit` | wrong_answer | asked for best_estimate; it gives penalised_least_squares |
| `network` | `learn_next_day_from_past_week` | `residual_block_bootstrap` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `network` | `learn_next_day_from_past_week` | `stochastic_gradient_descent` | wrong_answer | asked for best_estimate; it gives low_loss_on_held_out_data, least_squared_misfit |
| `network` | `learn_next_day_from_past_week` | `two_state_markov_chain` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
:::

(sentence-heatwave-chance-by-soil-moisture)=
## Heatwave chance by soil moisture

> From 20 000 summer days at a station, give the probability that a day is a heatwave day as a function of the soil moisture deficit.

```{include} parses/heatwave_chance_by_soil_moisture.md
```

**The chosen plan.** `binned_detection_fraction`: 0.00024 s, 483 000 bytes at most, an error that depends on the data.
1 more plan is feasible.

**Set aside by the parse:** `dependence_between_consecutive_days`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `chance` | `heatwave_chance_by_deficit` | `binned_detection_fraction` | admitted |  |
| `chance` | `heatwave_chance_by_deficit` | `logistic_regression` | admitted |  |
| `chance` | `heatwave_chance_by_deficit` | `difference_in_differences` | wrong_answer | asked for probability_of_an_outcome; it gives effect_against_a_comparison_group |
| `chance` | `heatwave_chance_by_deficit` | `error_propagated_gaussian_process` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `heatwave_chance_by_deficit` | `expectation_propagation` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `heatwave_chance_by_deficit` | `gaussian_process_regression` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `heatwave_chance_by_deficit` | `laplace_latent_field` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `heatwave_chance_by_deficit` | `multilayer_perceptron_regression` | wrong_answer | asked for probability_of_an_outcome; it gives best_estimate |
| `chance` | `heatwave_chance_by_deficit` | `ordinary_least_squares` | wrong_answer | asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval |
| `chance` | `heatwave_chance_by_deficit` | `population_prior_fit` | wrong_answer | asked for probability_of_an_outcome; it gives penalised_least_squares |
| `chance` | `heatwave_chance_by_deficit` | `residual_block_bootstrap` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `heatwave_chance_by_deficit` | `stochastic_gradient_descent` | wrong_answer | asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit |
| `chance` | `heatwave_chance_by_deficit` | `two_state_markov_chain` | undetermined | needs waits_from_a_yes, which the sentence does not declare |
:::

(sentence-how-alike-are-nearby-stations)=
## How alike are nearby stations

> From the mean daytime high at 149 Spanish stations, once the effect of height is taken out, give half the mean squared difference of two stations at each distance, to set the covariance of a map.

```{include} parses/how_alike_are_nearby_stations.md
```

**The chosen plan.** `empirical_variogram`: 4.44e-05 s, 178 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, spain_mean_high_map_v1 (real truth rung): skill 0.01 (against_likelihood)


**Set aside by the parse:** `stations_crowded_in_one_region`, `a_sea_between_two_stations`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `variogram` | `mean_high_variogram` | `empirical_variogram` | admitted |  |
| `variogram` | `mean_high_variogram` | `blocked_cross_validation` | wrong_answer | asked for spatial_dependence; it gives error_on_unseen_blocks |
| `variogram` | `mean_high_variogram` | `cloud_shaped_holdout` | wrong_answer | asked for spatial_dependence; it gives error_where_missing |
| `variogram` | `mean_high_variogram` | `cohens_kappa` | wrong_answer | asked for spatial_dependence; it gives agreement_beyond_chance |
| `variogram` | `mean_high_variogram` | `critical_success_index` | wrong_answer | asked for spatial_dependence; it gives event_detection_skill |
| `variogram` | `mean_high_variogram` | `effective_resolution_from_spectra` | wrong_answer | asked for spatial_dependence; it gives smallest_resolved_scale |
| `variogram` | `mean_high_variogram` | `empirical_quantile` | wrong_answer | asked for spatial_dependence; it gives quantile_of_a_sample |
| `variogram` | `mean_high_variogram` | `equitable_threat_score` | wrong_answer | asked for spatial_dependence; it gives event_detection_skill |
| `variogram` | `mean_high_variogram` | `gaussian_mutual_information` | wrong_answer | asked for spatial_dependence; it gives information_between_blocks |
| `variogram` | `mean_high_variogram` | `gaussian_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `mean_high_variogram` | `histogram_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `mean_high_variogram` | `median_and_mad` | wrong_answer | asked for spatial_dependence; it gives usual_level_and_spread |
| `variogram` | `mean_high_variogram` | `percent_agreement` | wrong_answer | asked for spatial_dependence; it gives agreement_beyond_chance |
| `variogram` | `mean_high_variogram` | `periodogram` | wrong_answer | asked for spatial_dependence; it gives variance |
| `variogram` | `mean_high_variogram` | `persistence_weighted_mean` | wrong_answer | asked for spatial_dependence; it gives best_estimate |
| `variogram` | `mean_high_variogram` | `random_holdout` | wrong_answer | asked for spatial_dependence; it gives error_where_missing |
| `variogram` | `mean_high_variogram` | `rank_histogram` | wrong_answer | asked for spatial_dependence; it gives rank_of_truth_uniform |
| `variogram` | `mean_high_variogram` | `rbig_mutual_information` | wrong_answer | asked for spatial_dependence; it gives information_between_blocks |
| `variogram` | `mean_high_variogram` | `rbig_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `mean_high_variogram` | `running_statistics` | wrong_answer | asked for spatial_dependence; it gives mean_and_variance_so_far, usual_level_and_spread |
| `variogram` | `mean_high_variogram` | `sample_mean_covariance` | wrong_answer | asked for spatial_dependence; it gives sample_statistics, invertible_covariance |
| `variogram` | `mean_high_variogram` | `shrinkage_covariance` | wrong_answer | asked for spatial_dependence; it gives invertible_covariance |
| `variogram` | `mean_high_variogram` | `split_conformal_interval` | wrong_answer | asked for spatial_dependence; it gives calibrated_interval |
| `variogram` | `mean_high_variogram` | `thinned_marked_point_process` | wrong_answer | asked for spatial_dependence; it gives best_estimate, calibrated_interval |
:::

(sentence-intervals-around-next-day-temperature)=
## Intervals around next day temperature

> Give a 90 % interval around a forecast of tomorrow's highest temperature at a station, on every day of ten years, from the errors of the same forecast on the ten years before.

```{include} parses/intervals_around_next_day_temperature.md
```

**The chosen plan.** `split_conformal_interval`: 8.03e-05 s, 29 200 bytes at most, a relative error of 0.

Beside it, as selection reports them:

- bench, madrid_next_day_interval_v1 (real truth rung): skill 0.00 (baseline), 0.00 (each_season), 0.03 (calibrated_in_summer); the 90% interval held 90%


**Set aside by the parse:** `coverage_in_each_season`, `warming_between_the_decades`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `conformal` | `interval_around_next_day` | `split_conformal_interval` | admitted |  |
| `conformal` | `interval_around_next_day` | `blocked_cross_validation` | wrong_answer | asked for calibrated_interval; it gives error_on_unseen_blocks |
| `conformal` | `interval_around_next_day` | `cloud_shaped_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `conformal` | `interval_around_next_day` | `cohens_kappa` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `conformal` | `interval_around_next_day` | `critical_success_index` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `conformal` | `interval_around_next_day` | `effective_resolution_from_spectra` | wrong_answer | asked for calibrated_interval; it gives smallest_resolved_scale |
| `conformal` | `interval_around_next_day` | `empirical_quantile` | wrong_answer | asked for calibrated_interval; it gives quantile_of_a_sample |
| `conformal` | `interval_around_next_day` | `empirical_variogram` | wrong_answer | asked for calibrated_interval; it gives spatial_dependence |
| `conformal` | `interval_around_next_day` | `equitable_threat_score` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `conformal` | `interval_around_next_day` | `gaussian_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `conformal` | `interval_around_next_day` | `gaussian_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `interval_around_next_day` | `histogram_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `interval_around_next_day` | `median_and_mad` | wrong_answer | asked for calibrated_interval; it gives usual_level_and_spread |
| `conformal` | `interval_around_next_day` | `percent_agreement` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `conformal` | `interval_around_next_day` | `periodogram` | wrong_answer | asked for calibrated_interval; it gives variance |
| `conformal` | `interval_around_next_day` | `persistence_weighted_mean` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `conformal` | `interval_around_next_day` | `random_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `conformal` | `interval_around_next_day` | `rank_histogram` | wrong_answer | asked for calibrated_interval; it gives rank_of_truth_uniform |
| `conformal` | `interval_around_next_day` | `rbig_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `conformal` | `interval_around_next_day` | `rbig_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `interval_around_next_day` | `running_statistics` | wrong_answer | asked for calibrated_interval; it gives mean_and_variance_so_far, usual_level_and_spread |
| `conformal` | `interval_around_next_day` | `sample_mean_covariance` | wrong_answer | asked for calibrated_interval; it gives sample_statistics, invertible_covariance |
| `conformal` | `interval_around_next_day` | `shrinkage_covariance` | wrong_answer | asked for calibrated_interval; it gives invertible_covariance |
| `conformal` | `interval_around_next_day` | `thinned_marked_point_process` | undetermined | needs detection_probability_known, which the sentence does not declare |
:::

(sentence-map-the-mean-daytime-high)=
## Map the mean daytime high

> Map the mean daytime high of ten years over Spain from 149 stations, once the effect of height is taken out, as the best linear estimate in every cell.

```{include} parses/map_the_mean_daytime_high.md
```

**The chosen plan.** `optimal_interpolation`: 0.0403 s, 1.672·10⁸ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, spain_mean_high_map_v1 (real truth rung): skill 0.54 (baseline), 0.78 (far_from_the_line), -0.07 (range_ten_times_too_short), -3.70 (height_left_in), 0.34 (against_nearest_stations)
- time of optimal_interpolation used beyond the sizes timed: M = 149 (timed down to 500, 3.4×), N = 20 000 (timed up to 10 000, 2×)
- memory of optimal_interpolation used beyond the sizes timed: M = 149 (timed down to 500, 3.4×), N = 20 000 (timed up to 10 000, 2×)


**Set aside by the parse:** `distance_to_the_coast`, `stations_crowded_in_one_region`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `interpolate` | `map_mean_high` | `optimal_interpolation` | admitted |  |
| `interpolate` | `map_mean_high` | `continuous_time_smoother` | wrong_answer | asked for best_linear_estimate; it gives calibrated_interval |
| `interpolate` | `map_mean_high` | `cubic_spline_interpolation` | wrong_answer | asked for best_linear_estimate; it gives smooth_through_every_value |
| `interpolate` | `map_mean_high` | `eof_reconstruction` | wrong_answer | asked for best_linear_estimate; it gives best_estimate |
| `interpolate` | `map_mean_high` | `inverse_distance_weighting` | wrong_answer | asked for best_linear_estimate; it gives weighted_average |
| `interpolate` | `map_mean_high` | `kalman_smoother` | wrong_answer | asked for best_linear_estimate; it gives calibrated_interval |
| `interpolate` | `map_mean_high` | `learned_interpolator` | wrong_answer | asked for best_linear_estimate; it gives calibrated_interval |
| `interpolate` | `map_mean_high` | `linear_interpolation` | wrong_answer | asked for best_linear_estimate; it gives between_neighbours |
| `interpolate` | `map_mean_high` | `local_optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `interpolate` | `map_mean_high` | `sine_activated_neural_field` | wrong_answer | asked for best_linear_estimate; it gives field_with_smooth_derivatives |
| `interpolate` | `map_mean_high` | `sparse_precision_mapping` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-patterns-of-european-summers)=
## Patterns of european summers

> From 70 summers of mean temperature anomaly on 20 000 cells over Europe, find the five patterns that hold most of their variation, and how much of each every summer has.

```{include} parses/patterns_of_european_summers.md
```

**The chosen plan.** `principal_components`: 280 s, 2.24·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `trend_left_in_the_anomalies`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `patterns` | `find_summer_patterns` | `principal_components` | admitted |  |
| `patterns` | `find_summer_patterns` | `bayesian_fourier_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `patterns` | `find_summer_patterns` | `dynamic_mode_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each |
| `patterns` | `find_summer_patterns` | `eigen_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number |
| `patterns` | `find_summer_patterns` | `fast_fourier_transform` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives exact_change_of_basis |
| `patterns` | `find_summer_patterns` | `hilbert_space_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `patterns` | `find_summer_patterns` | `midpoint_fourier_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `patterns` | `find_summer_patterns` | `singular_value_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives orthogonal_factors, condition_number |
:::

(sentence-percentile-of-european-daily-maxima)=
## Percentile of european daily maxima

> Give the 99th percentile of every daily maximum temperature of 2000 European stations over 70 years, fifty million values.

```{include} parses/percentile_of_european_daily_maxima.md
```

**The chosen plan.** `quickselect`: 0.204 s, 4.088·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `stations_with_short_records`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `select` | `percentile_of_daily_maxima` | `quickselect` | admitted |  |
| `select` | `percentile_of_daily_maxima` | `heap_select` | wrong_answer | asked for order_statistic; it gives smallest_next |
| `select` | `percentile_of_daily_maxima` | `radix_sort` | wrong_answer | asked for order_statistic; it gives ascending_by_key |
| `select` | `percentile_of_daily_maxima` | `sort_by_key` | wrong_answer | asked for order_statistic; it gives descending_by_key, ascending_by_key |
| `select` | `percentile_of_daily_maxima` | `top_k_selection` | wrong_answer | asked for order_statistic; it gives largest_k |
| `select` | `percentile_of_daily_maxima` | `topological_sort` | wrong_answer | asked for order_statistic; it gives dependencies_first |
:::

(sentence-probability-of-a-record-summer)=
## Probability of a record summer

> From 10 000 summers drawn by a weather generator pushed towards heat, give the probability in the present climate of a summer hotter than any on record, about one in ten thousand.

```{include} parses/probability_of_a_record_summer.md
```

**The chosen plan.** `importance_sampling`: 1e-05 s, 80 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `weather_generator_bias`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `reweight` | `estimate_record_probability` | `importance_sampling` | admitted |  |
| `reweight` | `estimate_record_probability` | `linear_error_propagation` | wrong_answer | asked for probability_of_a_rare_event; it gives spread_through_a_function |
| `reweight` | `estimate_record_probability` | `monte_carlo_estimate` | wrong_answer | needs draws_per_event = {'min': 10}; declared 1 |
| `reweight` | `estimate_record_probability` | `monte_carlo_propagation` | wrong_answer | asked for probability_of_a_rare_event; it gives spread_through_a_function |
| `reweight` | `estimate_record_probability` | `variance_based_sensitivity` | wrong_answer | asked for probability_of_a_rare_event; it gives share_of_output_variance |
:::

(sentence-red-noise-records-at-a-buoy)=
## Red noise records at a buoy

> Draw a thousand synthetic centuries of daily sea surface temperature anomaly at a Mediterranean buoy from a red-noise model fitted to its record.

```{include} parses/red_noise_records_at_a_buoy.md
```

**The chosen plan.** `euler_maruyama_step`: 0.73 s, 2.92·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `trend_and_seasonal_cycle`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `red_noise` | `draw_red_noise_records` | `euler_maruyama_step` | admitted |  |
| `red_noise` | `draw_red_noise_records` | `explicit_euler_step` | wrong_answer | asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `fourier_neural_operator` | wrong_answer | asked for one_draw_of_the_path; it gives state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `implicit_euler_step` | wrong_answer | asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `lie_trotter_step` | wrong_answer | asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `linear_inverse_model` | wrong_answer | asked for one_draw_of_the_path; it gives state_at_lead |
| `red_noise` | `draw_red_noise_records` | `operator_splitting_step` | wrong_answer | asked for one_draw_of_the_path; it gives second_order_in_the_step, state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `parallel_newton_integration` | wrong_answer | asked for one_draw_of_the_path; it gives state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `particle_advection` | wrong_answer | asked for one_draw_of_the_path; it gives path_of_each_parcel |
| `red_noise` | `draw_red_noise_records` | `runge_kutta_step` | wrong_answer | asked for one_draw_of_the_path; it gives fourth_order_in_the_step, state_after_the_steps |
| `red_noise` | `draw_red_noise_records` | `semi_lagrangian_advection` | wrong_answer | asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps |
:::

(sentence-rolling-maximum-temperature)=
## Rolling maximum temperature

> From fifty years of daily maximum temperature at a Spanish station, give for each day the highest daily maximum of the seven days ending on it.

```{include} parses/rolling_maximum_temperature.md
```

**The chosen plan.** `window_aggregate`: 0.000264 s, 294 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `missing_days`, `station_moves`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `sliding_max` | `rolling_seven_day_max` | `window_aggregate` | admitted |  |
| `sliding_max` | `rolling_seven_day_max` | `count_distinct_sketch` | wrong_answer | asked for one_value_per_row; it gives approximate_count |
| `sliding_max` | `rolling_seven_day_max` | `distributed_mean` | wrong_answer | asked for one_value_per_row; it gives mean_of_a_sample |
| `sliding_max` | `rolling_seven_day_max` | `exact_distinct_count` | wrong_answer | asked for one_value_per_row; it gives approximate_count, exact_count |
| `sliding_max` | `rolling_seven_day_max` | `group_by_aggregate` | wrong_answer | asked for one_value_per_row; it gives one_value_per_group |
| `sliding_max` | `rolling_seven_day_max` | `histogram` | wrong_answer | asked for one_value_per_row; it gives exact_count |
| `sliding_max` | `rolling_seven_day_max` | `map_reduce` | wrong_answer | asked for one_value_per_row; it gives same_in_any_order |
| `sliding_max` | `rolling_seven_day_max` | `prefix_sum` | wrong_answer | asked for one_value_per_row; it gives total_so_far |
| `sliding_max` | `rolling_seven_day_max` | `region_summary` | wrong_answer | asked for one_value_per_row; it gives records_with_attributes |
| `sliding_max` | `rolling_seven_day_max` | `running_window_by_prefix_sums` | wrong_answer | needs invertible_reduction = True; declared False |
| `sliding_max` | `rolling_seven_day_max` | `sample_maximum` | wrong_answer | asked for one_value_per_row; it gives extreme_of_a_sample |
| `sliding_max` | `rolling_seven_day_max` | `sample_mean` | wrong_answer | asked for one_value_per_row; it gives mean_of_a_sample |
| `sliding_max` | `rolling_seven_day_max` | `stitch_patches` | wrong_answer | asked for one_value_per_row; it gives weighted_blend |
:::

(sentence-smooth-buoy-temperature)=
## Smooth buoy temperature

> From thirty years of daily sea surface temperature at a Mediterranean buoy, give for each day the mean of the 31 days centred on it, the smooth climatology a marine heatwave is measured against.

```{include} parses/smooth_buoy_temperature.md
```

**The chosen plan.** `running_window_by_prefix_sums`: 3.68e-05 s, 263 000 bytes at most, an error that depends on the data.
1 more plan is feasible.

**Set aside by the parse:** `seasonal_cycle_by_calendar_day`, `missing_days`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `sliding_mean` | `running_mean_31_days` | `running_window_by_prefix_sums` | admitted |  |
| `sliding_mean` | `running_mean_31_days` | `window_aggregate` | admitted |  |
| `sliding_mean` | `running_mean_31_days` | `count_distinct_sketch` | wrong_answer | asked for one_value_per_row; it gives approximate_count |
| `sliding_mean` | `running_mean_31_days` | `distributed_mean` | wrong_answer | asked for one_value_per_row; it gives mean_of_a_sample |
| `sliding_mean` | `running_mean_31_days` | `exact_distinct_count` | wrong_answer | asked for one_value_per_row; it gives approximate_count, exact_count |
| `sliding_mean` | `running_mean_31_days` | `group_by_aggregate` | wrong_answer | asked for one_value_per_row; it gives one_value_per_group |
| `sliding_mean` | `running_mean_31_days` | `histogram` | wrong_answer | asked for one_value_per_row; it gives exact_count |
| `sliding_mean` | `running_mean_31_days` | `map_reduce` | wrong_answer | asked for one_value_per_row; it gives same_in_any_order |
| `sliding_mean` | `running_mean_31_days` | `prefix_sum` | wrong_answer | asked for one_value_per_row; it gives total_so_far |
| `sliding_mean` | `running_mean_31_days` | `region_summary` | wrong_answer | asked for one_value_per_row; it gives records_with_attributes |
| `sliding_mean` | `running_mean_31_days` | `sample_maximum` | wrong_answer | asked for one_value_per_row; it gives extreme_of_a_sample |
| `sliding_mean` | `running_mean_31_days` | `sample_mean` | wrong_answer | asked for one_value_per_row; it gives mean_of_a_sample |
| `sliding_mean` | `running_mean_31_days` | `stitch_patches` | wrong_answer | asked for one_value_per_row; it gives weighted_blend |
:::

(sentence-test-the-red-noise-generator)=
## Test the red noise generator

> Check that the red-noise generator's records have the variance of the model they are drawn from, within three standard errors, from a thousand draws.

```{include} parses/test_the_red_noise_generator.md
```

**The chosen plan.** `standard_error_bound_test`: 2e-06 s, 8 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `errors_that_change_the_spectrum_but_not_the_variance`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `check` | `check_generator_variance` | `standard_error_bound_test` | admitted |  |
| `check` | `check_generator_variance` | `connected_excess_test` | wrong_answer | asked for within_sampling_error; it gives false_alarm_rate_at_most |
| `check` | `check_generator_variance` | `cusum_change_point` | wrong_answer | asked for within_sampling_error; it gives first_crossing |
| `check` | `check_generator_variance` | `first_crossing_of_a_level` | wrong_answer | asked for within_sampling_error; it gives first_crossing |
| `check` | `check_generator_variance` | `gain_beyond_spread` | wrong_answer | asked for within_sampling_error; it gives gain_beyond_its_spread |
| `check` | `check_generator_variance` | `learned_scene_classifier` | wrong_answer | asked for within_sampling_error; it gives false_alarm_rate_at_most |
| `check` | `check_generator_variance` | `mcnemar_test` | wrong_answer | asked for within_sampling_error; it gives difference_at_significance |
| `check` | `check_generator_variance` | `peak_exceedance_test` | wrong_answer | asked for within_sampling_error; it gives false_alarm_rate_at_most |
| `check` | `check_generator_variance` | `residual_structure_test` | wrong_answer | asked for within_sampling_error; it gives residuals_are_not_noise |
| `check` | `check_generator_variance` | `two_proportion_z_test` | wrong_answer | asked for within_sampling_error; it gives difference_at_significance |
:::

(sentence-typical-summer-maximum-despite-glitches)=
## Typical summer maximum despite glitches

> From a station's 60 summer maxima, a few of them sensor glitches tens of degrees off, give the typical summer maximum and its spread.

```{include} parses/typical_summer_maximum_despite_glitches.md
```

**The chosen plan.** `median_and_mad`: 2.4e-06 s, 960 bytes at most, an error that depends on the data.

**Set aside by the parse:** `which_values_are_glitches`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `robust` | `typical_maximum_despite_glitches` | `median_and_mad` | admitted |  |
| `robust` | `typical_maximum_despite_glitches` | `blocked_cross_validation` | wrong_answer | asked for usual_level_and_spread; it gives error_on_unseen_blocks |
| `robust` | `typical_maximum_despite_glitches` | `cloud_shaped_holdout` | wrong_answer | asked for usual_level_and_spread; it gives error_where_missing |
| `robust` | `typical_maximum_despite_glitches` | `cohens_kappa` | wrong_answer | asked for usual_level_and_spread; it gives agreement_beyond_chance |
| `robust` | `typical_maximum_despite_glitches` | `critical_success_index` | wrong_answer | asked for usual_level_and_spread; it gives event_detection_skill |
| `robust` | `typical_maximum_despite_glitches` | `effective_resolution_from_spectra` | wrong_answer | asked for usual_level_and_spread; it gives smallest_resolved_scale |
| `robust` | `typical_maximum_despite_glitches` | `empirical_quantile` | wrong_answer | asked for usual_level_and_spread; it gives quantile_of_a_sample |
| `robust` | `typical_maximum_despite_glitches` | `empirical_variogram` | wrong_answer | asked for usual_level_and_spread; it gives spatial_dependence |
| `robust` | `typical_maximum_despite_glitches` | `equitable_threat_score` | wrong_answer | asked for usual_level_and_spread; it gives event_detection_skill |
| `robust` | `typical_maximum_despite_glitches` | `gaussian_mutual_information` | wrong_answer | asked for usual_level_and_spread; it gives information_between_blocks |
| `robust` | `typical_maximum_despite_glitches` | `gaussian_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `robust` | `typical_maximum_despite_glitches` | `histogram_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `robust` | `typical_maximum_despite_glitches` | `percent_agreement` | wrong_answer | asked for usual_level_and_spread; it gives agreement_beyond_chance |
| `robust` | `typical_maximum_despite_glitches` | `periodogram` | wrong_answer | asked for usual_level_and_spread; it gives variance |
| `robust` | `typical_maximum_despite_glitches` | `persistence_weighted_mean` | wrong_answer | asked for usual_level_and_spread; it gives best_estimate |
| `robust` | `typical_maximum_despite_glitches` | `random_holdout` | wrong_answer | asked for usual_level_and_spread; it gives error_where_missing |
| `robust` | `typical_maximum_despite_glitches` | `rank_histogram` | wrong_answer | asked for usual_level_and_spread; it gives rank_of_truth_uniform |
| `robust` | `typical_maximum_despite_glitches` | `rbig_mutual_information` | wrong_answer | asked for usual_level_and_spread; it gives information_between_blocks |
| `robust` | `typical_maximum_despite_glitches` | `rbig_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `robust` | `typical_maximum_despite_glitches` | `running_statistics` | wrong_answer | needs free_of_outliers = True; declared False |
| `robust` | `typical_maximum_despite_glitches` | `sample_mean_covariance` | wrong_answer | asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance |
| `robust` | `typical_maximum_despite_glitches` | `shrinkage_covariance` | wrong_answer | asked for usual_level_and_spread; it gives invertible_covariance |
| `robust` | `typical_maximum_despite_glitches` | `split_conformal_interval` | wrong_answer | asked for usual_level_and_spread; it gives calibrated_interval |
| `robust` | `typical_maximum_despite_glitches` | `thinned_marked_point_process` | wrong_answer | asked for usual_level_and_spread; it gives best_estimate, calibrated_interval |
:::

(sentence-uncertainty-of-return-levels)=
## Uncertainty of return levels

> Carry the covariance of a station's fitted location, scale and shape to its 20-, 50- and 100-year return levels.

```{include} parses/uncertainty_of_return_levels.md
```

**The chosen plan.** `monte_carlo_propagation`: 0.0005 s, 480 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `dependence_on_the_record_length`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `propagate` | `return_level_uncertainty` | `monte_carlo_propagation` | admitted |  |
| `propagate` | `return_level_uncertainty` | `importance_sampling` | wrong_answer | asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event |
| `propagate` | `return_level_uncertainty` | `linear_error_propagation` | wrong_answer | needs linear_regime = True; declared False |
| `propagate` | `return_level_uncertainty` | `monte_carlo_estimate` | wrong_answer | asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event |
| `propagate` | `return_level_uncertainty` | `variance_based_sensitivity` | wrong_answer | asked for spread_through_a_function; it gives share_of_output_variance |
:::

(sentence-what-the-land-tells-the-heat)=
## What the land tells the heat

> Over twenty summers at one site, how much do soil moisture and vegetation greenness tell about the land surface temperature, without assuming that they depend on each other linearly?

```{include} parses/what_the_land_tells_the_heat.md
```

**The chosen plan.** `rbig_mutual_information`: 0.053 s, 59 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `lag_at_which_it_peaks`, `days_not_independent`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `rbig_mutual_information` | admitted |  |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `blocked_cross_validation` | wrong_answer | asked for information_between_blocks; it gives error_on_unseen_blocks |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `cloud_shaped_holdout` | wrong_answer | asked for information_between_blocks; it gives error_where_missing |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `cohens_kappa` | wrong_answer | asked for information_between_blocks; it gives agreement_beyond_chance |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `critical_success_index` | wrong_answer | asked for information_between_blocks; it gives event_detection_skill |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `effective_resolution_from_spectra` | wrong_answer | asked for information_between_blocks; it gives smallest_resolved_scale |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `empirical_quantile` | wrong_answer | asked for information_between_blocks; it gives quantile_of_a_sample |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `empirical_variogram` | wrong_answer | asked for information_between_blocks; it gives spatial_dependence |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `equitable_threat_score` | wrong_answer | asked for information_between_blocks; it gives event_detection_skill |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `gaussian_mutual_information` | wrong_answer | needs jointly_gaussian = True; declared False |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `gaussian_total_correlation` | wrong_answer | asked for information_between_blocks; it gives information_shared_by_features |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `histogram_total_correlation` | wrong_answer | asked for information_between_blocks; it gives information_shared_by_features |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `median_and_mad` | wrong_answer | asked for information_between_blocks; it gives usual_level_and_spread |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `percent_agreement` | wrong_answer | asked for information_between_blocks; it gives agreement_beyond_chance |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `periodogram` | wrong_answer | asked for information_between_blocks; it gives variance |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `persistence_weighted_mean` | wrong_answer | asked for information_between_blocks; it gives best_estimate |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `random_holdout` | wrong_answer | asked for information_between_blocks; it gives error_where_missing |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `rank_histogram` | wrong_answer | asked for information_between_blocks; it gives rank_of_truth_uniform |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `rbig_total_correlation` | wrong_answer | asked for information_between_blocks; it gives information_shared_by_features |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `running_statistics` | wrong_answer | asked for information_between_blocks; it gives mean_and_variance_so_far, usual_level_and_spread |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `sample_mean_covariance` | wrong_answer | asked for information_between_blocks; it gives sample_statistics, invertible_covariance |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `shrinkage_covariance` | wrong_answer | asked for information_between_blocks; it gives invertible_covariance |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `split_conformal_interval` | wrong_answer | asked for information_between_blocks; it gives calibrated_interval |
| `gaussianize_then_measure` | `information_between_land_and_heat` | `thinned_marked_point_process` | wrong_answer | asked for information_between_blocks; it gives best_estimate, calibrated_interval |
:::

(sentence-yearly-rain-where-there-is-no-gauge)=
## Yearly rain where there is no gauge

> Estimate the logarithm of the mean yearly rain, as a departure from the network's mean and with its variance, at places in Spain with no rain gauge, from the position, the height and the mean daytime high of 145 stations that have one.

```{include} parses/yearly_rain_where_there_is_no_gauge.md
```

**The chosen plan.** `gaussian_process_regression`: 0.424 s, 2.337·10⁷ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, spain_yearly_rain_v1 (real truth rung): skill 0.19 (baseline), 0.19 (interval_away), 0.28 (interval_nearby), 0.05 (temperature_against_none), -0.51 (length_scale_too_short); the 90% interval held 87%


**Set aside by the parse:** `which_slope_faces_the_wind`, `stations_crowded_in_one_region`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `regress` | `learn_yearly_rain_from_climate` | `gaussian_process_regression` | admitted |  |
| `regress` | `learn_yearly_rain_from_climate` | `binned_detection_fraction` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `regress` | `learn_yearly_rain_from_climate` | `difference_in_differences` | wrong_answer | asked for calibrated_interval; it gives effect_against_a_comparison_group |
| `regress` | `learn_yearly_rain_from_climate` | `error_propagated_gaussian_process` | undetermined | needs input_noise_covariance_known, which the sentence does not declare |
| `regress` | `learn_yearly_rain_from_climate` | `expectation_propagation` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `regress` | `learn_yearly_rain_from_climate` | `laplace_latent_field` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `regress` | `learn_yearly_rain_from_climate` | `logistic_regression` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `regress` | `learn_yearly_rain_from_climate` | `multilayer_perceptron_regression` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `regress` | `learn_yearly_rain_from_climate` | `ordinary_least_squares` | undetermined | needs independent_errors, which the sentence does not declare |
| `regress` | `learn_yearly_rain_from_climate` | `population_prior_fit` | wrong_answer | asked for calibrated_interval; it gives penalised_least_squares |
| `regress` | `learn_yearly_rain_from_climate` | `residual_block_bootstrap` | unbound | no binding from the clause's nouns to its contract |
| `regress` | `learn_yearly_rain_from_climate` | `stochastic_gradient_descent` | wrong_answer | asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit |
| `regress` | `learn_yearly_rain_from_climate` | `two_state_markov_chain` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
:::
