---
title: "The ocean"
subtitle: "Knowledge base · literature · 79 sentences"
short_title: "The ocean"
label: "literature-ocean"
description: "The 79 sentences of the ocean application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 79 sentences filed under `ocean`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-advect-sst-with-long-steps)=
## Advect sst with long steps

> Carry a North Atlantic sea surface temperature anomaly on a million cells with the surface currents for ten days, in steps of six hours, four times what an explicit scheme allows.

```{include} parses/advect_sst_with_long_steps.md
```

**The chosen plan.** `semi_lagrangian_advection`: 2.95 s, 5.712·10⁷ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of semi_lagrangian_advection used beyond the sizes timed: T = 40 (timed up to 5, 8×)

1 more plan is feasible.

**Set aside by the parse:** `mixing_and_air_sea_flux`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `advect` | `advect_sst_ten_days` | `semi_lagrangian_advection` | admitted |  |
| `advect` | `advect_sst_ten_days` | `implicit_euler_step` | admitted |  |
| `advect` | `advect_sst_ten_days` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `advect` | `advect_sst_ten_days` | `explicit_euler_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `advect` | `advect_sst_ten_days` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `advect` | `advect_sst_ten_days` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `advect` | `advect_sst_ten_days` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `advect` | `advect_sst_ten_days` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `advect` | `advect_sst_ten_days` | `parallel_newton_integration` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `advect` | `advect_sst_ten_days` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `advect` | `advect_sst_ten_days` | `runge_kutta_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `advect` | `advect_sst_ten_days` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-altimeter-times-on-tai)=
## Altimeter times on tai

> Put the UTC times of a million altimeter measurements around the end of 2016 on TAI, across the leap second of 31 December.

```{include} parses/altimeter_times_on_tai.md
```

**The chosen plan.** `time_scale_conversion`: 0.02 s, 8·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `measurements_inside_the_leap_second`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `tai` | `utc_to_tai` | `time_scale_conversion` | admitted |  |
| `tai` | `utc_to_tai` | `geoid_height_correction` | wrong_answer | asked for same_instant_on_a_uniform_scale; it gives height_above_the_geoid |
| `tai` | `utc_to_tai` | `nondimensionalise` | wrong_answer | asked for same_instant_on_a_uniform_scale; it gives dimensionless_groups |
| `tai` | `utc_to_tai` | `scale_by_constant` | wrong_answer | asked for same_instant_on_a_uniform_scale; it gives physical_units |
:::

(sentence-argo-floats-near-crossovers)=
## Argo floats near crossovers

> For each of a month's 30 000 altimeter crossovers, list the Argo floats that surfaced within 50 km.

```{include} parses/argo_floats_near_crossovers.md
```

**The chosen plan.** `grid_index_search`: 0.0208 s, 2.141·10⁷ bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `floats_under_ice`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `radius` | `floats_within_radius_of_crossovers` | `grid_index_search` | admitted |  |
| `radius` | `floats_within_radius_of_crossovers` | `ball_tree_radius_query` | admitted |  |
| `radius` | `floats_within_radius_of_crossovers` | `as_of_join` | wrong_answer | asked for within_radius; it gives latest_at_or_before |
| `radius` | `floats_within_radius_of_crossovers` | `binary_search` | wrong_answer | asked for within_radius; it gives insertion_position |
| `radius` | `floats_within_radius_of_crossovers` | `containment_join` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
| `radius` | `floats_within_radius_of_crossovers` | `content_addressed_cache` | wrong_answer | asked for within_radius; it gives same_inputs_same_result |
| `radius` | `floats_within_radius_of_crossovers` | `dynamic_time_warping` | wrong_answer | asked for within_radius; it gives least_total_difference |
| `radius` | `floats_within_radius_of_crossovers` | `hash_lookup` | wrong_answer | asked for within_radius; it gives exact_key_match |
| `radius` | `floats_within_radius_of_crossovers` | `interval_tree_query` | wrong_answer | asked for within_radius; it gives overlaps_the_query |
| `radius` | `floats_within_radius_of_crossovers` | `kd_tree_search` | wrong_answer | asked for within_radius; it gives nearest_stored_point |
| `radius` | `floats_within_radius_of_crossovers` | `nearest_centroid_tracking` | wrong_answer | asked for within_radius; it gives same_label_for_the_same_feature |
| `radius` | `floats_within_radius_of_crossovers` | `nearest_neighbour_match` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
| `radius` | `floats_within_radius_of_crossovers` | `overlap_tracking` | wrong_answer | asked for within_radius; it gives same_label_for_the_same_feature |
| `radius` | `floats_within_radius_of_crossovers` | `predecessor_search` | wrong_answer | asked for within_radius; it gives latest_at_or_before |
| `radius` | `floats_within_radius_of_crossovers` | `r_tree_search` | wrong_answer | asked for within_radius; it gives overlaps_the_query |
| `radius` | `floats_within_radius_of_crossovers` | `recompute_on_request` | wrong_answer | asked for within_radius; it gives same_inputs_same_result |
| `radius` | `floats_within_radius_of_crossovers` | `sort_merge_join` | wrong_answer | asked for within_radius; it gives exact_key_match |
| `radius` | `floats_within_radius_of_crossovers` | `upwind_weighted_match` | wrong_answer | asked for within_radius; it gives one_partner_or_none |
:::

(sentence-argo-profile-at-every-metre)=
## Argo profile at every metre

> From an Argo float's temperature at 60 levels, give the temperature at every metre down to 2000 m, through every measured value and smooth between them.

```{include} parses/argo_profile_at_every_metre.md
```

**The chosen plan.** `cubic_spline_interpolation`: 4.12e-05 s, 1 920 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, argo_missing_depths_v1 (real truth rung): skill 0.03 (baseline), 0.03 (invented_extremes), 0.04 (upper_200), -0.01 (below_200), 0.23 (ten_levels), -0.12 (coarse_thermometer), -0.02 (against_a_monotone_curve)


**Set aside by the parse:** `salinity_and_density`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spline` | `interpolate_profile_smoothly` | `cubic_spline_interpolation` | admitted |  |
| `spline` | `interpolate_profile_smoothly` | `continuous_time_smoother` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline` | `interpolate_profile_smoothly` | `eof_reconstruction` | wrong_answer | asked for smooth_through_every_value; it gives best_estimate |
| `spline` | `interpolate_profile_smoothly` | `inverse_distance_weighting` | wrong_answer | asked for smooth_through_every_value; it gives weighted_average |
| `spline` | `interpolate_profile_smoothly` | `kalman_smoother` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline` | `interpolate_profile_smoothly` | `learned_interpolator` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline` | `interpolate_profile_smoothly` | `linear_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives between_neighbours |
| `spline` | `interpolate_profile_smoothly` | `local_optimal_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
| `spline` | `interpolate_profile_smoothly` | `optimal_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
| `spline` | `interpolate_profile_smoothly` | `sine_activated_neural_field` | wrong_answer | asked for smooth_through_every_value; it gives field_with_smooth_derivatives |
| `spline` | `interpolate_profile_smoothly` | `sparse_precision_mapping` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
:::

(sentence-benchmarks-in-itrf)=
## Benchmarks in itrf

> Move 10 000 tide-gauge benchmarks from ETRS89 to ITRF2014, the frame of the altimeters' orbits.

```{include} parses/benchmarks_in_itrf.md
```

**The chosen plan.** `datum_shift`: 0.0002 s, 80 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `plate_motion_since_the_epoch`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `datum` | `shift_benchmarks_to_itrf` | `datum_shift` | admitted |  |
| `datum` | `shift_benchmarks_to_itrf` | `affine_georeference` | wrong_answer | asked for same_point_in_the_other_datum; it gives map_coordinates_of_a_cell |
| `datum` | `shift_benchmarks_to_itrf` | `ecef_to_enu` | wrong_answer | asked for same_point_in_the_other_datum; it gives local_tangent_coordinates |
| `datum` | `shift_benchmarks_to_itrf` | `geodetic_to_ecef` | wrong_answer | asked for same_point_in_the_other_datum; it gives earth_centred_coordinates |
| `datum` | `shift_benchmarks_to_itrf` | `map_projection` | wrong_answer | asked for same_point_in_the_other_datum; it gives planar_coordinates |
| `datum` | `shift_benchmarks_to_itrf` | `solar_position` | wrong_answer | asked for same_point_in_the_other_datum; it gives sun_angles |
| `datum` | `shift_benchmarks_to_itrf` | `terrain_parallax_correction` | wrong_answer | asked for same_point_in_the_other_datum; it gives ground_position |
:::

(sentence-can-this-water-still-build-shells)=
## Can this water still build shells

> Say how far the surface water at this station is from dissolving a shell of aragonite each month, from the carbon and the alkalinity measured in the bottle and the calcium its salt implies.

```{include} parses/can_this_water_still_build_shells.md
```

**The chosen plan.** `carbonate_system_from_alkalinity` → `mineral_saturation_state`: 1.22e-05 s, 1 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `calcite_lasts_longer`, `the_line_moves_with_depth`, `slower_before_it_dissolves`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `acidity_then_saturation` | `how_acid_the_water_is` | `carbonate_system_from_alkalinity` | admitted |  |
| `acidity_then_saturation` | `how_acid_the_water_is` | `cholesky_solve` | wrong_answer | asked for acidity_of_the_water; it gives exact_to_rounding, solves_a_positive_definite_system |
| `acidity_then_saturation` | `how_acid_the_water_is` | `conjugate_gradient` | wrong_answer | asked for acidity_of_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system |
| `acidity_then_saturation` | `how_acid_the_water_is` | `pressure_from_carbon_and_acidity` | wrong_answer | asked for acidity_of_the_water; it gives partial_pressure_in_the_water |
| `acidity_then_saturation` | `how_acid_the_water_is` | `radiative_equilibrium_temperature` | wrong_answer | asked for acidity_of_the_water; it gives temperature_of_a_black_body |
| `acidity_then_saturation` | `how_acid_the_water_is` | `tikhonov_regularisation` | wrong_answer | asked for acidity_of_the_water; it gives penalised_least_squares, stable_least_squares |
| `acidity_then_saturation` | `how_acid_the_water_is` | `truncated_svd_solve` | wrong_answer | asked for acidity_of_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `mineral_saturation_state` | admitted |  |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `arrhenius_rate` | wrong_answer | asked for saturation_with_a_mineral; it gives rate_constant_at_a_temperature |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for saturation_with_a_mineral; it gives carbon_leaving_the_lit_column |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `continuous_ranked_probability_score` | wrong_answer | asked for saturation_with_a_mineral; it gives proper_score |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `depth_integrated_production` | wrong_answer | asked for saturation_with_a_mineral; it gives carbon_fixed_in_the_column |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `elementwise_difference` | wrong_answer | asked for saturation_with_a_mineral; it gives difference |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `elementwise_ratio` | wrong_answer | asked for saturation_with_a_mineral; it gives ratio |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for saturation_with_a_mineral; it gives gas_a_buried_stock_gives_off |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `front_displacement` | wrong_answer | asked for saturation_with_a_mineral; it gives distance_out_of_place |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `gas_transfer_with_the_wind` | wrong_answer | asked for saturation_with_a_mineral; it gives carbon_crossing_the_surface |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `geodesic_distance` | wrong_answer | asked for saturation_with_a_mineral; it gives shortest_path_on_the_ellipsoid |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `methane_from_a_wetland` | wrong_answer | asked for saturation_with_a_mineral; it gives gas_flooded_ground_gives_off |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `methane_from_flooded_rice_fields` | wrong_answer | asked for saturation_with_a_mineral; it gives gas_a_flooded_field_gives_off |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `methane_from_what_a_herd_eats` | wrong_answer | asked for saturation_with_a_mineral; it gives gas_a_herd_gives_off |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `mse_skill_score` | wrong_answer | asked for saturation_with_a_mineral; it gives beats_reference |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `sharpness_ratio` | wrong_answer | asked for saturation_with_a_mineral; it gives share_of_the_true_slope |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for saturation_with_a_mineral; it gives carbon_reaching_a_depth |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `spread_skill_ratio` | wrong_answer | asked for saturation_with_a_mineral; it gives spread_matches_error |
| `acidity_then_saturation` | `how_far_the_water_is_from_dissolving_shells` | `structural_similarity_index` | wrong_answer | asked for saturation_with_a_mineral; it gives pattern_similarity |
:::

(sentence-choose-the-next-boxes-to-visit)=
## Choose the next boxes to visit

> I can visit three of the 24 boxes of an ocean section in the next ten days. Which three would sharpen my map of sea level the most?

```{include} parses/choose_the_next_boxes_to_visit.md
```

**The chosen plan.** `visits_that_shrink_the_error`: 6.91e-06 s, 9 220 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_visits_chosen_v1 (real truth rung): skill 0.36 (baseline), 0.15 (one_size_of_noise), -0.08 (noise_the_wrong_way_round), 0.37 (noise_of_the_full_maps), 0.01 (against_the_largest_error_bar), 0.06 (against_a_rota_of_the_noisy_half), 0.24 (against_a_rota_that_spreads_out), 0.00 (one_size_against_a_rota_that_spreads_out), 0.25 (against_choosing_with_one_size), 0.04 (against_the_noisy_half_spread_out)


**Set aside by the parse:** `the_cost_of_the_trip`, `cycles_after_the_next`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `one_step_ahead` | `choose_the_next_boxes` | `visits_that_shrink_the_error` | admitted |  |
| `one_step_ahead` | `choose_the_next_boxes` | `bloom_filter_membership` | wrong_answer | asked for most_error_removed_by_the_visits; it gives no_false_negatives |
| `one_step_ahead` | `choose_the_next_boxes` | `deduplicate_by_key` | wrong_answer | asked for most_error_removed_by_the_visits; it gives one_row_per_key |
| `one_step_ahead` | `choose_the_next_boxes` | `distance_anti_join` | wrong_answer | asked for most_error_removed_by_the_visits; it gives none_within_radius |
| `one_step_ahead` | `choose_the_next_boxes` | `exact_membership` | wrong_answer | asked for most_error_removed_by_the_visits; it gives no_false_negatives |
| `one_step_ahead` | `choose_the_next_boxes` | `flag_predicate` | wrong_answer | asked for most_error_removed_by_the_visits; it gives all_that_pass |
| `one_step_ahead` | `choose_the_next_boxes` | `index_range_scan` | wrong_answer | asked for most_error_removed_by_the_visits; it gives key_in_range |
| `one_step_ahead` | `choose_the_next_boxes` | `minimum_run_length` | wrong_answer | asked for most_error_removed_by_the_visits; it gives all_that_pass |
| `one_step_ahead` | `choose_the_next_boxes` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for most_error_removed_by_the_visits; it gives depth_of_mixed_layer |
| `one_step_ahead` | `choose_the_next_boxes` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for most_error_removed_by_the_visits; it gives depth_of_mixed_layer |
| `one_step_ahead` | `choose_the_next_boxes` | `morphological_opening` | wrong_answer | asked for most_error_removed_by_the_visits; it gives pieces_that_hold_the_shape |
| `one_step_ahead` | `choose_the_next_boxes` | `pruned_scan` | wrong_answer | asked for most_error_removed_by_the_visits; it gives key_in_range |
| `one_step_ahead` | `choose_the_next_boxes` | `range_pruning` | wrong_answer | asked for most_error_removed_by_the_visits; it gives may_hold_a_match |
| `one_step_ahead` | `choose_the_next_boxes` | `reservoir_sampling` | wrong_answer | asked for most_error_removed_by_the_visits; it gives uniform_sample |
| `one_step_ahead` | `choose_the_next_boxes` | `runs_declustering` | wrong_answer | asked for most_error_removed_by_the_visits; it gives one_per_cluster |
| `one_step_ahead` | `choose_the_next_boxes` | `take_at_positions` | wrong_answer | asked for most_error_removed_by_the_visits; it gives one_value_per_row |
| `one_step_ahead` | `choose_the_next_boxes` | `uncertainty_sampling` | wrong_answer | asked for most_error_removed_by_the_visits; it gives most_informative_within_budget |
:::

(sentence-close-a-gulf-stream-heat-budget)=
## Close a gulf stream heat budget

> Over a year, give how much of the change of heat stored in a box of the Gulf Stream its advection, air–sea flux and diffusion do not explain.

```{include} parses/close_a_gulf_stream_heat_budget.md
```

**The chosen plan.** `budget_residual`: 3e-09 s, 24 bytes at most, an error that depends on the data.

**Set aside by the parse:** `errors_of_each_term`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `budget` | `close_the_box_budget` | `budget_residual` | admitted |  |
| `budget` | `close_the_box_budget` | `gauss_quadrature` | wrong_answer | asked for what_the_terms_do_not_explain; it gives exact_for_polynomials, integral_of_a_profile |
| `budget` | `close_the_box_budget` | `trapezoid_integration` | wrong_answer | asked for what_the_terms_do_not_explain; it gives area_under_straight_segments, integral_of_a_profile |
:::

(sentence-contours-of-the-gulf-stream)=
## Contours of the gulf stream

> Draw the lines where a day's sea surface height of the Gulf Stream is a multiple of 10 cm, which outline the stream and its rings.

```{include} parses/contours_of_the_gulf_stream.md
```

**The chosen plan.** `marching_squares_contours`: 0.008 s, 1.6·10⁷ bytes at most, a relative error of 0.

**Set aside by the parse:** `saddles_where_lines_could_join_either_way`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `contour` | `contour_ssh_every_10_cm` | `marching_squares_contours` | admitted |  |
| `contour` | `contour_ssh_every_10_cm` | `colour_mapping` | wrong_answer | asked for where_the_field_equals_the_level; it gives colour |
| `contour` | `contour_ssh_every_10_cm` | `hillshade` | wrong_answer | asked for where_the_field_equals_the_level; it gives illumination |
:::

(sentence-derive-geostrophic-currents)=
## Derive geostrophic currents

> From a daily map of sea level anomaly on a regular grid, compute the surface geostrophic currents and their errors, except within a few degrees of the equator.

```{include} parses/derive_geostrophic_currents.md
```

**The chosen plan.** `f_plane_geostrophy`: 0.000175 s, 1.6·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, geostrophic_currents_from_a_map_v1 (referee rung): skill 0.76 (baseline), -31.21 (across_the_equator)
- bench, currents_seen_by_buoys_v1 (real truth rung): skill 0.43 (baseline), 0.45 (buoys_with_their_drogue), 0.42 (buoys_without_a_drogue), 0.42 (six_hours_at_a_time), 0.65 (the_fastest_tenth), 0.52 (where_the_height_says_fast), -0.43 (height_of_ten_days_before), -0.98 (height_of_thirty_days_before), 0.32 (without_the_mean_current)

1 more plan is feasible.

**Set aside by the parse:** `ekman_current`, `mean_dynamic_topography`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `balance_the_slope` | `derive_currents_from_sla` | `f_plane_geostrophy` | admitted |  |
| `balance_the_slope` | `derive_currents_from_sla` | `blended_beta_plane_geostrophy` | admitted |  |
| `balance_the_slope` | `derive_currents_from_sla` | `buoyancy_frequency_squared` | wrong_answer | asked for calibrated_interval; it gives stratification |
| `balance_the_slope` | `derive_currents_from_sla` | `finite_difference_derivative` | wrong_answer | asked for calibrated_interval; it gives second_order_in_the_spacing, derivative |
| `balance_the_slope` | `derive_currents_from_sla` | `finite_time_lyapunov_exponent` | wrong_answer | asked for calibrated_interval; it gives stretching |
| `balance_the_slope` | `derive_currents_from_sla` | `flux_divergence` | wrong_answer | asked for calibrated_interval; it gives conserves_the_total |
| `balance_the_slope` | `derive_currents_from_sla` | `implicit_differentiation` | wrong_answer | asked for calibrated_interval; it gives gradient_through_a_minimiser |
| `balance_the_slope` | `derive_currents_from_sla` | `spectral_derivative` | wrong_answer | asked for calibrated_interval; it gives exact_for_resolved_waves, derivative |
| `balance_the_slope` | `derive_currents_from_sla` | `unrolled_differentiation` | wrong_answer | asked for calibrated_interval; it gives gradient_through_a_minimiser |
:::

(sentence-dimensionless-numbers-of-the-gulf-stream)=
## Dimensionless numbers of the gulf stream

> From the Gulf Stream's speed, width and depth, the Coriolis parameter, the eddy viscosity and the buoyancy frequency, give its Rossby, Ekman, Reynolds and Burger numbers.

```{include} parses/dimensionless_numbers_of_the_gulf_stream.md
```

**The chosen plan.** `nondimensionalise`: 2.16e-07 s, 288 bytes at most, a relative error of 0.

**Set aside by the parse:** `scales_that_vary_along_the_stream`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `scales` | `dimensionless_numbers_of_the_stream` | `nondimensionalise` | admitted |  |
| `scales` | `dimensionless_numbers_of_the_stream` | `geoid_height_correction` | wrong_answer | asked for dimensionless_groups; it gives height_above_the_geoid |
| `scales` | `dimensionless_numbers_of_the_stream` | `scale_by_constant` | wrong_answer | asked for dimensionless_groups; it gives physical_units |
| `scales` | `dimensionless_numbers_of_the_stream` | `time_scale_conversion` | wrong_answer | asked for dimensionless_groups; it gives same_instant_on_a_uniform_scale |
:::

(sentence-drifters-from-their-eddy-centres)=
## Drifters from their eddy centres

> Give the distance and bearing on the ellipsoid from each of 800 drifters to the centre of the eddy it is in.

```{include} parses/drifters_from_their_eddy_centres.md
```

**The chosen plan.** `geodesic_distance`: 0.00016 s, 6 400 bytes at most, a relative error of 0.

**Set aside by the parse:** `eddy_centre_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `geodesic` | `drifter_to_eddy_geodesics` | `geodesic_distance` | admitted |  |
| `geodesic` | `drifter_to_eddy_geodesics` | `arrhenius_rate` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives rate_constant_at_a_temperature |
| `geodesic` | `drifter_to_eddy_geodesics` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives carbon_leaving_the_lit_column |
| `geodesic` | `drifter_to_eddy_geodesics` | `continuous_ranked_probability_score` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives proper_score |
| `geodesic` | `drifter_to_eddy_geodesics` | `depth_integrated_production` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives carbon_fixed_in_the_column |
| `geodesic` | `drifter_to_eddy_geodesics` | `elementwise_difference` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives difference |
| `geodesic` | `drifter_to_eddy_geodesics` | `elementwise_ratio` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives ratio |
| `geodesic` | `drifter_to_eddy_geodesics` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives gas_a_buried_stock_gives_off |
| `geodesic` | `drifter_to_eddy_geodesics` | `front_displacement` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives distance_out_of_place |
| `geodesic` | `drifter_to_eddy_geodesics` | `gas_transfer_with_the_wind` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives carbon_crossing_the_surface |
| `geodesic` | `drifter_to_eddy_geodesics` | `methane_from_a_wetland` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives gas_flooded_ground_gives_off |
| `geodesic` | `drifter_to_eddy_geodesics` | `methane_from_flooded_rice_fields` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives gas_a_flooded_field_gives_off |
| `geodesic` | `drifter_to_eddy_geodesics` | `methane_from_what_a_herd_eats` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives gas_a_herd_gives_off |
| `geodesic` | `drifter_to_eddy_geodesics` | `mineral_saturation_state` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives saturation_with_a_mineral |
| `geodesic` | `drifter_to_eddy_geodesics` | `mse_skill_score` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives beats_reference |
| `geodesic` | `drifter_to_eddy_geodesics` | `sharpness_ratio` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives share_of_the_true_slope |
| `geodesic` | `drifter_to_eddy_geodesics` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives carbon_reaching_a_depth |
| `geodesic` | `drifter_to_eddy_geodesics` | `spread_skill_ratio` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives spread_matches_error |
| `geodesic` | `drifter_to_eddy_geodesics` | `structural_similarity_index` | wrong_answer | asked for shortest_path_on_the_ellipsoid; it gives pattern_similarity |
:::

(sentence-effective-resolution-of-sla-maps)=
## Effective resolution of sla maps

> Down to what wavelength do our daily sea level maps resolve what the satellite we left out saw along its tracks?

```{include} parses/effective_resolution_of_sla_maps.md
```

**The chosen plan.** `effective_resolution_from_spectra`: 0.041 s, 4.096·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `resolution_by_region`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `psd_score` | `resolve_map_against_held_out_tracks` | `effective_resolution_from_spectra` | admitted |  |
| `psd_score` | `resolve_map_against_held_out_tracks` | `blocked_cross_validation` | wrong_answer | asked for smallest_resolved_scale; it gives error_on_unseen_blocks |
| `psd_score` | `resolve_map_against_held_out_tracks` | `cloud_shaped_holdout` | wrong_answer | asked for smallest_resolved_scale; it gives error_where_missing |
| `psd_score` | `resolve_map_against_held_out_tracks` | `cohens_kappa` | wrong_answer | asked for smallest_resolved_scale; it gives agreement_beyond_chance |
| `psd_score` | `resolve_map_against_held_out_tracks` | `critical_success_index` | wrong_answer | asked for smallest_resolved_scale; it gives event_detection_skill |
| `psd_score` | `resolve_map_against_held_out_tracks` | `empirical_quantile` | wrong_answer | asked for smallest_resolved_scale; it gives quantile_of_a_sample |
| `psd_score` | `resolve_map_against_held_out_tracks` | `empirical_variogram` | wrong_answer | asked for smallest_resolved_scale; it gives spatial_dependence |
| `psd_score` | `resolve_map_against_held_out_tracks` | `equitable_threat_score` | wrong_answer | asked for smallest_resolved_scale; it gives event_detection_skill |
| `psd_score` | `resolve_map_against_held_out_tracks` | `gaussian_mutual_information` | wrong_answer | asked for smallest_resolved_scale; it gives information_between_blocks |
| `psd_score` | `resolve_map_against_held_out_tracks` | `gaussian_total_correlation` | wrong_answer | asked for smallest_resolved_scale; it gives information_shared_by_features |
| `psd_score` | `resolve_map_against_held_out_tracks` | `histogram_total_correlation` | wrong_answer | asked for smallest_resolved_scale; it gives information_shared_by_features |
| `psd_score` | `resolve_map_against_held_out_tracks` | `median_and_mad` | wrong_answer | asked for smallest_resolved_scale; it gives usual_level_and_spread |
| `psd_score` | `resolve_map_against_held_out_tracks` | `percent_agreement` | wrong_answer | asked for smallest_resolved_scale; it gives agreement_beyond_chance |
| `psd_score` | `resolve_map_against_held_out_tracks` | `periodogram` | wrong_answer | asked for smallest_resolved_scale; it gives variance |
| `psd_score` | `resolve_map_against_held_out_tracks` | `persistence_weighted_mean` | wrong_answer | asked for smallest_resolved_scale; it gives best_estimate |
| `psd_score` | `resolve_map_against_held_out_tracks` | `random_holdout` | wrong_answer | asked for smallest_resolved_scale; it gives error_where_missing |
| `psd_score` | `resolve_map_against_held_out_tracks` | `rank_histogram` | wrong_answer | asked for smallest_resolved_scale; it gives rank_of_truth_uniform |
| `psd_score` | `resolve_map_against_held_out_tracks` | `rbig_mutual_information` | wrong_answer | asked for smallest_resolved_scale; it gives information_between_blocks |
| `psd_score` | `resolve_map_against_held_out_tracks` | `rbig_total_correlation` | wrong_answer | asked for smallest_resolved_scale; it gives information_shared_by_features |
| `psd_score` | `resolve_map_against_held_out_tracks` | `running_statistics` | wrong_answer | asked for smallest_resolved_scale; it gives mean_and_variance_so_far, usual_level_and_spread |
| `psd_score` | `resolve_map_against_held_out_tracks` | `sample_mean_covariance` | wrong_answer | asked for smallest_resolved_scale; it gives sample_statistics, invertible_covariance |
| `psd_score` | `resolve_map_against_held_out_tracks` | `shrinkage_covariance` | wrong_answer | asked for smallest_resolved_scale; it gives invertible_covariance |
| `psd_score` | `resolve_map_against_held_out_tracks` | `split_conformal_interval` | wrong_answer | asked for smallest_resolved_scale; it gives calibrated_interval |
| `psd_score` | `resolve_map_against_held_out_tracks` | `thinned_marked_point_process` | wrong_answer | asked for smallest_resolved_scale; it gives best_estimate, calibrated_interval |
:::

(sentence-ensemble-covariance-of-a-column)=
## Ensemble covariance of a column

> From 50 ensemble members of a column's temperature at 200 levels, estimate the covariance between levels well enough to invert in a filter.

```{include} parses/ensemble_covariance_of_a_column.md
```

**The chosen plan.** `shrinkage_covariance`: 0.004 s, 720 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `covariance_between_distant_levels`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `shrink` | `ensemble_covariance_over_levels` | `shrinkage_covariance` | admitted |  |
| `shrink` | `ensemble_covariance_over_levels` | `blocked_cross_validation` | wrong_answer | asked for invertible_covariance; it gives error_on_unseen_blocks |
| `shrink` | `ensemble_covariance_over_levels` | `cloud_shaped_holdout` | wrong_answer | asked for invertible_covariance; it gives error_where_missing |
| `shrink` | `ensemble_covariance_over_levels` | `cohens_kappa` | wrong_answer | asked for invertible_covariance; it gives agreement_beyond_chance |
| `shrink` | `ensemble_covariance_over_levels` | `critical_success_index` | wrong_answer | asked for invertible_covariance; it gives event_detection_skill |
| `shrink` | `ensemble_covariance_over_levels` | `effective_resolution_from_spectra` | wrong_answer | asked for invertible_covariance; it gives smallest_resolved_scale |
| `shrink` | `ensemble_covariance_over_levels` | `empirical_quantile` | wrong_answer | asked for invertible_covariance; it gives quantile_of_a_sample |
| `shrink` | `ensemble_covariance_over_levels` | `empirical_variogram` | wrong_answer | asked for invertible_covariance; it gives spatial_dependence |
| `shrink` | `ensemble_covariance_over_levels` | `equitable_threat_score` | wrong_answer | asked for invertible_covariance; it gives event_detection_skill |
| `shrink` | `ensemble_covariance_over_levels` | `gaussian_mutual_information` | wrong_answer | asked for invertible_covariance; it gives information_between_blocks |
| `shrink` | `ensemble_covariance_over_levels` | `gaussian_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `ensemble_covariance_over_levels` | `histogram_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `ensemble_covariance_over_levels` | `median_and_mad` | wrong_answer | asked for invertible_covariance; it gives usual_level_and_spread |
| `shrink` | `ensemble_covariance_over_levels` | `percent_agreement` | wrong_answer | asked for invertible_covariance; it gives agreement_beyond_chance |
| `shrink` | `ensemble_covariance_over_levels` | `periodogram` | wrong_answer | asked for invertible_covariance; it gives variance |
| `shrink` | `ensemble_covariance_over_levels` | `persistence_weighted_mean` | wrong_answer | asked for invertible_covariance; it gives best_estimate |
| `shrink` | `ensemble_covariance_over_levels` | `random_holdout` | wrong_answer | asked for invertible_covariance; it gives error_where_missing |
| `shrink` | `ensemble_covariance_over_levels` | `rank_histogram` | wrong_answer | asked for invertible_covariance; it gives rank_of_truth_uniform |
| `shrink` | `ensemble_covariance_over_levels` | `rbig_mutual_information` | wrong_answer | asked for invertible_covariance; it gives information_between_blocks |
| `shrink` | `ensemble_covariance_over_levels` | `rbig_total_correlation` | wrong_answer | asked for invertible_covariance; it gives information_shared_by_features |
| `shrink` | `ensemble_covariance_over_levels` | `running_statistics` | wrong_answer | asked for invertible_covariance; it gives mean_and_variance_so_far, usual_level_and_spread |
| `shrink` | `ensemble_covariance_over_levels` | `sample_mean_covariance` | wrong_answer | needs samples_per_feature = {'min': 10}; declared 0.25 |
| `shrink` | `ensemble_covariance_over_levels` | `split_conformal_interval` | wrong_answer | asked for invertible_covariance; it gives calibrated_interval |
| `shrink` | `ensemble_covariance_over_levels` | `thinned_marked_point_process` | wrong_answer | asked for invertible_covariance; it gives best_estimate, calibrated_interval |
:::

(sentence-estimate-sea-level-trend)=
## Estimate sea level trend

> From 30 years of hourly sea level at a tide gauge, say how fast the sea has been rising there, in metres per year, and how sure that is.

```{include} parses/estimate_sea_level_trend.md
```

**The chosen plan.** `group_by_aggregate` → `residual_block_bootstrap`: 0.0123 s, 43 500 bytes at most, an error that depends on the data.

**Set aside by the parse:** `vertical_land_motion`, `air_pressure`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `group_by_aggregate` | admitted |  |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `count_distinct_sketch` | wrong_answer | asked for one_value_per_group; it gives approximate_count |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `distributed_mean` | wrong_answer | asked for one_value_per_group; it gives mean_of_a_sample |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `exact_distinct_count` | wrong_answer | asked for one_value_per_group; it gives approximate_count, exact_count |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `histogram` | wrong_answer | asked for one_value_per_group; it gives exact_count |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `map_reduce` | wrong_answer | asked for one_value_per_group; it gives same_in_any_order |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `prefix_sum` | wrong_answer | asked for one_value_per_group; it gives total_so_far |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `region_summary` | wrong_answer | asked for one_value_per_group; it gives records_with_attributes |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `running_window_by_prefix_sums` | wrong_answer | asked for one_value_per_group; it gives one_value_per_row |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `sample_maximum` | wrong_answer | asked for one_value_per_group; it gives extreme_of_a_sample |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `sample_mean` | wrong_answer | asked for one_value_per_group; it gives mean_of_a_sample |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `stitch_patches` | wrong_answer | asked for one_value_per_group; it gives weighted_blend |
| `monthly_means_then_fit` | `average_sea_level_by_month` | `window_aggregate` | wrong_answer | asked for one_value_per_group; it gives one_value_per_row |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `residual_block_bootstrap` | admitted |  |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `binned_detection_fraction` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `difference_in_differences` | wrong_answer | asked for calibrated_interval; it gives effect_against_a_comparison_group |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `error_propagated_gaussian_process` | undetermined | needs input_noise_covariance_known, which the sentence does not declare |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `expectation_propagation` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `gaussian_process_regression` | undetermined | needs input_noise_negligible, which the sentence does not declare |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `laplace_latent_field` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `logistic_regression` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `multilayer_perceptron_regression` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `ordinary_least_squares` | wrong_answer | needs independent_errors = True; declared False |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `population_prior_fit` | wrong_answer | asked for calibrated_interval; it gives penalised_least_squares |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `stochastic_gradient_descent` | wrong_answer | asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit |
| `monthly_means_then_fit` | `fit_sea_level_trend` | `two_state_markov_chain` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
:::

(sentence-features-of-a-repeated-track)=
## Features of a repeated track

> Write the covariance of sea level anomaly along a 1600 km altimeter track, repeated for a year, with 32 features per point, so that every element of the covariance is within a thousandth of the variance and the 8000 points can be mapped together.

```{include} parses/features_of_a_repeated_track.md
```

**The chosen plan.** `hilbert_space_features`: 0.000512 s, 2.048·10⁶ bytes at most, a relative error of 1.75e-05.

Beside it, as selection reports them:

- bench, track_covariance_features_v1 (referee rung): largest error 3e-06 (baseline), 3.4e-15 (twice_the_features), 0.17 (four_times_the_track), 0.0031 (rough_covariance)

1 more plan is feasible.

**Set aside by the parse:** `covariance_in_time`, `length_scale_fit`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `features` | `write_track_covariance_as_features` | `hilbert_space_features` | admitted |  |
| `features` | `write_track_covariance_as_features` | `midpoint_fourier_features` | admitted |  |
| `features` | `write_track_covariance_as_features` | `bayesian_fourier_features` | admitted |  |
| `features` | `write_track_covariance_as_features` | `dynamic_mode_decomposition` | wrong_answer | asked for covariance_as_a_product_of_features; it gives modes_with_one_frequency_each |
| `features` | `write_track_covariance_as_features` | `eigen_decomposition` | wrong_answer | asked for covariance_as_a_product_of_features; it gives orthonormal_modes, condition_number |
| `features` | `write_track_covariance_as_features` | `fast_fourier_transform` | wrong_answer | asked for covariance_as_a_product_of_features; it gives exact_change_of_basis |
| `features` | `write_track_covariance_as_features` | `principal_components` | wrong_answer | asked for covariance_as_a_product_of_features; it gives most_variance_in_fewest_patterns |
| `features` | `write_track_covariance_as_features` | `singular_value_decomposition` | wrong_answer | asked for covariance_as_a_product_of_features; it gives orthogonal_factors, condition_number |
:::

(sentence-fill-a-cloudy-season-in-the-gulf-stream)=
## Fill a cloudy season in the gulf stream

> Fill the cloud gaps in three months of daily sea surface temperature maps of a box in the Gulf Stream, with the best estimate for every hidden cell.

```{include} parses/fill_a_cloudy_season_in_the_gulf_stream.md
```

**The chosen plan.** `eof_reconstruction`: 0.31 s, 9.92·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_cloud_gaps_v1 (real truth rung): skill -1.21 (baseline), -0.86 (along_the_front), -1.21 (slope_of_the_front), -6.94 (hidden_two_days_at_most), -0.88 (hidden_ten_days_or_more), -0.84 (one_pattern), -0.47 (season_taken_out), -0.69 (days_with_something_to_see), -0.65 (satellite_readings)


**Set aside by the parse:** `error_along_the_front`, `cells_hidden_for_weeks`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill` | `reconstruct_under_clouds` | `eof_reconstruction` | admitted |  |
| `fill` | `reconstruct_under_clouds` | `continuous_time_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `reconstruct_under_clouds` | `cubic_spline_interpolation` | wrong_answer | asked for best_estimate; it gives smooth_through_every_value |
| `fill` | `reconstruct_under_clouds` | `inverse_distance_weighting` | wrong_answer | asked for best_estimate; it gives weighted_average |
| `fill` | `reconstruct_under_clouds` | `kalman_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `reconstruct_under_clouds` | `learned_interpolator` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `reconstruct_under_clouds` | `linear_interpolation` | wrong_answer | asked for best_estimate; it gives between_neighbours |
| `fill` | `reconstruct_under_clouds` | `local_optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill` | `reconstruct_under_clouds` | `optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill` | `reconstruct_under_clouds` | `sine_activated_neural_field` | wrong_answer | asked for best_estimate; it gives field_with_smooth_derivatives |
| `fill` | `reconstruct_under_clouds` | `sparse_precision_mapping` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
:::

(sentence-fill-cloud-gaps-sst)=
## Fill cloud gaps sst

> Fill the cloud gaps in a month of daily sea surface temperature images of a coastal sea, and say how large the error is where clouds were.

```{include} parses/fill_cloud_gaps_sst.md
```

**The chosen plan.** `eof_reconstruction` → `cloud_shaped_holdout`: 1.86 s, 1.488·10⁷ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, sst_cloud_gaps_v1 (referee rung): error ratio 1.48 (baseline), 0.54 (clouds_over_cold_water)


**Set aside by the parse:** `error_per_cell`, `never_observed_cells`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `eof_reconstruction` | admitted |  |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `continuous_time_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `cubic_spline_interpolation` | wrong_answer | asked for best_estimate; it gives smooth_through_every_value |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `inverse_distance_weighting` | wrong_answer | asked for best_estimate; it gives weighted_average |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `kalman_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `learned_interpolator` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `linear_interpolation` | wrong_answer | asked for best_estimate; it gives between_neighbours |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `local_optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `sine_activated_neural_field` | wrong_answer | asked for best_estimate; it gives field_with_smooth_derivatives |
| `fill_then_hold_out` | `reconstruct_under_clouds` | `sparse_precision_mapping` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill_then_hold_out` | `estimate_gap_error` | `cloud_shaped_holdout` | admitted |  |
| `fill_then_hold_out` | `estimate_gap_error` | `blocked_cross_validation` | wrong_answer | asked for error_where_missing; it gives error_on_unseen_blocks |
| `fill_then_hold_out` | `estimate_gap_error` | `cohens_kappa` | wrong_answer | asked for error_where_missing; it gives agreement_beyond_chance |
| `fill_then_hold_out` | `estimate_gap_error` | `critical_success_index` | wrong_answer | asked for error_where_missing; it gives event_detection_skill |
| `fill_then_hold_out` | `estimate_gap_error` | `effective_resolution_from_spectra` | wrong_answer | asked for error_where_missing; it gives smallest_resolved_scale |
| `fill_then_hold_out` | `estimate_gap_error` | `empirical_quantile` | wrong_answer | asked for error_where_missing; it gives quantile_of_a_sample |
| `fill_then_hold_out` | `estimate_gap_error` | `empirical_variogram` | wrong_answer | asked for error_where_missing; it gives spatial_dependence |
| `fill_then_hold_out` | `estimate_gap_error` | `equitable_threat_score` | wrong_answer | asked for error_where_missing; it gives event_detection_skill |
| `fill_then_hold_out` | `estimate_gap_error` | `gaussian_mutual_information` | wrong_answer | asked for error_where_missing; it gives information_between_blocks |
| `fill_then_hold_out` | `estimate_gap_error` | `gaussian_total_correlation` | wrong_answer | asked for error_where_missing; it gives information_shared_by_features |
| `fill_then_hold_out` | `estimate_gap_error` | `histogram_total_correlation` | wrong_answer | asked for error_where_missing; it gives information_shared_by_features |
| `fill_then_hold_out` | `estimate_gap_error` | `median_and_mad` | wrong_answer | asked for error_where_missing; it gives usual_level_and_spread |
| `fill_then_hold_out` | `estimate_gap_error` | `percent_agreement` | wrong_answer | asked for error_where_missing; it gives agreement_beyond_chance |
| `fill_then_hold_out` | `estimate_gap_error` | `periodogram` | wrong_answer | asked for error_where_missing; it gives variance |
| `fill_then_hold_out` | `estimate_gap_error` | `persistence_weighted_mean` | wrong_answer | asked for error_where_missing; it gives best_estimate |
| `fill_then_hold_out` | `estimate_gap_error` | `random_holdout` | wrong_answer | needs missing_at_random = True; declared False |
| `fill_then_hold_out` | `estimate_gap_error` | `rank_histogram` | wrong_answer | asked for error_where_missing; it gives rank_of_truth_uniform |
| `fill_then_hold_out` | `estimate_gap_error` | `rbig_mutual_information` | wrong_answer | asked for error_where_missing; it gives information_between_blocks |
| `fill_then_hold_out` | `estimate_gap_error` | `rbig_total_correlation` | wrong_answer | asked for error_where_missing; it gives information_shared_by_features |
| `fill_then_hold_out` | `estimate_gap_error` | `running_statistics` | wrong_answer | asked for error_where_missing; it gives mean_and_variance_so_far, usual_level_and_spread |
| `fill_then_hold_out` | `estimate_gap_error` | `sample_mean_covariance` | wrong_answer | asked for error_where_missing; it gives sample_statistics, invertible_covariance |
| `fill_then_hold_out` | `estimate_gap_error` | `shrinkage_covariance` | wrong_answer | asked for error_where_missing; it gives invertible_covariance |
| `fill_then_hold_out` | `estimate_gap_error` | `split_conformal_interval` | wrong_answer | asked for error_where_missing; it gives calibrated_interval |
| `fill_then_hold_out` | `estimate_gap_error` | `thinned_marked_point_process` | wrong_answer | asked for error_where_missing; it gives best_estimate, calibrated_interval |
:::

(sentence-fill-florida-current-gaps)=
## Fill florida current gaps

> Fill the missing days in a 40-year daily record of the Florida Current's transport, and give each day's error variance.

```{include} parses/fill_florida_current_gaps.md
```

**The chosen plan.** `kalman_smoother`: 0.00056 s, 1.344·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, florida_current_gaps_v1 (real truth rung): skill 0.04 (baseline), 0.00 (time_scale_ten_times_too_long); the 90% interval held 89%


**Set aside by the parse:** `seasonal_cycle`, `slow_trend`, `cable_calibration_changes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill` | `fill_transport_gaps` | `kalman_smoother` | admitted |  |
| `fill` | `fill_transport_gaps` | `continuous_time_smoother` | undetermined | needs near_continuous_record, which the sentence does not declare |
| `fill` | `fill_transport_gaps` | `cubic_spline_interpolation` | wrong_answer | asked for calibrated_interval; it gives smooth_through_every_value |
| `fill` | `fill_transport_gaps` | `eof_reconstruction` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `fill` | `fill_transport_gaps` | `inverse_distance_weighting` | wrong_answer | asked for calibrated_interval; it gives weighted_average |
| `fill` | `fill_transport_gaps` | `learned_interpolator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `fill` | `fill_transport_gaps` | `linear_interpolation` | wrong_answer | asked for calibrated_interval; it gives between_neighbours |
| `fill` | `fill_transport_gaps` | `local_optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `fill` | `fill_transport_gaps` | `optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `fill` | `fill_transport_gaps` | `sine_activated_neural_field` | wrong_answer | asked for calibrated_interval; it gives field_with_smooth_derivatives |
| `fill` | `fill_transport_gaps` | `sparse_precision_mapping` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-fill-the-clouds-of-one-pass)=
## Fill the clouds of one pass

> From the 11,568 clear pixels of one satellite pass over the Gulf Stream, estimate the temperature under the clouds on a lattice of 16,898 cells of 10 km, with an interval for each cell that can be trusted.

```{include} parses/fill_the_clouds_of_one_pass.md
```

**The chosen plan.** `sparse_precision_mapping`: 0.022 s, 1.361·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `clouds_taken_for_cold_water`, `covariance_fit`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill` | `fill_one_pass_under_clouds` | `sparse_precision_mapping` | admitted |  |
| `fill` | `fill_one_pass_under_clouds` | `optimal_interpolation` | infeasible | declared time 211 s is over the budget on its own |
| `fill` | `fill_one_pass_under_clouds` | `continuous_time_smoother` | undetermined | needs near_continuous_record, which the sentence does not declare |
| `fill` | `fill_one_pass_under_clouds` | `cubic_spline_interpolation` | wrong_answer | asked for calibrated_interval; it gives smooth_through_every_value |
| `fill` | `fill_one_pass_under_clouds` | `eof_reconstruction` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `fill` | `fill_one_pass_under_clouds` | `inverse_distance_weighting` | wrong_answer | asked for calibrated_interval; it gives weighted_average |
| `fill` | `fill_one_pass_under_clouds` | `kalman_smoother` | unbound | no binding from the clause's nouns to its contract |
| `fill` | `fill_one_pass_under_clouds` | `learned_interpolator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `fill` | `fill_one_pass_under_clouds` | `linear_interpolation` | wrong_answer | asked for calibrated_interval; it gives between_neighbours |
| `fill` | `fill_one_pass_under_clouds` | `local_optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `fill` | `fill_one_pass_under_clouds` | `sine_activated_neural_field` | wrong_answer | asked for calibrated_interval; it gives field_with_smooth_derivatives |
:::

(sentence-find-dominant-tides)=
## Find dominant tides

> From a year of readings of a tide gauge, with gaps of up to several days, name the five frequencies at which the sea level varies most.

```{include} parses/find_dominant_tides.md
```

**The chosen plan.** `ordinary_least_squares` → `group_by_aggregate` → `top_k_selection`: 0.0041 s, 2.099·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `storm_surge`, `gauge_datum`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `continuous_time_smoother` | wrong_answer | asked for between_neighbours; it gives calibrated_interval |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `cubic_spline_interpolation` | wrong_answer | asked for between_neighbours; it gives smooth_through_every_value |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `eof_reconstruction` | wrong_answer | asked for between_neighbours; it gives best_estimate |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `inverse_distance_weighting` | wrong_answer | asked for between_neighbours; it gives weighted_average |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `kalman_smoother` | wrong_answer | asked for between_neighbours; it gives calibrated_interval |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `learned_interpolator` | wrong_answer | asked for between_neighbours; it gives calibrated_interval |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `linear_interpolation` | wrong_answer | needs well_sampled = True; declared False |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `local_optimal_interpolation` | wrong_answer | asked for between_neighbours; it gives best_linear_estimate, calibrated_interval |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `optimal_interpolation` | wrong_answer | asked for between_neighbours; it gives best_linear_estimate, calibrated_interval |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `sine_activated_neural_field` | wrong_answer | asked for between_neighbours; it gives field_with_smooth_derivatives |
| `fill_then_spectrum_then_rank` | `fill_gauge_gaps` | `sparse_precision_mapping` | wrong_answer | asked for between_neighbours; it gives best_linear_estimate, calibrated_interval |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `periodogram` | admitted |  |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `blocked_cross_validation` | wrong_answer | asked for variance; it gives error_on_unseen_blocks |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `cloud_shaped_holdout` | wrong_answer | asked for variance; it gives error_where_missing |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `cohens_kappa` | wrong_answer | asked for variance; it gives agreement_beyond_chance |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `critical_success_index` | wrong_answer | asked for variance; it gives event_detection_skill |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `effective_resolution_from_spectra` | wrong_answer | asked for variance; it gives smallest_resolved_scale |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `empirical_quantile` | wrong_answer | asked for variance; it gives quantile_of_a_sample |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `empirical_variogram` | wrong_answer | asked for variance; it gives spatial_dependence |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `equitable_threat_score` | wrong_answer | asked for variance; it gives event_detection_skill |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `gaussian_mutual_information` | wrong_answer | asked for variance; it gives information_between_blocks |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `gaussian_total_correlation` | wrong_answer | asked for variance; it gives information_shared_by_features |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `histogram_total_correlation` | wrong_answer | asked for variance; it gives information_shared_by_features |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `median_and_mad` | wrong_answer | asked for variance; it gives usual_level_and_spread |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `percent_agreement` | wrong_answer | asked for variance; it gives agreement_beyond_chance |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `persistence_weighted_mean` | wrong_answer | asked for variance; it gives best_estimate |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `random_holdout` | wrong_answer | asked for variance; it gives error_where_missing |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `rank_histogram` | wrong_answer | asked for variance; it gives rank_of_truth_uniform |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `rbig_mutual_information` | wrong_answer | asked for variance; it gives information_between_blocks |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `rbig_total_correlation` | wrong_answer | asked for variance; it gives information_shared_by_features |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `running_statistics` | wrong_answer | asked for variance; it gives mean_and_variance_so_far, usual_level_and_spread |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `sample_mean_covariance` | wrong_answer | asked for variance; it gives sample_statistics, invertible_covariance |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `shrinkage_covariance` | wrong_answer | asked for variance; it gives invertible_covariance |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `split_conformal_interval` | wrong_answer | asked for variance; it gives calibrated_interval |
| `fill_then_spectrum_then_rank` | `estimate_sea_level_spectrum` | `thinned_marked_point_process` | wrong_answer | asked for variance; it gives best_estimate, calibrated_interval |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `top_k_selection` | admitted |  |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `heap_select` | wrong_answer | asked for largest_k; it gives smallest_next |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `quickselect` | wrong_answer | asked for largest_k; it gives order_statistic |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `radix_sort` | wrong_answer | asked for largest_k; it gives ascending_by_key |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `sort_by_key` | wrong_answer | asked for largest_k; it gives descending_by_key, ascending_by_key |
| `fill_then_spectrum_then_rank` | `rank_tide_frequencies` | `topological_sort` | wrong_answer | asked for largest_k; it gives dependencies_first |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `ordinary_least_squares` | admitted |  |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `binned_detection_fraction` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `difference_in_differences` | wrong_answer | asked for least_squared_misfit; it gives effect_against_a_comparison_group |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `error_propagated_gaussian_process` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `expectation_propagation` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `gaussian_process_regression` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `laplace_latent_field` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `logistic_regression` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `multilayer_perceptron_regression` | wrong_answer | asked for least_squared_misfit; it gives best_estimate |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `population_prior_fit` | wrong_answer | asked for least_squared_misfit; it gives penalised_least_squares |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `residual_block_bootstrap` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `stochastic_gradient_descent` | unbound | no binding from the clause's nouns to its contract |
| `fit_listed_tides_then_rank` | `fit_tidal_harmonics` | `two_state_markov_chain` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `group_by_aggregate` | admitted |  |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `count_distinct_sketch` | wrong_answer | asked for one_value_per_group; it gives approximate_count |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `distributed_mean` | wrong_answer | asked for one_value_per_group; it gives mean_of_a_sample |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `exact_distinct_count` | wrong_answer | asked for one_value_per_group; it gives approximate_count, exact_count |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `histogram` | wrong_answer | asked for one_value_per_group; it gives exact_count |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `map_reduce` | wrong_answer | asked for one_value_per_group; it gives same_in_any_order |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `prefix_sum` | wrong_answer | asked for one_value_per_group; it gives total_so_far |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `region_summary` | wrong_answer | asked for one_value_per_group; it gives records_with_attributes |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `running_window_by_prefix_sums` | wrong_answer | asked for one_value_per_group; it gives one_value_per_row |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `sample_maximum` | wrong_answer | asked for one_value_per_group; it gives extreme_of_a_sample |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `sample_mean` | wrong_answer | asked for one_value_per_group; it gives mean_of_a_sample |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `stitch_patches` | wrong_answer | asked for one_value_per_group; it gives weighted_blend |
| `fit_listed_tides_then_rank` | `combine_harmonic_pairs` | `window_aggregate` | wrong_answer | asked for one_value_per_group; it gives one_value_per_row |
| `fit_listed_tides_then_rank` | `rank_tides` | `top_k_selection` | admitted |  |
| `fit_listed_tides_then_rank` | `rank_tides` | `heap_select` | wrong_answer | asked for largest_k; it gives smallest_next |
| `fit_listed_tides_then_rank` | `rank_tides` | `quickselect` | wrong_answer | asked for largest_k; it gives order_statistic |
| `fit_listed_tides_then_rank` | `rank_tides` | `radix_sort` | wrong_answer | asked for largest_k; it gives ascending_by_key |
| `fit_listed_tides_then_rank` | `rank_tides` | `sort_by_key` | wrong_answer | asked for largest_k; it gives descending_by_key, ascending_by_key |
| `fit_listed_tides_then_rank` | `rank_tides` | `topological_sort` | wrong_answer | asked for largest_k; it gives dependencies_first |
:::

(sentence-florida-current-in-the-days-ahead)=
## Florida current in the days ahead

> Say what transport of the Florida Current to expect over the next ten days, from an average of its daily readings that gives each older one less weight.

```{include} parses/florida_current_in_the_days_ahead.md
```

**The chosen plan.** `exponential_smoothing`: 2.6e-05 s, 104 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, florida_current_days_ahead_v1 (real truth rung): skill 0.08 (baseline), 0.00 (tomorrow), 0.20 (in_ten_days), 0.31 (in_thirty_days), -0.23 (against_a_fading_departure), -0.22 (season_apart), -0.00 (season_apart_and_fading), 0.20 (against_the_season), 0.06 (memory_of_ten_days), -0.18 (memory_of_a_hundred_days)


**Set aside by the parse:** `seasonal_cycle`, `days_with_no_reading`, `error_of_the_forecast`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `follow` | `follow_transport` | `exponential_smoothing` | admitted |  |
| `follow` | `follow_transport` | `auxiliary_kalman_sampler` | wrong_answer | asked for recency_weighted_mean; it gives approximate_posterior |
| `follow` | `follow_transport` | `hamiltonian_path_sampler` | wrong_answer | asked for recency_weighted_mean; it gives approximate_posterior |
| `follow` | `follow_transport` | `median_filter` | wrong_answer | asked for recency_weighted_mean; it gives robust_local_value |
:::

(sentence-follow-a-buoy-as-days-arrive)=
## Follow a buoy as days arrive

> Follow a buoy's daily sea surface temperature with an average that forgets with a time scale of a month, updated as each day arrives.

```{include} parses/follow_a_buoy_as_days_arrive.md
```

**The chosen plan.** `exponential_smoothing`: 7.3e-06 s, 29 200 bytes at most, an error that depends on the data.

**Set aside by the parse:** `seasonal_cycle`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `follow` | `follow_buoy_sst` | `exponential_smoothing` | admitted |  |
| `follow` | `follow_buoy_sst` | `auxiliary_kalman_sampler` | wrong_answer | asked for recency_weighted_mean; it gives approximate_posterior |
| `follow` | `follow_buoy_sst` | `hamiltonian_path_sampler` | wrong_answer | asked for recency_weighted_mean; it gives approximate_posterior |
| `follow` | `follow_buoy_sst` | `median_filter` | wrong_answer | asked for recency_weighted_mean; it gives robust_local_value |
:::

(sentence-forecast-an-ensemble-with-a-neural-operator)=
## Forecast an ensemble with a neural operator

> Advance a thousand members of the quasi-geostrophic model a day ahead within an hour, on its doubly periodic channel, with a neural operator trained on the model's own runs.

```{include} parses/forecast_an_ensemble_with_a_neural_operator.md
```

**The chosen plan.** `fourier_neural_operator`: 524 s, 1.049·10¹⁰ bytes at most, an error that depends on the data.

**Set aside by the parse:** `states_unlike_the_training_runs`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `ensemble` | `advance_qg_ensemble_a_day` | `fourier_neural_operator` | admitted |  |
| `ensemble` | `advance_qg_ensemble_a_day` | `runge_kutta_step` | infeasible | declared time 15099 s is over the budget on its own |
| `ensemble` | `advance_qg_ensemble_a_day` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `ensemble` | `advance_qg_ensemble_a_day` | `explicit_euler_step` | unbound | no binding from the clause's nouns to its contract |
| `ensemble` | `advance_qg_ensemble_a_day` | `implicit_euler_step` | unbound | no binding from the clause's nouns to its contract |
| `ensemble` | `advance_qg_ensemble_a_day` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `ensemble` | `advance_qg_ensemble_a_day` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `ensemble` | `advance_qg_ensemble_a_day` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `ensemble` | `advance_qg_ensemble_a_day` | `parallel_newton_integration` | undetermined | needs nearby_trajectories_converge, which the sentence does not declare |
| `ensemble` | `advance_qg_ensemble_a_day` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `ensemble` | `advance_qg_ensemble_a_day` | `semi_lagrangian_advection` | unbound | no binding from the clause's nouns to its contract |
| `ensemble` | `advance_qg_ensemble_a_day` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-forecast-climate-indices-together)=
## Forecast climate indices together

> Forecast Niño 3.4, the NAO, the AO, the PDO and the global mean temperature together three months ahead, from the monthly values since 1950.

```{include} parses/forecast_climate_indices_together.md
```

**The chosen plan.** `linear_inverse_model`: 1.81e-05 s, 29 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, climate_indices_forecast_v1 (real truth rung): skill 0.20 (baseline), -0.15 (against_a_fading_departure), -0.04 (el_nino), -0.20 (pacific_decadal), -0.54 (global_temperature), -0.01 (north_atlantic_and_arctic), -0.08 (el_nino_across_spring), -0.25 (a_year_ahead), -0.72 (one_pattern), -0.25 (five_years_to_learn_from), -0.06 (fitted_at_three_months), -0.12 (global_temperature_at_three_months), -0.08 (pacific_decadal_at_three_months), -0.05 (the_other_four), -0.03 (without_global_temperature)


**Set aside by the parse:** `the_rule_changes_with_the_season`, `other_leads`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `forecast_the_indices` | `forecast_climate_indices` | `linear_inverse_model` | admitted |  |
| `forecast_the_indices` | `forecast_climate_indices` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `forecast_the_indices` | `forecast_climate_indices` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `forecast_the_indices` | `forecast_climate_indices` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forecast_the_indices` | `forecast_climate_indices` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
:::

(sentence-forecast-gulf-stream-temperature)=
## Forecast gulf stream temperature

> Forecast the map of sea surface temperature in a box of the Gulf Stream ten days ahead, from the daily maps of the four years before it.

```{include} parses/forecast_gulf_stream_temperature.md
```

**The chosen plan.** `linear_inverse_model`: 0.0702 s, 1.908·10⁷ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_temperature_forecast_v1 (real truth rung): skill 0.11 (baseline), -0.10 (against_a_fading_departure), -0.09 (along_the_front), -2.40 (one_day_ahead), -0.61 (three_months_to_learn_from), -0.14 (ten_patterns), -0.20 (sixty_patterns)


**Set aside by the parse:** `error_along_the_front`, `other_leads`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `forecast_the_map` | `forecast_sst_ten_days` | `linear_inverse_model` | admitted |  |
| `forecast_the_map` | `forecast_sst_ten_days` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `forecast_the_map` | `forecast_sst_ten_days` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `forecast_the_map` | `forecast_sst_ten_days` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forecast_the_map` | `forecast_sst_ten_days` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
:::

(sentence-forecast-sea-level-anomaly)=
## Forecast sea level anomaly

> Forecast the sea level anomaly map ten days ahead from the maps of the last month, and say whether such forecasts, made from each day of the past year, beat persisting the latest map.

```{include} parses/forecast_sea_level_anomaly.md
```

**The chosen plan.** `linear_inverse_model` → `mse_skill_score`: 13.2 s, 7.008·10⁹ bytes at most, an error that depends on the data.

**Set aside by the parse:** `skill_per_cell`, `other_leads`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `hindcast_then_score` | `forecast_sla_ten_days` | `linear_inverse_model` | admitted |  |
| `hindcast_then_score` | `forecast_sla_ten_days` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `hindcast_then_score` | `forecast_sla_ten_days` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `hindcast_then_score` | `forecast_sla_ten_days` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `hindcast_then_score` | `forecast_sla_ten_days` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `hindcast_then_score` | `score_against_persistence` | `mse_skill_score` | admitted |  |
| `hindcast_then_score` | `score_against_persistence` | `arrhenius_rate` | wrong_answer | asked for beats_reference; it gives rate_constant_at_a_temperature |
| `hindcast_then_score` | `score_against_persistence` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for beats_reference; it gives carbon_leaving_the_lit_column |
| `hindcast_then_score` | `score_against_persistence` | `continuous_ranked_probability_score` | wrong_answer | asked for beats_reference; it gives proper_score |
| `hindcast_then_score` | `score_against_persistence` | `depth_integrated_production` | wrong_answer | asked for beats_reference; it gives carbon_fixed_in_the_column |
| `hindcast_then_score` | `score_against_persistence` | `elementwise_difference` | wrong_answer | asked for beats_reference; it gives difference |
| `hindcast_then_score` | `score_against_persistence` | `elementwise_ratio` | wrong_answer | asked for beats_reference; it gives ratio |
| `hindcast_then_score` | `score_against_persistence` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for beats_reference; it gives gas_a_buried_stock_gives_off |
| `hindcast_then_score` | `score_against_persistence` | `front_displacement` | wrong_answer | asked for beats_reference; it gives distance_out_of_place |
| `hindcast_then_score` | `score_against_persistence` | `gas_transfer_with_the_wind` | wrong_answer | asked for beats_reference; it gives carbon_crossing_the_surface |
| `hindcast_then_score` | `score_against_persistence` | `geodesic_distance` | wrong_answer | asked for beats_reference; it gives shortest_path_on_the_ellipsoid |
| `hindcast_then_score` | `score_against_persistence` | `methane_from_a_wetland` | wrong_answer | asked for beats_reference; it gives gas_flooded_ground_gives_off |
| `hindcast_then_score` | `score_against_persistence` | `methane_from_flooded_rice_fields` | wrong_answer | asked for beats_reference; it gives gas_a_flooded_field_gives_off |
| `hindcast_then_score` | `score_against_persistence` | `methane_from_what_a_herd_eats` | wrong_answer | asked for beats_reference; it gives gas_a_herd_gives_off |
| `hindcast_then_score` | `score_against_persistence` | `mineral_saturation_state` | wrong_answer | asked for beats_reference; it gives saturation_with_a_mineral |
| `hindcast_then_score` | `score_against_persistence` | `sharpness_ratio` | wrong_answer | asked for beats_reference; it gives share_of_the_true_slope |
| `hindcast_then_score` | `score_against_persistence` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for beats_reference; it gives carbon_reaching_a_depth |
| `hindcast_then_score` | `score_against_persistence` | `spread_skill_ratio` | wrong_answer | asked for beats_reference; it gives spread_matches_error |
| `hindcast_then_score` | `score_against_persistence` | `structural_similarity_index` | wrong_answer | asked for beats_reference; it gives pattern_similarity |
:::

(sentence-gauge-hours-for-altimeter-passes)=
## Gauge hours for altimeter passes

> For each of 50 altimeter passes over a tide gauge, give the gauge hour at or before it in a 30-year hourly record already in order.

```{include} parses/gauge_hours_for_altimeter_passes.md
```

**The chosen plan.** `predecessor_search`: 4.79e-06 s, 2.103·10⁶ bytes at most, a relative error of 0.
1 more plan is feasible.

**Set aside by the parse:** `gaps_in_the_gauge_record`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `search` | `gauge_hour_at_each_pass` | `predecessor_search` | admitted |  |
| `search` | `gauge_hour_at_each_pass` | `as_of_join` | admitted |  |
| `search` | `gauge_hour_at_each_pass` | `ball_tree_radius_query` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `search` | `gauge_hour_at_each_pass` | `binary_search` | wrong_answer | asked for latest_at_or_before; it gives insertion_position |
| `search` | `gauge_hour_at_each_pass` | `containment_join` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `search` | `gauge_hour_at_each_pass` | `content_addressed_cache` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `search` | `gauge_hour_at_each_pass` | `dynamic_time_warping` | wrong_answer | asked for latest_at_or_before; it gives least_total_difference |
| `search` | `gauge_hour_at_each_pass` | `grid_index_search` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `search` | `gauge_hour_at_each_pass` | `hash_lookup` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `search` | `gauge_hour_at_each_pass` | `interval_tree_query` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `search` | `gauge_hour_at_each_pass` | `kd_tree_search` | wrong_answer | asked for latest_at_or_before; it gives nearest_stored_point |
| `search` | `gauge_hour_at_each_pass` | `nearest_centroid_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `search` | `gauge_hour_at_each_pass` | `nearest_neighbour_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `search` | `gauge_hour_at_each_pass` | `overlap_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `search` | `gauge_hour_at_each_pass` | `r_tree_search` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `search` | `gauge_hour_at_each_pass` | `recompute_on_request` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `search` | `gauge_hour_at_each_pass` | `sort_merge_join` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `search` | `gauge_hour_at_each_pass` | `upwind_weighted_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
:::

(sentence-gnss-motion-by-a-tide-gauge)=
## Gnss motion by a tide gauge

> From twenty years of daily GNSS positions by a tide gauge, give how far the antenna has moved east, north and up since the first day, so that the gauge's sea level can be corrected for the land's motion.

```{include} parses/gnss_motion_by_a_tide_gauge.md
```

**The chosen plan.** `geodetic_to_ecef` → `ecef_to_enu`: 0.000307 s, 58 400 bytes at most, a relative error of 0.

**Set aside by the parse:** `antenna_changes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `ecef_then_enu` | `gnss_to_earth_centred` | `geodetic_to_ecef` | admitted |  |
| `ecef_then_enu` | `gnss_to_earth_centred` | `affine_georeference` | wrong_answer | asked for earth_centred_coordinates; it gives map_coordinates_of_a_cell |
| `ecef_then_enu` | `gnss_to_earth_centred` | `datum_shift` | wrong_answer | asked for earth_centred_coordinates; it gives same_point_in_the_other_datum |
| `ecef_then_enu` | `gnss_to_earth_centred` | `ecef_to_enu` | wrong_answer | asked for earth_centred_coordinates; it gives local_tangent_coordinates |
| `ecef_then_enu` | `gnss_to_earth_centred` | `map_projection` | wrong_answer | asked for earth_centred_coordinates; it gives planar_coordinates |
| `ecef_then_enu` | `gnss_to_earth_centred` | `solar_position` | wrong_answer | asked for earth_centred_coordinates; it gives sun_angles |
| `ecef_then_enu` | `gnss_to_earth_centred` | `terrain_parallax_correction` | wrong_answer | asked for earth_centred_coordinates; it gives ground_position |
| `ecef_then_enu` | `gnss_to_east_north_up` | `ecef_to_enu` | admitted |  |
| `ecef_then_enu` | `gnss_to_east_north_up` | `affine_georeference` | wrong_answer | asked for local_tangent_coordinates; it gives map_coordinates_of_a_cell |
| `ecef_then_enu` | `gnss_to_east_north_up` | `datum_shift` | wrong_answer | asked for local_tangent_coordinates; it gives same_point_in_the_other_datum |
| `ecef_then_enu` | `gnss_to_east_north_up` | `geodetic_to_ecef` | wrong_answer | asked for local_tangent_coordinates; it gives earth_centred_coordinates |
| `ecef_then_enu` | `gnss_to_east_north_up` | `map_projection` | wrong_answer | asked for local_tangent_coordinates; it gives planar_coordinates |
| `ecef_then_enu` | `gnss_to_east_north_up` | `solar_position` | wrong_answer | asked for local_tangent_coordinates; it gives sun_angles |
| `ecef_then_enu` | `gnss_to_east_north_up` | `terrain_parallax_correction` | wrong_answer | asked for local_tangent_coordinates; it gives ground_position |
:::

(sentence-gulf-stream-front-in-its-place)=
## Gulf stream front in its place

> Did my ten-day forecast put the Gulf Stream front in the right place? Say how many kilometres off it was on a middling day of the four years I forecast.

```{include} parses/gulf_stream_front_in_its_place.md
```

**The chosen plan.** `front_displacement`: 0.181 s, 1.273·10⁸ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_temperature_forecast_v1 (real truth rung): front off by 22 km, its rival 0 km (baseline); 22 km, its rival 0 km (against_a_fading_departure); 0 km, its rival 0 km (one_day_ahead); 88 km, its rival 0 km (three_months_to_learn_from); 22 km, its rival 0 km (ten_patterns); 22 km, its rival 0 km (sixty_patterns)


**Set aside by the parse:** `how_sharp_the_front_is`, `meanders_that_moved_apart`, `shifts_within_a_cell`.

**Read more:** [Ocean events: find, pair and score fronts](https://jejjohnson.github.io/geotoolz/ocean-events/).

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `line_up_the_slopes` | `measure_front_offset` | `front_displacement` | admitted |  |
| `line_up_the_slopes` | `measure_front_offset` | `arrhenius_rate` | wrong_answer | asked for distance_out_of_place; it gives rate_constant_at_a_temperature |
| `line_up_the_slopes` | `measure_front_offset` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for distance_out_of_place; it gives carbon_leaving_the_lit_column |
| `line_up_the_slopes` | `measure_front_offset` | `continuous_ranked_probability_score` | wrong_answer | asked for distance_out_of_place; it gives proper_score |
| `line_up_the_slopes` | `measure_front_offset` | `depth_integrated_production` | wrong_answer | asked for distance_out_of_place; it gives carbon_fixed_in_the_column |
| `line_up_the_slopes` | `measure_front_offset` | `elementwise_difference` | wrong_answer | asked for distance_out_of_place; it gives difference |
| `line_up_the_slopes` | `measure_front_offset` | `elementwise_ratio` | wrong_answer | asked for distance_out_of_place; it gives ratio |
| `line_up_the_slopes` | `measure_front_offset` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for distance_out_of_place; it gives gas_a_buried_stock_gives_off |
| `line_up_the_slopes` | `measure_front_offset` | `gas_transfer_with_the_wind` | wrong_answer | asked for distance_out_of_place; it gives carbon_crossing_the_surface |
| `line_up_the_slopes` | `measure_front_offset` | `geodesic_distance` | wrong_answer | asked for distance_out_of_place; it gives shortest_path_on_the_ellipsoid |
| `line_up_the_slopes` | `measure_front_offset` | `methane_from_a_wetland` | wrong_answer | asked for distance_out_of_place; it gives gas_flooded_ground_gives_off |
| `line_up_the_slopes` | `measure_front_offset` | `methane_from_flooded_rice_fields` | wrong_answer | asked for distance_out_of_place; it gives gas_a_flooded_field_gives_off |
| `line_up_the_slopes` | `measure_front_offset` | `methane_from_what_a_herd_eats` | wrong_answer | asked for distance_out_of_place; it gives gas_a_herd_gives_off |
| `line_up_the_slopes` | `measure_front_offset` | `mineral_saturation_state` | wrong_answer | asked for distance_out_of_place; it gives saturation_with_a_mineral |
| `line_up_the_slopes` | `measure_front_offset` | `mse_skill_score` | wrong_answer | asked for distance_out_of_place; it gives beats_reference |
| `line_up_the_slopes` | `measure_front_offset` | `sharpness_ratio` | wrong_answer | asked for distance_out_of_place; it gives share_of_the_true_slope |
| `line_up_the_slopes` | `measure_front_offset` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for distance_out_of_place; it gives carbon_reaching_a_depth |
| `line_up_the_slopes` | `measure_front_offset` | `spread_skill_ratio` | wrong_answer | asked for distance_out_of_place; it gives spread_matches_error |
| `line_up_the_slopes` | `measure_front_offset` | `structural_similarity_index` | wrong_answer | asked for distance_out_of_place; it gives pattern_similarity |
:::

(sentence-gulf-stream-front-kept-sharp)=
## Gulf stream front kept sharp

> Did my ten-day forecast keep the Gulf Stream front as sharp as it is, or did it win by blurring it?

```{include} parses/gulf_stream_front_kept_sharp.md
```

**The chosen plan.** `sharpness_ratio`: 0.096 s, 7.276·10⁷ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_temperature_forecast_v1 (real truth rung): share of the true slope kept 0.70, its rival 1.00 (baseline); 0.70, its rival 0.70 (against_a_fading_departure); 0.81, its rival 1.00 (one_day_ahead); 0.87, its rival 1.00 (three_months_to_learn_from); 0.67, its rival 0.70 (ten_patterns); 0.72, its rival 0.70 (sixty_patterns)


**Set aside by the parse:** `where_the_front_is`, `which_scales_were_lost`, `how_smooth_the_satellite_product_is`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `compare_the_steep_cells` | `measure_front_sharpness` | `sharpness_ratio` | admitted |  |
| `compare_the_steep_cells` | `measure_front_sharpness` | `arrhenius_rate` | wrong_answer | asked for share_of_the_true_slope; it gives rate_constant_at_a_temperature |
| `compare_the_steep_cells` | `measure_front_sharpness` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for share_of_the_true_slope; it gives carbon_leaving_the_lit_column |
| `compare_the_steep_cells` | `measure_front_sharpness` | `continuous_ranked_probability_score` | wrong_answer | asked for share_of_the_true_slope; it gives proper_score |
| `compare_the_steep_cells` | `measure_front_sharpness` | `depth_integrated_production` | wrong_answer | asked for share_of_the_true_slope; it gives carbon_fixed_in_the_column |
| `compare_the_steep_cells` | `measure_front_sharpness` | `elementwise_difference` | wrong_answer | asked for share_of_the_true_slope; it gives difference |
| `compare_the_steep_cells` | `measure_front_sharpness` | `elementwise_ratio` | wrong_answer | asked for share_of_the_true_slope; it gives ratio |
| `compare_the_steep_cells` | `measure_front_sharpness` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for share_of_the_true_slope; it gives gas_a_buried_stock_gives_off |
| `compare_the_steep_cells` | `measure_front_sharpness` | `front_displacement` | wrong_answer | asked for share_of_the_true_slope; it gives distance_out_of_place |
| `compare_the_steep_cells` | `measure_front_sharpness` | `gas_transfer_with_the_wind` | wrong_answer | asked for share_of_the_true_slope; it gives carbon_crossing_the_surface |
| `compare_the_steep_cells` | `measure_front_sharpness` | `geodesic_distance` | wrong_answer | asked for share_of_the_true_slope; it gives shortest_path_on_the_ellipsoid |
| `compare_the_steep_cells` | `measure_front_sharpness` | `methane_from_a_wetland` | wrong_answer | asked for share_of_the_true_slope; it gives gas_flooded_ground_gives_off |
| `compare_the_steep_cells` | `measure_front_sharpness` | `methane_from_flooded_rice_fields` | wrong_answer | asked for share_of_the_true_slope; it gives gas_a_flooded_field_gives_off |
| `compare_the_steep_cells` | `measure_front_sharpness` | `methane_from_what_a_herd_eats` | wrong_answer | asked for share_of_the_true_slope; it gives gas_a_herd_gives_off |
| `compare_the_steep_cells` | `measure_front_sharpness` | `mineral_saturation_state` | wrong_answer | asked for share_of_the_true_slope; it gives saturation_with_a_mineral |
| `compare_the_steep_cells` | `measure_front_sharpness` | `mse_skill_score` | wrong_answer | asked for share_of_the_true_slope; it gives beats_reference |
| `compare_the_steep_cells` | `measure_front_sharpness` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for share_of_the_true_slope; it gives carbon_reaching_a_depth |
| `compare_the_steep_cells` | `measure_front_sharpness` | `spread_skill_ratio` | wrong_answer | asked for share_of_the_true_slope; it gives spread_matches_error |
| `compare_the_steep_cells` | `measure_front_sharpness` | `structural_similarity_index` | wrong_answer | asked for share_of_the_true_slope; it gives pattern_similarity |
:::

(sentence-heat-content-of-a-profile)=
## Heat content of a profile

> From an Argo float's temperature at 60 levels, give its temperature integrated over the upper 2000 m, through a profile that is smooth between the measured values.

```{include} parses/heat_content_of_a_profile.md
```

**The chosen plan.** `cubic_spline_interpolation` → `trapezoid_integration`: 4.72e-05 s, 16 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `salinity_and_density`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `cubic_spline_interpolation` | admitted |  |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `continuous_time_smoother` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `eof_reconstruction` | wrong_answer | asked for smooth_through_every_value; it gives best_estimate |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `inverse_distance_weighting` | wrong_answer | asked for smooth_through_every_value; it gives weighted_average |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `kalman_smoother` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `learned_interpolator` | wrong_answer | asked for smooth_through_every_value; it gives calibrated_interval |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `linear_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives between_neighbours |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `local_optimal_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `optimal_interpolation` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `sine_activated_neural_field` | wrong_answer | asked for smooth_through_every_value; it gives field_with_smooth_derivatives |
| `spline_then_integrate` | `interpolate_profile_smoothly` | `sparse_precision_mapping` | wrong_answer | asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval |
| `spline_then_integrate` | `integrate_temperature_over_depth` | `trapezoid_integration` | admitted |  |
| `spline_then_integrate` | `integrate_temperature_over_depth` | `budget_residual` | wrong_answer | asked for integral_of_a_profile; it gives what_the_terms_do_not_explain |
| `spline_then_integrate` | `integrate_temperature_over_depth` | `gauss_quadrature` | wrong_answer | needs evaluable_anywhere = True; declared False |
:::

(sentence-height-with-the-help-of-temperature)=
## Height with the help of temperature

> Fill the holes in three months of daily sea surface height maps of a box in the Gulf Stream, with the help of the temperature maps of the same days, which have none.

```{include} parses/height_with_the_help_of_temperature.md
```

**The chosen plan.** `eof_reconstruction`: 0.147 s, 4.71·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, height_helped_by_temperature_v1 (real truth rung): skill 0.02 (baseline), 0.01 (temperature_of_another_day), 0.00 (temperature_counts_a_third), 0.00 (july_to_september), -0.87 (against_a_line_in_time), -0.32 (holes_of_sixty_days), 0.01 (against_the_temperature_of_another_day), -0.17 (patterns_chosen_on_the_day_before)


**Set aside by the parse:** `error_inside_a_hole`, `holes_that_last_all_season`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fill` | `fill_height_from_shared_patterns` | `eof_reconstruction` | admitted |  |
| `fill` | `fill_height_from_shared_patterns` | `continuous_time_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `fill_height_from_shared_patterns` | `cubic_spline_interpolation` | wrong_answer | asked for best_estimate; it gives smooth_through_every_value |
| `fill` | `fill_height_from_shared_patterns` | `inverse_distance_weighting` | wrong_answer | asked for best_estimate; it gives weighted_average |
| `fill` | `fill_height_from_shared_patterns` | `kalman_smoother` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `fill_height_from_shared_patterns` | `learned_interpolator` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `fill` | `fill_height_from_shared_patterns` | `linear_interpolation` | wrong_answer | asked for best_estimate; it gives between_neighbours |
| `fill` | `fill_height_from_shared_patterns` | `local_optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill` | `fill_height_from_shared_patterns` | `optimal_interpolation` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
| `fill` | `fill_height_from_shared_patterns` | `sine_activated_neural_field` | wrong_answer | asked for best_estimate; it gives field_with_smooth_derivatives |
| `fill` | `fill_height_from_shared_patterns` | `sparse_precision_mapping` | wrong_answer | asked for best_estimate; it gives best_linear_estimate, calibrated_interval |
:::

(sentence-heights-above-the-geoid)=
## Heights above the geoid

> From the along-track sea surface heights of one altimeter cycle, given above the reference ellipsoid, give them above the geoid.

```{include} parses/heights_above_the_geoid.md
```

**The chosen plan.** `geoid_height_correction`: 0.001 s, 4·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `tide_correction`, `geoid_error_at_short_scales`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `subtract` | `subtract_geoid` | `geoid_height_correction` | admitted |  |
| `subtract` | `subtract_geoid` | `nondimensionalise` | wrong_answer | asked for height_above_the_geoid; it gives dimensionless_groups |
| `subtract` | `subtract_geoid` | `scale_by_constant` | wrong_answer | asked for height_above_the_geoid; it gives physical_units |
| `subtract` | `subtract_geoid` | `time_scale_conversion` | wrong_answer | asked for height_above_the_geoid; it gives same_instant_on_a_uniform_scale |
:::

(sentence-hidden-bloom-from-cell-counts)=
## Hidden bloom from cell counts

> From 500 daily counts of phytoplankton cells in a fixed volume of pier water, draw the daily log concentration behind them, a series that wanders with a memory of ten days.

```{include} parses/hidden_bloom_from_cell_counts.md
```

**The chosen plan.** `hamiltonian_path_sampler`: 6 s, 4·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, cell_count_path_v1 (referee rung): independent draws per 1000 passes 10 (500_days), 4.8 (2000_days)

1 more plan is feasible.

**Set aside by the parse:** `seasonal_cycle`, `patchiness_between_samples`, `covariance_fit`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `draw` | `draw_log_concentration` | `hamiltonian_path_sampler` | admitted |  |
| `draw` | `draw_log_concentration` | `auxiliary_kalman_sampler` | admitted |  |
| `draw` | `draw_log_concentration` | `exponential_smoothing` | wrong_answer | asked for approximate_posterior; it gives recency_weighted_mean |
| `draw` | `draw_log_concentration` | `median_filter` | wrong_answer | asked for approximate_posterior; it gives robust_local_value |
:::

(sentence-how-much-carbon-dioxide-is-this-water-taking-up)=
## How much carbon dioxide is this water taking up

> Say how much carbon dioxide this patch of sea is taking up each month, from the carbon and the alkalinity measured in the bottle, the pressure in the air above it, and the wind.

```{include} parses/how_much_carbon_dioxide_is_this_water_taking_up.md
```

**The chosen plan.** `carbonate_system_from_alkalinity` → `gas_transfer_with_the_wind`: 1.22e-05 s, 1 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `one_station_for_the_whole_patch`, `the_month_is_not_the_storm`, `the_skin_is_cooler_than_the_bottle`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `carbonate_system_from_alkalinity` | admitted |  |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `cholesky_solve` | wrong_answer | asked for partial_pressure_in_the_water; it gives exact_to_rounding, solves_a_positive_definite_system |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `conjugate_gradient` | wrong_answer | asked for partial_pressure_in_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `pressure_from_carbon_and_acidity` | unbound | no binding from the clause's nouns to its contract |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `radiative_equilibrium_temperature` | wrong_answer | asked for partial_pressure_in_the_water; it gives temperature_of_a_black_body |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `tikhonov_regularisation` | wrong_answer | asked for partial_pressure_in_the_water; it gives penalised_least_squares, stable_least_squares |
| `pressure_then_flux` | `what_pressure_of_carbon_the_water_holds` | `truncated_svd_solve` | wrong_answer | asked for partial_pressure_in_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `gas_transfer_with_the_wind` | admitted |  |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `arrhenius_rate` | wrong_answer | asked for carbon_crossing_the_surface; it gives rate_constant_at_a_temperature |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for carbon_crossing_the_surface; it gives carbon_leaving_the_lit_column |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `continuous_ranked_probability_score` | wrong_answer | asked for carbon_crossing_the_surface; it gives proper_score |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `depth_integrated_production` | wrong_answer | asked for carbon_crossing_the_surface; it gives carbon_fixed_in_the_column |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `elementwise_difference` | wrong_answer | asked for carbon_crossing_the_surface; it gives difference |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `elementwise_ratio` | wrong_answer | asked for carbon_crossing_the_surface; it gives ratio |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for carbon_crossing_the_surface; it gives gas_a_buried_stock_gives_off |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `front_displacement` | wrong_answer | asked for carbon_crossing_the_surface; it gives distance_out_of_place |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `geodesic_distance` | wrong_answer | asked for carbon_crossing_the_surface; it gives shortest_path_on_the_ellipsoid |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `methane_from_a_wetland` | wrong_answer | asked for carbon_crossing_the_surface; it gives gas_flooded_ground_gives_off |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `methane_from_flooded_rice_fields` | wrong_answer | asked for carbon_crossing_the_surface; it gives gas_a_flooded_field_gives_off |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `methane_from_what_a_herd_eats` | wrong_answer | asked for carbon_crossing_the_surface; it gives gas_a_herd_gives_off |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `mineral_saturation_state` | wrong_answer | asked for carbon_crossing_the_surface; it gives saturation_with_a_mineral |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `mse_skill_score` | wrong_answer | asked for carbon_crossing_the_surface; it gives beats_reference |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `sharpness_ratio` | wrong_answer | asked for carbon_crossing_the_surface; it gives share_of_the_true_slope |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for carbon_crossing_the_surface; it gives carbon_reaching_a_depth |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `spread_skill_ratio` | wrong_answer | asked for carbon_crossing_the_surface; it gives spread_matches_error |
| `pressure_then_flux` | `how_much_carbon_crosses_the_surface` | `structural_similarity_index` | wrong_answer | asked for carbon_crossing_the_surface; it gives pattern_similarity |
:::

(sentence-how-much-carbon-is-this-bloom-fixing)=
## How much carbon is this bloom fixing

> Say how much carbon the lit column of each patch of this bloom turns into living matter in a day, from the chlorophyll the satellite sees, the temperature, the light and the length of the day.

```{include} parses/how_much_carbon_is_this_bloom_fixing.md
```

**The chosen plan.** `depth_integrated_production`: 4e-06 s, 32 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_surface_speaks_for_the_column`, `chlorophyll_is_not_carbon`, `fixed_is_not_exported`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `depth_integrated_production` | admitted |  |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `arrhenius_rate` | wrong_answer | asked for carbon_fixed_in_the_column; it gives rate_constant_at_a_temperature |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_leaving_the_lit_column |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `continuous_ranked_probability_score` | wrong_answer | asked for carbon_fixed_in_the_column; it gives proper_score |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `elementwise_difference` | wrong_answer | asked for carbon_fixed_in_the_column; it gives difference |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `elementwise_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives ratio |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_buried_stock_gives_off |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `front_displacement` | wrong_answer | asked for carbon_fixed_in_the_column; it gives distance_out_of_place |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `gas_transfer_with_the_wind` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_crossing_the_surface |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `geodesic_distance` | wrong_answer | asked for carbon_fixed_in_the_column; it gives shortest_path_on_the_ellipsoid |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `methane_from_a_wetland` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_flooded_ground_gives_off |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `methane_from_flooded_rice_fields` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_flooded_field_gives_off |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `methane_from_what_a_herd_eats` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_herd_gives_off |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `mineral_saturation_state` | wrong_answer | asked for carbon_fixed_in_the_column; it gives saturation_with_a_mineral |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `mse_skill_score` | wrong_answer | asked for carbon_fixed_in_the_column; it gives beats_reference |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `sharpness_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives share_of_the_true_slope |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_reaching_a_depth |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `spread_skill_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives spread_matches_error |
| `production_in_one_step` | `how_much_carbon_the_lit_column_fixes` | `structural_similarity_index` | wrong_answer | asked for carbon_fixed_in_the_column; it gives pattern_similarity |
:::

(sentence-how-much-el-nino-warms-the-globe)=
## How much el nino warms the globe

> How much warmer is the globe for each degree of Niño 3.4 a few months before, beside its steady warming, over the months since 1970?

```{include} parses/how_much_el_nino_warms_the_globe.md
```

**The chosen plan.** `ordinary_least_squares`: 1.19e-05 s, 32 500 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, el_nino_and_global_temperature_v1 (real truth rung): skill 0.17 (baseline), 0.09 (no_delay), 0.00 (a_year_late), 0.17 (textbook_interval), 0.17 (textbook_interval_in_every_period); the 90% interval held 86%
- memory of ordinary_least_squares used beyond the sizes timed: n = 660 (timed down to 8 000, 12×), p = 3 (timed down to 16, 5.3×)


**Set aside by the parse:** `volcanic_eruptions`, `misfits_with_memory`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `ordinary_least_squares` | admitted |  |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `binned_detection_fraction` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `difference_in_differences` | wrong_answer | asked for least_squared_misfit; it gives effect_against_a_comparison_group |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `error_propagated_gaussian_process` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `expectation_propagation` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `gaussian_process_regression` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `laplace_latent_field` | wrong_answer | asked for least_squared_misfit; it gives approximate_posterior |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `logistic_regression` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `multilayer_perceptron_regression` | wrong_answer | asked for least_squared_misfit; it gives best_estimate |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `population_prior_fit` | wrong_answer | asked for least_squared_misfit; it gives penalised_least_squares |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `residual_block_bootstrap` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `stochastic_gradient_descent` | unbound | no binding from the clause's nouns to its contract |
| `fit_both_at_once` | `fit_warming_and_el_nino` | `two_state_markov_chain` | wrong_answer | asked for least_squared_misfit; it gives probability_of_an_outcome |
:::

(sentence-how-much-more-acid-has-this-water-become)=
## How much more acid has this water become

> Say how much more acid the surface water at this station has become since the record began, from the carbon and the alkalinity measured in the bottle each month.

```{include} parses/how_much_more_acid_has_this_water_become.md
```

**The chosen plan.** `carbonate_system_from_alkalinity` → `elementwise_ratio`: 1.22e-05 s, 1 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_constants_are_fits_too`, `the_first_month_is_a_season`, `it_is_not_the_same_water`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `acidity_then_ratio` | `how_acid_the_water_is` | `carbonate_system_from_alkalinity` | admitted |  |
| `acidity_then_ratio` | `how_acid_the_water_is` | `cholesky_solve` | wrong_answer | asked for acidity_of_the_water; it gives exact_to_rounding, solves_a_positive_definite_system |
| `acidity_then_ratio` | `how_acid_the_water_is` | `conjugate_gradient` | wrong_answer | asked for acidity_of_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system |
| `acidity_then_ratio` | `how_acid_the_water_is` | `pressure_from_carbon_and_acidity` | wrong_answer | asked for acidity_of_the_water; it gives partial_pressure_in_the_water |
| `acidity_then_ratio` | `how_acid_the_water_is` | `radiative_equilibrium_temperature` | wrong_answer | asked for acidity_of_the_water; it gives temperature_of_a_black_body |
| `acidity_then_ratio` | `how_acid_the_water_is` | `tikhonov_regularisation` | wrong_answer | asked for acidity_of_the_water; it gives penalised_least_squares, stable_least_squares |
| `acidity_then_ratio` | `how_acid_the_water_is` | `truncated_svd_solve` | wrong_answer | asked for acidity_of_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `elementwise_ratio` | admitted |  |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `arrhenius_rate` | wrong_answer | asked for ratio; it gives rate_constant_at_a_temperature |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for ratio; it gives carbon_leaving_the_lit_column |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `continuous_ranked_probability_score` | wrong_answer | asked for ratio; it gives proper_score |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `depth_integrated_production` | wrong_answer | asked for ratio; it gives carbon_fixed_in_the_column |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `elementwise_difference` | wrong_answer | asked for ratio; it gives difference |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for ratio; it gives gas_a_buried_stock_gives_off |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `front_displacement` | wrong_answer | asked for ratio; it gives distance_out_of_place |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `gas_transfer_with_the_wind` | wrong_answer | asked for ratio; it gives carbon_crossing_the_surface |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `geodesic_distance` | wrong_answer | asked for ratio; it gives shortest_path_on_the_ellipsoid |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `methane_from_a_wetland` | wrong_answer | asked for ratio; it gives gas_flooded_ground_gives_off |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `methane_from_flooded_rice_fields` | wrong_answer | asked for ratio; it gives gas_a_flooded_field_gives_off |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `methane_from_what_a_herd_eats` | wrong_answer | asked for ratio; it gives gas_a_herd_gives_off |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `mineral_saturation_state` | wrong_answer | asked for ratio; it gives saturation_with_a_mineral |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `mse_skill_score` | wrong_answer | asked for ratio; it gives beats_reference |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `sharpness_ratio` | wrong_answer | asked for ratio; it gives share_of_the_true_slope |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for ratio; it gives carbon_reaching_a_depth |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `spread_skill_ratio` | wrong_answer | asked for ratio; it gives spread_matches_error |
| `acidity_then_ratio` | `how_much_more_acid_the_water_is` | `structural_similarity_index` | wrong_answer | asked for ratio; it gives pattern_similarity |
:::

(sentence-how-much-of-this-bloom-sinks-for-good)=
## How much of this bloom sinks for good

> Say how much of the carbon each patch of this bloom fixes in a day sinks deep enough to stay down for good, from the chlorophyll at its surface, the temperature, the light and the length of the day.

```{include} parses/how_much_of_this_bloom_sinks_for_good.md
```

**The chosen plan.** `depth_integrated_production` → `carbon_sinking_out_of_the_lit_column` → `sinking_carbon_left_at_a_depth`: 1.2e-05 s, 32 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `sinking_comes_later_than_growing`, `animals_and_mixing_carry_it_too`, `a_kilometre_is_a_choice`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `depth_integrated_production` | admitted |  |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `arrhenius_rate` | wrong_answer | asked for carbon_fixed_in_the_column; it gives rate_constant_at_a_temperature |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_leaving_the_lit_column |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `continuous_ranked_probability_score` | wrong_answer | asked for carbon_fixed_in_the_column; it gives proper_score |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `elementwise_difference` | wrong_answer | asked for carbon_fixed_in_the_column; it gives difference |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `elementwise_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives ratio |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_buried_stock_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `front_displacement` | wrong_answer | asked for carbon_fixed_in_the_column; it gives distance_out_of_place |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `gas_transfer_with_the_wind` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_crossing_the_surface |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `geodesic_distance` | wrong_answer | asked for carbon_fixed_in_the_column; it gives shortest_path_on_the_ellipsoid |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `methane_from_a_wetland` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_flooded_ground_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `methane_from_flooded_rice_fields` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_flooded_field_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `methane_from_what_a_herd_eats` | wrong_answer | asked for carbon_fixed_in_the_column; it gives gas_a_herd_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `mineral_saturation_state` | wrong_answer | asked for carbon_fixed_in_the_column; it gives saturation_with_a_mineral |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `mse_skill_score` | wrong_answer | asked for carbon_fixed_in_the_column; it gives beats_reference |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `sharpness_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives share_of_the_true_slope |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for carbon_fixed_in_the_column; it gives carbon_reaching_a_depth |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `spread_skill_ratio` | wrong_answer | asked for carbon_fixed_in_the_column; it gives spread_matches_error |
| `fix_then_sink_then_thin` | `how_much_carbon_the_lit_column_fixes` | `structural_similarity_index` | wrong_answer | asked for carbon_fixed_in_the_column; it gives pattern_similarity |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `carbon_sinking_out_of_the_lit_column` | admitted |  |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `arrhenius_rate` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives rate_constant_at_a_temperature |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `continuous_ranked_probability_score` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives proper_score |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `depth_integrated_production` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives carbon_fixed_in_the_column |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `elementwise_difference` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives difference |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `elementwise_ratio` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives ratio |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives gas_a_buried_stock_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `front_displacement` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives distance_out_of_place |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `gas_transfer_with_the_wind` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives carbon_crossing_the_surface |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `geodesic_distance` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives shortest_path_on_the_ellipsoid |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `methane_from_a_wetland` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives gas_flooded_ground_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `methane_from_flooded_rice_fields` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives gas_a_flooded_field_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `methane_from_what_a_herd_eats` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives gas_a_herd_gives_off |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `mineral_saturation_state` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives saturation_with_a_mineral |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `mse_skill_score` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives beats_reference |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `sharpness_ratio` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives share_of_the_true_slope |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives carbon_reaching_a_depth |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `spread_skill_ratio` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives spread_matches_error |
| `fix_then_sink_then_thin` | `how_much_carbon_leaves_the_light` | `structural_similarity_index` | wrong_answer | asked for carbon_leaving_the_lit_column; it gives pattern_similarity |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `sinking_carbon_left_at_a_depth` | admitted |  |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `arrhenius_rate` | wrong_answer | asked for carbon_reaching_a_depth; it gives rate_constant_at_a_temperature |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for carbon_reaching_a_depth; it gives carbon_leaving_the_lit_column |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `continuous_ranked_probability_score` | wrong_answer | asked for carbon_reaching_a_depth; it gives proper_score |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `depth_integrated_production` | wrong_answer | asked for carbon_reaching_a_depth; it gives carbon_fixed_in_the_column |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `elementwise_difference` | wrong_answer | asked for carbon_reaching_a_depth; it gives difference |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `elementwise_ratio` | wrong_answer | asked for carbon_reaching_a_depth; it gives ratio |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for carbon_reaching_a_depth; it gives gas_a_buried_stock_gives_off |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `front_displacement` | wrong_answer | asked for carbon_reaching_a_depth; it gives distance_out_of_place |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `gas_transfer_with_the_wind` | wrong_answer | asked for carbon_reaching_a_depth; it gives carbon_crossing_the_surface |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `geodesic_distance` | wrong_answer | asked for carbon_reaching_a_depth; it gives shortest_path_on_the_ellipsoid |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `methane_from_a_wetland` | wrong_answer | asked for carbon_reaching_a_depth; it gives gas_flooded_ground_gives_off |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `methane_from_flooded_rice_fields` | wrong_answer | asked for carbon_reaching_a_depth; it gives gas_a_flooded_field_gives_off |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `methane_from_what_a_herd_eats` | wrong_answer | asked for carbon_reaching_a_depth; it gives gas_a_herd_gives_off |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `mineral_saturation_state` | wrong_answer | asked for carbon_reaching_a_depth; it gives saturation_with_a_mineral |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `mse_skill_score` | wrong_answer | asked for carbon_reaching_a_depth; it gives beats_reference |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `sharpness_ratio` | wrong_answer | asked for carbon_reaching_a_depth; it gives share_of_the_true_slope |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `spread_skill_ratio` | wrong_answer | asked for carbon_reaching_a_depth; it gives spread_matches_error |
| `fix_then_sink_then_thin` | `how_much_of_it_gets_deep_enough` | `structural_similarity_index` | wrong_answer | asked for carbon_reaching_a_depth; it gives pattern_similarity |
:::

(sentence-intervals-around-a-learned-map)=
## Intervals around a learned map

> Give a 90 % interval around a learned map of sea surface height in each of 40 000 cells, from its errors at 5000 held-out along-track points.

```{include} parses/intervals_around_a_learned_map.md
```

**The chosen plan.** `split_conformal_interval`: 0.00081 s, 320 000 bytes at most, a relative error of 0.

**Set aside by the parse:** `coverage_in_regions_unlike_the_held_out_ones`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `conformal` | `conformal_interval_per_cell` | `split_conformal_interval` | admitted |  |
| `conformal` | `conformal_interval_per_cell` | `blocked_cross_validation` | wrong_answer | asked for calibrated_interval; it gives error_on_unseen_blocks |
| `conformal` | `conformal_interval_per_cell` | `cloud_shaped_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `conformal` | `conformal_interval_per_cell` | `cohens_kappa` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `conformal` | `conformal_interval_per_cell` | `critical_success_index` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `conformal` | `conformal_interval_per_cell` | `effective_resolution_from_spectra` | wrong_answer | asked for calibrated_interval; it gives smallest_resolved_scale |
| `conformal` | `conformal_interval_per_cell` | `empirical_quantile` | wrong_answer | asked for calibrated_interval; it gives quantile_of_a_sample |
| `conformal` | `conformal_interval_per_cell` | `empirical_variogram` | wrong_answer | asked for calibrated_interval; it gives spatial_dependence |
| `conformal` | `conformal_interval_per_cell` | `equitable_threat_score` | wrong_answer | asked for calibrated_interval; it gives event_detection_skill |
| `conformal` | `conformal_interval_per_cell` | `gaussian_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `conformal` | `conformal_interval_per_cell` | `gaussian_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `conformal_interval_per_cell` | `histogram_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `conformal_interval_per_cell` | `median_and_mad` | wrong_answer | asked for calibrated_interval; it gives usual_level_and_spread |
| `conformal` | `conformal_interval_per_cell` | `percent_agreement` | wrong_answer | asked for calibrated_interval; it gives agreement_beyond_chance |
| `conformal` | `conformal_interval_per_cell` | `periodogram` | wrong_answer | asked for calibrated_interval; it gives variance |
| `conformal` | `conformal_interval_per_cell` | `persistence_weighted_mean` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `conformal` | `conformal_interval_per_cell` | `random_holdout` | wrong_answer | asked for calibrated_interval; it gives error_where_missing |
| `conformal` | `conformal_interval_per_cell` | `rank_histogram` | wrong_answer | asked for calibrated_interval; it gives rank_of_truth_uniform |
| `conformal` | `conformal_interval_per_cell` | `rbig_mutual_information` | wrong_answer | asked for calibrated_interval; it gives information_between_blocks |
| `conformal` | `conformal_interval_per_cell` | `rbig_total_correlation` | wrong_answer | asked for calibrated_interval; it gives information_shared_by_features |
| `conformal` | `conformal_interval_per_cell` | `running_statistics` | wrong_answer | asked for calibrated_interval; it gives mean_and_variance_so_far, usual_level_and_spread |
| `conformal` | `conformal_interval_per_cell` | `sample_mean_covariance` | wrong_answer | asked for calibrated_interval; it gives sample_statistics, invertible_covariance |
| `conformal` | `conformal_interval_per_cell` | `shrinkage_covariance` | wrong_answer | asked for calibrated_interval; it gives invertible_covariance |
| `conformal` | `conformal_interval_per_cell` | `thinned_marked_point_process` | undetermined | needs detection_probability_known, which the sentence does not declare |
:::

(sentence-is-the-twin-error-only-noise)=
## Is the twin error only noise

> Map a model truth sampled where the altimeters passed, and say whether the map's error is only noise or still holds structure in space.

```{include} parses/is_the_twin_error_only_noise.md
```

**The chosen plan.** `twin_experiment` → `residual_structure_test`: 8 s, 960 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `model_world_unlike_the_ocean`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `twin_then_test` | `run_mapping_twin` | `twin_experiment` | admitted |  |
| `twin_then_test` | `run_mapping_twin` | `grid_convergence_test` | wrong_answer | asked for error_against_a_known_truth; it gives observed_order_matches_the_design |
| `twin_then_test` | `test_twin_error_structure` | `residual_structure_test` | admitted |  |
| `twin_then_test` | `test_twin_error_structure` | `connected_excess_test` | wrong_answer | asked for residuals_are_not_noise; it gives false_alarm_rate_at_most |
| `twin_then_test` | `test_twin_error_structure` | `cusum_change_point` | wrong_answer | asked for residuals_are_not_noise; it gives first_crossing |
| `twin_then_test` | `test_twin_error_structure` | `first_crossing_of_a_level` | wrong_answer | asked for residuals_are_not_noise; it gives first_crossing |
| `twin_then_test` | `test_twin_error_structure` | `gain_beyond_spread` | wrong_answer | asked for residuals_are_not_noise; it gives gain_beyond_its_spread |
| `twin_then_test` | `test_twin_error_structure` | `learned_scene_classifier` | wrong_answer | asked for residuals_are_not_noise; it gives false_alarm_rate_at_most |
| `twin_then_test` | `test_twin_error_structure` | `mcnemar_test` | wrong_answer | asked for residuals_are_not_noise; it gives difference_at_significance |
| `twin_then_test` | `test_twin_error_structure` | `peak_exceedance_test` | wrong_answer | asked for residuals_are_not_noise; it gives false_alarm_rate_at_most |
| `twin_then_test` | `test_twin_error_structure` | `standard_error_bound_test` | wrong_answer | asked for residuals_are_not_noise; it gives within_sampling_error |
| `twin_then_test` | `test_twin_error_structure` | `two_proportion_z_test` | wrong_answer | asked for residuals_are_not_noise; it gives difference_at_significance |
:::

(sentence-is-this-win-real)=
## Is this win real

> My new forecast of the Gulf Stream's temperature beat the old one in the four years I held out. Is this win real, or luck?

```{include} parses/is_this_win_real.md
```

**The chosen plan.** `gain_beyond_spread`: 1.6e-08 s, 32 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, deciding_rules_v1 (referee rung): passes a copy of the rival 7% of the time (51% without), a better one 100%


**Set aside by the parse:** `whether_squared_error_is_the_right_score`, `how_large_a_gain_is_worth_having`, `years_unlike_these_four`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `gain_beyond_spread` | admitted |  |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `connected_excess_test` | wrong_answer | asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `cusum_change_point` | wrong_answer | asked for gain_beyond_its_spread; it gives first_crossing |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `first_crossing_of_a_level` | wrong_answer | asked for gain_beyond_its_spread; it gives first_crossing |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `learned_scene_classifier` | wrong_answer | asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `mcnemar_test` | wrong_answer | asked for gain_beyond_its_spread; it gives difference_at_significance |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `peak_exceedance_test` | wrong_answer | asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `residual_structure_test` | wrong_answer | asked for gain_beyond_its_spread; it gives residuals_are_not_noise |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `standard_error_bound_test` | wrong_answer | asked for gain_beyond_its_spread; it gives within_sampling_error |
| `hold_it_against_the_spread` | `hold_the_gain_against_its_spread` | `two_proportion_z_test` | wrong_answer | asked for gain_beyond_its_spread; it gives difference_at_significance |
:::

(sentence-learn-the-noise-of-an-ocean-section)=
## Learn the noise of an ocean section

> My filter assumes sea level is equally unpredictable everywhere along an ocean section. From how wrong its forecasts were over the last 200 cycles of ten days, learn how unpredictable each of the 24 boxes really is.

```{include} parses/learn_the_noise_of_an_ocean_section.md
```

**The chosen plan.** `noise_from_misfits`: 2.35 s, 2.088·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, gulf_stream_noise_learned_v1 (real truth rung): skill 0.01 (baseline), 0.01 (against_the_spread_of_the_readings), -0.00 (against_the_noise_of_the_full_maps), -0.35 (tuned_on_its_own_error_bars), 0.00 (a_model_that_forgets_nothing), 0.01 (first_guess_of_4_cm), 0.01 (one_year_of_readings)


**Set aside by the parse:** `what_the_model_gets_wrong`, `observation_error_taken_as_known`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `noise_from_misfits` | admitted |  |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `bootstrap_interval` | wrong_answer | asked for noise_that_explains_the_misfits; it gives calibrated_interval |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `exponential_wait_from_censored_records` | wrong_answer | asked for noise_that_explains_the_misfits; it gives share_acted_on_by_a_deadline |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `l_moments_fit` | wrong_answer | asked for noise_that_explains_the_misfits; it gives best_estimate |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `maximum_likelihood` | wrong_answer | asked for noise_that_explains_the_misfits; it gives best_estimate, calibrated_interval |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `posterior_sampling` | wrong_answer | asked for noise_that_explains_the_misfits; it gives calibrated_interval, approximate_posterior |
| `replay_the_filter` | `learn_unforeseen_sea_level` | `variational_inference` | wrong_answer | asked for noise_that_explains_the_misfits; it gives closest_in_the_family, approximate_posterior |
:::

(sentence-map-sea-surface-height)=
## Map sea surface height

> Map the sea level anomaly on a regular grid from the along-track altimetry of several satellites, with a calibrated error in every cell.

```{include} parses/map_sea_surface_height.md
```

**The chosen plan.** `flag_predicate` → `local_optimal_interpolation`: 55.5 s, 2.272·10⁸ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of local_optimal_interpolation used beyond the sizes timed: N = 40 000 (timed up to 2 000, 20×)
- memory of local_optimal_interpolation used beyond the sizes timed: N = 40 000 (timed up to 2 000, 20×)


**Set aside by the parse:** `mean_dynamic_topography`, `tide_model`, `mission_names`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `interpolate` | `select_valid_tracks` | `flag_predicate` | admitted |  |
| `interpolate` | `select_valid_tracks` | `bloom_filter_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `interpolate` | `select_valid_tracks` | `deduplicate_by_key` | wrong_answer | asked for all_that_pass; it gives one_row_per_key |
| `interpolate` | `select_valid_tracks` | `distance_anti_join` | wrong_answer | asked for all_that_pass; it gives none_within_radius |
| `interpolate` | `select_valid_tracks` | `exact_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `interpolate` | `select_valid_tracks` | `index_range_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `interpolate` | `select_valid_tracks` | `minimum_run_length` | unbound | no binding from the clause's nouns to its contract |
| `interpolate` | `select_valid_tracks` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `interpolate` | `select_valid_tracks` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `interpolate` | `select_valid_tracks` | `morphological_opening` | wrong_answer | asked for all_that_pass; it gives pieces_that_hold_the_shape |
| `interpolate` | `select_valid_tracks` | `pruned_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `interpolate` | `select_valid_tracks` | `range_pruning` | wrong_answer | asked for all_that_pass; it gives may_hold_a_match |
| `interpolate` | `select_valid_tracks` | `reservoir_sampling` | wrong_answer | asked for all_that_pass; it gives uniform_sample |
| `interpolate` | `select_valid_tracks` | `runs_declustering` | wrong_answer | asked for all_that_pass; it gives one_per_cluster |
| `interpolate` | `select_valid_tracks` | `take_at_positions` | wrong_answer | asked for all_that_pass; it gives one_value_per_row |
| `interpolate` | `select_valid_tracks` | `uncertainty_sampling` | wrong_answer | asked for all_that_pass; it gives most_informative_within_budget |
| `interpolate` | `select_valid_tracks` | `visits_that_shrink_the_error` | wrong_answer | asked for all_that_pass; it gives most_error_removed_by_the_visits |
| `interpolate` | `map_sla` | `local_optimal_interpolation` | admitted |  |
| `interpolate` | `map_sla` | `optimal_interpolation` | infeasible | declared memory 51.2 GB is over the platform |
| `interpolate` | `map_sla` | `continuous_time_smoother` | undetermined | needs near_continuous_record, which the sentence does not declare |
| `interpolate` | `map_sla` | `cubic_spline_interpolation` | wrong_answer | asked for calibrated_interval; it gives smooth_through_every_value |
| `interpolate` | `map_sla` | `eof_reconstruction` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `interpolate` | `map_sla` | `inverse_distance_weighting` | wrong_answer | asked for calibrated_interval; it gives weighted_average |
| `interpolate` | `map_sla` | `kalman_smoother` | unbound | no binding from the clause's nouns to its contract |
| `interpolate` | `map_sla` | `learned_interpolator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `interpolate` | `map_sla` | `linear_interpolation` | wrong_answer | asked for calibrated_interval; it gives between_neighbours |
| `interpolate` | `map_sla` | `sine_activated_neural_field` | wrong_answer | asked for calibrated_interval; it gives field_with_smooth_derivatives |
| `interpolate` | `map_sla` | `sparse_precision_mapping` | unbound | no binding from the clause's nouns to its contract |
| `assimilate` | `select_valid_tracks` | `flag_predicate` | admitted |  |
| `assimilate` | `select_valid_tracks` | `bloom_filter_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `assimilate` | `select_valid_tracks` | `deduplicate_by_key` | wrong_answer | asked for all_that_pass; it gives one_row_per_key |
| `assimilate` | `select_valid_tracks` | `distance_anti_join` | wrong_answer | asked for all_that_pass; it gives none_within_radius |
| `assimilate` | `select_valid_tracks` | `exact_membership` | wrong_answer | asked for all_that_pass; it gives no_false_negatives |
| `assimilate` | `select_valid_tracks` | `index_range_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `assimilate` | `select_valid_tracks` | `minimum_run_length` | unbound | no binding from the clause's nouns to its contract |
| `assimilate` | `select_valid_tracks` | `mixed_layer_depth_density_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `assimilate` | `select_valid_tracks` | `mixed_layer_depth_temperature_threshold` | wrong_answer | asked for all_that_pass; it gives depth_of_mixed_layer |
| `assimilate` | `select_valid_tracks` | `morphological_opening` | wrong_answer | asked for all_that_pass; it gives pieces_that_hold_the_shape |
| `assimilate` | `select_valid_tracks` | `pruned_scan` | wrong_answer | asked for all_that_pass; it gives key_in_range |
| `assimilate` | `select_valid_tracks` | `range_pruning` | wrong_answer | asked for all_that_pass; it gives may_hold_a_match |
| `assimilate` | `select_valid_tracks` | `reservoir_sampling` | wrong_answer | asked for all_that_pass; it gives uniform_sample |
| `assimilate` | `select_valid_tracks` | `runs_declustering` | wrong_answer | asked for all_that_pass; it gives one_per_cluster |
| `assimilate` | `select_valid_tracks` | `take_at_positions` | wrong_answer | asked for all_that_pass; it gives one_value_per_row |
| `assimilate` | `select_valid_tracks` | `uncertainty_sampling` | wrong_answer | asked for all_that_pass; it gives most_informative_within_budget |
| `assimilate` | `select_valid_tracks` | `visits_that_shrink_the_error` | wrong_answer | asked for all_that_pass; it gives most_error_removed_by_the_visits |
| `assimilate` | `assimilate_sla` | `variational_assimilation_laplace` | infeasible | declared time 116160 s is over the budget on its own |
| `assimilate` | `assimilate_sla` | `kalman_update` | undetermined | needs linear_regime, which the sentence does not declare |
| `assimilate` | `assimilate_sla` | `variational_assimilation` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
:::

(sentence-mean-of-a-forty-year-sst-archive)=
## Mean of a forty year sst archive

> Give the mean of every value of a 40-year daily sea surface temperature analysis, two hundred billion values, within an hour.

```{include} parses/mean_of_a_forty_year_sst_archive.md
```

**The chosen plan.** `distributed_mean`: 1 360 s, 8·10⁶ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of distributed_mean used beyond the sizes timed: n = 2·10¹¹ (timed up to 4·10⁷, 5 000×)


**Set aside by the parse:** `weighting_by_cell_area`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `mean` | `mean_of_the_sst_archive` | `distributed_mean` | admitted |  |
| `mean` | `mean_of_the_sst_archive` | `sample_mean` | infeasible | declared memory 1600.0 GB is over the platform |
| `mean` | `mean_of_the_sst_archive` | `count_distinct_sketch` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count |
| `mean` | `mean_of_the_sst_archive` | `exact_distinct_count` | wrong_answer | asked for mean_of_a_sample; it gives approximate_count, exact_count |
| `mean` | `mean_of_the_sst_archive` | `group_by_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_group |
| `mean` | `mean_of_the_sst_archive` | `histogram` | wrong_answer | asked for mean_of_a_sample; it gives exact_count |
| `mean` | `mean_of_the_sst_archive` | `map_reduce` | wrong_answer | asked for mean_of_a_sample; it gives same_in_any_order |
| `mean` | `mean_of_the_sst_archive` | `prefix_sum` | wrong_answer | asked for mean_of_a_sample; it gives total_so_far |
| `mean` | `mean_of_the_sst_archive` | `region_summary` | wrong_answer | asked for mean_of_a_sample; it gives records_with_attributes |
| `mean` | `mean_of_the_sst_archive` | `running_window_by_prefix_sums` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
| `mean` | `mean_of_the_sst_archive` | `sample_maximum` | wrong_answer | asked for mean_of_a_sample; it gives extreme_of_a_sample |
| `mean` | `mean_of_the_sst_archive` | `stitch_patches` | wrong_answer | asked for mean_of_a_sample; it gives weighted_blend |
| `mean` | `mean_of_the_sst_archive` | `window_aggregate` | wrong_answer | asked for mean_of_a_sample; it gives one_value_per_row |
:::

(sentence-mix-a-column-for-a-month)=
## Mix a column for a month

> Mix the heat of a 200-level ocean column for a month in hourly steps, with a mixed layer whose diffusion would need steps of seconds for an explicit scheme, to within 5 %.

```{include} parses/mix_a_column_for_a_month.md
```

**The chosen plan.** `implicit_euler_step`: 0.0864 s, 8 000 bytes at most, a relative error of 0.02.

**Set aside by the parse:** `surface_fluxes`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `mix` | `mix_column_a_month` | `implicit_euler_step` | admitted |  |
| `mix` | `mix_column_a_month` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `mix` | `mix_column_a_month` | `explicit_euler_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `mix` | `mix_column_a_month` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `mix` | `mix_column_a_month` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `mix` | `mix_column_a_month` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `mix` | `mix_column_a_month` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `mix` | `mix_column_a_month` | `parallel_newton_integration` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `mix` | `mix_column_a_month` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `mix` | `mix_column_a_month` | `runge_kutta_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `mix` | `mix_column_a_month` | `semi_lagrangian_advection` | unbound | no binding from the clause's nouns to its contract |
| `mix` | `mix_column_a_month` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-mixed-layer-under-a-float)=
## Mixed layer under a float

> From an Argo float's temperature and salinity at its 60 levels, find how deep the mixed layer goes under it.

```{include} parses/mixed_layer_under_a_float.md
```

**The chosen plan.** `mixed_layer_depth_density_threshold`: 6e-08 s, 480 bytes at most, an error that depends on the data.
1 more plan is feasible.

**Set aside by the parse:** `barrier_layer_thickness`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `density_threshold` | `find_mixed_layer_depth` | `mixed_layer_depth_density_threshold` | admitted |  |
| `density_threshold` | `find_mixed_layer_depth` | `mixed_layer_depth_temperature_threshold` | admitted |  |
| `density_threshold` | `find_mixed_layer_depth` | `bloom_filter_membership` | wrong_answer | asked for depth_of_mixed_layer; it gives no_false_negatives |
| `density_threshold` | `find_mixed_layer_depth` | `deduplicate_by_key` | wrong_answer | asked for depth_of_mixed_layer; it gives one_row_per_key |
| `density_threshold` | `find_mixed_layer_depth` | `distance_anti_join` | wrong_answer | asked for depth_of_mixed_layer; it gives none_within_radius |
| `density_threshold` | `find_mixed_layer_depth` | `exact_membership` | wrong_answer | asked for depth_of_mixed_layer; it gives no_false_negatives |
| `density_threshold` | `find_mixed_layer_depth` | `flag_predicate` | wrong_answer | asked for depth_of_mixed_layer; it gives all_that_pass |
| `density_threshold` | `find_mixed_layer_depth` | `index_range_scan` | wrong_answer | asked for depth_of_mixed_layer; it gives key_in_range |
| `density_threshold` | `find_mixed_layer_depth` | `minimum_run_length` | wrong_answer | asked for depth_of_mixed_layer; it gives all_that_pass |
| `density_threshold` | `find_mixed_layer_depth` | `morphological_opening` | wrong_answer | asked for depth_of_mixed_layer; it gives pieces_that_hold_the_shape |
| `density_threshold` | `find_mixed_layer_depth` | `pruned_scan` | wrong_answer | asked for depth_of_mixed_layer; it gives key_in_range |
| `density_threshold` | `find_mixed_layer_depth` | `range_pruning` | wrong_answer | asked for depth_of_mixed_layer; it gives may_hold_a_match |
| `density_threshold` | `find_mixed_layer_depth` | `reservoir_sampling` | wrong_answer | asked for depth_of_mixed_layer; it gives uniform_sample |
| `density_threshold` | `find_mixed_layer_depth` | `runs_declustering` | wrong_answer | asked for depth_of_mixed_layer; it gives one_per_cluster |
| `density_threshold` | `find_mixed_layer_depth` | `take_at_positions` | wrong_answer | asked for depth_of_mixed_layer; it gives one_value_per_row |
| `density_threshold` | `find_mixed_layer_depth` | `uncertainty_sampling` | wrong_answer | asked for depth_of_mixed_layer; it gives most_informative_within_budget |
| `density_threshold` | `find_mixed_layer_depth` | `visits_that_shrink_the_error` | wrong_answer | asked for depth_of_mixed_layer; it gives most_error_removed_by_the_visits |
:::

(sentence-model-heights-at-the-tracks)=
## Model heights at the tracks

> Give a model's sea surface height at 20 000 along-track points by multiplying its million-cell state by the stored sparse matrix of interpolation weights.

```{include} parses/model_heights_at_the_tracks.md
```

**The chosen plan.** `sparse_matvec`: 0.00016 s, 1.28·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `weights_outdated_by_a_changed_grid`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `observe` | `sample_model_at_tracks` | `sparse_matvec` | admitted |  |
| `observe` | `sample_model_at_tracks` | `backward_footprint` | wrong_answer | asked for exact_product; it gives linear_response_matrix |
| `observe` | `sample_model_at_tracks` | `convolution` | wrong_answer | asked for exact_product; it gives same_weights_everywhere |
| `observe` | `sample_model_at_tracks` | `fft_convolution` | wrong_answer | asked for exact_product; it gives same_weights_everywhere |
| `observe` | `sample_model_at_tracks` | `footprint_emulator` | wrong_answer | asked for exact_product; it gives linear_response_matrix |
| `observe` | `sample_model_at_tracks` | `green_function_superposition` | wrong_answer | asked for exact_product; it gives sum_of_unit_responses |
| `observe` | `sample_model_at_tracks` | `perturbation_jacobian` | wrong_answer | asked for exact_product; it gives linear_response_matrix |
| `observe` | `sample_model_at_tracks` | `whiskbroom_pixel_growth` | wrong_answer | asked for exact_product; it gives smallest_resolved_scale |
:::

(sentence-neural-field-of-gulf-stream-sla)=
## Neural field of gulf stream sla

> Turn a year of along-track altimetry over the Gulf Stream into daily gap-free maps of sea level anomaly, smooth enough that their gradients give the currents and the vorticity.

```{include} parses/neural_field_of_gulf_stream_sla.md
```

**The chosen plan.** `sine_activated_neural_field`: 3 550 s, 1.04·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `error_of_the_map`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `coordinate_network` | `fit_neural_field_to_sla` | `sine_activated_neural_field` | admitted |  |
| `coordinate_network` | `fit_neural_field_to_sla` | `continuous_time_smoother` | wrong_answer | asked for field_with_smooth_derivatives; it gives calibrated_interval |
| `coordinate_network` | `fit_neural_field_to_sla` | `cubic_spline_interpolation` | wrong_answer | asked for field_with_smooth_derivatives; it gives smooth_through_every_value |
| `coordinate_network` | `fit_neural_field_to_sla` | `eof_reconstruction` | wrong_answer | asked for field_with_smooth_derivatives; it gives best_estimate |
| `coordinate_network` | `fit_neural_field_to_sla` | `inverse_distance_weighting` | wrong_answer | asked for field_with_smooth_derivatives; it gives weighted_average |
| `coordinate_network` | `fit_neural_field_to_sla` | `kalman_smoother` | wrong_answer | asked for field_with_smooth_derivatives; it gives calibrated_interval |
| `coordinate_network` | `fit_neural_field_to_sla` | `learned_interpolator` | wrong_answer | asked for field_with_smooth_derivatives; it gives calibrated_interval |
| `coordinate_network` | `fit_neural_field_to_sla` | `linear_interpolation` | wrong_answer | asked for field_with_smooth_derivatives; it gives between_neighbours |
| `coordinate_network` | `fit_neural_field_to_sla` | `local_optimal_interpolation` | wrong_answer | asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval |
| `coordinate_network` | `fit_neural_field_to_sla` | `optimal_interpolation` | wrong_answer | asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval |
| `coordinate_network` | `fit_neural_field_to_sla` | `sparse_precision_mapping` | wrong_answer | asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval |
:::

(sentence-oscillating-sst-modes)=
## Oscillating sst modes

> From twenty years of weekly sea surface temperature anomalies in a basin, find the patterns that each oscillate at one frequency and grow or decay at one rate.

```{include} parses/oscillating_sst_modes.md
```

**The chosen plan.** `dynamic_mode_decomposition`: 433 s, 9.984·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `seasonal_cycle_removed_before`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `dmd` | `find_oscillating_sst_modes` | `dynamic_mode_decomposition` | admitted |  |
| `dmd` | `find_oscillating_sst_modes` | `bayesian_fourier_features` | wrong_answer | asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features |
| `dmd` | `find_oscillating_sst_modes` | `eigen_decomposition` | wrong_answer | asked for modes_with_one_frequency_each; it gives orthonormal_modes, condition_number |
| `dmd` | `find_oscillating_sst_modes` | `fast_fourier_transform` | wrong_answer | asked for modes_with_one_frequency_each; it gives exact_change_of_basis |
| `dmd` | `find_oscillating_sst_modes` | `hilbert_space_features` | wrong_answer | asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features |
| `dmd` | `find_oscillating_sst_modes` | `midpoint_fourier_features` | wrong_answer | asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features |
| `dmd` | `find_oscillating_sst_modes` | `principal_components` | wrong_answer | asked for modes_with_one_frequency_each; it gives most_variance_in_fewest_patterns |
| `dmd` | `find_oscillating_sst_modes` | `singular_value_decomposition` | wrong_answer | asked for modes_with_one_frequency_each; it gives orthogonal_factors, condition_number |
:::

(sentence-particle-backscatter-profiles-from-floats)=
## Particle backscatter profiles from floats

> From the ocean-colour products at the surface and the temperature and salinity profiles of Argo floats, estimate the particulate backscattering profile under each float, learned from the BGC-Argo floats that measure both.

```{include} parses/particle_backscatter_profiles_from_floats.md
```

**The chosen plan.** `multilayer_perceptron_regression`: 62 s, 2.48·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `conversion_to_carbon`, `coastal_waters`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `learn_then_fill` | `learn_profile_from_surface` | `multilayer_perceptron_regression` | admitted |  |
| `learn_then_fill` | `learn_profile_from_surface` | `binned_detection_fraction` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
| `learn_then_fill` | `learn_profile_from_surface` | `difference_in_differences` | wrong_answer | asked for best_estimate; it gives effect_against_a_comparison_group |
| `learn_then_fill` | `learn_profile_from_surface` | `error_propagated_gaussian_process` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `learn_then_fill` | `learn_profile_from_surface` | `expectation_propagation` | wrong_answer | asked for best_estimate; it gives approximate_posterior |
| `learn_then_fill` | `learn_profile_from_surface` | `gaussian_process_regression` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `learn_then_fill` | `learn_profile_from_surface` | `laplace_latent_field` | wrong_answer | asked for best_estimate; it gives approximate_posterior |
| `learn_then_fill` | `learn_profile_from_surface` | `logistic_regression` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
| `learn_then_fill` | `learn_profile_from_surface` | `ordinary_least_squares` | wrong_answer | asked for best_estimate; it gives least_squared_misfit, calibrated_interval |
| `learn_then_fill` | `learn_profile_from_surface` | `population_prior_fit` | wrong_answer | asked for best_estimate; it gives penalised_least_squares |
| `learn_then_fill` | `learn_profile_from_surface` | `residual_block_bootstrap` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `learn_then_fill` | `learn_profile_from_surface` | `stochastic_gradient_descent` | wrong_answer | asked for best_estimate; it gives low_loss_on_held_out_data, least_squared_misfit |
| `learn_then_fill` | `learn_profile_from_surface` | `two_state_markov_chain` | wrong_answer | asked for best_estimate; it gives probability_of_an_outcome |
:::

(sentence-rank-qg-parameter-sensitivity)=
## Rank qg parameter sensitivity

> From 8000 runs of the quasi-geostrophic model with six parameters drawn over their ranges, give the share of the eddy kinetic energy's variance each parameter explains.

```{include} parses/rank_qg_parameter_sensitivity.md
```

**The chosen plan.** `variance_based_sensitivity`: 6.4e-05 s, 384 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `interactions_between_more_than_two_parameters`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `rank` | `rank_qg_parameters` | `variance_based_sensitivity` | admitted |  |
| `rank` | `rank_qg_parameters` | `importance_sampling` | wrong_answer | asked for share_of_output_variance; it gives weighted_mean_with_effective_size, probability_of_a_rare_event |
| `rank` | `rank_qg_parameters` | `linear_error_propagation` | wrong_answer | asked for share_of_output_variance; it gives spread_through_a_function |
| `rank` | `rank_qg_parameters` | `monte_carlo_estimate` | wrong_answer | asked for share_of_output_variance; it gives mean_with_standard_error, probability_of_a_rare_event |
| `rank` | `rank_qg_parameters` | `monte_carlo_propagation` | wrong_answer | asked for share_of_output_variance; it gives spread_through_a_function |
:::

(sentence-ranks-of-an-ssh-ensemble)=
## Ranks of an ssh ensemble

> Count how often the next day's SSH analysis falls at each rank among the 50 sorted members of our forecast, over the whole basin, to see whether the ensemble is too narrow, too wide or biased.

```{include} parses/ranks_of_an_ssh_ensemble.md
```

**The chosen plan.** `rank_histogram`: 0.05 s, 4·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `neighbouring_cells_not_independent`, `analysis_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `rank_histogram` | admitted |  |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `blocked_cross_validation` | wrong_answer | asked for rank_of_truth_uniform; it gives error_on_unseen_blocks |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `cloud_shaped_holdout` | wrong_answer | asked for rank_of_truth_uniform; it gives error_where_missing |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `cohens_kappa` | wrong_answer | asked for rank_of_truth_uniform; it gives agreement_beyond_chance |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `critical_success_index` | wrong_answer | asked for rank_of_truth_uniform; it gives event_detection_skill |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `effective_resolution_from_spectra` | wrong_answer | asked for rank_of_truth_uniform; it gives smallest_resolved_scale |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `empirical_quantile` | wrong_answer | asked for rank_of_truth_uniform; it gives quantile_of_a_sample |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `empirical_variogram` | wrong_answer | asked for rank_of_truth_uniform; it gives spatial_dependence |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `equitable_threat_score` | wrong_answer | asked for rank_of_truth_uniform; it gives event_detection_skill |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `gaussian_mutual_information` | wrong_answer | asked for rank_of_truth_uniform; it gives information_between_blocks |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `gaussian_total_correlation` | wrong_answer | asked for rank_of_truth_uniform; it gives information_shared_by_features |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `histogram_total_correlation` | wrong_answer | asked for rank_of_truth_uniform; it gives information_shared_by_features |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `median_and_mad` | wrong_answer | asked for rank_of_truth_uniform; it gives usual_level_and_spread |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `percent_agreement` | wrong_answer | asked for rank_of_truth_uniform; it gives agreement_beyond_chance |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `periodogram` | wrong_answer | asked for rank_of_truth_uniform; it gives variance |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `persistence_weighted_mean` | wrong_answer | asked for rank_of_truth_uniform; it gives best_estimate |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `random_holdout` | wrong_answer | asked for rank_of_truth_uniform; it gives error_where_missing |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `rbig_mutual_information` | wrong_answer | asked for rank_of_truth_uniform; it gives information_between_blocks |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `rbig_total_correlation` | wrong_answer | asked for rank_of_truth_uniform; it gives information_shared_by_features |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `running_statistics` | wrong_answer | asked for rank_of_truth_uniform; it gives mean_and_variance_so_far, usual_level_and_spread |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `sample_mean_covariance` | wrong_answer | asked for rank_of_truth_uniform; it gives sample_statistics, invertible_covariance |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `shrinkage_covariance` | wrong_answer | asked for rank_of_truth_uniform; it gives invertible_covariance |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `split_conformal_interval` | wrong_answer | asked for rank_of_truth_uniform; it gives calibrated_interval |
| `rank_histogram` | `rank_ssh_analysis_among_members` | `thinned_marked_point_process` | wrong_answer | asked for rank_of_truth_uniform; it gives best_estimate, calibrated_interval |
:::

(sentence-salinity-where-the-float-lost-its-sensor)=
## Salinity where the float lost its sensor

> An Argo float's salinity sensor drifted, and its later profiles have a good temperature only. Estimate their salinity, with its error, from the temperature and the pressure, learning from the profiles that have both.

```{include} parses/salinity_where_the_float_lost_its_sensor.md
```

**The chosen plan.** `gaussian_process_regression`: 0.375 s, 6·10⁶ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, argo_lost_salinity_v1 (real truth rung): skill -0.96 (baseline), -0.96 (interval_in_other_water), 0.21 (interval_in_the_same_water), -6.50 (length_scale_too_short), 0.61 (below_200), -1.24 (interval_in_the_upper_200); the 90% interval held 92%


**Set aside by the parse:** `water_the_float_has_not_met`, `readings_of_one_profile_are_alike`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `regress` | `learn_salinity_from_temperature` | `gaussian_process_regression` | admitted |  |
| `regress` | `learn_salinity_from_temperature` | `binned_detection_fraction` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `regress` | `learn_salinity_from_temperature` | `difference_in_differences` | wrong_answer | asked for calibrated_interval; it gives effect_against_a_comparison_group |
| `regress` | `learn_salinity_from_temperature` | `error_propagated_gaussian_process` | undetermined | needs input_noise_covariance_known, which the sentence does not declare |
| `regress` | `learn_salinity_from_temperature` | `expectation_propagation` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `regress` | `learn_salinity_from_temperature` | `laplace_latent_field` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `regress` | `learn_salinity_from_temperature` | `logistic_regression` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `regress` | `learn_salinity_from_temperature` | `multilayer_perceptron_regression` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `regress` | `learn_salinity_from_temperature` | `ordinary_least_squares` | undetermined | needs independent_errors, which the sentence does not declare |
| `regress` | `learn_salinity_from_temperature` | `population_prior_fit` | wrong_answer | asked for calibrated_interval; it gives penalised_least_squares |
| `regress` | `learn_salinity_from_temperature` | `residual_block_bootstrap` | unbound | no binding from the clause's nouns to its contract |
| `regress` | `learn_salinity_from_temperature` | `stochastic_gradient_descent` | wrong_answer | asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit |
| `regress` | `learn_salinity_from_temperature` | `two_state_markov_chain` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
:::

(sentence-score-an-ssh-ensemble-forecast)=
## Score an ssh ensemble forecast

> Score a 50-member forecast of sea surface height five days ahead against the analysis of that day, in each of 40 000 cells, rewarding both accuracy and a spread that matches the error.

```{include} parses/score_an_ssh_ensemble_forecast.md
```

**The chosen plan.** `continuous_ranked_probability_score`: 0.1 s, 1.6·10⁷ bytes at most, a relative error of 0.

**Set aside by the parse:** `error_of_the_analysis_itself`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `crps` | `score_ssh_ensemble` | `continuous_ranked_probability_score` | admitted |  |
| `crps` | `score_ssh_ensemble` | `arrhenius_rate` | wrong_answer | asked for proper_score; it gives rate_constant_at_a_temperature |
| `crps` | `score_ssh_ensemble` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for proper_score; it gives carbon_leaving_the_lit_column |
| `crps` | `score_ssh_ensemble` | `depth_integrated_production` | wrong_answer | asked for proper_score; it gives carbon_fixed_in_the_column |
| `crps` | `score_ssh_ensemble` | `elementwise_difference` | wrong_answer | asked for proper_score; it gives difference |
| `crps` | `score_ssh_ensemble` | `elementwise_ratio` | wrong_answer | asked for proper_score; it gives ratio |
| `crps` | `score_ssh_ensemble` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for proper_score; it gives gas_a_buried_stock_gives_off |
| `crps` | `score_ssh_ensemble` | `front_displacement` | wrong_answer | asked for proper_score; it gives distance_out_of_place |
| `crps` | `score_ssh_ensemble` | `gas_transfer_with_the_wind` | wrong_answer | asked for proper_score; it gives carbon_crossing_the_surface |
| `crps` | `score_ssh_ensemble` | `geodesic_distance` | wrong_answer | asked for proper_score; it gives shortest_path_on_the_ellipsoid |
| `crps` | `score_ssh_ensemble` | `methane_from_a_wetland` | wrong_answer | asked for proper_score; it gives gas_flooded_ground_gives_off |
| `crps` | `score_ssh_ensemble` | `methane_from_flooded_rice_fields` | wrong_answer | asked for proper_score; it gives gas_a_flooded_field_gives_off |
| `crps` | `score_ssh_ensemble` | `methane_from_what_a_herd_eats` | wrong_answer | asked for proper_score; it gives gas_a_herd_gives_off |
| `crps` | `score_ssh_ensemble` | `mineral_saturation_state` | wrong_answer | asked for proper_score; it gives saturation_with_a_mineral |
| `crps` | `score_ssh_ensemble` | `mse_skill_score` | wrong_answer | asked for proper_score; it gives beats_reference |
| `crps` | `score_ssh_ensemble` | `sharpness_ratio` | wrong_answer | asked for proper_score; it gives share_of_the_true_slope |
| `crps` | `score_ssh_ensemble` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for proper_score; it gives carbon_reaching_a_depth |
| `crps` | `score_ssh_ensemble` | `spread_skill_ratio` | wrong_answer | asked for proper_score; it gives spread_matches_error |
| `crps` | `score_ssh_ensemble` | `structural_similarity_index` | wrong_answer | asked for proper_score; it gives pattern_similarity |
:::

(sentence-score-heatwave-days-of-a-reconstruction)=
## Score heatwave days of a reconstruction

> Score how well our learned SST reconstruction of the North-West Atlantic finds the marine heatwave days the satellite saw over ten years, as one number, fairly however many days it flags.

```{include} parses/score_heatwave_days_of_a_reconstruction.md
```

**The chosen plan.** `equitable_threat_score`: 0.584 s, 4.672·10⁹ bytes at most, a relative error of 0.

**Set aside by the parse:** `where_the_misses_fall`, `heatwave_intensity`, `cloudy_days`.

**Read more:** [Ocean events: find, pair and score heatwaves](https://jejjohnson.github.io/geotoolz/ocean-events/).

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `equitable_threat_score` | admitted |  |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `blocked_cross_validation` | wrong_answer | asked for event_detection_skill; it gives error_on_unseen_blocks |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `cloud_shaped_holdout` | wrong_answer | asked for event_detection_skill; it gives error_where_missing |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `cohens_kappa` | wrong_answer | asked for event_detection_skill; it gives agreement_beyond_chance |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `critical_success_index` | wrong_answer | needs chance_agreement_negligible = True; declared False |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `effective_resolution_from_spectra` | wrong_answer | asked for event_detection_skill; it gives smallest_resolved_scale |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `empirical_quantile` | wrong_answer | asked for event_detection_skill; it gives quantile_of_a_sample |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `empirical_variogram` | wrong_answer | asked for event_detection_skill; it gives spatial_dependence |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `gaussian_mutual_information` | wrong_answer | asked for event_detection_skill; it gives information_between_blocks |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `gaussian_total_correlation` | wrong_answer | asked for event_detection_skill; it gives information_shared_by_features |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `histogram_total_correlation` | wrong_answer | asked for event_detection_skill; it gives information_shared_by_features |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `median_and_mad` | wrong_answer | asked for event_detection_skill; it gives usual_level_and_spread |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `percent_agreement` | wrong_answer | asked for event_detection_skill; it gives agreement_beyond_chance |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `periodogram` | wrong_answer | asked for event_detection_skill; it gives variance |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `persistence_weighted_mean` | wrong_answer | asked for event_detection_skill; it gives best_estimate |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `random_holdout` | wrong_answer | asked for event_detection_skill; it gives error_where_missing |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `rank_histogram` | wrong_answer | asked for event_detection_skill; it gives rank_of_truth_uniform |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `rbig_mutual_information` | wrong_answer | asked for event_detection_skill; it gives information_between_blocks |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `rbig_total_correlation` | wrong_answer | asked for event_detection_skill; it gives information_shared_by_features |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `running_statistics` | wrong_answer | asked for event_detection_skill; it gives mean_and_variance_so_far, usual_level_and_spread |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `sample_mean_covariance` | wrong_answer | asked for event_detection_skill; it gives sample_statistics, invertible_covariance |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `shrinkage_covariance` | wrong_answer | asked for event_detection_skill; it gives invertible_covariance |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `split_conformal_interval` | wrong_answer | asked for event_detection_skill; it gives calibrated_interval |
| `threat_score_beyond_chance` | `score_heatwave_detection` | `thinned_marked_point_process` | wrong_answer | asked for event_detection_skill; it gives best_estimate, calibrated_interval |
:::

(sentence-send-gliders-to-eddies)=
## Send gliders to eddies

> Send each of 20 gliders to one of 50 eddies to be sampled, at most one glider an eddy, so that the total days in transit are fewest.

```{include} parses/send_gliders_to_eddies.md
```

**The chosen plan.** `min_cost_flow`: 0.00154 s, 34 200 bytes at most, a relative error of 0.

**Set aside by the parse:** `currents_changing_during_transit`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `assign` | `assign_gliders_to_eddies` | `min_cost_flow` | admitted |  |
| `assign` | `assign_gliders_to_eddies` | `max_flow` | wrong_answer | asked for least_total_cost; it gives maximum_throughput |
:::

(sentence-shared-information-at-a-mooring)=
## Shared information at a mooring

> From a year of hourly values of twenty variables a mooring measures together, say how much they share, without assuming they are jointly Gaussian.

```{include} parses/shared_information_at_a_mooring.md
```

**The chosen plan.** `rbig_total_correlation`: 0.702 s, 1.405·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `units_of_each_variable`, `change_through_the_year`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `gaussianize` | `estimate_shared_information` | `rbig_total_correlation` | admitted |  |
| `gaussianize` | `estimate_shared_information` | `histogram_total_correlation` | infeasible | declared time 100000000000 s is over the budget on its own |
| `gaussianize` | `estimate_shared_information` | `blocked_cross_validation` | wrong_answer | asked for information_shared_by_features; it gives error_on_unseen_blocks |
| `gaussianize` | `estimate_shared_information` | `cloud_shaped_holdout` | wrong_answer | asked for information_shared_by_features; it gives error_where_missing |
| `gaussianize` | `estimate_shared_information` | `cohens_kappa` | wrong_answer | asked for information_shared_by_features; it gives agreement_beyond_chance |
| `gaussianize` | `estimate_shared_information` | `critical_success_index` | wrong_answer | asked for information_shared_by_features; it gives event_detection_skill |
| `gaussianize` | `estimate_shared_information` | `effective_resolution_from_spectra` | wrong_answer | asked for information_shared_by_features; it gives smallest_resolved_scale |
| `gaussianize` | `estimate_shared_information` | `empirical_quantile` | wrong_answer | asked for information_shared_by_features; it gives quantile_of_a_sample |
| `gaussianize` | `estimate_shared_information` | `empirical_variogram` | wrong_answer | asked for information_shared_by_features; it gives spatial_dependence |
| `gaussianize` | `estimate_shared_information` | `equitable_threat_score` | wrong_answer | asked for information_shared_by_features; it gives event_detection_skill |
| `gaussianize` | `estimate_shared_information` | `gaussian_mutual_information` | wrong_answer | asked for information_shared_by_features; it gives information_between_blocks |
| `gaussianize` | `estimate_shared_information` | `gaussian_total_correlation` | undetermined | needs jointly_gaussian, which the sentence does not declare |
| `gaussianize` | `estimate_shared_information` | `median_and_mad` | wrong_answer | asked for information_shared_by_features; it gives usual_level_and_spread |
| `gaussianize` | `estimate_shared_information` | `percent_agreement` | wrong_answer | asked for information_shared_by_features; it gives agreement_beyond_chance |
| `gaussianize` | `estimate_shared_information` | `periodogram` | wrong_answer | asked for information_shared_by_features; it gives variance |
| `gaussianize` | `estimate_shared_information` | `persistence_weighted_mean` | wrong_answer | asked for information_shared_by_features; it gives best_estimate |
| `gaussianize` | `estimate_shared_information` | `random_holdout` | wrong_answer | asked for information_shared_by_features; it gives error_where_missing |
| `gaussianize` | `estimate_shared_information` | `rank_histogram` | wrong_answer | asked for information_shared_by_features; it gives rank_of_truth_uniform |
| `gaussianize` | `estimate_shared_information` | `rbig_mutual_information` | wrong_answer | asked for information_shared_by_features; it gives information_between_blocks |
| `gaussianize` | `estimate_shared_information` | `running_statistics` | wrong_answer | asked for information_shared_by_features; it gives mean_and_variance_so_far, usual_level_and_spread |
| `gaussianize` | `estimate_shared_information` | `sample_mean_covariance` | wrong_answer | asked for information_shared_by_features; it gives sample_statistics, invertible_covariance |
| `gaussianize` | `estimate_shared_information` | `shrinkage_covariance` | wrong_answer | asked for information_shared_by_features; it gives invertible_covariance |
| `gaussianize` | `estimate_shared_information` | `split_conformal_interval` | wrong_answer | asked for information_shared_by_features; it gives calibrated_interval |
| `gaussianize` | `estimate_shared_information` | `thinned_marked_point_process` | wrong_answer | asked for information_shared_by_features; it gives best_estimate, calibrated_interval |
:::

(sentence-sla-variogram-along-track)=
## Sla variogram along track

> From a month of along-track sea level anomalies over the Gulf Stream, 20 000 points, give half the mean squared difference at each separation, to fit the length scale of the map's covariance.

```{include} parses/sla_variogram_along_track.md
```

**The chosen plan.** `empirical_variogram`: 0.8 s, 3.2·10⁹ bytes at most, an error that depends on the data.

**Set aside by the parse:** `anisotropy_along_the_stream`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `variogram` | `sla_variogram` | `empirical_variogram` | admitted |  |
| `variogram` | `sla_variogram` | `blocked_cross_validation` | wrong_answer | asked for spatial_dependence; it gives error_on_unseen_blocks |
| `variogram` | `sla_variogram` | `cloud_shaped_holdout` | wrong_answer | asked for spatial_dependence; it gives error_where_missing |
| `variogram` | `sla_variogram` | `cohens_kappa` | wrong_answer | asked for spatial_dependence; it gives agreement_beyond_chance |
| `variogram` | `sla_variogram` | `critical_success_index` | wrong_answer | asked for spatial_dependence; it gives event_detection_skill |
| `variogram` | `sla_variogram` | `effective_resolution_from_spectra` | wrong_answer | asked for spatial_dependence; it gives smallest_resolved_scale |
| `variogram` | `sla_variogram` | `empirical_quantile` | wrong_answer | asked for spatial_dependence; it gives quantile_of_a_sample |
| `variogram` | `sla_variogram` | `equitable_threat_score` | wrong_answer | asked for spatial_dependence; it gives event_detection_skill |
| `variogram` | `sla_variogram` | `gaussian_mutual_information` | wrong_answer | asked for spatial_dependence; it gives information_between_blocks |
| `variogram` | `sla_variogram` | `gaussian_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `sla_variogram` | `histogram_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `sla_variogram` | `median_and_mad` | wrong_answer | asked for spatial_dependence; it gives usual_level_and_spread |
| `variogram` | `sla_variogram` | `percent_agreement` | wrong_answer | asked for spatial_dependence; it gives agreement_beyond_chance |
| `variogram` | `sla_variogram` | `periodogram` | wrong_answer | asked for spatial_dependence; it gives variance |
| `variogram` | `sla_variogram` | `persistence_weighted_mean` | wrong_answer | asked for spatial_dependence; it gives best_estimate |
| `variogram` | `sla_variogram` | `random_holdout` | wrong_answer | asked for spatial_dependence; it gives error_where_missing |
| `variogram` | `sla_variogram` | `rank_histogram` | wrong_answer | asked for spatial_dependence; it gives rank_of_truth_uniform |
| `variogram` | `sla_variogram` | `rbig_mutual_information` | wrong_answer | asked for spatial_dependence; it gives information_between_blocks |
| `variogram` | `sla_variogram` | `rbig_total_correlation` | wrong_answer | asked for spatial_dependence; it gives information_shared_by_features |
| `variogram` | `sla_variogram` | `running_statistics` | wrong_answer | asked for spatial_dependence; it gives mean_and_variance_so_far, usual_level_and_spread |
| `variogram` | `sla_variogram` | `sample_mean_covariance` | wrong_answer | asked for spatial_dependence; it gives sample_statistics, invertible_covariance |
| `variogram` | `sla_variogram` | `shrinkage_covariance` | wrong_answer | asked for spatial_dependence; it gives invertible_covariance |
| `variogram` | `sla_variogram` | `split_conformal_interval` | wrong_answer | asked for spatial_dependence; it gives calibrated_interval |
| `variogram` | `sla_variogram` | `thinned_marked_point_process` | wrong_answer | asked for spatial_dependence; it gives best_estimate, calibrated_interval |
:::

(sentence-smooth-a-fast-thermistor)=
## Smooth a fast thermistor

> From a thermistor read 100 times a second for 40 seconds, whose noise is twice the temperature's own spread, estimate the temperature at every reading and give the error variance there.

```{include} parses/smooth_a_fast_thermistor.md
```

**The chosen plan.** `kalman_smoother`: 8e-05 s, 192 000 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, fast_thermistor_v1 (referee rung): largest gap to the exact variance 1.6e-14 (baseline), 4.5e-13 (precise_readings)

1 more plan is feasible.

**Set aside by the parse:** `sensor_lag`, `conductivity_mismatch`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `smooth` | `estimate_thermistor_temperature` | `kalman_smoother` | admitted |  |
| `smooth` | `estimate_thermistor_temperature` | `continuous_time_smoother` | admitted |  |
| `smooth` | `estimate_thermistor_temperature` | `cubic_spline_interpolation` | wrong_answer | asked for calibrated_interval; it gives smooth_through_every_value |
| `smooth` | `estimate_thermistor_temperature` | `eof_reconstruction` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `smooth` | `estimate_thermistor_temperature` | `inverse_distance_weighting` | wrong_answer | asked for calibrated_interval; it gives weighted_average |
| `smooth` | `estimate_thermistor_temperature` | `learned_interpolator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `smooth` | `estimate_thermistor_temperature` | `linear_interpolation` | wrong_answer | asked for calibrated_interval; it gives between_neighbours |
| `smooth` | `estimate_thermistor_temperature` | `local_optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `smooth` | `estimate_thermistor_temperature` | `optimal_interpolation` | unbound | no binding from the clause's nouns to its contract |
| `smooth` | `estimate_thermistor_temperature` | `sine_activated_neural_field` | wrong_answer | asked for calibrated_interval; it gives field_with_smooth_derivatives |
| `smooth` | `estimate_thermistor_temperature` | `sparse_precision_mapping` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-smooth-an-sst-map)=
## Smooth an sst map

> Smooth a 4000 by 4000 sea surface temperature map with a Gaussian kernel 51 cells wide, the same everywhere.

```{include} parses/smooth_an_sst_map.md
```

**The chosen plan.** `fft_convolution`: 0.532 s, 3.878·10⁸ bytes at most, a relative error of 0.

Beside it, as selection reports them:

- time of fft_convolution used beyond the sizes timed: P = 1.6·10⁷ (timed up to 4·10⁶, 4×)
- memory of fft_convolution used beyond the sizes timed: P = 1.6·10⁷ (timed up to 4·10⁶, 4×)

1 more plan is feasible.

**Set aside by the parse:** `land_cells_in_the_kernel`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `smooth` | `smooth_sst_map` | `fft_convolution` | admitted |  |
| `smooth` | `smooth_sst_map` | `convolution` | admitted |  |
| `smooth` | `smooth_sst_map` | `backward_footprint` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `smooth` | `smooth_sst_map` | `footprint_emulator` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `smooth` | `smooth_sst_map` | `green_function_superposition` | wrong_answer | asked for same_weights_everywhere; it gives sum_of_unit_responses |
| `smooth` | `smooth_sst_map` | `perturbation_jacobian` | wrong_answer | asked for same_weights_everywhere; it gives linear_response_matrix |
| `smooth` | `smooth_sst_map` | `sparse_matvec` | wrong_answer | asked for same_weights_everywhere; it gives exact_product |
| `smooth` | `smooth_sst_map` | `whiskbroom_pixel_growth` | wrong_answer | asked for same_weights_everywhere; it gives smallest_resolved_scale |
:::

(sentence-spread-of-an-ssh-ensemble)=
## Spread of an ssh ensemble

> Does our 50-member SSH forecast spread as much as its mean errs against the next day's analysis, over the whole basin?

```{include} parses/spread_of_an_ssh_ensemble.md
```

**The chosen plan.** `spread_skill_ratio`: 0.05 s, 4·10⁸ bytes at most, a relative error of 0.

**Set aside by the parse:** `where_it_is_too_narrow`, `analysis_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spread_over_error` | `check_ssh_ensemble_spread` | `spread_skill_ratio` | admitted |  |
| `spread_over_error` | `check_ssh_ensemble_spread` | `arrhenius_rate` | wrong_answer | asked for spread_matches_error; it gives rate_constant_at_a_temperature |
| `spread_over_error` | `check_ssh_ensemble_spread` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for spread_matches_error; it gives carbon_leaving_the_lit_column |
| `spread_over_error` | `check_ssh_ensemble_spread` | `continuous_ranked_probability_score` | wrong_answer | asked for spread_matches_error; it gives proper_score |
| `spread_over_error` | `check_ssh_ensemble_spread` | `depth_integrated_production` | wrong_answer | asked for spread_matches_error; it gives carbon_fixed_in_the_column |
| `spread_over_error` | `check_ssh_ensemble_spread` | `elementwise_difference` | wrong_answer | asked for spread_matches_error; it gives difference |
| `spread_over_error` | `check_ssh_ensemble_spread` | `elementwise_ratio` | wrong_answer | asked for spread_matches_error; it gives ratio |
| `spread_over_error` | `check_ssh_ensemble_spread` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for spread_matches_error; it gives gas_a_buried_stock_gives_off |
| `spread_over_error` | `check_ssh_ensemble_spread` | `front_displacement` | wrong_answer | asked for spread_matches_error; it gives distance_out_of_place |
| `spread_over_error` | `check_ssh_ensemble_spread` | `gas_transfer_with_the_wind` | wrong_answer | asked for spread_matches_error; it gives carbon_crossing_the_surface |
| `spread_over_error` | `check_ssh_ensemble_spread` | `geodesic_distance` | wrong_answer | asked for spread_matches_error; it gives shortest_path_on_the_ellipsoid |
| `spread_over_error` | `check_ssh_ensemble_spread` | `methane_from_a_wetland` | wrong_answer | asked for spread_matches_error; it gives gas_flooded_ground_gives_off |
| `spread_over_error` | `check_ssh_ensemble_spread` | `methane_from_flooded_rice_fields` | wrong_answer | asked for spread_matches_error; it gives gas_a_flooded_field_gives_off |
| `spread_over_error` | `check_ssh_ensemble_spread` | `methane_from_what_a_herd_eats` | wrong_answer | asked for spread_matches_error; it gives gas_a_herd_gives_off |
| `spread_over_error` | `check_ssh_ensemble_spread` | `mineral_saturation_state` | wrong_answer | asked for spread_matches_error; it gives saturation_with_a_mineral |
| `spread_over_error` | `check_ssh_ensemble_spread` | `mse_skill_score` | wrong_answer | asked for spread_matches_error; it gives beats_reference |
| `spread_over_error` | `check_ssh_ensemble_spread` | `sharpness_ratio` | wrong_answer | asked for spread_matches_error; it gives share_of_the_true_slope |
| `spread_over_error` | `check_ssh_ensemble_spread` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for spread_matches_error; it gives carbon_reaching_a_depth |
| `spread_over_error` | `check_ssh_ensemble_spread` | `structural_similarity_index` | wrong_answer | asked for spread_matches_error; it gives pattern_similarity |
:::

(sentence-sst-from-iasi-with-input-noise)=
## Sst from iasi with input noise

> Retrieve the SST at every pixel of a new IASI granule from its principal components, learning from two thousand match-ups with buoys, with error bars that carry the instrument noise we already know.

```{include} parses/sst_from_iasi_with_input_noise.md
```

**The chosen plan.** `error_propagated_gaussian_process`: 412 s, 1.632·10⁹ bytes at most, an error that depends on the data.

**Set aside by the parse:** `cloud_screening`, `channel_selection`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `error_propagated_gaussian_process` | admitted |  |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `binned_detection_fraction` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `difference_in_differences` | wrong_answer | asked for calibrated_interval; it gives effect_against_a_comparison_group |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `expectation_propagation` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `gaussian_process_regression` | wrong_answer | needs input_noise_negligible = True; declared False |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `laplace_latent_field` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `logistic_regression` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `multilayer_perceptron_regression` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `ordinary_least_squares` | undetermined | needs independent_errors, which the sentence does not declare |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `population_prior_fit` | wrong_answer | asked for calibrated_interval; it gives penalised_least_squares |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `residual_block_bootstrap` | unbound | no binding from the clause's nouns to its contract |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `stochastic_gradient_descent` | wrong_answer | asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit |
| `propagate_the_input_noise` | `retrieve_sst_with_input_noise` | `two_state_markov_chain` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
:::

(sentence-sst-patterns-of-a-reconstruction)=
## Sst patterns of a reconstruction

> For each day of a year, say how alike in pattern our learned SST reconstruction and the satellite map are, fronts and eddies included, and not only how close they are cell by cell.

```{include} parses/sst_patterns_of_a_reconstruction.md
```

**The chosen plan.** `structural_similarity_index`: 17.9 s, 8·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `pointwise_error`, `cloudy_cells`, `units_of_the_difference`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `structural_similarity` | `compare_sst_patterns` | `structural_similarity_index` | admitted |  |
| `structural_similarity` | `compare_sst_patterns` | `arrhenius_rate` | wrong_answer | asked for pattern_similarity; it gives rate_constant_at_a_temperature |
| `structural_similarity` | `compare_sst_patterns` | `carbon_sinking_out_of_the_lit_column` | wrong_answer | asked for pattern_similarity; it gives carbon_leaving_the_lit_column |
| `structural_similarity` | `compare_sst_patterns` | `continuous_ranked_probability_score` | wrong_answer | asked for pattern_similarity; it gives proper_score |
| `structural_similarity` | `compare_sst_patterns` | `depth_integrated_production` | wrong_answer | asked for pattern_similarity; it gives carbon_fixed_in_the_column |
| `structural_similarity` | `compare_sst_patterns` | `elementwise_difference` | wrong_answer | asked for pattern_similarity; it gives difference |
| `structural_similarity` | `compare_sst_patterns` | `elementwise_ratio` | wrong_answer | asked for pattern_similarity; it gives ratio |
| `structural_similarity` | `compare_sst_patterns` | `first_order_decay_of_a_buried_stock` | wrong_answer | asked for pattern_similarity; it gives gas_a_buried_stock_gives_off |
| `structural_similarity` | `compare_sst_patterns` | `front_displacement` | wrong_answer | asked for pattern_similarity; it gives distance_out_of_place |
| `structural_similarity` | `compare_sst_patterns` | `gas_transfer_with_the_wind` | wrong_answer | asked for pattern_similarity; it gives carbon_crossing_the_surface |
| `structural_similarity` | `compare_sst_patterns` | `geodesic_distance` | wrong_answer | asked for pattern_similarity; it gives shortest_path_on_the_ellipsoid |
| `structural_similarity` | `compare_sst_patterns` | `methane_from_a_wetland` | wrong_answer | asked for pattern_similarity; it gives gas_flooded_ground_gives_off |
| `structural_similarity` | `compare_sst_patterns` | `methane_from_flooded_rice_fields` | wrong_answer | asked for pattern_similarity; it gives gas_a_flooded_field_gives_off |
| `structural_similarity` | `compare_sst_patterns` | `methane_from_what_a_herd_eats` | wrong_answer | asked for pattern_similarity; it gives gas_a_herd_gives_off |
| `structural_similarity` | `compare_sst_patterns` | `mineral_saturation_state` | wrong_answer | asked for pattern_similarity; it gives saturation_with_a_mineral |
| `structural_similarity` | `compare_sst_patterns` | `mse_skill_score` | wrong_answer | asked for pattern_similarity; it gives beats_reference |
| `structural_similarity` | `compare_sst_patterns` | `sharpness_ratio` | wrong_answer | asked for pattern_similarity; it gives share_of_the_true_slope |
| `structural_similarity` | `compare_sst_patterns` | `sinking_carbon_left_at_a_depth` | wrong_answer | asked for pattern_similarity; it gives carbon_reaching_a_depth |
| `structural_similarity` | `compare_sst_patterns` | `spread_skill_ratio` | wrong_answer | asked for pattern_similarity; it gives spread_matches_error |
:::

(sentence-step-qg-model-ten-days)=
## Step qg model ten days

> Advance a quasi-geostrophic model of the Gulf Stream ten days in steps of five minutes, inside the explicit limit, to within 1 % of a converged run.

```{include} parses/step_qg_model_ten_days.md
```

**The chosen plan.** `runge_kutta_step`: 151 s, 2.621·10⁶ bytes at most, a relative error of 6.25e-06.

**Set aside by the parse:** `boundary_forcing`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `step` | `step_qg_ten_days` | `explicit_euler_step` | admitted |  |
| `step` | `step_qg_ten_days` | `implicit_euler_step` | admitted |  |
| `step` | `step_qg_ten_days` | `runge_kutta_step` | admitted |  |
| `step` | `step_qg_ten_days` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `step` | `step_qg_ten_days` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `step` | `step_qg_ten_days` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_qg_ten_days` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `step` | `step_qg_ten_days` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_qg_ten_days` | `parallel_newton_integration` | undetermined | needs nearby_trajectories_converge, which the sentence does not declare |
| `step` | `step_qg_ten_days` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `step` | `step_qg_ten_days` | `semi_lagrangian_advection` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_qg_ten_days` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-stratification-under-a-float)=
## Stratification under a float

> From an Argo float's density at its 60 levels, say how strongly the column resists vertical stirring at each level, and where it is unstable.

```{include} parses/stratification_under_a_float.md
```

**The chosen plan.** `buoyancy_frequency_squared`: 6e-08 s, 480 bytes at most, an error that depends on the data.

**Set aside by the parse:** `compressibility`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `buoyancy_frequency` | `stratification_of_a_column` | `buoyancy_frequency_squared` | admitted |  |
| `buoyancy_frequency` | `stratification_of_a_column` | `blended_beta_plane_geostrophy` | wrong_answer | asked for stratification; it gives calibrated_interval |
| `buoyancy_frequency` | `stratification_of_a_column` | `f_plane_geostrophy` | wrong_answer | asked for stratification; it gives calibrated_interval |
| `buoyancy_frequency` | `stratification_of_a_column` | `finite_difference_derivative` | wrong_answer | asked for stratification; it gives second_order_in_the_spacing, derivative |
| `buoyancy_frequency` | `stratification_of_a_column` | `finite_time_lyapunov_exponent` | wrong_answer | asked for stratification; it gives stretching |
| `buoyancy_frequency` | `stratification_of_a_column` | `flux_divergence` | wrong_answer | asked for stratification; it gives conserves_the_total |
| `buoyancy_frequency` | `stratification_of_a_column` | `implicit_differentiation` | wrong_answer | asked for stratification; it gives gradient_through_a_minimiser |
| `buoyancy_frequency` | `stratification_of_a_column` | `spectral_derivative` | wrong_answer | asked for stratification; it gives exact_for_resolved_waves, derivative |
| `buoyancy_frequency` | `stratification_of_a_column` | `unrolled_differentiation` | wrong_answer | asked for stratification; it gives gradient_through_a_minimiser |
:::

(sentence-streamfunction-from-vorticity)=
## Streamfunction from vorticity

> From the relative vorticity of a basin's surface flow on 1000 by 1000 cells, give the streamfunction whose Laplacian it is, zero on the coast.

```{include} parses/streamfunction_from_vorticity.md
```

**The chosen plan.** `conjugate_gradient`: 30 s, 4·10⁷ bytes at most, a relative error of 1e-06.

**Set aside by the parse:** `islands_with_their_own_constant`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `elliptic` | `invert_laplacian_for_streamfunction` | `conjugate_gradient` | admitted |  |
| `elliptic` | `invert_laplacian_for_streamfunction` | `cholesky_solve` | infeasible | declared time 16300000 s is over the budget on its own |
| `elliptic` | `invert_laplacian_for_streamfunction` | `carbonate_system_from_alkalinity` | wrong_answer | asked for solves_a_positive_definite_system; it gives acidity_of_the_water, partial_pressure_in_the_water |
| `elliptic` | `invert_laplacian_for_streamfunction` | `pressure_from_carbon_and_acidity` | wrong_answer | asked for solves_a_positive_definite_system; it gives partial_pressure_in_the_water |
| `elliptic` | `invert_laplacian_for_streamfunction` | `radiative_equilibrium_temperature` | wrong_answer | asked for solves_a_positive_definite_system; it gives temperature_of_a_black_body |
| `elliptic` | `invert_laplacian_for_streamfunction` | `tikhonov_regularisation` | wrong_answer | asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares |
| `elliptic` | `invert_laplacian_for_streamfunction` | `truncated_svd_solve` | wrong_answer | asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares |
:::

(sentence-stretching-across-the-gulf-stream)=
## Stretching across the gulf stream

> At 10 000 points across the Gulf Stream, say how fast water released side by side separates over a week of the surface currents from altimetry, to find the fronts that steer it.

```{include} parses/stretching_across_the_gulf_stream.md
```

**The chosen plan.** `finite_time_lyapunov_exponent`: 0.0672 s, 80 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `ageostrophic_and_wind_driven_currents`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `ftle` | `stretching_of_surface_currents` | `finite_time_lyapunov_exponent` | admitted |  |
| `ftle` | `stretching_of_surface_currents` | `blended_beta_plane_geostrophy` | wrong_answer | asked for stretching; it gives calibrated_interval |
| `ftle` | `stretching_of_surface_currents` | `buoyancy_frequency_squared` | wrong_answer | asked for stretching; it gives stratification |
| `ftle` | `stretching_of_surface_currents` | `f_plane_geostrophy` | wrong_answer | asked for stretching; it gives calibrated_interval |
| `ftle` | `stretching_of_surface_currents` | `finite_difference_derivative` | wrong_answer | asked for stretching; it gives second_order_in_the_spacing, derivative |
| `ftle` | `stretching_of_surface_currents` | `flux_divergence` | wrong_answer | asked for stretching; it gives conserves_the_total |
| `ftle` | `stretching_of_surface_currents` | `implicit_differentiation` | wrong_answer | asked for stretching; it gives gradient_through_a_minimiser |
| `ftle` | `stretching_of_surface_currents` | `spectral_derivative` | wrong_answer | asked for stretching; it gives exact_for_resolved_waves, derivative |
| `ftle` | `stretching_of_surface_currents` | `unrolled_differentiation` | wrong_answer | asked for stretching; it gives gradient_through_a_minimiser |
:::

(sentence-temperature-carried-for-three-days)=
## Temperature carried for three days

> Carry today's map of sea surface temperature in a box of the Gulf Stream with the currents from altimetry, and give the map three days later, in steps of six hours.

```{include} parses/temperature_carried_for_three_days.md
```

**The chosen plan.** `semi_lagrangian_advection`: 0.00142 s, 91 400 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- bench, temperature_carried_three_days_v1 (real truth rung): skill -1.15 (baseline), -1.49 (along_the_front), -1.46 (against_a_fading_departure), -1.06 (only_the_departure_moved), -3.87 (one_long_step), -1.27 (hourly_steps), -0.63 (the_mean_current_alone), -1.56 (ten_days_ahead), -1.08 (the_height_of_each_day), -1.30 (currents_reversed), 0.06 (a_share_of_the_move), 0.03 (a_share_of_the_reversed_move), -0.25 (satellite_readings)
- time of semi_lagrangian_advection used beyond the sizes timed: P = 1 600 (timed down to 100 000, 62×), T = 12 (timed up to 5, 2.4×)
- memory of semi_lagrangian_advection used beyond the sizes timed: P = 1 600 (timed down to 100 000, 62×)

1 more plan is feasible.

**Set aside by the parse:** `mixing_and_air_sea_flux`, `wind_driven_current`, `water_entering_the_box`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `carry` | `carry_sst_three_days` | `semi_lagrangian_advection` | admitted |  |
| `carry` | `carry_sst_three_days` | `implicit_euler_step` | admitted |  |
| `carry` | `carry_sst_three_days` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `carry` | `carry_sst_three_days` | `explicit_euler_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `carry` | `carry_sst_three_days` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `carry` | `carry_sst_three_days` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `carry` | `carry_sst_three_days` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `carry` | `carry_sst_three_days` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `carry` | `carry_sst_three_days` | `parallel_newton_integration` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `carry` | `carry_sst_three_days` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `carry` | `carry_sst_three_days` | `runge_kutta_step` | wrong_answer | needs step_within_stability_limit = True; declared False |
| `carry` | `carry_sst_three_days` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-tracer-gradient-spectrally)=
## Tracer gradient spectrally

> On the model's doubly periodic channel of 256 by 256 cells, give the eastward derivative of a tracer whose shortest waves span eight cells, to within 5 %.

```{include} parses/tracer_gradient_spectrally.md
```

**The chosen plan.** `spectral_derivative`: 0.00262 s, 2.359·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `waves_shorter_than_two_cells`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `spectral` | `tracer_gradient_on_periodic_channel` | `finite_difference_derivative` | admitted |  |
| `spectral` | `tracer_gradient_on_periodic_channel` | `spectral_derivative` | admitted |  |
| `spectral` | `tracer_gradient_on_periodic_channel` | `blended_beta_plane_geostrophy` | wrong_answer | asked for derivative; it gives calibrated_interval |
| `spectral` | `tracer_gradient_on_periodic_channel` | `buoyancy_frequency_squared` | wrong_answer | asked for derivative; it gives stratification |
| `spectral` | `tracer_gradient_on_periodic_channel` | `f_plane_geostrophy` | wrong_answer | asked for derivative; it gives calibrated_interval |
| `spectral` | `tracer_gradient_on_periodic_channel` | `finite_time_lyapunov_exponent` | wrong_answer | asked for derivative; it gives stretching |
| `spectral` | `tracer_gradient_on_periodic_channel` | `flux_divergence` | wrong_answer | asked for derivative; it gives conserves_the_total |
| `spectral` | `tracer_gradient_on_periodic_channel` | `implicit_differentiation` | wrong_answer | asked for derivative; it gives gradient_through_a_minimiser |
| `spectral` | `tracer_gradient_on_periodic_channel` | `unrolled_differentiation` | wrong_answer | asked for derivative; it gives gradient_through_a_minimiser |
:::

(sentence-track-ocean-eddies)=
## Track ocean eddies

> From a year of daily sea level anomaly maps, find every mesoscale eddy: when it was first seen, how long it lived, how large it grew and its peak anomaly, whose sign is its polarity.

```{include} parses/track_ocean_eddies.md
```

**The chosen plan.** `exceeds_reference` → `connected_components` → `overlap_tracking` → `region_summary`: 0.444 s, 2.834·10⁸ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- memory of overlap_tracking used beyond the sizes timed: T = 365 (timed up to 30, 12×)

1 more plan is feasible.

**Set aside by the parse:** `centroid_path`, `eddy_shape`, `submesoscale_eddies`.

**Read more:** [Ocean events: find, pair and score eddies](https://jejjohnson.github.io/geotoolz/ocean-events/).

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `mark_label_link_summarise` | `mark_eddy_cells` | `exceeds_reference` | admitted |  |
| `mark_label_link_summarise` | `mark_eddy_cells` | `global_mixture` | wrong_answer | asked for one_label; it gives probability |
| `mark_label_link_summarise` | `mark_eddy_cells` | `learned_segmentation` | undetermined | needs trained_model_available, which the sentence does not declare |
| `mark_label_link_summarise` | `mark_eddy_cells` | `split_based_mixture` | wrong_answer | asked for one_label; it gives probability |
| `mark_label_link_summarise` | `mark_eddy_cells` | `threshold_mask` | unbound | no binding from the clause's nouns to its contract |
| `mark_label_link_summarise` | `label_eddies_each_day` | `connected_components` | admitted |  |
| `mark_label_link_summarise` | `label_eddies_each_day` | `breadth_first_search` | wrong_answer | asked for one_group_per_connected_region; it gives by_hops_from_start |
| `mark_label_link_summarise` | `label_eddies_each_day` | `depth_first_search` | wrong_answer | asked for one_group_per_connected_region; it gives by_discovery |
| `mark_label_link_summarise` | `label_eddies_each_day` | `dijkstra_shortest_path` | wrong_answer | asked for one_group_per_connected_region; it gives cheapest_path_cost |
| `mark_label_link_summarise` | `label_eddies_each_day` | `distance_transform` | wrong_answer | asked for one_group_per_connected_region; it gives distance_to_nearest |
| `mark_label_link_summarise` | `label_eddies_each_day` | `incremental_recompute` | wrong_answer | asked for one_group_per_connected_region; it gives downstream_of_a_change |
| `mark_label_link_summarise` | `link_eddies_in_time` | `overlap_tracking` | admitted |  |
| `mark_label_link_summarise` | `link_eddies_in_time` | `nearest_centroid_tracking` | admitted |  |
| `mark_label_link_summarise` | `link_eddies_in_time` | `as_of_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives latest_at_or_before |
| `mark_label_link_summarise` | `link_eddies_in_time` | `ball_tree_radius_query` | wrong_answer | asked for same_label_for_the_same_feature; it gives within_radius |
| `mark_label_link_summarise` | `link_eddies_in_time` | `binary_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives insertion_position |
| `mark_label_link_summarise` | `link_eddies_in_time` | `containment_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
| `mark_label_link_summarise` | `link_eddies_in_time` | `content_addressed_cache` | wrong_answer | asked for same_label_for_the_same_feature; it gives same_inputs_same_result |
| `mark_label_link_summarise` | `link_eddies_in_time` | `dynamic_time_warping` | wrong_answer | asked for same_label_for_the_same_feature; it gives least_total_difference |
| `mark_label_link_summarise` | `link_eddies_in_time` | `grid_index_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives within_radius |
| `mark_label_link_summarise` | `link_eddies_in_time` | `hash_lookup` | wrong_answer | asked for same_label_for_the_same_feature; it gives exact_key_match |
| `mark_label_link_summarise` | `link_eddies_in_time` | `interval_tree_query` | wrong_answer | asked for same_label_for_the_same_feature; it gives overlaps_the_query |
| `mark_label_link_summarise` | `link_eddies_in_time` | `kd_tree_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives nearest_stored_point |
| `mark_label_link_summarise` | `link_eddies_in_time` | `nearest_neighbour_match` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
| `mark_label_link_summarise` | `link_eddies_in_time` | `predecessor_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives latest_at_or_before |
| `mark_label_link_summarise` | `link_eddies_in_time` | `r_tree_search` | wrong_answer | asked for same_label_for_the_same_feature; it gives overlaps_the_query |
| `mark_label_link_summarise` | `link_eddies_in_time` | `recompute_on_request` | wrong_answer | asked for same_label_for_the_same_feature; it gives same_inputs_same_result |
| `mark_label_link_summarise` | `link_eddies_in_time` | `sort_merge_join` | wrong_answer | asked for same_label_for_the_same_feature; it gives exact_key_match |
| `mark_label_link_summarise` | `link_eddies_in_time` | `upwind_weighted_match` | wrong_answer | asked for same_label_for_the_same_feature; it gives one_partner_or_none |
| `mark_label_link_summarise` | `summarise_eddy` | `region_summary` | admitted |  |
| `mark_label_link_summarise` | `summarise_eddy` | `count_distinct_sketch` | wrong_answer | asked for records_with_attributes; it gives approximate_count |
| `mark_label_link_summarise` | `summarise_eddy` | `distributed_mean` | wrong_answer | asked for records_with_attributes; it gives mean_of_a_sample |
| `mark_label_link_summarise` | `summarise_eddy` | `exact_distinct_count` | wrong_answer | asked for records_with_attributes; it gives approximate_count, exact_count |
| `mark_label_link_summarise` | `summarise_eddy` | `group_by_aggregate` | wrong_answer | asked for records_with_attributes; it gives one_value_per_group |
| `mark_label_link_summarise` | `summarise_eddy` | `histogram` | wrong_answer | asked for records_with_attributes; it gives exact_count |
| `mark_label_link_summarise` | `summarise_eddy` | `map_reduce` | wrong_answer | asked for records_with_attributes; it gives same_in_any_order |
| `mark_label_link_summarise` | `summarise_eddy` | `prefix_sum` | wrong_answer | asked for records_with_attributes; it gives total_so_far |
| `mark_label_link_summarise` | `summarise_eddy` | `running_window_by_prefix_sums` | wrong_answer | asked for records_with_attributes; it gives one_value_per_row |
| `mark_label_link_summarise` | `summarise_eddy` | `sample_maximum` | wrong_answer | asked for records_with_attributes; it gives extreme_of_a_sample |
| `mark_label_link_summarise` | `summarise_eddy` | `sample_mean` | wrong_answer | asked for records_with_attributes; it gives mean_of_a_sample |
| `mark_label_link_summarise` | `summarise_eddy` | `stitch_patches` | wrong_answer | asked for records_with_attributes; it gives weighted_blend |
| `mark_label_link_summarise` | `summarise_eddy` | `window_aggregate` | wrong_answer | asked for records_with_attributes; it gives one_value_per_row |
:::

(sentence-truth-run-of-a-chaotic-model)=
## Truth run of a chaotic model

> Step Lorenz's three-variable convection model through eight time units in steps of 0.005, about seven times as long as an error in it takes to grow threefold, as the truth of an assimilation test, to within a thousandth.

```{include} parses/truth_run_of_a_chaotic_model.md
```

**The chosen plan.** `runge_kutta_step`: 7.68e-05 s, 120 bytes at most, a relative error of 6.25e-10.

Beside it, as selection reports them:

- bench, chaotic_trajectory_v1 (referee rung): error at the end of the run 3.2e-05 (baseline), 0.0014 (twice_the_step)


**Set aside by the parse:** `model_error`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `step` | `step_convection_model` | `explicit_euler_step` | admitted |  |
| `step` | `step_convection_model` | `runge_kutta_step` | admitted |  |
| `step` | `step_convection_model` | `euler_maruyama_step` | wrong_answer | asked for state_after_the_steps; it gives one_draw_of_the_path |
| `step` | `step_convection_model` | `fourier_neural_operator` | undetermined | needs trained_model_available, which the sentence does not declare |
| `step` | `step_convection_model` | `implicit_euler_step` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_convection_model` | `lie_trotter_step` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_convection_model` | `linear_inverse_model` | wrong_answer | asked for state_after_the_steps; it gives state_at_lead |
| `step` | `step_convection_model` | `operator_splitting_step` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_convection_model` | `parallel_newton_integration` | wrong_answer | needs nearby_trajectories_converge = True; declared False |
| `step` | `step_convection_model` | `particle_advection` | wrong_answer | asked for state_after_the_steps; it gives path_of_each_parcel |
| `step` | `step_convection_model` | `semi_lagrangian_advection` | unbound | no binding from the clause's nouns to its contract |
| `step` | `step_convection_model` | `two_step_decay_chain` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-tune-an-analysis-by-its-hypergradient)=
## Tune an analysis by its hypergradient

> Give how the error of a 3D-Var analysis of sea level on ten million cells, measured at held-out tracks, changes with its background error scale and correlation length.

```{include} parses/tune_an_analysis_by_its_hypergradient.md
```

**The chosen plan.** `implicit_differentiation`: 500 s, 3.2·10⁸ bytes at most, an error that depends on the data.

**Set aside by the parse:** `held_out_tracks_near_the_assimilated_ones`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `hypergradient` | `hypergradient_of_the_analysis` | `implicit_differentiation` | admitted |  |
| `hypergradient` | `hypergradient_of_the_analysis` | `unrolled_differentiation` | infeasible | declared memory 40.0 GB is over the platform |
| `hypergradient` | `hypergradient_of_the_analysis` | `blended_beta_plane_geostrophy` | wrong_answer | asked for gradient_through_a_minimiser; it gives calibrated_interval |
| `hypergradient` | `hypergradient_of_the_analysis` | `buoyancy_frequency_squared` | wrong_answer | asked for gradient_through_a_minimiser; it gives stratification |
| `hypergradient` | `hypergradient_of_the_analysis` | `f_plane_geostrophy` | wrong_answer | asked for gradient_through_a_minimiser; it gives calibrated_interval |
| `hypergradient` | `hypergradient_of_the_analysis` | `finite_difference_derivative` | wrong_answer | asked for gradient_through_a_minimiser; it gives second_order_in_the_spacing, derivative |
| `hypergradient` | `hypergradient_of_the_analysis` | `finite_time_lyapunov_exponent` | wrong_answer | asked for gradient_through_a_minimiser; it gives stretching |
| `hypergradient` | `hypergradient_of_the_analysis` | `flux_divergence` | wrong_answer | asked for gradient_through_a_minimiser; it gives conserves_the_total |
| `hypergradient` | `hypergradient_of_the_analysis` | `spectral_derivative` | wrong_answer | asked for gradient_through_a_minimiser; it gives exact_for_resolved_waves, derivative |
:::

(sentence-twin-experiment-for-mapping)=
## Twin experiment for mapping

> Take a month of sea surface height from a high-resolution model as the truth, sample it where the altimeters passed, map it, and give the error of the map in every cell.

```{include} parses/twin_experiment_for_mapping.md
```

**The chosen plan.** `twin_experiment`: 8 s, 960 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `model_world_unlike_the_ocean`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `twin` | `run_mapping_twin` | `twin_experiment` | admitted |  |
| `twin` | `run_mapping_twin` | `grid_convergence_test` | wrong_answer | asked for error_against_a_known_truth; it gives observed_order_matches_the_design |
:::

(sentence-update-todays-sea-level-map)=
## Update todays sea level map

> Update today's forecast of sea level anomaly on 40 000 cells with today's 2000 along- track points, and give each cell's error variance.

```{include} parses/update_todays_sea_level_map.md
```

**The chosen plan.** `kalman_update`: 168 s, 1.482·10¹⁰ bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- memory of kalman_update used beyond the sizes timed: M = 2 000 (timed up to 500, 4×), N = 40 000 (timed up to 4 000, 10×)

1 more plan is feasible.

**Set aside by the parse:** `model_error_growth_since_yesterday`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `update` | `update_sla_with_todays_tracks` | `kalman_update` | admitted |  |
| `update` | `update_sla_with_todays_tracks` | `variational_assimilation_laplace` | admitted |  |
| `update` | `update_sla_with_todays_tracks` | `variational_assimilation` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
:::

(sentence-validate-a-learned-map-on-unseen-regions)=
## Validate a learned map on unseen regions

> Estimate how well a learned map of sea surface height will do on parts of the Gulf Stream it was not trained on, from a million training pairs in ten regions.

```{include} parses/validate_a_learned_map_on_unseen_regions.md
```

**The chosen plan.** `blocked_cross_validation`: 100 s, 8·10⁶ bytes at most, an error that depends on the data.

**Set aside by the parse:** `shift_to_other_ocean_basins`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `blocked` | `score_mapper_on_unseen_regions` | `blocked_cross_validation` | admitted |  |
| `blocked` | `score_mapper_on_unseen_regions` | `cloud_shaped_holdout` | wrong_answer | asked for error_on_unseen_blocks; it gives error_where_missing |
| `blocked` | `score_mapper_on_unseen_regions` | `cohens_kappa` | wrong_answer | asked for error_on_unseen_blocks; it gives agreement_beyond_chance |
| `blocked` | `score_mapper_on_unseen_regions` | `critical_success_index` | wrong_answer | asked for error_on_unseen_blocks; it gives event_detection_skill |
| `blocked` | `score_mapper_on_unseen_regions` | `effective_resolution_from_spectra` | wrong_answer | asked for error_on_unseen_blocks; it gives smallest_resolved_scale |
| `blocked` | `score_mapper_on_unseen_regions` | `empirical_quantile` | wrong_answer | asked for error_on_unseen_blocks; it gives quantile_of_a_sample |
| `blocked` | `score_mapper_on_unseen_regions` | `empirical_variogram` | wrong_answer | asked for error_on_unseen_blocks; it gives spatial_dependence |
| `blocked` | `score_mapper_on_unseen_regions` | `equitable_threat_score` | wrong_answer | asked for error_on_unseen_blocks; it gives event_detection_skill |
| `blocked` | `score_mapper_on_unseen_regions` | `gaussian_mutual_information` | wrong_answer | asked for error_on_unseen_blocks; it gives information_between_blocks |
| `blocked` | `score_mapper_on_unseen_regions` | `gaussian_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mapper_on_unseen_regions` | `histogram_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mapper_on_unseen_regions` | `median_and_mad` | wrong_answer | asked for error_on_unseen_blocks; it gives usual_level_and_spread |
| `blocked` | `score_mapper_on_unseen_regions` | `percent_agreement` | wrong_answer | asked for error_on_unseen_blocks; it gives agreement_beyond_chance |
| `blocked` | `score_mapper_on_unseen_regions` | `periodogram` | wrong_answer | asked for error_on_unseen_blocks; it gives variance |
| `blocked` | `score_mapper_on_unseen_regions` | `persistence_weighted_mean` | wrong_answer | asked for error_on_unseen_blocks; it gives best_estimate |
| `blocked` | `score_mapper_on_unseen_regions` | `random_holdout` | wrong_answer | asked for error_on_unseen_blocks; it gives error_where_missing |
| `blocked` | `score_mapper_on_unseen_regions` | `rank_histogram` | wrong_answer | asked for error_on_unseen_blocks; it gives rank_of_truth_uniform |
| `blocked` | `score_mapper_on_unseen_regions` | `rbig_mutual_information` | wrong_answer | asked for error_on_unseen_blocks; it gives information_between_blocks |
| `blocked` | `score_mapper_on_unseen_regions` | `rbig_total_correlation` | wrong_answer | asked for error_on_unseen_blocks; it gives information_shared_by_features |
| `blocked` | `score_mapper_on_unseen_regions` | `running_statistics` | wrong_answer | asked for error_on_unseen_blocks; it gives mean_and_variance_so_far, usual_level_and_spread |
| `blocked` | `score_mapper_on_unseen_regions` | `sample_mean_covariance` | wrong_answer | asked for error_on_unseen_blocks; it gives sample_statistics, invertible_covariance |
| `blocked` | `score_mapper_on_unseen_regions` | `shrinkage_covariance` | wrong_answer | asked for error_on_unseen_blocks; it gives invertible_covariance |
| `blocked` | `score_mapper_on_unseen_regions` | `split_conformal_interval` | wrong_answer | asked for error_on_unseen_blocks; it gives calibrated_interval |
| `blocked` | `score_mapper_on_unseen_regions` | `thinned_marked_point_process` | wrong_answer | asked for error_on_unseen_blocks; it gives best_estimate, calibrated_interval |
:::

(sentence-verify-qg-order-of-accuracy)=
## Verify qg order of accuracy

> Run the quasi-geostrophic model on four grids, each twice as fine, against an exact Rossby wave, and say whether the error falls with the square of the spacing as the scheme was designed to.

```{include} parses/verify_qg_order_of_accuracy.md
```

**The chosen plan.** `grid_convergence_test`: 0.21 s, 2.097·10⁶ bytes at most, a relative error of 0.

**Set aside by the parse:** `boundaries_and_forcing_the_wave_lacks`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `order` | `check_qg_order` | `grid_convergence_test` | admitted |  |
| `order` | `check_qg_order` | `twin_experiment` | wrong_answer | asked for observed_order_matches_the_design; it gives error_against_a_known_truth |
:::

(sentence-virtual-drifters-in-the-gulf-stream)=
## Virtual drifters in the gulf stream

> Release 10 000 virtual drifters across the Gulf Stream and give each one's position every hour for thirty days, carried by the surface currents from altimetry.

```{include} parses/virtual_drifters_in_the_gulf_stream.md
```

**The chosen plan.** `particle_advection`: 0.288 s, 5.76·10⁷ bytes at most, an error that depends on the data.

**Set aside by the parse:** `ageostrophic_and_wind_driven_currents`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `drift` | `track_virtual_drifters` | `particle_advection` | admitted |  |
| `drift` | `track_virtual_drifters` | `euler_maruyama_step` | wrong_answer | asked for path_of_each_parcel; it gives one_draw_of_the_path |
| `drift` | `track_virtual_drifters` | `explicit_euler_step` | wrong_answer | asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `fourier_neural_operator` | wrong_answer | asked for path_of_each_parcel; it gives state_after_the_steps |
| `drift` | `track_virtual_drifters` | `implicit_euler_step` | wrong_answer | asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `lie_trotter_step` | wrong_answer | asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `linear_inverse_model` | wrong_answer | asked for path_of_each_parcel; it gives state_at_lead |
| `drift` | `track_virtual_drifters` | `operator_splitting_step` | wrong_answer | asked for path_of_each_parcel; it gives second_order_in_the_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `parallel_newton_integration` | wrong_answer | asked for path_of_each_parcel; it gives state_after_the_steps |
| `drift` | `track_virtual_drifters` | `runge_kutta_step` | wrong_answer | asked for path_of_each_parcel; it gives fourth_order_in_the_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `semi_lagrangian_advection` | wrong_answer | asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps |
| `drift` | `track_virtual_drifters` | `two_step_decay_chain` | wrong_answer | asked for path_of_each_parcel; it gives state_after_the_steps |
:::
