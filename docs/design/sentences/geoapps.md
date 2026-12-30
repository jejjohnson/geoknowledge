---
title: "Geoapps"
subtitle: "Knowledge base · literature · 12 sentences"
short_title: "Geoapps"
label: "literature-geoapps"
description: "The 12 sentences of the geoapps application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 12 sentences filed under `geoapps`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-audit-sample-of-scenes)=
## Audit sample of scenes

> Keep a fair sample of a thousand scenes from the stream the app receives, whatever its length turns out to be, for auditing.

```{include} parses/audit_sample_of_scenes.md
```

**The chosen plan.** `reservoir_sampling`: 0.002 s, 8 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `audits_that_need_rare_scenes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `reservoir` | `sample_scenes_for_audit` | `reservoir_sampling` | admitted |  |
| `reservoir` | `sample_scenes_for_audit` | `bloom_filter_membership` | wrong_answer | asked for uniform_sample; it gives no_false_negatives |
| `reservoir` | `sample_scenes_for_audit` | `deduplicate_by_key` | wrong_answer | asked for uniform_sample; it gives one_row_per_key |
| `reservoir` | `sample_scenes_for_audit` | `distance_anti_join` | wrong_answer | asked for uniform_sample; it gives none_within_radius |
| `reservoir` | `sample_scenes_for_audit` | `exact_membership` | wrong_answer | asked for uniform_sample; it gives no_false_negatives |
| `reservoir` | `sample_scenes_for_audit` | `flag_predicate` | wrong_answer | asked for uniform_sample; it gives all_that_pass |
| `reservoir` | `sample_scenes_for_audit` | `index_range_scan` | wrong_answer | asked for uniform_sample; it gives key_in_range |
| `reservoir` | `sample_scenes_for_audit` | `minimum_run_length` | wrong_answer | asked for uniform_sample; it gives all_that_pass |
| `reservoir` | `sample_scenes_for_audit` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for uniform_sample; it gives depth_of_mixed_layer |
| `reservoir` | `sample_scenes_for_audit` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for uniform_sample; it gives depth_of_mixed_layer |
| `reservoir` | `sample_scenes_for_audit` | `morphological_opening` | wrong_answer | asked for uniform_sample; it gives pieces_that_hold_the_shape |
| `reservoir` | `sample_scenes_for_audit` | `pruned_scan` | wrong_answer | asked for uniform_sample; it gives key_in_range |
| `reservoir` | `sample_scenes_for_audit` | `range_pruning` | wrong_answer | asked for uniform_sample; it gives may_hold_a_match |
| `reservoir` | `sample_scenes_for_audit` | `runs_declustering` | wrong_answer | asked for uniform_sample; it gives one_per_cluster |
| `reservoir` | `sample_scenes_for_audit` | `take_at_positions` | wrong_answer | asked for uniform_sample; it gives one_value_per_row |
| `reservoir` | `sample_scenes_for_audit` | `uncertainty_sampling` | wrong_answer | asked for uniform_sample; it gives most_informative_within_budget |
| `reservoir` | `sample_scenes_for_audit` | `visits_that_shrink_the_error` | wrong_answer | asked for uniform_sample; it gives most_error_removed_by_the_visits |
:::

(sentence-choose-scenes-to-label)=
## Choose scenes to label

> From ten thousand unlabelled scenes and the detector's score on each, pick the two hundred whose labels would most improve the detector, within a day of one labeller's time.

```{include} parses/choose_scenes_to_label.md
```

**The chosen plan.** `uncertainty_sampling`: 0.0002 s, 80 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `retraining`, `random_holdout_for_rates`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `least_confident_first` | `pick_scenes_to_label` | `uncertainty_sampling` | admitted |  |
| `least_confident_first` | `pick_scenes_to_label` | `bloom_filter_membership` | wrong_answer | asked for most_informative_within_budget; it gives no_false_negatives |
| `least_confident_first` | `pick_scenes_to_label` | `deduplicate_by_key` | wrong_answer | asked for most_informative_within_budget; it gives one_row_per_key |
| `least_confident_first` | `pick_scenes_to_label` | `distance_anti_join` | wrong_answer | asked for most_informative_within_budget; it gives none_within_radius |
| `least_confident_first` | `pick_scenes_to_label` | `exact_membership` | wrong_answer | asked for most_informative_within_budget; it gives no_false_negatives |
| `least_confident_first` | `pick_scenes_to_label` | `flag_predicate` | wrong_answer | asked for most_informative_within_budget; it gives all_that_pass |
| `least_confident_first` | `pick_scenes_to_label` | `index_range_scan` | wrong_answer | asked for most_informative_within_budget; it gives key_in_range |
| `least_confident_first` | `pick_scenes_to_label` | `minimum_run_length` | wrong_answer | asked for most_informative_within_budget; it gives all_that_pass |
| `least_confident_first` | `pick_scenes_to_label` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for most_informative_within_budget; it gives depth_of_mixed_layer |
| `least_confident_first` | `pick_scenes_to_label` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for most_informative_within_budget; it gives depth_of_mixed_layer |
| `least_confident_first` | `pick_scenes_to_label` | `morphological_opening` | wrong_answer | asked for most_informative_within_budget; it gives pieces_that_hold_the_shape |
| `least_confident_first` | `pick_scenes_to_label` | `pruned_scan` | wrong_answer | asked for most_informative_within_budget; it gives key_in_range |
| `least_confident_first` | `pick_scenes_to_label` | `range_pruning` | wrong_answer | asked for most_informative_within_budget; it gives may_hold_a_match |
| `least_confident_first` | `pick_scenes_to_label` | `reservoir_sampling` | wrong_answer | asked for most_informative_within_budget; it gives uniform_sample |
| `least_confident_first` | `pick_scenes_to_label` | `runs_declustering` | wrong_answer | asked for most_informative_within_budget; it gives one_per_cluster |
| `least_confident_first` | `pick_scenes_to_label` | `take_at_positions` | wrong_answer | asked for most_informative_within_budget; it gives one_value_per_row |
| `least_confident_first` | `pick_scenes_to_label` | `visits_that_shrink_the_error` | wrong_answer | asked for most_informative_within_budget; it gives most_error_removed_by_the_visits |
:::

(sentence-colour-a-column-for-the-viewer)=
## Colour a column for the viewer

> Give each cell of a methane column enhancement of 2000 by 2000 cells its colour on the viewer's scale from 0 to 2000 ppm m.

```{include} parses/colour_a_column_for_the_viewer.md
```

**The chosen plan.** `colour_mapping`: 0.04 s, 1.28·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `readers_with_colour_blindness`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `colour` | `colour_the_column` | `colour_mapping` | admitted |  |
| `colour` | `colour_the_column` | `hillshade` | wrong_answer | asked for colour; it gives illumination |
| `colour` | `colour_the_column` | `marching_squares_contours` | wrong_answer | asked for colour; it gives where_the_field_equals_the_level |
:::

(sentence-compare-two-detectors)=
## Compare two detectors

> From two detectors' decisions on the same labelled scenes, say whether the new one is right more often than the old one, with at most a 5 % chance of saying so wrongly.

```{include} parses/compare_two_detectors.md
```

**The chosen plan.** `mcnemar_test`: 8e-07 s, 3 200 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, paired_detector_comparison_v1 (referee rung): power 97.5%, false rejections 1.5%, over 200 studies


**Set aside by the parse:** `error_types`, `representativeness_of_the_labelled_scenes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `paired_test` | `compare_detectors_on_same_scenes` | `mcnemar_test` | admitted |  |
| `paired_test` | `compare_detectors_on_same_scenes` | `connected_excess_test` | wrong_answer | asked for difference_at_significance; it gives false_alarm_rate_at_most |
| `paired_test` | `compare_detectors_on_same_scenes` | `cusum_change_point` | wrong_answer | asked for difference_at_significance; it gives first_crossing |
| `paired_test` | `compare_detectors_on_same_scenes` | `first_crossing_of_a_level` | wrong_answer | asked for difference_at_significance; it gives first_crossing |
| `paired_test` | `compare_detectors_on_same_scenes` | `gain_beyond_spread` | wrong_answer | asked for difference_at_significance; it gives gain_beyond_its_spread |
| `paired_test` | `compare_detectors_on_same_scenes` | `learned_scene_classifier` | wrong_answer | asked for difference_at_significance; it gives false_alarm_rate_at_most |
| `paired_test` | `compare_detectors_on_same_scenes` | `peak_exceedance_test` | wrong_answer | asked for difference_at_significance; it gives false_alarm_rate_at_most |
| `paired_test` | `compare_detectors_on_same_scenes` | `residual_structure_test` | wrong_answer | asked for difference_at_significance; it gives residuals_are_not_noise |
| `paired_test` | `compare_detectors_on_same_scenes` | `standard_error_bound_test` | wrong_answer | asked for difference_at_significance; it gives within_sampling_error |
| `paired_test` | `compare_detectors_on_same_scenes` | `two_proportion_z_test` | wrong_answer | needs paired_samples = False; declared True |
:::

(sentence-measure-labeller-agreement)=
## Measure labeller agreement

> From two labellers' plume masks on the same two hundred scenes, say how far they agree beyond chance, with an interval.

```{include} parses/measure_labeller_agreement.md
```

**The chosen plan.** `cohens_kappa`: 2 s, 1.601·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `where_they_disagree`, `which_is_right`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `cohens_kappa` | admitted |  |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `blocked_cross_validation` | wrong_answer | asked for agreement_beyond_chance; it gives error_on_unseen_blocks |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `cloud_shaped_holdout` | wrong_answer | asked for agreement_beyond_chance; it gives error_where_missing |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `critical_success_index` | wrong_answer | asked for agreement_beyond_chance; it gives event_detection_skill |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `effective_resolution_from_spectra` | wrong_answer | asked for agreement_beyond_chance; it gives smallest_resolved_scale |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `empirical_quantile` | wrong_answer | asked for agreement_beyond_chance; it gives quantile_of_a_sample |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `empirical_variogram` | wrong_answer | asked for agreement_beyond_chance; it gives spatial_dependence |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `equitable_threat_score` | wrong_answer | asked for agreement_beyond_chance; it gives event_detection_skill |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `gaussian_mutual_information` | wrong_answer | asked for agreement_beyond_chance; it gives information_between_blocks |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `gaussian_total_correlation` | wrong_answer | asked for agreement_beyond_chance; it gives information_shared_by_features |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `histogram_total_correlation` | wrong_answer | asked for agreement_beyond_chance; it gives information_shared_by_features |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `median_and_mad` | wrong_answer | asked for agreement_beyond_chance; it gives usual_level_and_spread |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `percent_agreement` | wrong_answer | needs chance_agreement_negligible = True; declared False |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `periodogram` | wrong_answer | asked for agreement_beyond_chance; it gives variance |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `persistence_weighted_mean` | wrong_answer | asked for agreement_beyond_chance; it gives best_estimate |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `random_holdout` | wrong_answer | asked for agreement_beyond_chance; it gives error_where_missing |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `rank_histogram` | wrong_answer | asked for agreement_beyond_chance; it gives rank_of_truth_uniform |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `rbig_mutual_information` | wrong_answer | asked for agreement_beyond_chance; it gives information_between_blocks |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `rbig_total_correlation` | wrong_answer | asked for agreement_beyond_chance; it gives information_shared_by_features |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `running_statistics` | wrong_answer | asked for agreement_beyond_chance; it gives mean_and_variance_so_far, usual_level_and_spread |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `sample_mean_covariance` | wrong_answer | asked for agreement_beyond_chance; it gives sample_statistics, invertible_covariance |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `shrinkage_covariance` | wrong_answer | asked for agreement_beyond_chance; it gives invertible_covariance |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `split_conformal_interval` | wrong_answer | asked for agreement_beyond_chance; it gives calibrated_interval |
| `kappa_with_resampled_scenes` | `score_labeller_agreement` | `thinned_marked_point_process` | wrong_answer | asked for agreement_beyond_chance; it gives best_estimate, calibrated_interval |
:::

(sentence-next-zoom-level-of-a-mosaic)=
## Next zoom level of a mosaic

> Average each two by two block of a 20 000 by 20 000 Sentinel-2 mosaic band into one cell, for the viewer's next zoom level out.

```{include} parses/next_zoom_level_of_a_mosaic.md
```

**The chosen plan.** `pyramid_downsample`: 0.8 s, 6.4·10⁹ bytes at most, a relative error of 0.

**Set aside by the parse:** `no_data_cells_in_a_block`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `zoom` | `next_zoom_level` | `pyramid_downsample` | admitted |  |
| `zoom` | `next_zoom_level` | `reproject_resample` | wrong_answer | asked for block_mean; it gives value_on_the_new_grid |
:::

(sentence-rerun-after-an-input-changes)=
## Rerun after an input changes

> When the wind product that the methane pipeline reads changes, list the steps to rerun, each after the steps it reads.

```{include} parses/rerun_after_an_input_changes.md
```

**The chosen plan.** `incremental_recompute` → `topological_sort`: 9.6e-07 s, 640 bytes at most, a relative error of 0.

**Set aside by the parse:** `steps_whose_output_does_not_change`, `cost_of_each_step`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `stale_then_order` | `find_stale_steps` | `incremental_recompute` | admitted |  |
| `stale_then_order` | `find_stale_steps` | `breadth_first_search` | wrong_answer | asked for downstream_of_a_change; it gives by_hops_from_start |
| `stale_then_order` | `find_stale_steps` | `connected_components` | wrong_answer | asked for downstream_of_a_change; it gives one_group_per_connected_region |
| `stale_then_order` | `find_stale_steps` | `depth_first_search` | wrong_answer | asked for downstream_of_a_change; it gives by_discovery |
| `stale_then_order` | `find_stale_steps` | `dijkstra_shortest_path` | wrong_answer | asked for downstream_of_a_change; it gives cheapest_path_cost |
| `stale_then_order` | `find_stale_steps` | `distance_transform` | wrong_answer | asked for downstream_of_a_change; it gives distance_to_nearest |
| `stale_then_order` | `order_stale_steps` | `topological_sort` | admitted |  |
| `stale_then_order` | `order_stale_steps` | `heap_select` | wrong_answer | asked for dependencies_first; it gives smallest_next |
| `stale_then_order` | `order_stale_steps` | `quickselect` | wrong_answer | asked for dependencies_first; it gives order_statistic |
| `stale_then_order` | `order_stale_steps` | `radix_sort` | wrong_answer | asked for dependencies_first; it gives ascending_by_key |
| `stale_then_order` | `order_stale_steps` | `sort_by_key` | wrong_answer | asked for dependencies_first; it gives descending_by_key, ascending_by_key |
| `stale_then_order` | `order_stale_steps` | `top_k_selection` | wrong_answer | asked for dependencies_first; it gives largest_k |
:::

(sentence-reuse-pipeline-results)=
## Reuse pipeline results

> For each of a day's 10 000 pipeline step requests, return the result of the same inputs within ten minutes, keeping at most 20 GB of results.

```{include} parses/reuse_pipeline_results.md
```

**The chosen plan.** `content_addressed_cache`: 1 s, 80 000 bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `inputs_left_out_of_the_hash`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `cache` | `reuse_stored_results` | `content_addressed_cache` | admitted |  |
| `cache` | `reuse_stored_results` | `recompute_on_request` | admitted |  |
| `cache` | `reuse_stored_results` | `as_of_join` | wrong_answer | asked for same_inputs_same_result; it gives latest_at_or_before |
| `cache` | `reuse_stored_results` | `ball_tree_radius_query` | wrong_answer | asked for same_inputs_same_result; it gives within_radius |
| `cache` | `reuse_stored_results` | `binary_search` | wrong_answer | asked for same_inputs_same_result; it gives insertion_position |
| `cache` | `reuse_stored_results` | `containment_join` | wrong_answer | asked for same_inputs_same_result; it gives one_partner_or_none |
| `cache` | `reuse_stored_results` | `dynamic_time_warping` | wrong_answer | asked for same_inputs_same_result; it gives least_total_difference |
| `cache` | `reuse_stored_results` | `grid_index_search` | wrong_answer | asked for same_inputs_same_result; it gives within_radius |
| `cache` | `reuse_stored_results` | `hash_lookup` | wrong_answer | asked for same_inputs_same_result; it gives exact_key_match |
| `cache` | `reuse_stored_results` | `interval_tree_query` | wrong_answer | asked for same_inputs_same_result; it gives overlaps_the_query |
| `cache` | `reuse_stored_results` | `kd_tree_search` | wrong_answer | asked for same_inputs_same_result; it gives nearest_stored_point |
| `cache` | `reuse_stored_results` | `nearest_centroid_tracking` | wrong_answer | asked for same_inputs_same_result; it gives same_label_for_the_same_feature |
| `cache` | `reuse_stored_results` | `nearest_neighbour_match` | wrong_answer | asked for same_inputs_same_result; it gives one_partner_or_none |
| `cache` | `reuse_stored_results` | `overlap_tracking` | wrong_answer | asked for same_inputs_same_result; it gives same_label_for_the_same_feature |
| `cache` | `reuse_stored_results` | `predecessor_search` | wrong_answer | asked for same_inputs_same_result; it gives latest_at_or_before |
| `cache` | `reuse_stored_results` | `r_tree_search` | wrong_answer | asked for same_inputs_same_result; it gives overlaps_the_query |
| `cache` | `reuse_stored_results` | `sort_merge_join` | wrong_answer | asked for same_inputs_same_result; it gives exact_key_match |
| `cache` | `reuse_stored_results` | `upwind_weighted_match` | wrong_answer | asked for same_inputs_same_result; it gives one_partner_or_none |
:::

(sentence-scenes-far-from-labelled-sites)=
## Scenes far from labelled sites

> From 200 000 candidate scenes, keep those with no labelled site within 20 km, to offer the labellers new ground.

```{include} parses/scenes_far_from_labelled_sites.md
```

**The chosen plan.** `distance_anti_join`: 0.0043 s, 1.72·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `sites_labelled_as_empty`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `unlabelled` | `keep_scenes_away_from_labels` | `distance_anti_join` | admitted |  |
| `unlabelled` | `keep_scenes_away_from_labels` | `bloom_filter_membership` | wrong_answer | asked for none_within_radius; it gives no_false_negatives |
| `unlabelled` | `keep_scenes_away_from_labels` | `deduplicate_by_key` | wrong_answer | asked for none_within_radius; it gives one_row_per_key |
| `unlabelled` | `keep_scenes_away_from_labels` | `exact_membership` | wrong_answer | asked for none_within_radius; it gives no_false_negatives |
| `unlabelled` | `keep_scenes_away_from_labels` | `flag_predicate` | wrong_answer | asked for none_within_radius; it gives all_that_pass |
| `unlabelled` | `keep_scenes_away_from_labels` | `index_range_scan` | wrong_answer | asked for none_within_radius; it gives key_in_range |
| `unlabelled` | `keep_scenes_away_from_labels` | `minimum_run_length` | wrong_answer | asked for none_within_radius; it gives all_that_pass |
| `unlabelled` | `keep_scenes_away_from_labels` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for none_within_radius; it gives depth_of_mixed_layer |
| `unlabelled` | `keep_scenes_away_from_labels` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for none_within_radius; it gives depth_of_mixed_layer |
| `unlabelled` | `keep_scenes_away_from_labels` | `morphological_opening` | wrong_answer | asked for none_within_radius; it gives pieces_that_hold_the_shape |
| `unlabelled` | `keep_scenes_away_from_labels` | `pruned_scan` | wrong_answer | asked for none_within_radius; it gives key_in_range |
| `unlabelled` | `keep_scenes_away_from_labels` | `range_pruning` | wrong_answer | asked for none_within_radius; it gives may_hold_a_match |
| `unlabelled` | `keep_scenes_away_from_labels` | `reservoir_sampling` | wrong_answer | asked for none_within_radius; it gives uniform_sample |
| `unlabelled` | `keep_scenes_away_from_labels` | `runs_declustering` | wrong_answer | asked for none_within_radius; it gives one_per_cluster |
| `unlabelled` | `keep_scenes_away_from_labels` | `take_at_positions` | wrong_answer | asked for none_within_radius; it gives one_value_per_row |
| `unlabelled` | `keep_scenes_away_from_labels` | `uncertainty_sampling` | wrong_answer | asked for none_within_radius; it gives most_informative_within_budget |
| `unlabelled` | `keep_scenes_away_from_labels` | `visits_that_shrink_the_error` | wrong_answer | asked for none_within_radius; it gives most_error_removed_by_the_visits |
:::

(sentence-serve-the-most-urgent-scene)=
## Serve the most urgent scene

> Keep the 50 000 scenes waiting to be labelled so that the most urgent can always be served next, while new scenes keep arriving.

```{include} parses/serve_the_most_urgent_scene.md
```

**The chosen plan.** `heap_select`: 0.001 s, 400 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `priorities_that_change_while_waiting`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `queue` | `serve_next_scene` | `heap_select` | admitted |  |
| `queue` | `serve_next_scene` | `quickselect` | wrong_answer | asked for smallest_next; it gives order_statistic |
| `queue` | `serve_next_scene` | `radix_sort` | wrong_answer | asked for smallest_next; it gives ascending_by_key |
| `queue` | `serve_next_scene` | `sort_by_key` | wrong_answer | asked for smallest_next; it gives descending_by_key, ascending_by_key |
| `queue` | `serve_next_scene` | `top_k_selection` | wrong_answer | asked for smallest_next; it gives largest_k |
| `queue` | `serve_next_scene` | `topological_sort` | wrong_answer | asked for smallest_next; it gives dependencies_first |
:::

(sentence-store-a-label-mask-as-runs)=
## Store a label mask as runs

> Store a labelled plume mask of 1000 by 1000 cells without loss in at most 50 kB, as the app sends it.

```{include} parses/store_a_label_mask_as_runs.md
```

**The chosen plan.** `run_length_encoding`: 0.0012 s, 3.4·10⁶ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of run_length_encoding used beyond the sizes timed: n = 1·10⁶ (timed down to 4·10⁶, 4×)
- memory of run_length_encoding used beyond the sizes timed: n = 1·10⁶ (timed down to 4·10⁶, 4×)


**Set aside by the parse:** `masks_with_many_small_pieces`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `runs` | `encode_mask_as_runs` | `run_length_encoding` | admitted |  |
| `runs` | `encode_mask_as_runs` | `bit_packed_mask` | infeasible | declared storage 1.25e+05 bytes over 5e+04 bytes on its own |
| `runs` | `encode_mask_as_runs` | `space_filling_key` | wrong_answer | asked for lossless_recoding; it gives mostly_order_keeping |
:::

(sentence-swir-on-the-visible-grid)=
## Swir on the visible grid

> Put a shortwave infrared band of a Sentinel-2 tile, on its 20 m grid, onto the tile's 10 m grid, so the labelling app can show it in false colour under the visible bands.

```{include} parses/swir_on_the_visible_grid.md
```

**The chosen plan.** `reproject_resample`: 1.81 s, 7.234·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `detail_finer_than_20_m`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `prolong` | `put_swir_on_the_visible_grid` | `reproject_resample` | admitted |  |
| `prolong` | `put_swir_on_the_visible_grid` | `pyramid_downsample` | wrong_answer | asked for value_on_the_new_grid; it gives block_mean, conserves_the_total |
:::
