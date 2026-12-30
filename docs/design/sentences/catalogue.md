---
title: "The catalogue"
subtitle: "Knowledge base · literature · 5 sentences"
short_title: "The catalogue"
label: "literature-catalogue"
description: "The 5 sentences of the catalogue application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 5 sentences filed under `catalogue`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-count-scenes-across-missions)=
## Count scenes across missions

> Count the different scenes among the fifty billion records of ten missions' archives, to within 2 %.

```{include} parses/count_scenes_across_missions.md
```

**The chosen plan.** `count_distinct_sketch`: 250 s, 32 800 bytes at most, a relative error of 0.0163.

**Set aside by the parse:** `the_same_scene_under_two_ids`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `count` | `count_distinct_scenes` | `count_distinct_sketch` | admitted |  |
| `count` | `count_distinct_scenes` | `exact_distinct_count` | infeasible | declared memory 972.0 GB is over the platform |
| `count` | `count_distinct_scenes` | `distributed_mean` | wrong_answer | asked for approximate_count; it gives mean_of_a_sample |
| `count` | `count_distinct_scenes` | `group_by_aggregate` | wrong_answer | asked for approximate_count; it gives one_value_per_group |
| `count` | `count_distinct_scenes` | `histogram` | wrong_answer | asked for approximate_count; it gives exact_count |
| `count` | `count_distinct_scenes` | `map_reduce` | wrong_answer | asked for approximate_count; it gives same_in_any_order |
| `count` | `count_distinct_scenes` | `prefix_sum` | wrong_answer | asked for approximate_count; it gives total_so_far |
| `count` | `count_distinct_scenes` | `region_summary` | wrong_answer | asked for approximate_count; it gives records_with_attributes |
| `count` | `count_distinct_scenes` | `running_window_by_prefix_sums` | wrong_answer | asked for approximate_count; it gives one_value_per_row |
| `count` | `count_distinct_scenes` | `sample_maximum` | wrong_answer | asked for approximate_count; it gives extreme_of_a_sample |
| `count` | `count_distinct_scenes` | `sample_mean` | wrong_answer | asked for approximate_count; it gives mean_of_a_sample |
| `count` | `count_distinct_scenes` | `stitch_patches` | wrong_answer | asked for approximate_count; it gives weighted_blend |
| `count` | `count_distinct_scenes` | `window_aggregate` | wrong_answer | asked for approximate_count; it gives one_value_per_row |
:::

(sentence-find-new-offered-scenes)=
## Find new offered scenes

> From five million scene identifiers a provider offers, say which are certainly not among the two billion already in the archive, on one workstation.

```{include} parses/find_new_offered_scenes.md
```

**The chosen plan.** `bloom_filter_membership`: 2.83 s, 2.5·10⁹ bytes at most, a relative error of 0.0082.

Beside it, as selection reports them:

- time of bloom_filter_membership used beyond the sizes timed: m = 5·10⁶ (timed up to 1·10⁶, 5×)


**Set aside by the parse:** `scenes_that_changed_upstream`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `approximate_membership` | `check_offers_against_archive` | `bloom_filter_membership` | admitted |  |
| `approximate_membership` | `check_offers_against_archive` | `exact_membership` | infeasible | declared memory 176.2 GB is over the platform |
| `approximate_membership` | `check_offers_against_archive` | `deduplicate_by_key` | wrong_answer | asked for no_false_negatives; it gives one_row_per_key |
| `approximate_membership` | `check_offers_against_archive` | `distance_anti_join` | wrong_answer | asked for no_false_negatives; it gives none_within_radius |
| `approximate_membership` | `check_offers_against_archive` | `flag_predicate` | wrong_answer | asked for no_false_negatives; it gives all_that_pass |
| `approximate_membership` | `check_offers_against_archive` | `index_range_scan` | wrong_answer | asked for no_false_negatives; it gives key_in_range |
| `approximate_membership` | `check_offers_against_archive` | `minimum_run_length` | wrong_answer | asked for no_false_negatives; it gives all_that_pass |
| `approximate_membership` | `check_offers_against_archive` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for no_false_negatives; it gives depth_of_mixed_layer |
| `approximate_membership` | `check_offers_against_archive` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for no_false_negatives; it gives depth_of_mixed_layer |
| `approximate_membership` | `check_offers_against_archive` | `morphological_opening` | wrong_answer | asked for no_false_negatives; it gives pieces_that_hold_the_shape |
| `approximate_membership` | `check_offers_against_archive` | `pruned_scan` | wrong_answer | asked for no_false_negatives; it gives key_in_range |
| `approximate_membership` | `check_offers_against_archive` | `range_pruning` | wrong_answer | asked for no_false_negatives; it gives may_hold_a_match |
| `approximate_membership` | `check_offers_against_archive` | `reservoir_sampling` | wrong_answer | asked for no_false_negatives; it gives uniform_sample |
| `approximate_membership` | `check_offers_against_archive` | `runs_declustering` | wrong_answer | asked for no_false_negatives; it gives one_per_cluster |
| `approximate_membership` | `check_offers_against_archive` | `take_at_positions` | wrong_answer | asked for no_false_negatives; it gives one_value_per_row |
| `approximate_membership` | `check_offers_against_archive` | `uncertainty_sampling` | wrong_answer | asked for no_false_negatives; it gives most_informative_within_budget |
| `approximate_membership` | `check_offers_against_archive` | `visits_that_shrink_the_error` | wrong_answer | asked for no_false_negatives; it gives most_error_removed_by_the_visits |
:::

(sentence-find-scenes-over-site)=
## Find scenes over site

> From a catalogue of two million scenes, kept as files written in order of time, list the ones that were taken in one month and whose box meets a small box around one site, newest first.

```{include} parses/find_scenes_over_site.md
```

**The chosen plan.** `pruned_scan` → `r_tree_search` → `sort_by_key`: 0.000621 s, 672 000 bytes at most, a relative error of 0.

Beside it, as selection reports them:

- memory of sort_by_key used beyond the sizes timed: n = 40 (timed down to 1 000, 25×)


**Set aside by the parse:** `exact_footprint`, `cloud_cover`, `processing_level`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `month_then_site_then_order` | `keep_scenes_in_month` | `pruned_scan` | admitted |  |
| `month_then_site_then_order` | `keep_scenes_in_month` | `bloom_filter_membership` | wrong_answer | asked for key_in_range; it gives no_false_negatives |
| `month_then_site_then_order` | `keep_scenes_in_month` | `deduplicate_by_key` | wrong_answer | asked for key_in_range; it gives one_row_per_key |
| `month_then_site_then_order` | `keep_scenes_in_month` | `distance_anti_join` | wrong_answer | asked for key_in_range; it gives none_within_radius |
| `month_then_site_then_order` | `keep_scenes_in_month` | `exact_membership` | wrong_answer | asked for key_in_range; it gives no_false_negatives |
| `month_then_site_then_order` | `keep_scenes_in_month` | `flag_predicate` | wrong_answer | asked for key_in_range; it gives all_that_pass |
| `month_then_site_then_order` | `keep_scenes_in_month` | `index_range_scan` | wrong_answer | needs indexed_on_key = True; declared False |
| `month_then_site_then_order` | `keep_scenes_in_month` | `minimum_run_length` | wrong_answer | asked for key_in_range; it gives all_that_pass |
| `month_then_site_then_order` | `keep_scenes_in_month` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for key_in_range; it gives depth_of_mixed_layer |
| `month_then_site_then_order` | `keep_scenes_in_month` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for key_in_range; it gives depth_of_mixed_layer |
| `month_then_site_then_order` | `keep_scenes_in_month` | `morphological_opening` | wrong_answer | asked for key_in_range; it gives pieces_that_hold_the_shape |
| `month_then_site_then_order` | `keep_scenes_in_month` | `range_pruning` | wrong_answer | asked for key_in_range; it gives may_hold_a_match |
| `month_then_site_then_order` | `keep_scenes_in_month` | `reservoir_sampling` | wrong_answer | asked for key_in_range; it gives uniform_sample |
| `month_then_site_then_order` | `keep_scenes_in_month` | `runs_declustering` | wrong_answer | asked for key_in_range; it gives one_per_cluster |
| `month_then_site_then_order` | `keep_scenes_in_month` | `take_at_positions` | wrong_answer | asked for key_in_range; it gives one_value_per_row |
| `month_then_site_then_order` | `keep_scenes_in_month` | `uncertainty_sampling` | wrong_answer | asked for key_in_range; it gives most_informative_within_budget |
| `month_then_site_then_order` | `keep_scenes_in_month` | `visits_that_shrink_the_error` | wrong_answer | asked for key_in_range; it gives most_error_removed_by_the_visits |
| `month_then_site_then_order` | `keep_scenes_over_site` | `r_tree_search` | admitted |  |
| `month_then_site_then_order` | `keep_scenes_over_site` | `as_of_join` | wrong_answer | asked for overlaps_the_query; it gives latest_at_or_before |
| `month_then_site_then_order` | `keep_scenes_over_site` | `ball_tree_radius_query` | wrong_answer | asked for overlaps_the_query; it gives within_radius |
| `month_then_site_then_order` | `keep_scenes_over_site` | `binary_search` | wrong_answer | asked for overlaps_the_query; it gives insertion_position |
| `month_then_site_then_order` | `keep_scenes_over_site` | `containment_join` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
| `month_then_site_then_order` | `keep_scenes_over_site` | `content_addressed_cache` | wrong_answer | asked for overlaps_the_query; it gives same_inputs_same_result |
| `month_then_site_then_order` | `keep_scenes_over_site` | `dynamic_time_warping` | wrong_answer | asked for overlaps_the_query; it gives least_total_difference |
| `month_then_site_then_order` | `keep_scenes_over_site` | `grid_index_search` | wrong_answer | asked for overlaps_the_query; it gives within_radius |
| `month_then_site_then_order` | `keep_scenes_over_site` | `hash_lookup` | wrong_answer | asked for overlaps_the_query; it gives exact_key_match |
| `month_then_site_then_order` | `keep_scenes_over_site` | `interval_tree_query` | unbound | no binding from the clause's nouns to its contract |
| `month_then_site_then_order` | `keep_scenes_over_site` | `kd_tree_search` | wrong_answer | asked for overlaps_the_query; it gives nearest_stored_point |
| `month_then_site_then_order` | `keep_scenes_over_site` | `nearest_centroid_tracking` | wrong_answer | asked for overlaps_the_query; it gives same_label_for_the_same_feature |
| `month_then_site_then_order` | `keep_scenes_over_site` | `nearest_neighbour_match` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
| `month_then_site_then_order` | `keep_scenes_over_site` | `overlap_tracking` | wrong_answer | asked for overlaps_the_query; it gives same_label_for_the_same_feature |
| `month_then_site_then_order` | `keep_scenes_over_site` | `predecessor_search` | wrong_answer | asked for overlaps_the_query; it gives latest_at_or_before |
| `month_then_site_then_order` | `keep_scenes_over_site` | `recompute_on_request` | wrong_answer | asked for overlaps_the_query; it gives same_inputs_same_result |
| `month_then_site_then_order` | `keep_scenes_over_site` | `sort_merge_join` | wrong_answer | asked for overlaps_the_query; it gives exact_key_match |
| `month_then_site_then_order` | `keep_scenes_over_site` | `upwind_weighted_match` | wrong_answer | asked for overlaps_the_query; it gives one_partner_or_none |
| `month_then_site_then_order` | `order_scenes_newest_first` | `sort_by_key` | admitted |  |
| `month_then_site_then_order` | `order_scenes_newest_first` | `heap_select` | wrong_answer | asked for descending_by_key; it gives smallest_next |
| `month_then_site_then_order` | `order_scenes_newest_first` | `quickselect` | wrong_answer | asked for descending_by_key; it gives order_statistic |
| `month_then_site_then_order` | `order_scenes_newest_first` | `radix_sort` | wrong_answer | asked for descending_by_key; it gives ascending_by_key |
| `month_then_site_then_order` | `order_scenes_newest_first` | `top_k_selection` | wrong_answer | asked for descending_by_key; it gives largest_k |
| `month_then_site_then_order` | `order_scenes_newest_first` | `topological_sort` | wrong_answer | asked for descending_by_key; it gives dependencies_first |
:::

(sentence-latest-granule-of-each-scene)=
## Latest granule of each scene

> From two million granules a provider delivered, some several times after reprocessing, keep for each scene only the granule delivered last.

```{include} parses/latest_granule_of_each_scene.md
```

**The chosen plan.** `deduplicate_by_key`: 0.04 s, 3.2·10⁷ bytes at most, a relative error of 0.

**Set aside by the parse:** `granules_withdrawn_by_the_provider`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `latest` | `keep_latest_granule` | `deduplicate_by_key` | admitted |  |
| `latest` | `keep_latest_granule` | `bloom_filter_membership` | wrong_answer | asked for one_row_per_key; it gives no_false_negatives |
| `latest` | `keep_latest_granule` | `distance_anti_join` | wrong_answer | asked for one_row_per_key; it gives none_within_radius |
| `latest` | `keep_latest_granule` | `exact_membership` | wrong_answer | asked for one_row_per_key; it gives no_false_negatives |
| `latest` | `keep_latest_granule` | `flag_predicate` | wrong_answer | asked for one_row_per_key; it gives all_that_pass |
| `latest` | `keep_latest_granule` | `index_range_scan` | wrong_answer | asked for one_row_per_key; it gives key_in_range |
| `latest` | `keep_latest_granule` | `minimum_run_length` | wrong_answer | asked for one_row_per_key; it gives all_that_pass |
| `latest` | `keep_latest_granule` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for one_row_per_key; it gives depth_of_mixed_layer |
| `latest` | `keep_latest_granule` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for one_row_per_key; it gives depth_of_mixed_layer |
| `latest` | `keep_latest_granule` | `morphological_opening` | wrong_answer | asked for one_row_per_key; it gives pieces_that_hold_the_shape |
| `latest` | `keep_latest_granule` | `pruned_scan` | wrong_answer | asked for one_row_per_key; it gives key_in_range |
| `latest` | `keep_latest_granule` | `range_pruning` | wrong_answer | asked for one_row_per_key; it gives may_hold_a_match |
| `latest` | `keep_latest_granule` | `reservoir_sampling` | wrong_answer | asked for one_row_per_key; it gives uniform_sample |
| `latest` | `keep_latest_granule` | `runs_declustering` | wrong_answer | asked for one_row_per_key; it gives one_per_cluster |
| `latest` | `keep_latest_granule` | `take_at_positions` | wrong_answer | asked for one_row_per_key; it gives one_value_per_row |
| `latest` | `keep_latest_granule` | `uncertainty_sampling` | wrong_answer | asked for one_row_per_key; it gives most_informative_within_budget |
| `latest` | `keep_latest_granule` | `visits_that_shrink_the_error` | wrong_answer | asked for one_row_per_key; it gives most_error_removed_by_the_visits |
:::

(sentence-order-an-archive-along-a-curve)=
## Order an archive along a curve

> Order a hundred million archived scenes on disk so that scenes close on the ground are close on disk: key each centre along a Hilbert curve, then sort by the key.

```{include} parses/order_an_archive_along_a_curve.md
```

**The chosen plan.** `space_filling_key` → `radix_sort`: 4.8 s, 2.6·10⁹ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- memory of radix_sort used beyond the sizes timed: n = 1·10⁸ (timed up to 1.6·10⁷, 6.2×)

1 more plan is feasible.

**Set aside by the parse:** `scenes_that_cross_a_curve_jump`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `curve_then_sort` | `key_scenes_along_a_curve` | `space_filling_key` | admitted |  |
| `curve_then_sort` | `key_scenes_along_a_curve` | `bit_packed_mask` | wrong_answer | asked for mostly_order_keeping; it gives lossless_recoding |
| `curve_then_sort` | `key_scenes_along_a_curve` | `run_length_encoding` | wrong_answer | asked for mostly_order_keeping; it gives lossless_recoding |
| `curve_then_sort` | `sort_scenes_by_key` | `radix_sort` | admitted |  |
| `curve_then_sort` | `sort_scenes_by_key` | `sort_by_key` | admitted |  |
| `curve_then_sort` | `sort_scenes_by_key` | `heap_select` | wrong_answer | asked for ascending_by_key; it gives smallest_next |
| `curve_then_sort` | `sort_scenes_by_key` | `quickselect` | wrong_answer | asked for ascending_by_key; it gives order_statistic |
| `curve_then_sort` | `sort_scenes_by_key` | `top_k_selection` | wrong_answer | asked for ascending_by_key; it gives largest_k |
| `curve_then_sort` | `sort_scenes_by_key` | `topological_sort` | wrong_answer | asked for ascending_by_key; it gives dependencies_first |
:::
