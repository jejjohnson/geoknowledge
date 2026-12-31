---
title: "Methane"
subtitle: "Knowledge base · literature · 49 sentences"
short_title: "Methane"
label: "literature-methane"
description: "The 49 sentences of the methane application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 49 sentences filed under `methane`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-advance-a-plume-by-splitting)=
## Advance a plume by splitting

> Advance a simulated plume an hour in 120 steps of 30 s, taking advection and turbulent diffusion in turn, to within 1 % of an unsplit run.

```{include} parses/advance_a_plume_by_splitting.md
```

**The chosen plan.** `operator_splitting_step`: 1.8 s, 4·10⁶ bytes at most, a relative error of 0.0025.

**Set aside by the parse:** `wind_changing_within_the_hour`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `split` | `advance_plume_an_hour` | `lie_trotter_step` | admitted |  |
| `split` | `advance_plume_an_hour` | `operator_splitting_step` | admitted |  |
| `split` | `advance_plume_an_hour` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `split` | `advance_plume_an_hour` | `explicit_euler_step` | undetermined | needs step_within_stability_limit, which the sentence does not declare |
| `split` | `advance_plume_an_hour` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `split` | `advance_plume_an_hour` | `implicit_euler_step` | unbound | no binding from the clause's nouns to its contract |
| `split` | `advance_plume_an_hour` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `split` | `advance_plume_an_hour` | `parallel_newton_integration` | undetermined | needs step_within_stability_limit, which the sentence does not declare |
| `split` | `advance_plume_an_hour` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `split` | `advance_plume_an_hour` | `runge_kutta_step` | undetermined | needs step_within_stability_limit, which the sentence does not declare |
| `split` | `advance_plume_an_hour` | `semi_lagrangian_advection` | unbound | no binding from the clause's nouns to its contract |
| `split` | `advance_plume_an_hour` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-attach-wind-to-detections)=
## Attach wind to detections

> From a year of plume detections and an hourly wind record, give each detection the wind valid at or before its time, if that wind is no older than an hour.

```{include} parses/attach_wind_to_detections.md
```

**The chosen plan.** `as_of_join`: 0.000191 s, 578 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `wind_at_the_plume_height`, `interpolation_between_steps`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `as_of` | `attach_wind_steps` | `as_of_join` | admitted |  |
| `as_of` | `attach_wind_steps` | `ball_tree_radius_query` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `as_of` | `attach_wind_steps` | `binary_search` | wrong_answer | asked for latest_at_or_before; it gives insertion_position |
| `as_of` | `attach_wind_steps` | `containment_join` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `as_of` | `attach_wind_steps` | `content_addressed_cache` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `as_of` | `attach_wind_steps` | `dynamic_time_warping` | wrong_answer | asked for latest_at_or_before; it gives least_total_difference |
| `as_of` | `attach_wind_steps` | `grid_index_search` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `as_of` | `attach_wind_steps` | `hash_lookup` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `as_of` | `attach_wind_steps` | `interval_tree_query` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `as_of` | `attach_wind_steps` | `kd_tree_search` | wrong_answer | asked for latest_at_or_before; it gives nearest_stored_point |
| `as_of` | `attach_wind_steps` | `nearest_centroid_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `as_of` | `attach_wind_steps` | `nearest_neighbour_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `as_of` | `attach_wind_steps` | `overlap_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `as_of` | `attach_wind_steps` | `predecessor_search` | undetermined | needs sorted_input, which the sentence does not declare |
| `as_of` | `attach_wind_steps` | `r_tree_search` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `as_of` | `attach_wind_steps` | `recompute_on_request` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `as_of` | `attach_wind_steps` | `sort_merge_join` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `as_of` | `attach_wind_steps` | `upwind_weighted_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
:::

(sentence-average-basin-column-over-a-decade)=
## Average basin column over a decade

> From a decade of good soundings over a basin, about a hundred billion values in a hundred thousand files, give their mean.

```{include} parses/average_basin_column_over_a_decade.md
```

**The chosen plan.** `distributed_mean`: 682 s, 8·10⁶ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of distributed_mean used beyond the sizes timed: n = 1·10¹¹ (timed up to 4·10⁷, 2 500×)


**Set aside by the parse:** `seasonal_cycle`, `trend`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `map_then_reduce` | `average_decade_xch4` | `distributed_mean` | admitted |  |
| `map_then_reduce` | `average_decade_xch4` | `sample_mean` | infeasible | declared memory 800.0 GB is over the platform |
| `map_then_reduce` | `average_decade_xch4` | `count_distinct_sketch` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count |
| `map_then_reduce` | `average_decade_xch4` | `exact_distinct_count` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count, exact_count |
| `map_then_reduce` | `average_decade_xch4` | `group_by_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_group |
| `map_then_reduce` | `average_decade_xch4` | `histogram` | wrong_answer | asked for mean_of_a_sample; it gives exact_count |
| `map_then_reduce` | `average_decade_xch4` | `map_reduce` | wrong_answer | asked for mean_of_a_sample; it gives same_in_any_order |
| `map_then_reduce` | `average_decade_xch4` | `prefix_sum` | wrong_answer | asked for mean_of_a_sample; it gives total_so_far |
| `map_then_reduce` | `average_decade_xch4` | `region_summary` | wrong_answer | asked for mean_of_a_sample; it gives records_with_attributes |
| `map_then_reduce` | `average_decade_xch4` | `running_window_by_prefix_sums` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `map_then_reduce` | `average_decade_xch4` | `sample_maximum` | wrong_answer | asked for mean_of_a_sample; it gives extreme_of_a_sample |
| `map_then_reduce` | `average_decade_xch4` | `stitch_patches` | wrong_answer | asked for mean_of_a_sample; it gives weighted_blend |
| `map_then_reduce` | `average_decade_xch4` | `window_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
:::

(sentence-background-covariance-from-few-pixels)=
## Background covariance from few pixels

> From the 400 background pixels of a scene, estimate the mean radiance and the covariance of the 85 bands, well enough that the matched filter can invert it.

```{include} parses/background_covariance_from_few_pixels.md
```

**The chosen plan.** `shrinkage_covariance`: 0.00578 s, 388 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `plume_pixels_in_the_background`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `shrink` | `estimate_background_covariance` | `shrinkage_covariance` | admitted |  |
| `shrink` | `estimate_background_covariance` | `blocked_cross_validation` | wrong_answer | asked for invertible_covariance; it gives error_on_unseen_blocks |
| `shrink` | `estimate_background_covariance` | `cloud_shaped_holdout` | wrong_answer | asked for invertible_covariance; it gives error_where_missing |
| `shrink` | `estimate_background_covariance` | `cohens_kappa` | wrong_answer | asked for invertible_covariance; it gives agreement_beyond_chance |
| `shrink` | `estimate_background_covariance` | `critical_success_index` | wrong_answer | asked for invertible_covariance; it gives event_detection_skill |
| `shrink` | `estimate_background_covariance` | `effective_resolution_from_spectra` | wrong_answer | asked for invertible_covariance; it gives smallest_resolved_scale |
| `shrink` | `estimate_background_covariance` | `empirical_quantile` | wrong_answer | asked for invertible_covariance; it gives quantile_of_a_sample |
| `shrink` | `estimate_background_covariance` | `empirical_variogram` | wrong_answer | asked for invertible_covariance; it gives spatial_dependence |
| `shrink` | `estimate_background_covariance` | `equitable_threat_score` | wrong_answer | asked for invertible_covariance; it gives event_detection_skill |
| `shrink` | `estimate_background_covariance` | `gaussian_mutual_information` | wrong_answer | asked for invertible_covariance; it gives information_between_blocks |
| `shrink` | `estimate_background_covariance` | `gaussian_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `estimate_background_covariance` | `histogram_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `estimate_background_covariance` | `median_and_mad` | wrong_answer | asked for invertible_covariance; it gives usual_level_and_spread |
| `shrink` | `estimate_background_covariance` | `percent_agreement` | wrong_answer | asked for invertible_covariance; it gives agreement_beyond_chance |
| `shrink` | `estimate_background_covariance` | `periodogram` | wrong_answer | asked for invertible_covariance; it gives variance |
| `shrink` | `estimate_background_covariance` | `persistence_weighted_mean` | wrong_answer | asked for invertible_covariance; it gives best_estimate |
| `shrink` | `estimate_background_covariance` | `random_holdout` | wrong_answer | asked for invertible_covariance; it gives error_where_missing |
| `shrink` | `estimate_background_covariance` | `rank_histogram` | wrong_answer | asked for invertible_covariance; it gives rank_of_truth_uniform |
| `shrink` | `estimate_background_covariance` | `rbig_mutual_information` | wrong_answer | asked for invertible_covariance; it gives information_between_blocks |
| `shrink` | `estimate_background_covariance` | `rbig_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `estimate_background_covariance` | `running_statistics` | wrong_answer | asked for invertible_covariance; it gives mean_and_variance_so_far, usual_level_and_spread |
| `shrink` | `estimate_background_covariance` | `sample_mean_covariance` | wrong_answer | needs samples_per_feature = {'min': 10}; declared 4.7 |
| `shrink` | `estimate_background_covariance` | `split_conformal_interval` | wrong_answer | asked for invertible_covariance; it gives calibrated_interval |
| `shrink` | `estimate_background_covariance` | `thinned_marked_point_process` | wrong_answer | asked for invertible_covariance; it gives best_estimate, calibrated_interval |
:::

(sentence-blur-a-simulated-scene)=
## Blur a simulated scene

> Blur a simulated plume scene of 1000 by 1000 pixels by the instrument's 3 by 3 point spread function, the same across the scene, so it can be compared with what the instrument saw.

```{include} parses/blur_a_simulated_scene.md
```

**The chosen plan.** `convolution`: 0.018 s, 1.6·10⁷ bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `blur_that_varies_across_the_swath`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `blur` | `blur_by_point_spread` | `convolution` | admitted |  |
| `blur` | `blur_by_point_spread` | `fft_convolution` | admitted |  |
| `blur` | `blur_by_point_spread` | `backward_footprint` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `blur` | `blur_by_point_spread` | `footprint_emulator` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `blur` | `blur_by_point_spread` | `green_function_superposition` | wrong_answer | asked for same_weights_everywhere; it gives sum_of_unit_responses |
| `blur` | `blur_by_point_spread` | `perturbation_jacobian` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `blur` | `blur_by_point_spread` | `sparse_matvec` | wrong_answer | asked for same_weights_everywhere; it gives exact_product |
| `blur` | `blur_by_point_spread` | `whiskbroom_pixel_growth` | wrong_answer | asked for same_weights_everywhere; it gives smallest_resolved_scale |
:::

(sentence-coarsen-a-plume-to-a-model-grid)=
## Coarsen a plume to a model grid

> Put the column of a large-eddy plume on 2 m cells onto cells eight times wider, as a transport model's grid would hold it, without losing or making methane.

```{include} parses/coarsen_a_plume_to_a_model_grid.md
```

**The chosen plan.** `pyramid_downsample`: 0.00839 s, 6.711·10⁷ bytes at most, a relative error of 0.

**Set aside by the parse:** `subgrid_variance_lost`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `restrict` | `coarsen_to_model_grid` | `pyramid_downsample` | admitted |  |
| `restrict` | `coarsen_to_model_grid` | `reproject_resample` | wrong_answer | asked for conserves_the_total; it gives value_on_the_new_grid |
:::

(sentence-column-from-a-profile)=
## Column from a profile

> From methane's number density at 50 retrieval levels, give the column above the ground.

```{include} parses/column_from_a_profile.md
```

**The chosen plan.** `trapezoid_integration`: 1.5e-07 s, 400 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_atmosphere_above_the_top_level`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `integrate` | `integrate_profile_to_column` | `trapezoid_integration` | admitted |  |
| `integrate` | `integrate_profile_to_column` | `budget_residual` | wrong_answer | asked for integral_of_a_profile; it gives what_the_terms_do_not_explain |
| `integrate` | `integrate_profile_to_column` | `gauss_quadrature` | wrong_answer | needs evaluable_anywhere = True; declared False |
:::

(sentence-conservative-plume-tendency)=
## Conservative plume tendency

> In a large-eddy simulation of a plume on 500 by 500 cells, give how fast the methane in each cell changes from what the wind carries across its faces, without making or losing any.

```{include} parses/conservative_plume_tendency.md
```

**The chosen plan.** `flux_divergence`: 0.0025 s, 6·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `boundary_inflow`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `tendency` | `conservative_advection_tendency` | `flux_divergence` | admitted |  |
| `tendency` | `conservative_advection_tendency` | `blended_beta_plane_geostrophy` | wrong_answer | asked for conserves_the_total; it gives calibrated_interval |
| `tendency` | `conservative_advection_tendency` | `buoyancy_frequency_squared` | wrong_answer | asked for conserves_the_total; it gives stratification |
| `tendency` | `conservative_advection_tendency` | `f_plane_geostrophy` | wrong_answer | asked for conserves_the_total; it gives calibrated_interval |
| `tendency` | `conservative_advection_tendency` | `finite_difference_derivative` | wrong_answer | asked for conserves_the_total; it gives second_order_in_the_spacing, derivative |
| `tendency` | `conservative_advection_tendency` | `finite_time_lyapunov_exponent` | wrong_answer | asked for conserves_the_total; it gives stretching |
| `tendency` | `conservative_advection_tendency` | `implicit_differentiation` | wrong_answer | asked for conserves_the_total; it gives gradient_through_a_minimiser |
| `tendency` | `conservative_advection_tendency` | `spectral_derivative` | wrong_answer | asked for conserves_the_total; it gives exact_for_resolved_waves, derivative |
| `tendency` | `conservative_advection_tendency` | `unrolled_differentiation` | wrong_answer | asked for conserves_the_total; it gives gradient_through_a_minimiser |
:::

(sentence-count-sources-seen)=
## Count sources seen

> From a decade of detections by every instrument, about twenty billion rows, say how many distinct sources were seen, to within 2 %.

```{include} parses/count_sources_seen.md
```

**The chosen plan.** `count_distinct_sketch`: 100 s, 32 800 bytes at most, a relative error of 0.0163.

**Set aside by the parse:** `sources_never_detected`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `count_distinct` | `count_distinct_sources` | `count_distinct_sketch` | admitted |  |
| `count_distinct` | `count_distinct_sources` | `exact_distinct_count` | infeasible | declared memory 388.8 GB is over the platform |
| `count_distinct` | `count_distinct_sources` | `distributed_mean` | wrong_answer | asked for approximate_count; it gives mean_of_a_sample |
| `count_distinct` | `count_distinct_sources` | `group_by_aggregate` | wrong_answer | asked for approximate_count; it gives one_value_per_group |
| `count_distinct` | `count_distinct_sources` | `histogram` | wrong_answer | asked for approximate_count; it gives exact_count |
| `count_distinct` | `count_distinct_sources` | `map_reduce` | wrong_answer | asked for approximate_count; it gives same_in_any_order |
| `count_distinct` | `count_distinct_sources` | `prefix_sum` | wrong_answer | asked for approximate_count; it gives total_so_far |
| `count_distinct` | `count_distinct_sources` | `region_summary` | wrong_answer | asked for approximate_count; it gives records_with_attributes |
| `count_distinct` | `count_distinct_sources` | `running_window_by_prefix_sums` | wrong_answer | asked for approximate_count; it gives one_value_per_row |
| `count_distinct` | `count_distinct_sources` | `sample_maximum` | wrong_answer | asked for approximate_count; it gives extreme_of_a_sample |
| `count_distinct` | `count_distinct_sources` | `sample_mean` | wrong_answer | asked for approximate_count; it gives mean_of_a_sample |
| `count_distinct` | `count_distinct_sources` | `stitch_patches` | wrong_answer | asked for approximate_count; it gives weighted_blend |
| `count_distinct` | `count_distinct_sources` | `window_aggregate` | wrong_answer | asked for approximate_count; it gives one_value_per_row |
:::

(sentence-decide-which-detections-to-notify)=
## Decide which detections to notify

> For each of a day's 200 detections, decide whether to notify the operator, given the probability that it is a real emission and the cost in hours of a false alarm and of a missed leak.

```{include} parses/decide_which_detections_to_notify.md
```

**The chosen plan.** `expected_loss_decision`: 8e-07 s, 1 600 bytes at most, a relative error of 0.

**Set aside by the parse:** `calibration_of_the_probabilities`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `decide` | `choose_notifications` | `expected_loss_decision` | admitted |  |
| `decide` | `choose_notifications` | `fixed_threshold_decision` | wrong_answer | needs losses_symmetric = True; declared False |
:::

(sentence-deduplicate-delivered-detections)=
## Deduplicate delivered detections

> From a month of plume detections a provider delivered, some delivered again with corrections, keep one row per detection, the one issued last.

```{include} parses/deduplicate_delivered_detections.md
```

**The chosen plan.** `deduplicate_by_key`: 0.00024 s, 192 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `corrections_that_change_the_key`, `detections_withdrawn`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `latest_per_key` | `keep_latest_version` | `deduplicate_by_key` | admitted |  |
| `latest_per_key` | `keep_latest_version` | `bloom_filter_membership` | wrong_answer | asked for one_row_per_key; it gives no_false_negatives |
| `latest_per_key` | `keep_latest_version` | `distance_anti_join` | wrong_answer | asked for one_row_per_key; it gives none_within_radius |
| `latest_per_key` | `keep_latest_version` | `exact_membership` | wrong_answer | asked for one_row_per_key; it gives no_false_negatives |
| `latest_per_key` | `keep_latest_version` | `flag_predicate` | wrong_answer | asked for one_row_per_key; it gives all_that_pass |
| `latest_per_key` | `keep_latest_version` | `index_range_scan` | wrong_answer | asked for one_row_per_key; it gives key_in_range |
| `latest_per_key` | `keep_latest_version` | `minimum_run_length` | wrong_answer | asked for one_row_per_key; it gives all_that_pass |
| `latest_per_key` | `keep_latest_version` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for one_row_per_key; it gives depth_of_mixed_layer |
| `latest_per_key` | `keep_latest_version` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for one_row_per_key; it gives depth_of_mixed_layer |
| `latest_per_key` | `keep_latest_version` | `morphological_opening` | wrong_answer | asked for one_row_per_key; it gives pieces_that_hold_the_shape |
| `latest_per_key` | `keep_latest_version` | `pruned_scan` | wrong_answer | asked for one_row_per_key; it gives key_in_range |
| `latest_per_key` | `keep_latest_version` | `range_pruning` | wrong_answer | asked for one_row_per_key; it gives may_hold_a_match |
| `latest_per_key` | `keep_latest_version` | `reservoir_sampling` | wrong_answer | asked for one_row_per_key; it gives uniform_sample |
| `latest_per_key` | `keep_latest_version` | `runs_declustering` | wrong_answer | asked for one_row_per_key; it gives one_per_cluster |
| `latest_per_key` | `keep_latest_version` | `take_at_positions` | wrong_answer | asked for one_row_per_key; it gives one_value_per_row |
| `latest_per_key` | `keep_latest_version` | `uncertainty_sampling` | wrong_answer | asked for one_row_per_key; it gives most_informative_within_budget |
| `latest_per_key` | `keep_latest_version` | `visits_that_shrink_the_error` | wrong_answer | asked for one_row_per_key; it gives most_error_removed_by_the_visits |
:::

(sentence-detect-methane-plume)=
## Detect methane plume

> Decide whether one hyperspectral scene holds a methane plume from a point source, with at most one false alarm in a hundred empty scenes.

```{include} parses/detect_methane_plume.md
```

A reading kept as rejected, `quantify_then_report`: Reading "is there a plume" as "is the flux above zero". Two checks reject it: the flux clause is given a wind the sentence does not supply, and its answer is a rate with an interval, not a yes or no with a false-alarm rate. A mask always marks something, so a flux can be computed from an empty scene.

**The chosen plan.** `matched_filter` → `peak_exceedance_test`: 26.8 s, 1.464·10¹⁰ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, empty_and_leaking_scenes_v1 (referee rung): sees 90% of sources from 60 kg h⁻¹
- time of matched_filter used beyond the sizes timed: P = 1.59·10⁶ (timed up to 200 000, 7.9×)
- memory of matched_filter used beyond the sizes timed: P = 1.59·10⁶ (timed up to 200 000, 7.9×)

1 more plan is feasible.

**Set aside by the parse:** `wind_estimate`, `source_location`, `facility_identity`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `retrieve_detect` | `retrieve_column` | `matched_filter` | admitted |  |
| `retrieve_detect` | `retrieve_column` | `iterative_least_squares` | infeasible | declared time 4810 s is over the budget on its own |
| `retrieve_detect` | `retrieve_column` | `band_ratio_index` | wrong_answer | asked for physical_units; it gives relative_index |
| `retrieve_detect` | `retrieve_column` | `linear_amplitude_fit` | unbound | no binding from the clause's nouns to its contract |
| `retrieve_detect` | `detect_plume` | `peak_exceedance_test` | admitted |  |
| `retrieve_detect` | `detect_plume` | `connected_excess_test` | admitted |  |
| `retrieve_detect` | `detect_plume` | `cusum_change_point` | wrong_answer | asked for false_alarm_rate_at_most; it gives first_crossing |
| `retrieve_detect` | `detect_plume` | `first_crossing_of_a_level` | wrong_answer | asked for false_alarm_rate_at_most; it gives first_crossing |
| `retrieve_detect` | `detect_plume` | `gain_beyond_spread` | wrong_answer | asked for false_alarm_rate_at_most; it gives gain_beyond_its_spread |
| `retrieve_detect` | `detect_plume` | `learned_scene_classifier` | undetermined | needs trained_model_available, which the sentence does not declare |
| `retrieve_detect` | `detect_plume` | `mcnemar_test` | wrong_answer | asked for false_alarm_rate_at_most; it gives difference_at_significance |
| `retrieve_detect` | `detect_plume` | `residual_structure_test` | wrong_answer | asked for false_alarm_rate_at_most; it gives residuals_are_not_noise |
| `retrieve_detect` | `detect_plume` | `standard_error_bound_test` | wrong_answer | asked for false_alarm_rate_at_most; it gives within_sampling_error |
| `retrieve_detect` | `detect_plume` | `two_proportion_z_test` | wrong_answer | asked for false_alarm_rate_at_most; it gives difference_at_significance |
:::

(sentence-did-the-notices-shorten-the-leaks)=
## Did the notices shorten the leaks

> Say what writing to the operators did to how often a plume is seen at the facilities the campaign reached, as their change from before the notices to after, less the change over the same months at the watched facilities nobody was written to.

```{include} parses/did_the_notices_shorten_the_leaks.md
```

**The chosen plan.** `difference_in_differences`: 1.92e-06 s, 640 bytes at most, an error that depends on the data.

**Set aside by the parse:** `paths_without_the_change`, `written_to_because_a_plume_was_seen`, `leaks_below_the_limit`, `everything_else_that_reaches_an_operator`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `two_differences` | `plume_share_either_side_of_the_notices` | `difference_in_differences` | admitted |  |
| `two_differences` | `plume_share_either_side_of_the_notices` | `binned_detection_fraction` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
| `two_differences` | `plume_share_either_side_of_the_notices` | `error_propagated_gaussian_process` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `plume_share_either_side_of_the_notices` | `expectation_propagation` | wrong_answer | asked for effect_against_a_comparison_group; it gives approximate_posterior |
| `two_differences` | `plume_share_either_side_of_the_notices` | `gaussian_process_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `plume_share_either_side_of_the_notices` | `laplace_latent_field` | wrong_answer | asked for effect_against_a_comparison_group; it gives approximate_posterior |
| `two_differences` | `plume_share_either_side_of_the_notices` | `logistic_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
| `two_differences` | `plume_share_either_side_of_the_notices` | `multilayer_perceptron_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives best_estimate |
| `two_differences` | `plume_share_either_side_of_the_notices` | `ordinary_least_squares` | wrong_answer | asked for effect_against_a_comparison_group; it gives least_squared_misfit, calibrated_interval |
| `two_differences` | `plume_share_either_side_of_the_notices` | `population_prior_fit` | wrong_answer | asked for effect_against_a_comparison_group; it gives penalised_least_squares |
| `two_differences` | `plume_share_either_side_of_the_notices` | `residual_block_bootstrap` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `plume_share_either_side_of_the_notices` | `stochastic_gradient_descent` | wrong_answer | asked for effect_against_a_comparison_group; it gives low_loss_on_held_out_data, least_squared_misfit |
| `two_differences` | `plume_share_either_side_of_the_notices` | `two_state_markov_chain` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
:::

(sentence-estimate-annual-emissions-from-overpasses)=
## Estimate annual emissions from overpasses

> From a year of overpasses of one facility, some with a plume and its rate and some with none, estimate the facility's mean emission rate over the year with an interval, allowing for plumes the satellite missed.

```{include} parses/estimate_annual_emissions_from_overpasses.md
```

**The chosen plan.** `thinned_marked_point_process`: 0.04 s, 32 400 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, annual_emissions_from_overpasses_v1 (referee rung): relative error -0.35 to 0.44 over 30 seeds; the 90% interval held 100%


**Set aside by the parse:** `night_and_cloud`, `error_of_each_rate`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `thinned_point_process` | `estimate_mean_emission_rate` | `thinned_marked_point_process` | admitted |  |
| `thinned_point_process` | `estimate_mean_emission_rate` | `blocked_cross_validation` | wrong_answer | asked for calibrated_interval; it gives error_on_unseen_blocks |
| `thinned_point_process` | `estimate_mean_emission_rate` | `cloud_shaped_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `thinned_point_process` | `estimate_mean_emission_rate` | `cohens_kappa` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `thinned_point_process` | `estimate_mean_emission_rate` | `critical_success_index` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `thinned_point_process` | `estimate_mean_emission_rate` | `effective_resolution_from_spectra` | wrong_answer | asked for calibrated_interval; it gives smallest_resolved_scale |
| `thinned_point_process` | `estimate_mean_emission_rate` | `empirical_quantile` | wrong_answer | asked for calibrated_interval; it gives quantile_of_a_sample |
| `thinned_point_process` | `estimate_mean_emission_rate` | `empirical_variogram` | wrong_answer | asked for calibrated_interval; it gives spatial_dependence |
| `thinned_point_process` | `estimate_mean_emission_rate` | `equitable_threat_score` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `thinned_point_process` | `estimate_mean_emission_rate` | `gaussian_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `thinned_point_process` | `estimate_mean_emission_rate` | `gaussian_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `thinned_point_process` | `estimate_mean_emission_rate` | `histogram_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `thinned_point_process` | `estimate_mean_emission_rate` | `median_and_mad` | wrong_answer | asked for calibrated_interval; it gives usual_level_and_spread |
| `thinned_point_process` | `estimate_mean_emission_rate` | `percent_agreement` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `thinned_point_process` | `estimate_mean_emission_rate` | `periodogram` | wrong_answer | asked for calibrated_interval; it gives variance |
| `thinned_point_process` | `estimate_mean_emission_rate` | `persistence_weighted_mean` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `thinned_point_process` | `estimate_mean_emission_rate` | `random_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `thinned_point_process` | `estimate_mean_emission_rate` | `rank_histogram` | wrong_answer | asked for calibrated_interval; it gives rank_of_truth_uniform |
| `thinned_point_process` | `estimate_mean_emission_rate` | `rbig_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `thinned_point_process` | `estimate_mean_emission_rate` | `rbig_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `thinned_point_process` | `estimate_mean_emission_rate` | `running_statistics` | wrong_answer | asked for calibrated_interval; it gives mean_and_variance_so_far, usual_level_and_spread |
| `thinned_point_process` | `estimate_mean_emission_rate` | `sample_mean_covariance` | wrong_answer | asked for calibrated_interval; it gives sample_statistics, invertible_covariance |
| `thinned_point_process` | `estimate_mean_emission_rate` | `shrinkage_covariance` | wrong_answer | asked for calibrated_interval; it gives invertible_covariance |
| `thinned_point_process` | `estimate_mean_emission_rate` | `split_conformal_interval` | undetermined | needs exchangeable, which the sentence does not declare |
:::

(sentence-estimate-detection-probability)=
## Estimate detection probability

> From a year of overpasses of sources whose rates are known, each with the wind and whether a plume was detected, give the probability of detecting a plume as a function of source rate over wind speed.

```{include} parses/estimate_detection_probability.md
```

**The chosen plan.** `elementwise_ratio` → `logistic_regression`: 0.000463 s, 18 700 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, detection_curve_from_overpasses_v1 (referee rung): largest gap to the true curve 0.07 to 0.17 over 10 years
- time of logistic_regression used beyond the sizes timed: n = 300 (timed down to 20 000, 67×)
- memory of logistic_regression used beyond the sizes timed: n = 300 (timed down to 20 000, 67×)


**Set aside by the parse:** `surface_albedo`, `solar_zenith_angle`, `scene_noise`, `detector_version`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `scale_then_fit` | `scale_rates_by_wind` | `elementwise_ratio` | admitted |  |
| `scale_then_fit` | `scale_rates_by_wind` | `arrhenius_rate` | wrong_answer | asked for ratio; it gives rate_constant_at_a_temperature |
| `scale_then_fit` | `scale_rates_by_wind` | `continuous_ranked_probability_score` | wrong_answer | asked for ratio; it gives proper_score |
| `scale_then_fit` | `scale_rates_by_wind` | `elementwise_difference` | wrong_answer | asked for ratio; it gives difference |
| `scale_then_fit` | `scale_rates_by_wind` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for ratio; it gives gas_a_buried_stock_gives_off |
| `scale_then_fit` | `scale_rates_by_wind` | `front_displacement` | wrong_answer | asked for ratio; it gives distance_out_of_place |
| `scale_then_fit` | `scale_rates_by_wind` | `geodesic_distance` | wrong_answer | asked for ratio; it gives shortest_path_on_the_ellipsoid |
| `scale_then_fit` | `scale_rates_by_wind` | `methane_from_a_wetland` | wrong_answer | asked for ratio; it gives gas_flooded_ground_gives_off |
| `scale_then_fit` | `scale_rates_by_wind` | `methane_from_flooded_rice_fields` | wrong_answer | asked for ratio; it gives gas_a_flooded_field_gives_off |
| `scale_then_fit` | `scale_rates_by_wind` | `methane_from_what_a_herd_eats` | wrong_answer | asked for ratio; it gives gas_a_herd_gives_off |
| `scale_then_fit` | `scale_rates_by_wind` | `mineral_saturation_state` | wrong_answer | asked for ratio; it gives saturation_with_a_mineral |
| `scale_then_fit` | `scale_rates_by_wind` | `mse_skill_score` | wrong_answer | asked for ratio; it gives beats_reference |
| `scale_then_fit` | `scale_rates_by_wind` | `sharpness_ratio` | wrong_answer | asked for ratio; it gives share_of_the_true_slope |
| `scale_then_fit` | `scale_rates_by_wind` | `spread_skill_ratio` | wrong_answer | asked for ratio; it gives spread_matches_error |
| `scale_then_fit` | `scale_rates_by_wind` | `structural_similarity_index` | wrong_answer | asked for ratio; it gives pattern_similarity |
| `scale_then_fit` | `fit_detection_curve` | `logistic_regression` | admitted |  |
| `scale_then_fit` | `fit_detection_curve` | `binned_detection_fraction` | wrong_answer | needs well_sampled = True; declared False |
| `scale_then_fit` | `fit_detection_curve` | `difference_in_differences` | wrong_answer | asked for probability_of_an_outcome; it gives effect_against_a_comparison_group |
| `scale_then_fit` | `fit_detection_curve` | `error_propagated_gaussian_process` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `scale_then_fit` | `fit_detection_curve` | `expectation_propagation` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `scale_then_fit` | `fit_detection_curve` | `gaussian_process_regression` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `scale_then_fit` | `fit_detection_curve` | `laplace_latent_field` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `scale_then_fit` | `fit_detection_curve` | `multilayer_perceptron_regression` | wrong_answer | asked for probability_of_an_outcome; it gives best_estimate |
| `scale_then_fit` | `fit_detection_curve` | `ordinary_least_squares` | wrong_answer | asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval |
| `scale_then_fit` | `fit_detection_curve` | `population_prior_fit` | wrong_answer | asked for probability_of_an_outcome; it gives penalised_least_squares |
| `scale_then_fit` | `fit_detection_curve` | `residual_block_bootstrap` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `scale_then_fit` | `fit_detection_curve` | `stochastic_gradient_descent` | wrong_answer | asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit |
| `scale_then_fit` | `fit_detection_curve` | `two_state_markov_chain` | undetermined | needs waits_from_a_yes, which the sentence does not declare |
:::

(sentence-estimate-methane-flux)=
## Estimate methane flux

> Estimate the methane flux of a point source from one hyperspectral scene, given the wind.

```{include} parses/estimate_methane_flux.md
```

A reading kept as rejected, `retrieve_mask_quantify`: The design doc's first parse. The join check rejects it: retrieve_column outputs a column enhancement in ppm m and mask_plume takes a column mass in kg m-2. The unit conversion is its own clause, with its own assumption about air temperature and pressure.

**The chosen plan.** `matched_filter` → `scale_by_constant` → `threshold_mask` → `cross_sectional_flux`: 26.8 s, 1.464·10¹⁰ bytes at most, a relative error of 0.247.

Beside it, as selection reports them:

- bench, permian_point_source_v1 (referee rung): relative error -0.18 to -0.06 over 8 seeds
- time of matched_filter used beyond the sizes timed: P = 1.59·10⁶ (timed up to 200 000, 7.9×)
- memory of matched_filter used beyond the sizes timed: P = 1.59·10⁶ (timed up to 200 000, 7.9×)


**Set aside by the parse:** `surface_type`, `facility_identity`, `overpass_time`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `retrieve_convert_mask_quantify` | `retrieve_column` | `matched_filter` | admitted |  |
| `retrieve_convert_mask_quantify` | `retrieve_column` | `iterative_least_squares` | infeasible | declared time 4810 s is over the budget on its own |
| `retrieve_convert_mask_quantify` | `retrieve_column` | `band_ratio_index` | wrong_answer | asked for physical_units; it gives relative_index |
| `retrieve_convert_mask_quantify` | `retrieve_column` | `linear_amplitude_fit` | unbound | no binding from the clause's nouns to its contract |
| `retrieve_convert_mask_quantify` | `convert_column_units` | `scale_by_constant` | admitted |  |
| `retrieve_convert_mask_quantify` | `convert_column_units` | `geoid_height_correction` | wrong_answer | asked for physical_units; it gives height_above_the_geoid |
| `retrieve_convert_mask_quantify` | `convert_column_units` | `nondimensionalise` | wrong_answer | asked for physical_units; it gives dimensionless_groups |
| `retrieve_convert_mask_quantify` | `mask_plume` | `threshold_mask` | admitted |  |
| `retrieve_convert_mask_quantify` | `mask_plume` | `exceeds_reference` | unbound | no binding from the clause's nouns to its contract |
| `retrieve_convert_mask_quantify` | `mask_plume` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `retrieve_convert_mask_quantify` | `mask_plume` | `learned_segmentation` | undetermined | needs trained_model_available, which the sentence does not declare |
| `retrieve_convert_mask_quantify` | `mask_plume` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `ime_flux` | admitted |  |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `cross_sectional_flux` | admitted |  |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `analytical_bayesian_inversion` | undetermined | needs prior_covariance_declared, which the sentence does not declare |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `end_member_mixing` | wrong_answer | asked for calibrated_interval; it gives shares_of_the_sources |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `mean_delay_shift` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `richardson_lucy_deconvolution` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `retrieve_convert_mask_quantify` | `quantify_flux` | `steady_mass_balance` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-find-emission-change)=
## Find emission change

> From two years of emission rates estimated at one facility, one per overpass, say at which overpass its emission rate rose above what was usual in the year before.

```{include} parses/find_emission_change.md
```

**The chosen plan.** `median_and_mad` → `cusum_change_point`: 2.85e-06 s, 1 200 bytes at most, an error that depends on the data.

**Set aside by the parse:** `overpasses_without_a_plume`, `error_of_each_rate`, `detection_limit`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `median_and_mad` | admitted |  |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `blocked_cross_validation` | wrong_answer | asked for usual_level_and_spread; it gives error_on_unseen_blocks |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `cloud_shaped_holdout` | wrong_answer | asked for usual_level_and_spread; it gives error_where_missing |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `cohens_kappa` | wrong_answer | asked for usual_level_and_spread; it gives agreement_beyond_chance |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `critical_success_index` | wrong_answer | asked for usual_level_and_spread; it gives event_detection_skill |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `effective_resolution_from_spectra` | wrong_answer | asked for usual_level_and_spread; it gives smallest_resolved_scale |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `empirical_quantile` | wrong_answer | asked for usual_level_and_spread; it gives quantile_of_a_sample |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `empirical_variogram` | wrong_answer | asked for usual_level_and_spread; it gives spatial_dependence |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `equitable_threat_score` | wrong_answer | asked for usual_level_and_spread; it gives event_detection_skill |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `gaussian_mutual_information` | wrong_answer | asked for usual_level_and_spread; it gives information_between_blocks |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `gaussian_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `histogram_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `percent_agreement` | wrong_answer | asked for usual_level_and_spread; it gives agreement_beyond_chance |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `periodogram` | wrong_answer | asked for usual_level_and_spread; it gives variance |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `persistence_weighted_mean` | wrong_answer | asked for usual_level_and_spread; it gives best_estimate |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `random_holdout` | wrong_answer | asked for usual_level_and_spread; it gives error_where_missing |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `rank_histogram` | wrong_answer | asked for usual_level_and_spread; it gives rank_of_truth_uniform |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `rbig_mutual_information` | wrong_answer | asked for usual_level_and_spread; it gives information_between_blocks |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `rbig_total_correlation` | wrong_answer | asked for usual_level_and_spread; it gives information_shared_by_features |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `running_statistics` | wrong_answer | needs free_of_outliers = True; declared False |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `sample_mean_covariance` | wrong_answer | asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `shrinkage_covariance` | wrong_answer | asked for usual_level_and_spread; it gives invertible_covariance |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `split_conformal_interval` | wrong_answer | asked for usual_level_and_spread; it gives calibrated_interval |
| `baseline_then_summed_excess` | `estimate_baseline_flux` | `thinned_marked_point_process` | wrong_answer | asked for usual_level_and_spread; it gives best_estimate, calibrated_interval |
| `baseline_then_summed_excess` | `detect_flux_change` | `cusum_change_point` | admitted |  |
| `baseline_then_summed_excess` | `detect_flux_change` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `baseline_then_summed_excess` | `detect_flux_change` | `first_crossing_of_a_level` | unbound | no binding from the clause's nouns to its contract |
| `baseline_then_summed_excess` | `detect_flux_change` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `baseline_then_summed_excess` | `detect_flux_change` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `baseline_then_summed_excess` | `detect_flux_change` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `baseline_then_summed_excess` | `detect_flux_change` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `baseline_then_summed_excess` | `detect_flux_change` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `baseline_then_summed_excess` | `detect_flux_change` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `baseline_then_summed_excess` | `detect_flux_change` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::

(sentence-find-facilities-near-soundings)=
## Find facilities near soundings

> For each of 60 000 soundings over a basin, list the facilities within five kilometres of it.

```{include} parses/find_facilities_near_soundings.md
```

**The chosen plan.** `ball_tree_radius_query`: 0.0411 s, 9.6·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `sounding_footprint`, `plume_transport`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `radius_query` | `find_facilities_within_radius` | `ball_tree_radius_query` | admitted |  |
| `radius_query` | `find_facilities_within_radius` | `as_of_join` | wrong_answer | asked for within_radius; it gives latest_at_or_before |
| `radius_query` | `find_facilities_within_radius` | `binary_search` | wrong_answer | asked for within_radius; it gives insertion_position |
| `radius_query` | `find_facilities_within_radius` | `containment_join` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
| `radius_query` | `find_facilities_within_radius` | `content_addressed_cache` | wrong_answer | asked for within_radius; it gives same_inputs_same_result |
| `radius_query` | `find_facilities_within_radius` | `dynamic_time_warping` | wrong_answer | asked for within_radius; it gives least_total_difference |
| `radius_query` | `find_facilities_within_radius` | `grid_index_search` | wrong_answer | needs evenly_spread = True; declared False |
| `radius_query` | `find_facilities_within_radius` | `hash_lookup` | wrong_answer | asked for within_radius; it gives exact_key_match |
| `radius_query` | `find_facilities_within_radius` | `interval_tree_query` | wrong_answer | asked for within_radius; it gives overlaps_the_query |
| `radius_query` | `find_facilities_within_radius` | `kd_tree_search` | wrong_answer | asked for within_radius; it gives nearest_stored_point |
| `radius_query` | `find_facilities_within_radius` | `nearest_centroid_tracking` | wrong_answer | asked for within_radius; it gives same_label_for_the_same_feature |
| `radius_query` | `find_facilities_within_radius` | `nearest_neighbour_match` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
| `radius_query` | `find_facilities_within_radius` | `overlap_tracking` | wrong_answer | asked for within_radius; it gives same_label_for_the_same_feature |
| `radius_query` | `find_facilities_within_radius` | `predecessor_search` | wrong_answer | asked for within_radius; it gives latest_at_or_before |
| `radius_query` | `find_facilities_within_radius` | `r_tree_search` | wrong_answer | asked for within_radius; it gives overlaps_the_query |
| `radius_query` | `find_facilities_within_radius` | `recompute_on_request` | wrong_answer | asked for within_radius; it gives same_inputs_same_result |
| `radius_query` | `find_facilities_within_radius` | `sort_merge_join` | wrong_answer | asked for within_radius; it gives exact_key_match |
| `radius_query` | `find_facilities_within_radius` | `upwind_weighted_match` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
:::

(sentence-find-maintenance-at-detection)=
## Find maintenance at detection

> For each plume detection of a year, list the maintenance events reported at the facilities whose time window contains the detection's time.

```{include} parses/find_maintenance_at_detection.md
```

**The chosen plan.** `interval_tree_query`: 0.00016 s, 72 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `unreported_maintenance`, `facility_of_each_event`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `window_query` | `find_maintenance_covering_detections` | `interval_tree_query` | admitted |  |
| `window_query` | `find_maintenance_covering_detections` | `as_of_join` | wrong_answer | asked for overlaps_the_query; it gives latest_at_or_before |
| `window_query` | `find_maintenance_covering_detections` | `ball_tree_radius_query` | wrong_answer | asked for overlaps_the_query; it gives within_radius |
| `window_query` | `find_maintenance_covering_detections` | `binary_search` | wrong_answer | asked for overlaps_the_query; it gives insertion_position |
| `window_query` | `find_maintenance_covering_detections` | `containment_join` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
| `window_query` | `find_maintenance_covering_detections` | `content_addressed_cache` | wrong_answer | asked for overlaps_the_query; it gives same_inputs_same_result |
| `window_query` | `find_maintenance_covering_detections` | `dynamic_time_warping` | wrong_answer | asked for overlaps_the_query; it gives least_total_difference |
| `window_query` | `find_maintenance_covering_detections` | `grid_index_search` | wrong_answer | asked for overlaps_the_query; it gives within_radius |
| `window_query` | `find_maintenance_covering_detections` | `hash_lookup` | wrong_answer | asked for overlaps_the_query; it gives exact_key_match |
| `window_query` | `find_maintenance_covering_detections` | `kd_tree_search` | wrong_answer | asked for overlaps_the_query; it gives nearest_stored_point |
| `window_query` | `find_maintenance_covering_detections` | `nearest_centroid_tracking` | wrong_answer | asked for overlaps_the_query; it gives same_label_for_the_same_feature |
| `window_query` | `find_maintenance_covering_detections` | `nearest_neighbour_match` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
| `window_query` | `find_maintenance_covering_detections` | `overlap_tracking` | wrong_answer | asked for overlaps_the_query; it gives same_label_for_the_same_feature |
| `window_query` | `find_maintenance_covering_detections` | `predecessor_search` | wrong_answer | asked for overlaps_the_query; it gives latest_at_or_before |
| `window_query` | `find_maintenance_covering_detections` | `r_tree_search` | unbound | no binding from the clause's nouns to its contract |
| `window_query` | `find_maintenance_covering_detections` | `recompute_on_request` | wrong_answer | asked for overlaps_the_query; it gives same_inputs_same_result |
| `window_query` | `find_maintenance_covering_detections` | `sort_merge_join` | wrong_answer | asked for overlaps_the_query; it gives exact_key_match |
| `window_query` | `find_maintenance_covering_detections` | `upwind_weighted_match` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
:::

(sentence-fit-a-background-model-by-minibatches)=
## Fit a background model by minibatches

> Fit a linear model of the background methane column on 40 predictors over five years of an instrument's soundings, two billion of them, within an hour.

```{include} parses/fit_a_background_model_by_minibatches.md
```

**The chosen plan.** `stochastic_gradient_descent`: 9.41 s, 328 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of stochastic_gradient_descent used beyond the sizes timed: K = 1·10⁶ (timed up to 8 000, 120×)


**Set aside by the parse:** `plumes_in_the_soundings`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit` | `fit_background_model` | `stochastic_gradient_descent` | admitted |  |
| `fit` | `fit_background_model` | `ordinary_least_squares` | infeasible | declared time 6400 s is over the budget on its own |
| `fit` | `fit_background_model` | `binned_detection_fraction` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit` | `fit_background_model` | `difference_in_differences` | wrong_answer | asked for least_squared_misfit; it gives effect_against_a_comparison_group |
| `fit` | `fit_background_model` | `error_propagated_gaussian_process` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit` | `fit_background_model` | `expectation_propagation` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit` | `fit_background_model` | `gaussian_process_regression` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit` | `fit_background_model` | `laplace_latent_field` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit` | `fit_background_model` | `logistic_regression` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit` | `fit_background_model` | `multilayer_perceptron_regression` | wrong_answer | asked for least_squared_misfit; it gives best_estimate |
| `fit` | `fit_background_model` | `population_prior_fit` | wrong_answer | asked for least_squared_misfit; it gives penalised_least_squares |
| `fit` | `fit_background_model` | `residual_block_bootstrap` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit` | `fit_background_model` | `two_state_markov_chain` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
:::

(sentence-footprints-for-a-week-at-a-tower)=
## Footprints for a week at a tower

> For a week of hourly measurements at one tower, give how much each rises for a unit emission in each of 10 000 cells of the 1 km grid around it, within six hours.

```{include} parses/footprints_for_a_week_at_a_tower.md
```

**The chosen plan.** `backward_footprint`: 6 720 s, 1.344·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `transport_model_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `by_rows` | `compute_tower_footprints` | `backward_footprint` | admitted |  |
| `by_rows` | `compute_tower_footprints` | `perturbation_jacobian` | infeasible | declared time 100000 s is over the budget on its own |
| `by_rows` | `compute_tower_footprints` | `convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `by_rows` | `compute_tower_footprints` | `fft_convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `by_rows` | `compute_tower_footprints` | `footprint_emulator` | wrong_answer | needs trained_model_available = True; declared False |
| `by_rows` | `compute_tower_footprints` | `green_function_superposition` | wrong_answer | asked for linear_response_matrix; it gives sum_of_unit_responses |
| `by_rows` | `compute_tower_footprints` | `sparse_matvec` | wrong_answer | asked for linear_response_matrix; it gives exact_product |
| `by_rows` | `compute_tower_footprints` | `whiskbroom_pixel_growth` | wrong_answer | asked for linear_response_matrix; it gives smallest_resolved_scale |
:::

(sentence-footprints-for-a-year-at-four-towers)=
## Footprints for a year at four towers

> For every hourly measurement of 2024 at four towers, give how much each rises for a unit emission in each of 10 000 cells of the 1 km grid, within a day and to within 10 %.

```{include} parses/footprints_for_a_year_at_four_towers.md
```

**The chosen plan.** `footprint_emulator`: 35 s, 2.803·10⁹ bytes at most, a relative error of 0.05.

**Set aside by the parse:** `meteorology_unlike_the_training_years`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `emulated` | `compute_tower_footprints` | `footprint_emulator` | admitted |  |
| `emulated` | `compute_tower_footprints` | `perturbation_jacobian` | infeasible | declared time 100000 s is over the budget on its own |
| `emulated` | `compute_tower_footprints` | `backward_footprint` | infeasible | declared time 1401600 s is over the budget on its own |
| `emulated` | `compute_tower_footprints` | `convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `emulated` | `compute_tower_footprints` | `fft_convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `emulated` | `compute_tower_footprints` | `green_function_superposition` | wrong_answer | asked for linear_response_matrix; it gives sum_of_unit_responses |
| `emulated` | `compute_tower_footprints` | `sparse_matvec` | wrong_answer | asked for linear_response_matrix; it gives exact_product |
| `emulated` | `compute_tower_footprints` | `whiskbroom_pixel_growth` | wrong_answer | asked for linear_response_matrix; it gives smallest_resolved_scale |
:::

(sentence-group-detections-into-sources)=
## Group detections into sources

> From a month of plume detections over a basin by several satellites, group them into sources, one per emitting location, and within a day of the last overpass list the sources not already on the watchlist.

```{include} parses/group_detections_into_sources.md
```

**The chosen plan.** `density_clustering` → `sample_mean` → `distance_anti_join`: 4.97e-05 s, 16 500 bytes at most, an error that depends on the data.

**Set aside by the parse:** `facility_of_each_source`, `misplaced_detections`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `cluster_locate_flag` | `cluster_plumes_into_sources` | `density_clustering` | admitted |  |
| `cluster_locate_flag` | `cluster_plumes_into_sources` | `k_means` | wrong_answer | asked for density_connected; it gives nearest_centre |
| `cluster_locate_flag` | `cluster_plumes_into_sources` | `union_find` | wrong_answer | asked for density_connected; it gives same_group |
| `cluster_locate_flag` | `locate_sources` | `sample_mean` | admitted |  |
| `cluster_locate_flag` | `locate_sources` | `count_distinct_sketch` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count |
| `cluster_locate_flag` | `locate_sources` | `distributed_mean` | unbound | no binding from the clause's nouns to its contract |
| `cluster_locate_flag` | `locate_sources` | `exact_distinct_count` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count, exact_count |
| `cluster_locate_flag` | `locate_sources` | `group_by_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_group |
| `cluster_locate_flag` | `locate_sources` | `histogram` | wrong_answer | asked for mean_of_a_sample; it gives exact_count |
| `cluster_locate_flag` | `locate_sources` | `map_reduce` | wrong_answer | asked for mean_of_a_sample; it gives same_in_any_order |
| `cluster_locate_flag` | `locate_sources` | `prefix_sum` | wrong_answer | asked for mean_of_a_sample; it gives total_so_far |
| `cluster_locate_flag` | `locate_sources` | `region_summary` | wrong_answer | asked for mean_of_a_sample; it gives records_with_attributes |
| `cluster_locate_flag` | `locate_sources` | `running_window_by_prefix_sums` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `cluster_locate_flag` | `locate_sources` | `sample_maximum` | wrong_answer | asked for mean_of_a_sample; it gives extreme_of_a_sample |
| `cluster_locate_flag` | `locate_sources` | `stitch_patches` | wrong_answer | asked for mean_of_a_sample; it gives weighted_blend |
| `cluster_locate_flag` | `locate_sources` | `window_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `cluster_locate_flag` | `flag_new_sources` | `distance_anti_join` | admitted |  |
| `cluster_locate_flag` | `flag_new_sources` | `bloom_filter_membership` | wrong_answer | asked for none_within_radius; it gives no_false_negatives |
| `cluster_locate_flag` | `flag_new_sources` | `deduplicate_by_key` | wrong_answer | asked for none_within_radius; it gives one_row_per_key |
| `cluster_locate_flag` | `flag_new_sources` | `exact_membership` | wrong_answer | asked for none_within_radius; it gives no_false_negatives |
| `cluster_locate_flag` | `flag_new_sources` | `flag_predicate` | wrong_answer | asked for none_within_radius; it gives all_that_pass |
| `cluster_locate_flag` | `flag_new_sources` | `index_range_scan` | wrong_answer | asked for none_within_radius; it gives key_in_range |
| `cluster_locate_flag` | `flag_new_sources` | `minimum_run_length` | wrong_answer | asked for none_within_radius; it gives all_that_pass |
| `cluster_locate_flag` | `flag_new_sources` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for none_within_radius; it gives depth_of_mixed_layer |
| `cluster_locate_flag` | `flag_new_sources` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for none_within_radius; it gives depth_of_mixed_layer |
| `cluster_locate_flag` | `flag_new_sources` | `morphological_opening` | wrong_answer | asked for none_within_radius; it gives pieces_that_hold_the_shape |
| `cluster_locate_flag` | `flag_new_sources` | `pruned_scan` | wrong_answer | asked for none_within_radius; it gives key_in_range |
| `cluster_locate_flag` | `flag_new_sources` | `range_pruning` | wrong_answer | asked for none_within_radius; it gives may_hold_a_match |
| `cluster_locate_flag` | `flag_new_sources` | `reservoir_sampling` | wrong_answer | asked for none_within_radius; it gives uniform_sample |
| `cluster_locate_flag` | `flag_new_sources` | `runs_declustering` | wrong_answer | asked for none_within_radius; it gives one_per_cluster |
| `cluster_locate_flag` | `flag_new_sources` | `take_at_positions` | wrong_answer | asked for none_within_radius; it gives one_value_per_row |
| `cluster_locate_flag` | `flag_new_sources` | `uncertainty_sampling` | wrong_answer | asked for none_within_radius; it gives most_informative_within_budget |
| `cluster_locate_flag` | `flag_new_sources` | `visits_that_shrink_the_error` | wrong_answer | asked for none_within_radius; it gives most_error_removed_by_the_visits |
:::

(sentence-group-facilities-into-networks)=
## Group facilities into networks

> From the pipelines of a basin, each joining two facilities or junctions, give every facility the number of the network it belongs to.

```{include} parses/group_facilities_into_networks.md
```

**The chosen plan.** `union_find`: 5.5e-05 s, 80 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `ownership`, `flow_direction`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `merge_pairs` | `group_by_pipelines` | `union_find` | admitted |  |
| `merge_pairs` | `group_by_pipelines` | `density_clustering` | wrong_answer | asked for same_group; it gives density_connected |
| `merge_pairs` | `group_by_pipelines` | `k_means` | wrong_answer | asked for same_group; it gives nearest_centre |
:::

(sentence-how-big-are-the-large-leaks)=
## How big are the large leaks

> From the leaks seen by aircraft over the Permian Basin in one autumn, find the heavy-tailed distribution that best fits the sizes of those above 600 kg of methane an hour, so that it can be compared with the leaks of later flights.

```{include} parses/how_big_are_the_large_leaks.md
```

**The chosen plan.** `maximum_likelihood`: 0.002 s, 8 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, large_leak_sizes_v1 (real truth rung): skill -0.00 (baseline), 0.07 (against_a_light_tail), -0.06 (every_size), 0.00 (higher_threshold), -0.00 (mean_of_each_source), -0.00 (same_aircraft), -0.00 (same_season), -0.04 (ten_leaks), -0.01 (twenty_leaks)


**Set aside by the parse:** `error_of_each_rate`, `leaks_below_the_threshold`, `repeat_visits`, `changes_between_the_seasons`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit_the_tail` | `fit_large_leaks` | `maximum_likelihood` | admitted |  |
| `fit_the_tail` | `fit_large_leaks` | `bootstrap_interval` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fit_the_tail` | `fit_large_leaks` | `exponential_wait_from_censored_records` | wrong_answer | asked for best_estimate; it gives share_acted_on_by_a_deadline |
| `fit_the_tail` | `fit_large_leaks` | `l_moments_fit` | undetermined | needs stationary, which the sentence does not declare |
| `fit_the_tail` | `fit_large_leaks` | `noise_from_misfits` | wrong_answer | asked for best_estimate; it gives noise_that_explains_the_misfits |
| `fit_the_tail` | `fit_large_leaks` | `posterior_sampling` | wrong_answer | asked for best_estimate; it gives calibrated_interval, approximate_posterior |
| `fit_the_tail` | `fit_large_leaks` | `variational_inference` | wrong_answer | asked for best_estimate; it gives closest_in_the_family, approximate_posterior |
:::

(sentence-how-fast-do-the-operators-we-told-stop-their-leaks)=
## How fast do the operators we told stop their leaks

> We wrote to the operators of forty leaks we saw. Say what share of leaks we report will have stopped within thirty days, from the days since each notice went out and whether that leak was still running when the record ended.

```{include} parses/how_fast_do_the_operators_we_told_stop_their_leaks.md
```

**The chosen plan.** `exponential_wait_from_censored_records`: 4e-08 s, 320 bytes at most, an error that depends on the data.

**Set aside by the parse:** `stopped_may_only_be_paused`, `every_operator_alike`, `chosen_by_being_seen`, `the_rate_can_move`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `exponential_wait_from_censored_records` | admitted |  |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `bootstrap_interval` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives calibrated_interval |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `l_moments_fit` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives best_estimate |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `maximum_likelihood` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives best_estimate, calibrated_interval |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `noise_from_misfits` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives noise_that_explains_the_misfits |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `posterior_sampling` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives calibrated_interval, approximate_posterior |
| `waits_in_one_step` | `what_share_is_stopped_by_the_deadline` | `variational_inference` | wrong_answer | asked for share_acted_on_by_a_deadline; it gives closest_in_the_family, approximate_posterior |
:::

(sentence-how-ill-conditioned-is-the-background)=
## How ill conditioned is the background

> Give the eigenvalues of the 85-band background covariance of a scene, whose ratio of largest to smallest says how much the matched filter's solve amplifies rounding and noise.

```{include} parses/how_ill_conditioned_is_the_background.md
```

**The chosen plan.** `eigen_decomposition`: 0.000473 s, 294 000 bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `how_the_covariance_was_estimated`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spectrum` | `spectrum_of_background_covariance` | `eigen_decomposition` | admitted |  |
| `spectrum` | `spectrum_of_background_covariance` | `singular_value_decomposition` | admitted |  |
| `spectrum` | `spectrum_of_background_covariance` | `bayesian_fourier_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_background_covariance` | `dynamic_mode_decomposition` | wrong_answer | asked for condition_number; it gives modes_with_one_frequency_each |
| `spectrum` | `spectrum_of_background_covariance` | `fast_fourier_transform` | wrong_answer | asked for condition_number; it gives exact_change_of_basis |
| `spectrum` | `spectrum_of_background_covariance` | `hilbert_space_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_background_covariance` | `midpoint_fourier_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_background_covariance` | `principal_components` | wrong_answer | asked for condition_number; it gives most_variance_in_fewest_patterns |
:::

(sentence-how-ill-posed-are-the-unit-plumes)=
## How ill posed are the unit plumes

> Give the singular values of the 2500 by 400 matrix of unit plumes, whose ratio of largest to smallest says how much noise recovering the source rates amplifies.

```{include} parses/how_ill_posed_are_the_unit_plumes.md
```

**The chosen plan.** `singular_value_decomposition`: 1.6 s, 4.184·10⁷ bytes at most, a relative error of 0.

**Set aside by the parse:** `noise_level_of_the_pixels`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spectrum` | `spectrum_of_unit_plumes` | `singular_value_decomposition` | admitted |  |
| `spectrum` | `spectrum_of_unit_plumes` | `bayesian_fourier_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_unit_plumes` | `dynamic_mode_decomposition` | wrong_answer | asked for condition_number; it gives modes_with_one_frequency_each |
| `spectrum` | `spectrum_of_unit_plumes` | `eigen_decomposition` | wrong_answer | needs symmetric_positive_definite = True; declared False |
| `spectrum` | `spectrum_of_unit_plumes` | `fast_fourier_transform` | wrong_answer | asked for condition_number; it gives exact_change_of_basis |
| `spectrum` | `spectrum_of_unit_plumes` | `hilbert_space_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_unit_plumes` | `midpoint_fourier_features` | wrong_answer | asked for condition_number; it gives covariance_as_a_product_of_features |
| `spectrum` | `spectrum_of_unit_plumes` | `principal_components` | wrong_answer | asked for condition_number; it gives most_variance_in_fewest_patterns |
:::

(sentence-how-much-methane-do-these-paddies-give-off)=
## How much methane do these paddies give off

> For each rice paddy in a district, say how much methane it gives off over the season, from its size, the days the rice stands, how it was watered and what was ploughed into it.

```{include} parses/how_much_methane_do_these_paddies_give_off.md
```

**The chosen plan.** `methane_from_flooded_rice_fields`: 1.5e-06 s, 12 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_plain_rate_is_a_mean`, `nobody_records_the_draining`, `nitrous_oxide_goes_the_other_way`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `methane_from_flooded_rice_fields` | admitted |  |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `arrhenius_rate` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives rate_constant_at_a_temperature |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `continuous_ranked_probability_score` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives proper_score |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `elementwise_difference` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives difference |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `elementwise_ratio` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives ratio |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives gas_a_buried_stock_gives_off |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `front_displacement` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives distance_out_of_place |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `geodesic_distance` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives shortest_path_on_the_ellipsoid |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `methane_from_a_wetland` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives gas_flooded_ground_gives_off |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `methane_from_what_a_herd_eats` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives gas_a_herd_gives_off |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `mineral_saturation_state` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives saturation_with_a_mineral |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `mse_skill_score` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives beats_reference |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `sharpness_ratio` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives share_of_the_true_slope |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `spread_skill_ratio` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives spread_matches_error |
| `paddies_in_one_step` | `how_much_gas_the_paddies_give_off` | `structural_similarity_index` | wrong_answer | asked for gas_a_flooded_field_gives_off; it gives pattern_similarity |
:::

(sentence-how-much-methane-does-this-herd-give-off)=
## How much methane does this herd give off

> For each dairy in a county, say how much methane its animals give off in a day, from how many it holds and the energy one of them takes in, with the share of that energy lost as methane and the energy a kilogram of methane carries.

```{include} parses/how_much_methane_does_this_herd_give_off.md
```

**The chosen plan.** `methane_from_what_a_herd_eats`: 6e-08 s, 480 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_manure_is_not_the_animals`, `one_intake_for_every_animal`, `the_share_moves_with_the_feed`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `methane_from_what_a_herd_eats` | admitted |  |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `arrhenius_rate` | wrong_answer | asked for gas_a_herd_gives_off; it gives rate_constant_at_a_temperature |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `continuous_ranked_probability_score` | wrong_answer | asked for gas_a_herd_gives_off; it gives proper_score |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `elementwise_difference` | wrong_answer | asked for gas_a_herd_gives_off; it gives difference |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `elementwise_ratio` | wrong_answer | asked for gas_a_herd_gives_off; it gives ratio |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for gas_a_herd_gives_off; it gives gas_a_buried_stock_gives_off |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `front_displacement` | wrong_answer | asked for gas_a_herd_gives_off; it gives distance_out_of_place |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `geodesic_distance` | wrong_answer | asked for gas_a_herd_gives_off; it gives shortest_path_on_the_ellipsoid |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `methane_from_a_wetland` | wrong_answer | asked for gas_a_herd_gives_off; it gives gas_flooded_ground_gives_off |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `methane_from_flooded_rice_fields` | wrong_answer | asked for gas_a_herd_gives_off; it gives gas_a_flooded_field_gives_off |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `mineral_saturation_state` | wrong_answer | asked for gas_a_herd_gives_off; it gives saturation_with_a_mineral |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `mse_skill_score` | wrong_answer | asked for gas_a_herd_gives_off; it gives beats_reference |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `sharpness_ratio` | wrong_answer | asked for gas_a_herd_gives_off; it gives share_of_the_true_slope |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `spread_skill_ratio` | wrong_answer | asked for gas_a_herd_gives_off; it gives spread_matches_error |
| `herds_in_one_step` | `how_much_gas_the_herds_give_off` | `structural_similarity_index` | wrong_answer | asked for gas_a_herd_gives_off; it gives pattern_similarity |
:::

(sentence-how-much-methane-does-this-marsh-give-off)=
## How much methane does this marsh give off

> For each square of a marsh, say how much methane it gives off in a day, from the share of it under water, the carbon its soil breathes out and how warm the ground is.

```{include} parses/how_much_methane_does_this_marsh_give_off.md
```

**The chosen plan.** `methane_from_a_wetland`: 1e-05 s, 80 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_share_is_the_globes`, `share_and_warmth_go_together`, `maps_of_flooding_disagree`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `methane_from_a_wetland` | admitted |  |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `arrhenius_rate` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives rate_constant_at_a_temperature |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `continuous_ranked_probability_score` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives proper_score |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `elementwise_difference` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives difference |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `elementwise_ratio` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives ratio |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives gas_a_buried_stock_gives_off |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `front_displacement` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives distance_out_of_place |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `geodesic_distance` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives shortest_path_on_the_ellipsoid |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `methane_from_flooded_rice_fields` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives gas_a_flooded_field_gives_off |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `methane_from_what_a_herd_eats` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives gas_a_herd_gives_off |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `mineral_saturation_state` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives saturation_with_a_mineral |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `mse_skill_score` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives beats_reference |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `sharpness_ratio` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives share_of_the_true_slope |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `spread_skill_ratio` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives spread_matches_error |
| `marsh_in_one_step` | `how_much_gas_the_marsh_gives_off` | `structural_similarity_index` | wrong_answer | asked for gas_flooded_ground_gives_off; it gives pattern_similarity |
:::

(sentence-how-much-methane-should-this-tip-be-making)=
## How much methane should this tip be making

> A satellite has seen methane over a municipal tip. Say how much the waste buried in it should be giving off this year, from the tonnage it took in each year of its life, the rate at which that waste rots, the gas a kilogram of it holds and the share its cover eats.

```{include} parses/how_much_methane_should_this_tip_be_making.md
```

**The chosen plan.** `first_order_decay_of_a_buried_stock`: 3e-08 s, 240 bytes at most, an error that depends on the data.

**Set aside by the parse:** `what_the_wells_collect`, `the_fitted_rate_is_wide`, `a_year_is_not_an_hour`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `first_order_decay_of_a_buried_stock` | admitted |  |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `arrhenius_rate` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives rate_constant_at_a_temperature |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `continuous_ranked_probability_score` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives proper_score |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `elementwise_difference` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives difference |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `elementwise_ratio` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives ratio |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `front_displacement` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives distance_out_of_place |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `geodesic_distance` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives shortest_path_on_the_ellipsoid |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `methane_from_a_wetland` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives gas_flooded_ground_gives_off |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `methane_from_flooded_rice_fields` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives gas_a_flooded_field_gives_off |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `methane_from_what_a_herd_eats` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives gas_a_herd_gives_off |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `mineral_saturation_state` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives saturation_with_a_mineral |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `mse_skill_score` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives beats_reference |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `sharpness_ratio` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives share_of_the_true_slope |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `spread_skill_ratio` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives spread_matches_error |
| `decay_in_one_step` | `how_much_gas_the_tip_gives_off` | `structural_similarity_index` | wrong_answer | asked for gas_a_buried_stock_gives_off; it gives pattern_similarity |
:::

(sentence-invert-basin-emissions)=
## Invert basin emissions

> From a month of TROPOMI-like soundings over a basin and a prior inventory, estimate the emissions of each 25 km cell with its posterior error, and say how many independent pieces of information the soundings gave.

```{include} parses/invert_basin_emissions.md
```

**The chosen plan.** `flag_predicate` → `perturbation_jacobian` → `analytical_bayesian_inversion`: 1 060 s, 4.88·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `boundary_conditions`, `transport_model_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `select_jacobian_invert` | `select_valid_soundings` | `flag_predicate` | admitted |  |
| `select_jacobian_invert` | `select_valid_soundings` | `bloom_filter_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `select_jacobian_invert` | `select_valid_soundings` | `deduplicate_by_key` | wrong_answer | asked for all_that_pass; it gives one_row_per_key |
| `select_jacobian_invert` | `select_valid_soundings` | `distance_anti_join` | wrong_answer | asked for all_that_pass; it gives none_within_radius |
| `select_jacobian_invert` | `select_valid_soundings` | `exact_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `select_jacobian_invert` | `select_valid_soundings` | `index_range_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `select_jacobian_invert` | `select_valid_soundings` | `minimum_run_length` | unbound | no binding from the clause's nouns to its contract |
| `select_jacobian_invert` | `select_valid_soundings` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `select_jacobian_invert` | `select_valid_soundings` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `select_jacobian_invert` | `select_valid_soundings` | `morphological_opening` | wrong_answer | asked for all_that_pass; it gives pieces_that_hold_the_shape |
| `select_jacobian_invert` | `select_valid_soundings` | `pruned_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `select_jacobian_invert` | `select_valid_soundings` | `range_pruning` | wrong_answer | asked for all_that_pass; it gives may_hold_a_match |
| `select_jacobian_invert` | `select_valid_soundings` | `reservoir_sampling` | wrong_answer | asked for all_that_pass; it gives uniform_sample |
| `select_jacobian_invert` | `select_valid_soundings` | `runs_declustering` | wrong_answer | asked for all_that_pass; it gives one_per_cluster |
| `select_jacobian_invert` | `select_valid_soundings` | `take_at_positions` | wrong_answer | asked for all_that_pass; it gives one_value_per_row |
| `select_jacobian_invert` | `select_valid_soundings` | `uncertainty_sampling` | wrong_answer | asked for all_that_pass; it gives most_informative_within_budget |
| `select_jacobian_invert` | `select_valid_soundings` | `visits_that_shrink_the_error` | wrong_answer | asked for all_that_pass; it gives most_error_removed_by_the_visits |
| `select_jacobian_invert` | `build_transport_jacobian` | `perturbation_jacobian` | admitted |  |
| `select_jacobian_invert` | `build_transport_jacobian` | `backward_footprint` | undetermined | needs adjoint_available, which the sentence does not declare |
| `select_jacobian_invert` | `build_transport_jacobian` | `convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `select_jacobian_invert` | `build_transport_jacobian` | `fft_convolution` | wrong_answer | asked for linear_response_matrix; it gives same_weights_everywhere |
| `select_jacobian_invert` | `build_transport_jacobian` | `footprint_emulator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `select_jacobian_invert` | `build_transport_jacobian` | `green_function_superposition` | wrong_answer | asked for linear_response_matrix; it gives sum_of_unit_responses |
| `select_jacobian_invert` | `build_transport_jacobian` | `sparse_matvec` | wrong_answer | asked for linear_response_matrix; it gives exact_product |
| `select_jacobian_invert` | `build_transport_jacobian` | `whiskbroom_pixel_growth` | wrong_answer | asked for linear_response_matrix; it gives smallest_resolved_scale |
| `select_jacobian_invert` | `invert_emissions_analytically` | `analytical_bayesian_inversion` | admitted |  |
| `select_jacobian_invert` | `invert_emissions_analytically` | `cross_sectional_flux` | undetermined | needs wind_direction_known, which the sentence does not declare |
| `select_jacobian_invert` | `invert_emissions_analytically` | `end_member_mixing` | wrong_answer | asked for calibrated_interval; it gives shares_of_the_sources |
| `select_jacobian_invert` | `invert_emissions_analytically` | `ime_flux` | undetermined | needs wind_uncertainty_declared, which the sentence does not declare |
| `select_jacobian_invert` | `invert_emissions_analytically` | `mean_delay_shift` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `select_jacobian_invert` | `invert_emissions_analytically` | `richardson_lucy_deconvolution` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `select_jacobian_invert` | `invert_emissions_analytically` | `steady_mass_balance` | undetermined | needs wind_uncertainty_declared, which the sentence does not declare |
:::

(sentence-list-upstream-facilities)=
## List upstream facilities

> From a basin's gathering pipelines, list every facility and junction upstream of the node nearest a detected leak, nearest first by number of segments.

```{include} parses/list_upstream_facilities.md
```

**The chosen plan.** `breadth_first_search`: 4.4e-05 s, 80 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `segment_lengths`, `valves_closed`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `walk_upstream` | `list_upstream_by_hops` | `breadth_first_search` | admitted |  |
| `walk_upstream` | `list_upstream_by_hops` | `connected_components` | wrong_answer | asked for by_hops_from_start; it gives one_group_per_connected_region |
| `walk_upstream` | `list_upstream_by_hops` | `depth_first_search` | wrong_answer | asked for by_hops_from_start; it gives by_discovery |
| `walk_upstream` | `list_upstream_by_hops` | `dijkstra_shortest_path` | wrong_answer | asked for by_hops_from_start; it gives cheapest_path_cost |
| `walk_upstream` | `list_upstream_by_hops` | `distance_transform` | wrong_answer | asked for by_hops_from_start; it gives distance_to_nearest |
| `walk_upstream` | `list_upstream_by_hops` | `incremental_recompute` | wrong_answer | asked for by_hops_from_start; it gives downstream_of_a_change |
:::

(sentence-map-methane-column)=
## Map methane column

> Map the column-averaged methane over a basin on a regular grid from the soundings of several overpasses, with a calibrated error in every cell.

```{include} parses/map_methane_column.md
```

**The chosen plan.** `flag_predicate` → `local_optimal_interpolation`: 2.57 s, 1.05·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `wind_estimate`, `emission_inventory`, `surface_albedo`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `interpolate` | `select_valid_soundings` | `flag_predicate` | admitted |  |
| `interpolate` | `select_valid_soundings` | `bloom_filter_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `interpolate` | `select_valid_soundings` | `deduplicate_by_key` | wrong_answer | asked for all_that_pass; it gives one_row_per_key |
| `interpolate` | `select_valid_soundings` | `distance_anti_join` | wrong_answer | asked for all_that_pass; it gives none_within_radius |
| `interpolate` | `select_valid_soundings` | `exact_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `interpolate` | `select_valid_soundings` | `index_range_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `interpolate` | `select_valid_soundings` | `minimum_run_length` | unbound | no binding from the clause's nouns to its contract |
| `interpolate` | `select_valid_soundings` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `interpolate` | `select_valid_soundings` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `interpolate` | `select_valid_soundings` | `morphological_opening` | wrong_answer | asked for all_that_pass; it gives pieces_that_hold_the_shape |
| `interpolate` | `select_valid_soundings` | `pruned_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `interpolate` | `select_valid_soundings` | `range_pruning` | wrong_answer | asked for all_that_pass; it gives may_hold_a_match |
| `interpolate` | `select_valid_soundings` | `reservoir_sampling` | wrong_answer | asked for all_that_pass; it gives uniform_sample |
| `interpolate` | `select_valid_soundings` | `runs_declustering` | wrong_answer | asked for all_that_pass; it gives one_per_cluster |
| `interpolate` | `select_valid_soundings` | `take_at_positions` | wrong_answer | asked for all_that_pass; it gives one_value_per_row |
| `interpolate` | `select_valid_soundings` | `uncertainty_sampling` | wrong_answer | asked for all_that_pass; it gives most_informative_within_budget |
| `interpolate` | `select_valid_soundings` | `visits_that_shrink_the_error` | wrong_answer | asked for all_that_pass; it gives most_error_removed_by_the_visits |
| `interpolate` | `map_xch4` | `local_optimal_interpolation` | admitted |  |
| `interpolate` | `map_xch4` | `optimal_interpolation` | infeasible | declared memory 63.8 GB is over the platform |
| `interpolate` | `map_xch4` | `continuous_time_smoother` | undetermined | needs near_continuous_record, which the sentence does not declare |
| `interpolate` | `map_xch4` | `cubic_spline_interpolation` | wrong_answer | asked for calibrated_interval; it gives smooth_through_every_value |
| `interpolate` | `map_xch4` | `eof_reconstruction` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `interpolate` | `map_xch4` | `inverse_distance_weighting` | wrong_answer | asked for calibrated_interval; it gives weighted_average |
| `interpolate` | `map_xch4` | `kalman_smoother` | unbound | no binding from the clause's nouns to its contract |
| `interpolate` | `map_xch4` | `learned_interpolator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `interpolate` | `map_xch4` | `linear_interpolation` | wrong_answer | asked for calibrated_interval; it gives between_neighbours |
| `interpolate` | `map_xch4` | `sine_activated_neural_field` | wrong_answer | asked for calibrated_interval; it gives field_with_smooth_derivatives |
| `interpolate` | `map_xch4` | `sparse_precision_mapping` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-parallax-of-an-oblique-scene)=
## Parallax of an oblique scene

> For an oblique scene of 2000 by 2000 pixels over mountains, give how far each pixel must move to sit over its ground point, from a DEM and the view angle.

```{include} parses/parallax_of_an_oblique_scene.md
```

**The chosen plan.** `terrain_parallax_correction`: 0.08 s, 6.4·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `plume_height_above_the_ground`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `parallax` | `correct_oblique_parallax` | `terrain_parallax_correction` | admitted |  |
| `parallax` | `correct_oblique_parallax` | `affine_georeference` | wrong_answer | asked for ground_position; it gives map_coordinates_of_a_cell |
| `parallax` | `correct_oblique_parallax` | `datum_shift` | wrong_answer | asked for ground_position; it gives same_point_in_the_other_datum |
| `parallax` | `correct_oblique_parallax` | `ecef_to_enu` | wrong_answer | asked for ground_position; it gives local_tangent_coordinates |
| `parallax` | `correct_oblique_parallax` | `geodetic_to_ecef` | wrong_answer | asked for ground_position; it gives earth_centred_coordinates |
| `parallax` | `correct_oblique_parallax` | `map_projection` | wrong_answer | asked for ground_position; it gives planar_coordinates |
| `parallax` | `correct_oblique_parallax` | `solar_position` | wrong_answer | asked for ground_position; it gives sun_angles |
:::

(sentence-patterns-of-simulated-plumes)=
## Patterns of simulated plumes

> From 300 simulated plumes on 2500 pixels, each with another wind and stability, find the 12 patterns that hold most of their variation, and how much of each every plume has.

```{include} parses/patterns_of_simulated_plumes.md
```

**The chosen plan.** `principal_components`: 18.8 s, 1.2·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `plumes_outside_the_simulated_conditions`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `reduce` | `find_plume_patterns` | `principal_components` | admitted |  |
| `reduce` | `find_plume_patterns` | `bayesian_fourier_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `reduce` | `find_plume_patterns` | `dynamic_mode_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each |
| `reduce` | `find_plume_patterns` | `eigen_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number |
| `reduce` | `find_plume_patterns` | `fast_fourier_transform` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives exact_change_of_basis |
| `reduce` | `find_plume_patterns` | `hilbert_space_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `reduce` | `find_plume_patterns` | `midpoint_fourier_features` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features |
| `reduce` | `find_plume_patterns` | `singular_value_decomposition` | wrong_answer | asked for most_variance_in_fewest_patterns; it gives orthogonal_factors, condition_number |
:::

(sentence-plan-tomorrows-tasking)=
## Plan tomorrows tasking

> Given tomorrow's 40 candidate sites, the 8 overpass slots that could see each, and each site's chance of a detection, assign at most one site to each slot so that the expected number of detections is largest.

```{include} parses/plan_tomorrows_tasking.md
```

**The chosen plan.** `min_cost_flow`: 0.0004 s, 12 800 bytes at most, a relative error of 0.

**Set aside by the parse:** `cloud_forecast_error`, `slew_time_between_sites`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `cheapest_flow` | `assign_slots_to_sites` | `min_cost_flow` | admitted |  |
| `cheapest_flow` | `assign_slots_to_sites` | `max_flow` | wrong_answer | asked for least_total_cost; it gives maximum_throughput |
:::

(sentence-plume-from-unit-sources)=
## Plume from unit sources

> From the emission rate of each of 400 source cells of a site and the stored plume of a unit source in each, give the column enhancement at 2500 pixels.

```{include} parses/plume_from_unit_sources.md
```

**The chosen plan.** `green_function_superposition`: 0.001 s, 8·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `wind_different_from_the_stored_one`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `superpose` | `superpose_unit_plumes` | `green_function_superposition` | admitted |  |
| `superpose` | `superpose_unit_plumes` | `backward_footprint` | wrong_answer | asked for sum_of_unit_responses; it gives linear_response_matrix |
| `superpose` | `superpose_unit_plumes` | `convolution` | wrong_answer | asked for sum_of_unit_responses; it gives same_weights_everywhere |
| `superpose` | `superpose_unit_plumes` | `fft_convolution` | wrong_answer | asked for sum_of_unit_responses; it gives same_weights_everywhere |
| `superpose` | `superpose_unit_plumes` | `footprint_emulator` | wrong_answer | asked for sum_of_unit_responses; it gives linear_response_matrix |
| `superpose` | `superpose_unit_plumes` | `perturbation_jacobian` | wrong_answer | asked for sum_of_unit_responses; it gives linear_response_matrix |
| `superpose` | `superpose_unit_plumes` | `sparse_matvec` | wrong_answer | asked for sum_of_unit_responses; it gives exact_product |
| `superpose` | `superpose_unit_plumes` | `whiskbroom_pixel_growth` | wrong_answer | asked for sum_of_unit_responses; it gives smallest_resolved_scale |
:::

(sentence-plume-pixels-on-the-map)=
## Plume pixels on the map

> Give the map coordinates of each of 5000 pixels of a detected plume from its row and column and the scene's geotransform.

```{include} parses/plume_pixels_on_the_map.md
```

**The chosen plan.** `affine_georeference`: 2e-05 s, 40 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `a_scene_with_ground_control_points_instead`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `georeference` | `map_coordinates_of_plume_pixels` | `affine_georeference` | admitted |  |
| `georeference` | `map_coordinates_of_plume_pixels` | `datum_shift` | wrong_answer | asked for map_coordinates_of_a_cell; it gives same_point_in_the_other_datum |
| `georeference` | `map_coordinates_of_plume_pixels` | `ecef_to_enu` | wrong_answer | asked for map_coordinates_of_a_cell; it gives local_tangent_coordinates |
| `georeference` | `map_coordinates_of_plume_pixels` | `geodetic_to_ecef` | wrong_answer | asked for map_coordinates_of_a_cell; it gives earth_centred_coordinates |
| `georeference` | `map_coordinates_of_plume_pixels` | `map_projection` | wrong_answer | asked for map_coordinates_of_a_cell; it gives planar_coordinates |
| `georeference` | `map_coordinates_of_plume_pixels` | `solar_position` | wrong_answer | asked for map_coordinates_of_a_cell; it gives sun_angles |
| `georeference` | `map_coordinates_of_plume_pixels` | `terrain_parallax_correction` | wrong_answer | asked for map_coordinates_of_a_cell; it gives ground_position |
:::

(sentence-propagate-wind-error-to-flux)=
## Propagate wind error to flux

> From one plume's integrated mass enhancement and a wind speed with its error, give the variance of the flux, when the effective wind is a logarithm of the wind speed.

```{include} parses/propagate_wind_error_to_flux.md
```

**The chosen plan.** `monte_carlo_propagation`: 0.0002 s, 160 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `error_of_the_mass`, `error_of_the_length`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `sample_the_wind` | `propagate_wind_error` | `monte_carlo_propagation` | admitted |  |
| `sample_the_wind` | `propagate_wind_error` | `importance_sampling` | wrong_answer | asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event |
| `sample_the_wind` | `propagate_wind_error` | `linear_error_propagation` | wrong_answer | needs linear_regime = True; declared False |
| `sample_the_wind` | `propagate_wind_error` | `monte_carlo_estimate` | wrong_answer | asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event |
| `sample_the_wind` | `propagate_wind_error` | `variance_based_sensitivity` | wrong_answer | asked for spread_through_a_function; it gives share_of_output_variance |
:::

(sentence-radiance-at-instrument-resolution)=
## Radiance at instrument resolution

> Convolve a line-by-line radiance spectrum of 4096 wavenumbers in the 2.3 µm window with the spectrometer's line shape, 1001 taps wide and the same across the window.

```{include} parses/radiance_at_instrument_resolution.md
```

**The chosen plan.** `fft_convolution`: 6.83e-05 s, 99 300 bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `line_shape_that_varies_across_the_detector`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `convolve` | `convolve_with_line_shape` | `fft_convolution` | admitted |  |
| `convolve` | `convolve_with_line_shape` | `convolution` | admitted |  |
| `convolve` | `convolve_with_line_shape` | `backward_footprint` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `convolve` | `convolve_with_line_shape` | `footprint_emulator` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `convolve` | `convolve_with_line_shape` | `green_function_superposition` | wrong_answer | asked for same_weights_everywhere; it gives sum_of_unit_responses |
| `convolve` | `convolve_with_line_shape` | `perturbation_jacobian` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `convolve` | `convolve_with_line_shape` | `sparse_matvec` | wrong_answer | asked for same_weights_everywhere; it gives exact_product |
| `convolve` | `convolve_with_line_shape` | `whiskbroom_pixel_growth` | wrong_answer | asked for same_weights_everywhere; it gives smallest_resolved_scale |
:::

(sentence-rank-facilities-by-unreported-methane)=
## Rank facilities by unreported methane

> Rank the facilities of a basin by how far the methane detected over them in a year is above what they reported.

```{include} parses/rank_facilities_by_unreported_methane.md
```

**The chosen plan.** `upwind_weighted_match` → `sample_mean` → `scale_by_constant` → `elementwise_difference` → `sort_by_key`: 0.00302 s, 22 400 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- memory of sort_by_key used beyond the sizes timed: n = 800 (timed down to 1 000, 1.2×)


**Set aside by the parse:** `overpass_schedule`, `detection_limit`, `facility_operator`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `attribute_total_compare_rank` | `attribute_plumes` | `upwind_weighted_match` | admitted |  |
| `attribute_total_compare_rank` | `attribute_plumes` | `as_of_join` | wrong_answer | asked for one_partner_or_none; it gives latest_at_or_before |
| `attribute_total_compare_rank` | `attribute_plumes` | `ball_tree_radius_query` | wrong_answer | asked for one_partner_or_none; it gives within_radius |
| `attribute_total_compare_rank` | `attribute_plumes` | `binary_search` | wrong_answer | asked for one_partner_or_none; it gives insertion_position |
| `attribute_total_compare_rank` | `attribute_plumes` | `containment_join` | wrong_answer | needs footprints_available = True; declared False |
| `attribute_total_compare_rank` | `attribute_plumes` | `content_addressed_cache` | wrong_answer | asked for one_partner_or_none; it gives same_inputs_same_result |
| `attribute_total_compare_rank` | `attribute_plumes` | `dynamic_time_warping` | wrong_answer | asked for one_partner_or_none; it gives least_total_difference |
| `attribute_total_compare_rank` | `attribute_plumes` | `grid_index_search` | wrong_answer | asked for one_partner_or_none; it gives within_radius |
| `attribute_total_compare_rank` | `attribute_plumes` | `hash_lookup` | wrong_answer | asked for one_partner_or_none; it gives exact_key_match |
| `attribute_total_compare_rank` | `attribute_plumes` | `interval_tree_query` | wrong_answer | asked for one_partner_or_none; it gives overlaps_the_query |
| `attribute_total_compare_rank` | `attribute_plumes` | `kd_tree_search` | wrong_answer | asked for one_partner_or_none; it gives nearest_stored_point |
| `attribute_total_compare_rank` | `attribute_plumes` | `nearest_centroid_tracking` | wrong_answer | asked for one_partner_or_none; it gives same_label_for_the_same_feature |
| `attribute_total_compare_rank` | `attribute_plumes` | `nearest_neighbour_match` | wrong_answer | needs sources_well_separated = True; declared False |
| `attribute_total_compare_rank` | `attribute_plumes` | `overlap_tracking` | wrong_answer | asked for one_partner_or_none; it gives same_label_for_the_same_feature |
| `attribute_total_compare_rank` | `attribute_plumes` | `predecessor_search` | wrong_answer | asked for one_partner_or_none; it gives latest_at_or_before |
| `attribute_total_compare_rank` | `attribute_plumes` | `r_tree_search` | wrong_answer | asked for one_partner_or_none; it gives overlaps_the_query |
| `attribute_total_compare_rank` | `attribute_plumes` | `recompute_on_request` | wrong_answer | asked for one_partner_or_none; it gives same_inputs_same_result |
| `attribute_total_compare_rank` | `attribute_plumes` | `sort_merge_join` | wrong_answer | asked for one_partner_or_none; it gives exact_key_match |
| `attribute_total_compare_rank` | `average_detected_rate` | `sample_mean` | admitted |  |
| `attribute_total_compare_rank` | `average_detected_rate` | `count_distinct_sketch` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count |
| `attribute_total_compare_rank` | `average_detected_rate` | `distributed_mean` | unbound | no binding from the clause's nouns to its contract |
| `attribute_total_compare_rank` | `average_detected_rate` | `exact_distinct_count` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count, exact_count |
| `attribute_total_compare_rank` | `average_detected_rate` | `group_by_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_group |
| `attribute_total_compare_rank` | `average_detected_rate` | `histogram` | wrong_answer | asked for mean_of_a_sample; it gives exact_count |
| `attribute_total_compare_rank` | `average_detected_rate` | `map_reduce` | wrong_answer | asked for mean_of_a_sample; it gives same_in_any_order |
| `attribute_total_compare_rank` | `average_detected_rate` | `prefix_sum` | wrong_answer | asked for mean_of_a_sample; it gives total_so_far |
| `attribute_total_compare_rank` | `average_detected_rate` | `region_summary` | wrong_answer | asked for mean_of_a_sample; it gives records_with_attributes |
| `attribute_total_compare_rank` | `average_detected_rate` | `running_window_by_prefix_sums` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `attribute_total_compare_rank` | `average_detected_rate` | `sample_maximum` | wrong_answer | asked for mean_of_a_sample; it gives extreme_of_a_sample |
| `attribute_total_compare_rank` | `average_detected_rate` | `stitch_patches` | wrong_answer | asked for mean_of_a_sample; it gives weighted_blend |
| `attribute_total_compare_rank` | `average_detected_rate` | `window_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `attribute_total_compare_rank` | `convert_rate_to_annual` | `scale_by_constant` | admitted |  |
| `attribute_total_compare_rank` | `convert_rate_to_annual` | `geoid_height_correction` | wrong_answer | asked for physical_units; it gives height_above_the_geoid |
| `attribute_total_compare_rank` | `convert_rate_to_annual` | `nondimensionalise` | wrong_answer | asked for physical_units; it gives dimensionless_groups |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `elementwise_difference` | admitted |  |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `arrhenius_rate` | wrong_answer | asked for difference; it gives rate_constant_at_a_temperature |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `continuous_ranked_probability_score` | wrong_answer | asked for difference; it gives proper_score |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `elementwise_ratio` | wrong_answer | asked for difference; it gives ratio |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for difference; it gives gas_a_buried_stock_gives_off |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `front_displacement` | wrong_answer | asked for difference; it gives distance_out_of_place |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `geodesic_distance` | wrong_answer | asked for difference; it gives shortest_path_on_the_ellipsoid |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `methane_from_a_wetland` | wrong_answer | asked for difference; it gives gas_flooded_ground_gives_off |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `methane_from_flooded_rice_fields` | wrong_answer | asked for difference; it gives gas_a_flooded_field_gives_off |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `methane_from_what_a_herd_eats` | wrong_answer | asked for difference; it gives gas_a_herd_gives_off |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `mineral_saturation_state` | wrong_answer | asked for difference; it gives saturation_with_a_mineral |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `mse_skill_score` | wrong_answer | asked for difference; it gives beats_reference |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `sharpness_ratio` | wrong_answer | asked for difference; it gives share_of_the_true_slope |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `spread_skill_ratio` | wrong_answer | asked for difference; it gives spread_matches_error |
| `attribute_total_compare_rank` | `compute_excess_over_reported` | `structural_similarity_index` | wrong_answer | asked for difference; it gives pattern_similarity |
| `attribute_total_compare_rank` | `rank_facilities` | `sort_by_key` | admitted |  |
| `attribute_total_compare_rank` | `rank_facilities` | `heap_select` | wrong_answer | asked for descending_by_key; it gives smallest_next |
| `attribute_total_compare_rank` | `rank_facilities` | `quickselect` | wrong_answer | asked for descending_by_key; it gives order_statistic |
| `attribute_total_compare_rank` | `rank_facilities` | `radix_sort` | wrong_answer | asked for descending_by_key; it gives ascending_by_key |
| `attribute_total_compare_rank` | `rank_facilities` | `top_k_selection` | wrong_answer | asked for descending_by_key; it gives largest_k |
| `attribute_total_compare_rank` | `rank_facilities` | `topological_sort` | wrong_answer | asked for descending_by_key; it gives dependencies_first |
:::

(sentence-recover-rates-from-pixels)=
## Recover rates from pixels

> From the column enhancement at 2500 pixels and the stored plume of a unit source in each of 400 cells, recover each cell's emission rate without the noise blowing up.

```{include} parses/recover_rates_from_pixels.md
```

**The chosen plan.** `tikhonov_regularisation`: 0.0123 s, 1.059·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `prior_knowledge_of_the_sources`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `regularise` | `recover_source_rates` | `tikhonov_regularisation` | admitted |  |
| `regularise` | `recover_source_rates` | `carbonate_system_from_alkalinity` | wrong_answer | asked for stable_least_squares; it gives acidity_of_the_water, partial_pressure_in_the_water |
| `regularise` | `recover_source_rates` | `cholesky_solve` | wrong_answer | asked for stable_least_squares; it gives exact_to_rounding, solves_a_positive_definite_system |
| `regularise` | `recover_source_rates` | `conjugate_gradient` | wrong_answer | asked for stable_least_squares; it gives residual_below_tolerance, solves_a_positive_definite_system |
| `regularise` | `recover_source_rates` | `pressure_from_carbon_and_acidity` | wrong_answer | asked for stable_least_squares; it gives partial_pressure_in_the_water |
| `regularise` | `recover_source_rates` | `radiative_equilibrium_temperature` | wrong_answer | asked for stable_least_squares; it gives temperature_of_a_black_body |
| `regularise` | `recover_source_rates` | `truncated_svd_solve` | undetermined | needs spectral_gap, which the sentence does not declare |
:::

(sentence-solar-zenith-of-soundings)=
## Solar zenith of soundings

> Give the Sun's zenith and azimuth at each of 60 000 soundings, from where and when each was taken.

```{include} parses/solar_zenith_of_soundings.md
```

**The chosen plan.** `solar_position`: 0.012 s, 480 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `refraction_near_the_horizon`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `sun` | `sun_angles_of_soundings` | `solar_position` | admitted |  |
| `sun` | `sun_angles_of_soundings` | `affine_georeference` | wrong_answer | asked for sun_angles; it gives map_coordinates_of_a_cell |
| `sun` | `sun_angles_of_soundings` | `datum_shift` | wrong_answer | asked for sun_angles; it gives same_point_in_the_other_datum |
| `sun` | `sun_angles_of_soundings` | `ecef_to_enu` | wrong_answer | asked for sun_angles; it gives local_tangent_coordinates |
| `sun` | `sun_angles_of_soundings` | `geodetic_to_ecef` | wrong_answer | asked for sun_angles; it gives earth_centred_coordinates |
| `sun` | `sun_angles_of_soundings` | `map_projection` | wrong_answer | asked for sun_angles; it gives planar_coordinates |
| `sun` | `sun_angles_of_soundings` | `terrain_parallax_correction` | wrong_answer | asked for sun_angles; it gives ground_position |
:::

(sentence-soundings-in-utm-metres)=
## Soundings in utm metres

> Project 60 000 soundings from longitude and latitude on WGS84 into metres of the basin's UTM zone.

```{include} parses/soundings_in_utm_metres.md
```

**The chosen plan.** `map_projection`: 0.0036 s, 480 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `distortion_far_from_the_zone_centre`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `project` | `project_soundings_to_utm` | `map_projection` | admitted |  |
| `project` | `project_soundings_to_utm` | `affine_georeference` | wrong_answer | asked for planar_coordinates; it gives map_coordinates_of_a_cell |
| `project` | `project_soundings_to_utm` | `datum_shift` | wrong_answer | asked for planar_coordinates; it gives same_point_in_the_other_datum |
| `project` | `project_soundings_to_utm` | `ecef_to_enu` | wrong_answer | asked for planar_coordinates; it gives local_tangent_coordinates |
| `project` | `project_soundings_to_utm` | `geodetic_to_ecef` | wrong_answer | asked for planar_coordinates; it gives earth_centred_coordinates |
| `project` | `project_soundings_to_utm` | `solar_position` | wrong_answer | asked for planar_coordinates; it gives sun_angles |
| `project` | `project_soundings_to_utm` | `terrain_parallax_correction` | wrong_answer | asked for planar_coordinates; it gives ground_position |
:::

(sentence-which-plumes-are-the-same-leak)=
## Which plumes are the same leak

> Of the plumes seen from aircraft over the Permian Basin on 31 days of one autumn, which come from the same source, going by position alone?

```{include} parses/which_plumes_are_the_same_leak.md
```

**The chosen plan.** `density_clustering`: 0.000123 s, 98 100 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, same_leak_from_position_v1 (real truth rung): skill 0.66 (baseline), 0.66 (crowded_places), 0.74 (sparse_places), -2.54 (radius_of_a_satellite), -1.01 (five_plumes_make_a_source), 0.72 (later_flights)


**Set aside by the parse:** `facility_of_each_source`, `pictures_of_the_ground`, `time_between_the_plumes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `link_by_short_steps` | `cluster_airborne_plumes` | `density_clustering` | admitted |  |
| `link_by_short_steps` | `cluster_airborne_plumes` | `k_means` | wrong_answer | asked for density_connected; it gives nearest_centre |
| `link_by_short_steps` | `cluster_airborne_plumes` | `union_find` | wrong_answer | asked for density_connected; it gives same_group |
:::

(sentence-whiten-matched-filter-target)=
## Whiten matched filter target

> Divide the 85-band background covariance of a scene into the methane target signature, the direction the matched filter projects each pixel onto.

```{include} parses/whiten_matched_filter_target.md
```

**The chosen plan.** `cholesky_solve`: 3.25e-05 s, 175 000 bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `where_the_background_was_taken`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `whiten` | `whiten_target_against_background` | `cholesky_solve` | admitted |  |
| `whiten` | `whiten_target_against_background` | `conjugate_gradient` | admitted |  |
| `whiten` | `whiten_target_against_background` | `carbonate_system_from_alkalinity` | wrong_answer | asked for solves_a_positive_definite_system; it gives acidity_of_the_water, partial_pressure_in_the_water |
| `whiten` | `whiten_target_against_background` | `pressure_from_carbon_and_acidity` | wrong_answer | asked for solves_a_positive_definite_system; it gives partial_pressure_in_the_water |
| `whiten` | `whiten_target_against_background` | `radiative_equilibrium_temperature` | wrong_answer | asked for solves_a_positive_definite_system; it gives temperature_of_a_black_body |
| `whiten` | `whiten_target_against_background` | `tikhonov_regularisation` | wrong_answer | asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares |
| `whiten` | `whiten_target_against_background` | `truncated_svd_solve` | wrong_answer | asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares |
:::

(sentence-will-the-leak-still-be-on)=
## Will the leak still be on

> A methane leak was seen from an aircraft over the Permian Basin. Give the probability that the next flight over it sees it again, as a function of the hours between the two, from 18 days of repeated flights that also list the looks that saw nothing.

```{include} parses/will_the_leak_still_be_on.md
```

**The chosen plan.** `logistic_regression`: 0.00154 s, 62 400 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of logistic_regression used beyond the sizes timed: n = 1 000 (timed down to 20 000, 20×)
- memory of logistic_regression used beyond the sizes timed: n = 1 000 (timed down to 20 000, 20×)

1 more plan is feasible.

**Set aside by the parse:** `rate_of_the_leak`, `wind_at_each_look`, `hour_of_the_day`, `looks_before_the_last_one`, `differences_between_sources`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `chance` | `chance_seen_again_by_wait` | `logistic_regression` | admitted |  |
| `chance` | `chance_seen_again_by_wait` | `two_state_markov_chain` | admitted |  |
| `chance` | `chance_seen_again_by_wait` | `binned_detection_fraction` | undetermined | needs well_sampled, which the sentence does not declare |
| `chance` | `chance_seen_again_by_wait` | `difference_in_differences` | wrong_answer | asked for probability_of_an_outcome; it gives effect_against_a_comparison_group |
| `chance` | `chance_seen_again_by_wait` | `error_propagated_gaussian_process` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `chance_seen_again_by_wait` | `expectation_propagation` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `chance_seen_again_by_wait` | `gaussian_process_regression` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `chance_seen_again_by_wait` | `laplace_latent_field` | wrong_answer | asked for probability_of_an_outcome; it gives approximate_posterior |
| `chance` | `chance_seen_again_by_wait` | `multilayer_perceptron_regression` | wrong_answer | asked for probability_of_an_outcome; it gives best_estimate |
| `chance` | `chance_seen_again_by_wait` | `ordinary_least_squares` | wrong_answer | asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval |
| `chance` | `chance_seen_again_by_wait` | `population_prior_fit` | wrong_answer | asked for probability_of_an_outcome; it gives penalised_least_squares |
| `chance` | `chance_seen_again_by_wait` | `residual_block_bootstrap` | wrong_answer | asked for probability_of_an_outcome; it gives calibrated_interval |
| `chance` | `chance_seen_again_by_wait` | `stochastic_gradient_descent` | wrong_answer | asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit |
:::
