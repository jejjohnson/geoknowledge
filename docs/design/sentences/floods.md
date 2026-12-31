---
title: "Floods"
subtitle: "Knowledge base · literature · 11 sentences"
short_title: "Floods"
label: "literature-floods"
description: "The 11 sentences of the floods application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 11 sentences filed under `floods`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-clean-a-basin-flood-mask)=
## Clean a basin flood mask

> Remove from a basin's flood mask, on 100 000 by 100 000 cells, every piece of water too small to hold a 3 by 3 square, one patch at a time.

```{include} parses/clean_a_basin_flood_mask.md
```

**The chosen plan.** `split_into_patches` → `morphological_opening` → `stitch_patches`: 249 s, 2.768·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `narrow_channels_removed_with_the_specks`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `patches` | `cut_mask_into_patches` | `split_into_patches` | admitted |  |
| `patches` | `open_each_mask_patch` | `morphological_opening` | admitted |  |
| `patches` | `open_each_mask_patch` | `bloom_filter_membership` | wrong_answer | asked for pieces_that_hold_the_shape; it gives no_false_negatives |
| `patches` | `open_each_mask_patch` | `deduplicate_by_key` | wrong_answer | asked for pieces_that_hold_the_shape; it gives one_row_per_key |
| `patches` | `open_each_mask_patch` | `distance_anti_join` | wrong_answer | asked for pieces_that_hold_the_shape; it gives none_within_radius |
| `patches` | `open_each_mask_patch` | `exact_membership` | wrong_answer | asked for pieces_that_hold_the_shape; it gives no_false_negatives |
| `patches` | `open_each_mask_patch` | `flag_predicate` | wrong_answer | asked for pieces_that_hold_the_shape; it gives all_that_pass |
| `patches` | `open_each_mask_patch` | `index_range_scan` | wrong_answer | asked for pieces_that_hold_the_shape; it gives key_in_range |
| `patches` | `open_each_mask_patch` | `minimum_run_length` | wrong_answer | asked for pieces_that_hold_the_shape; it gives all_that_pass |
| `patches` | `open_each_mask_patch` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for pieces_that_hold_the_shape; it gives depth_of_mixed_layer |
| `patches` | `open_each_mask_patch` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for pieces_that_hold_the_shape; it gives depth_of_mixed_layer |
| `patches` | `open_each_mask_patch` | `pruned_scan` | wrong_answer | asked for pieces_that_hold_the_shape; it gives key_in_range |
| `patches` | `open_each_mask_patch` | `range_pruning` | wrong_answer | asked for pieces_that_hold_the_shape; it gives may_hold_a_match |
| `patches` | `open_each_mask_patch` | `reservoir_sampling` | wrong_answer | asked for pieces_that_hold_the_shape; it gives uniform_sample |
| `patches` | `open_each_mask_patch` | `runs_declustering` | wrong_answer | asked for pieces_that_hold_the_shape; it gives one_per_cluster |
| `patches` | `open_each_mask_patch` | `take_at_positions` | wrong_answer | asked for pieces_that_hold_the_shape; it gives one_value_per_row |
| `patches` | `open_each_mask_patch` | `uncertainty_sampling` | wrong_answer | asked for pieces_that_hold_the_shape; it gives most_informative_within_budget |
| `patches` | `open_each_mask_patch` | `visits_that_shrink_the_error` | wrong_answer | asked for pieces_that_hold_the_shape; it gives most_error_removed_by_the_visits |
| `patches` | `stitch_mask_patches` | `stitch_patches` | admitted |  |
| `patches` | `stitch_mask_patches` | `count_distinct_sketch` | wrong_answer | asked for weighted_blend; it gives approximate_count |
| `patches` | `stitch_mask_patches` | `distributed_mean` | wrong_answer | asked for weighted_blend; it gives mean_of_a_sample |
| `patches` | `stitch_mask_patches` | `exact_distinct_count` | wrong_answer | asked for weighted_blend; it gives approximate_count, exact_count |
| `patches` | `stitch_mask_patches` | `group_by_aggregate` | wrong_answer | asked for weighted_blend; it gives one_value_per_group |
| `patches` | `stitch_mask_patches` | `histogram` | wrong_answer | asked for weighted_blend; it gives exact_count |
| `patches` | `stitch_mask_patches` | `map_reduce` | wrong_answer | asked for weighted_blend; it gives same_in_any_order |
| `patches` | `stitch_mask_patches` | `prefix_sum` | wrong_answer | asked for weighted_blend; it gives total_so_far |
| `patches` | `stitch_mask_patches` | `region_summary` | wrong_answer | asked for weighted_blend; it gives records_with_attributes |
| `patches` | `stitch_mask_patches` | `running_window_by_prefix_sums` | wrong_answer | asked for weighted_blend; it gives one_value_per_row |
| `patches` | `stitch_mask_patches` | `sample_maximum` | wrong_answer | asked for weighted_blend; it gives extreme_of_a_sample |
| `patches` | `stitch_mask_patches` | `sample_mean` | wrong_answer | asked for weighted_blend; it gives mean_of_a_sample |
| `patches` | `stitch_mask_patches` | `window_aggregate` | wrong_answer | asked for weighted_blend; it gives one_value_per_row |
:::

(sentence-despeckle-a-basin-mosaic)=
## Despeckle a basin mosaic

> Remove the speckle from a radar mosaic of a basin on 100 000 by 100 000 cells, too large for memory, by a 5 by 5 median, one patch at a time.

```{include} parses/despeckle_a_basin_mosaic.md
```

**The chosen plan.** `split_into_patches` → `median_filter` → `stitch_patches`: 685 s, 2.768·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `seams_where_margins_are_too_narrow`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `patches` | `cut_mosaic_into_patches` | `split_into_patches` | admitted |  |
| `patches` | `despeckle_each_patch` | `median_filter` | admitted |  |
| `patches` | `despeckle_each_patch` | `auxiliary_kalman_sampler` | wrong_answer | asked for robust_local_value; it gives approximate_posterior |
| `patches` | `despeckle_each_patch` | `exponential_smoothing` | wrong_answer | asked for robust_local_value; it gives recency_weighted_mean |
| `patches` | `despeckle_each_patch` | `hamiltonian_path_sampler` | wrong_answer | asked for robust_local_value; it gives approximate_posterior |
| `patches` | `stitch_despeckled_patches` | `stitch_patches` | admitted |  |
| `patches` | `stitch_despeckled_patches` | `count_distinct_sketch` | wrong_answer | asked for weighted_blend; it gives approximate_count |
| `patches` | `stitch_despeckled_patches` | `distributed_mean` | wrong_answer | asked for weighted_blend; it gives mean_of_a_sample |
| `patches` | `stitch_despeckled_patches` | `exact_distinct_count` | wrong_answer | asked for weighted_blend; it gives approximate_count, exact_count |
| `patches` | `stitch_despeckled_patches` | `group_by_aggregate` | wrong_answer | asked for weighted_blend; it gives one_value_per_group |
| `patches` | `stitch_despeckled_patches` | `histogram` | wrong_answer | asked for weighted_blend; it gives exact_count |
| `patches` | `stitch_despeckled_patches` | `map_reduce` | wrong_answer | asked for weighted_blend; it gives same_in_any_order |
| `patches` | `stitch_despeckled_patches` | `prefix_sum` | wrong_answer | asked for weighted_blend; it gives total_so_far |
| `patches` | `stitch_despeckled_patches` | `region_summary` | wrong_answer | asked for weighted_blend; it gives records_with_attributes |
| `patches` | `stitch_despeckled_patches` | `running_window_by_prefix_sums` | wrong_answer | asked for weighted_blend; it gives one_value_per_row |
| `patches` | `stitch_despeckled_patches` | `sample_maximum` | wrong_answer | asked for weighted_blend; it gives extreme_of_a_sample |
| `patches` | `stitch_despeckled_patches` | `sample_mean` | wrong_answer | asked for weighted_blend; it gives mean_of_a_sample |
| `patches` | `stitch_despeckled_patches` | `window_aggregate` | wrong_answer | asked for weighted_blend; it gives one_value_per_row |
:::

(sentence-follow-flooded-areas)=
## Follow flooded areas

> Across a season of Sentinel-1 acquisitions six days apart, give each flooded area one number for as long as it stays flooded.

```{include} parses/follow_flooded_areas.md
```

**The chosen plan.** `nearest_centroid_tracking`: 5.41 s, 9·10⁹ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of nearest_centroid_tracking used beyond the sizes timed: N = 2.5·10⁷ (timed up to 1·10⁶, 25×)
- memory of nearest_centroid_tracking used beyond the sizes timed: N = 2.5·10⁷ (timed up to 1·10⁶, 25×)


**Set aside by the parse:** `areas_that_merge_or_split`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `follow` | `link_flooded_areas` | `nearest_centroid_tracking` | admitted |  |
| `follow` | `link_flooded_areas` | `as_of_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives latest_at_or_before |
| `follow` | `link_flooded_areas` | `ball_tree_radius_query` | wrong_answer | asked for same_label_for_the_same_feature; it gives within_radius |
| `follow` | `link_flooded_areas` | `binary_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives insertion_position |
| `follow` | `link_flooded_areas` | `containment_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
| `follow` | `link_flooded_areas` | `content_addressed_cache` | wrong_answer | asked for same_label_for_the_same_feature; it gives same_inputs_same_result |
| `follow` | `link_flooded_areas` | `dynamic_time_warping` | wrong_answer | asked for same_label_for_the_same_feature; it gives least_total_difference |
| `follow` | `link_flooded_areas` | `grid_index_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives within_radius |
| `follow` | `link_flooded_areas` | `hash_lookup` | wrong_answer | asked for same_label_for_the_same_feature; it gives exact_key_match |
| `follow` | `link_flooded_areas` | `interval_tree_query` | wrong_answer | asked for same_label_for_the_same_feature; it gives overlaps_the_query |
| `follow` | `link_flooded_areas` | `kd_tree_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives nearest_stored_point |
| `follow` | `link_flooded_areas` | `nearest_neighbour_match` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
| `follow` | `link_flooded_areas` | `overlap_tracking` | wrong_answer | needs well_sampled = True; declared False |
| `follow` | `link_flooded_areas` | `predecessor_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives latest_at_or_before |
| `follow` | `link_flooded_areas` | `r_tree_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives overlaps_the_query |
| `follow` | `link_flooded_areas` | `recompute_on_request` | wrong_answer | asked for same_label_for_the_same_feature; it gives same_inputs_same_result |
| `follow` | `link_flooded_areas` | `sort_merge_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives exact_key_match |
| `follow` | `link_flooded_areas` | `upwind_weighted_match` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
:::

(sentence-hillshade-under-the-flood-map)=
## Hillshade under the flood map

> Shade a basin's terrain on 10 000 by 10 000 cells as lit from the north-west, to lay under the flood map.

```{include} parses/hillshade_under_the_flood_map.md
```

**The chosen plan.** `hillshade`: 1.2 s, 2.4·10⁹ bytes at most, a relative error of 0.

**Set aside by the parse:** `vertical_exaggeration`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `shade` | `shade_the_basin` | `hillshade` | admitted |  |
| `shade` | `shade_the_basin` | `colour_mapping` | wrong_answer | asked for illumination; it gives colour |
| `shade` | `shade_the_basin` | `marching_squares_contours` | wrong_answer | asked for illumination; it gives where_the_field_equals_the_level |
:::

(sentence-how-far-from-the-flood)=
## How far from the flood

> For each cell of a 5000 by 5000 scene, give the distance to the nearest flooded cell, to say which roads are near the water.

```{include} parses/how_far_from_the_flood.md
```

**The chosen plan.** `distance_transform`: 0.25 s, 6·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `distance_along_roads_not_straight_lines`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `distance` | `distance_to_nearest_water` | `distance_transform` | admitted |  |
| `distance` | `distance_to_nearest_water` | `breadth_first_search` | wrong_answer | asked for distance_to_nearest; it gives by_hops_from_start |
| `distance` | `distance_to_nearest_water` | `connected_components` | wrong_answer | asked for distance_to_nearest; it gives one_group_per_connected_region |
| `distance` | `distance_to_nearest_water` | `depth_first_search` | wrong_answer | asked for distance_to_nearest; it gives by_discovery |
| `distance` | `distance_to_nearest_water` | `dijkstra_shortest_path` | wrong_answer | asked for distance_to_nearest; it gives cheapest_path_cost |
| `distance` | `distance_to_nearest_water` | `incremental_recompute` | wrong_answer | asked for distance_to_nearest; it gives downstream_of_a_change |
:::

(sentence-keep-a-speckled-flood-mask)=
## Keep a speckled flood mask

> Keep the flood mask of each radar scene of 10 000 by 10 000 cells, speckle and all, without loss in at most 20 MB.

```{include} parses/keep_a_speckled_flood_mask.md
```

**The chosen plan.** `bit_packed_mask`: 0.017 s, 2.128·10⁸ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of bit_packed_mask used beyond the sizes timed: n = 1·10⁸ (timed up to 6.4·10⁷, 1.6×)
- memory of bit_packed_mask used beyond the sizes timed: n = 1·10⁸ (timed up to 6.4·10⁷, 1.6×)


**Set aside by the parse:** `masks_cleaned_before_they_are_kept`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `keep` | `encode_scene_flood_mask` | `bit_packed_mask` | admitted |  |
| `keep` | `encode_scene_flood_mask` | `run_length_encoding` | infeasible | declared storage 8e+07 bytes over 2e+07 bytes on its own |
| `keep` | `encode_scene_flood_mask` | `space_filling_key` | wrong_answer | asked for lossless_recoding; it gives mostly_order_keeping |
:::

(sentence-map-flood-extent)=
## Map flood extent

> From a SAR scene taken after a flood and one taken before, map the newly flooded area, and say how sure each cell is.

```{include} parses/map_flood_extent.md
```

**The chosen plan.** `elementwise_difference` → `split_based_mixture`: 1.02 s, 4·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `flooded_vegetation`, `urban_flooding`, `radar_shadow`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `change_then_mixture` | `difference_backscatter` | `elementwise_difference` | admitted |  |
| `change_then_mixture` | `difference_backscatter` | `continuous_ranked_probability_score` | wrong_answer | asked for difference; it gives proper_score |
| `change_then_mixture` | `difference_backscatter` | `elementwise_ratio` | wrong_answer | asked for difference; it gives ratio |
| `change_then_mixture` | `difference_backscatter` | `front_displacement` | wrong_answer | asked for difference; it gives distance_out_of_place |
| `change_then_mixture` | `difference_backscatter` | `geodesic_distance` | wrong_answer | asked for difference; it gives shortest_path_on_the_ellipsoid |
| `change_then_mixture` | `difference_backscatter` | `mse_skill_score` | wrong_answer | asked for difference; it gives beats_reference |
| `change_then_mixture` | `difference_backscatter` | `sharpness_ratio` | wrong_answer | asked for difference; it gives share_of_the_true_slope |
| `change_then_mixture` | `difference_backscatter` | `spread_skill_ratio` | wrong_answer | asked for difference; it gives spread_matches_error |
| `change_then_mixture` | `difference_backscatter` | `structural_similarity_index` | wrong_answer | asked for difference; it gives pattern_similarity |
| `change_then_mixture` | `classify_flooded_cells` | `split_based_mixture` | admitted |  |
| `change_then_mixture` | `classify_flooded_cells` | `exceeds_reference` | wrong_answer | asked for probability; it gives one_label |
| `change_then_mixture` | `classify_flooded_cells` | `global_mixture` | wrong_answer | needs bimodal_histogram = True; declared False |
| `change_then_mixture` | `classify_flooded_cells` | `learned_segmentation` | wrong_answer | asked for probability; it gives one_label |
| `change_then_mixture` | `classify_flooded_cells` | `threshold_mask` | wrong_answer | asked for probability; it gives one_label |
:::

(sentence-mask-a-flood-with-a-threshold)=
## Mask a flood with a threshold

> Mark each cell of a 5000 by 5000 radar scene whose backscatter fell by more than a threshold between before and during the flood.

```{include} parses/mask_a_flood_with_a_threshold.md
```

**The chosen plan.** `exceeds_reference`: 0.025 s, 2·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `permanent_water_and_radar_shadow`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `threshold` | `mask_flooded_cells` | `exceeds_reference` | admitted |  |
| `threshold` | `mask_flooded_cells` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `threshold` | `mask_flooded_cells` | `learned_segmentation` | wrong_answer | needs trained_model_available = True; declared False |
| `threshold` | `mask_flooded_cells` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `threshold` | `mask_flooded_cells` | `threshold_mask` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-reaches-below-a-dam)=
## Reaches below a dam

> List the river reaches below a dam about to release water, nearest first by how many confluences away.

```{include} parses/reaches_below_a_dam.md
```

**The chosen plan.** `breadth_first_search`: 2.4e-05 s, 48 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `travel_time_along_each_reach`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `downstream` | `list_reaches_below_the_dam` | `breadth_first_search` | admitted |  |
| `downstream` | `list_reaches_below_the_dam` | `connected_components` | wrong_answer | asked for by_hops_from_start; it gives one_group_per_connected_region |
| `downstream` | `list_reaches_below_the_dam` | `depth_first_search` | wrong_answer | asked for by_hops_from_start; it gives by_discovery |
| `downstream` | `list_reaches_below_the_dam` | `dijkstra_shortest_path` | wrong_answer | asked for by_hops_from_start; it gives cheapest_path_cost |
| `downstream` | `list_reaches_below_the_dam` | `distance_transform` | wrong_answer | asked for by_hops_from_start; it gives distance_to_nearest |
| `downstream` | `list_reaches_below_the_dam` | `incremental_recompute` | wrong_answer | asked for by_hops_from_start; it gives downstream_of_a_change |
:::

(sentence-river-systems-of-a-basin)=
## River systems of a basin

> Give each of 3000 river reaches of a basin the number of the connected river system its confluences join it to.

```{include} parses/river_systems_of_a_basin.md
```

**The chosen plan.** `union_find`: 2.99e-05 s, 48 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `reaches_joined_only_by_canals`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `systems` | `group_reaches_into_systems` | `union_find` | admitted |  |
| `systems` | `group_reaches_into_systems` | `density_clustering` | wrong_answer | asked for same_group; it gives density_connected |
| `systems` | `group_reaches_into_systems` | `k_means` | wrong_answer | asked for same_group; it gives nearest_centre |
:::

(sentence-when-the-river-began-to-rise)=
## When the river began to rise

> From a gauge's hourly level over a wet season, flag the first hour the river's rise above its usual level becomes more than chance.

```{include} parses/when_the_river_began_to_rise.md
```

**The chosen plan.** `cusum_change_point`: 1.31e-05 s, 35 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, river_begins_to_rise_v1 (real truth rung): skill -0.08 (baseline), -0.23 (against_a_set_rise), -0.23 (one_usual_level), -0.36 (textbook_limit), -0.38 (other_gauge), -0.24 (usual_of_two_days), 0.13 (cheap_false_alarms), -0.80 (dear_false_alarms), -0.33 (rises_of_half_a_metre), -0.08 (against_silence), 0.14 (confirmed_readings), -0.40 (cheap_against_a_set_rise)


**Set aside by the parse:** `tidal_or_dam_controlled_levels`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `rise` | `flag_the_rise` | `cusum_change_point` | admitted |  |
| `rise` | `flag_the_rise` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `rise` | `flag_the_rise` | `first_crossing_of_a_level` | unbound | no binding from the clause's nouns to its contract |
| `rise` | `flag_the_rise` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `rise` | `flag_the_rise` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `rise` | `flag_the_rise` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `rise` | `flag_the_rise` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `rise` | `flag_the_rise` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `rise` | `flag_the_rise` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `rise` | `flag_the_rise` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::
