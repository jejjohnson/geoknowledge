---
title: "Prices and jobs in one economy"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "Prices and jobs in one economy"
label: "literature-prices_and_jobs"
description: "The 3 sentences of the prices_and_jobs application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `prices_and_jobs`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-many-jobs-did-the-wage-rise-cost)=
## How many jobs did the wage rise cost

> Say what the minimum wage rise cost in jobs, as the change on the side of the state line the law reached less the change across the line over the same months.

```{include} parses/how_many_jobs_did_the_wage_rise_cost.md
```

**The chosen plan.** `difference_in_differences`: 1.44e-06 s, 480 bytes at most, an error that depends on the data.

**Set aside by the parse:** `paths_without_the_change`, `jobs_that_moved_across_the_line`, `counties_move_together`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `two_differences` | `jobs_either_side_of_the_line` | `difference_in_differences` | admitted |  |
| `two_differences` | `jobs_either_side_of_the_line` | `binned_detection_fraction` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
| `two_differences` | `jobs_either_side_of_the_line` | `error_propagated_gaussian_process` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `jobs_either_side_of_the_line` | `expectation_propagation` | wrong_answer | asked for effect_against_a_comparison_group; it gives approximate_posterior |
| `two_differences` | `jobs_either_side_of_the_line` | `gaussian_process_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `jobs_either_side_of_the_line` | `laplace_latent_field` | wrong_answer | asked for effect_against_a_comparison_group; it gives approximate_posterior |
| `two_differences` | `jobs_either_side_of_the_line` | `logistic_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
| `two_differences` | `jobs_either_side_of_the_line` | `multilayer_perceptron_regression` | wrong_answer | asked for effect_against_a_comparison_group; it gives best_estimate |
| `two_differences` | `jobs_either_side_of_the_line` | `ordinary_least_squares` | wrong_answer | asked for effect_against_a_comparison_group; it gives least_squared_misfit, calibrated_interval |
| `two_differences` | `jobs_either_side_of_the_line` | `population_prior_fit` | wrong_answer | asked for effect_against_a_comparison_group; it gives penalised_least_squares |
| `two_differences` | `jobs_either_side_of_the_line` | `residual_block_bootstrap` | wrong_answer | asked for effect_against_a_comparison_group; it gives calibrated_interval |
| `two_differences` | `jobs_either_side_of_the_line` | `stochastic_gradient_descent` | wrong_answer | asked for effect_against_a_comparison_group; it gives low_loss_on_held_out_data, least_squared_misfit |
| `two_differences` | `jobs_either_side_of_the_line` | `two_state_markov_chain` | wrong_answer | asked for effect_against_a_comparison_group; it gives probability_of_an_outcome |
:::

(sentence-what-will-unemployment-be-in-six-months)=
## What will unemployment be in six months

> Say what unemployment and the indicators beside it will be six months from now, from the monthly record up to this month.

```{include} parses/what_will_unemployment_be_in_six_months.md
```

**The chosen plan.** `linear_inverse_model`: 0.00219 s, 605 000 bytes at most, an error that depends on the data.

**Set aside by the parse:** `revised_history`, `relations_that_move`, `the_forecast_changes_the_answer`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `linear_inverse_model` | admitted |  |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `fade_the_patterns_forward` | `the_panel_six_months_out` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
:::

(sentence-where-does-unemployment-stand-now)=
## Where does unemployment stand now

> Say where unemployment stands this month, from the figures that had been published by the day the question is asked, with the revisions that came later left out.

```{include} parses/where_does_unemployment_stand_now.md
```

**The chosen plan.** `as_of_join` → `take_at_positions` → `nowcast_from_a_local_level`: 3.34e-06 s, 8 570 bytes at most, an error that depends on the data.

Beside it, as selection reports them:

- time of as_of_join used beyond the sizes timed: nl = 24 (timed down to 5 000, 210×), nr = 180 (timed down to 8 760, 49×)
- memory of as_of_join used beyond the sizes timed: nl = 24 (timed down to 5 000, 210×), nr = 180 (timed down to 8 760, 49×)


**Set aside by the parse:** `revisions_are_corrections`, `publication_calendar`, `size_of_the_next_revision`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `as_of_join` | admitted |  |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `ball_tree_radius_query` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `binary_search` | wrong_answer | asked for latest_at_or_before; it gives insertion_position |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `containment_join` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `content_addressed_cache` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `dynamic_time_warping` | wrong_answer | asked for latest_at_or_before; it gives least_total_difference |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `grid_index_search` | wrong_answer | asked for latest_at_or_before; it gives within_radius |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `hash_lookup` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `interval_tree_query` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `kd_tree_search` | wrong_answer | asked for latest_at_or_before; it gives nearest_stored_point |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `nearest_centroid_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `nearest_neighbour_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `overlap_tracking` | wrong_answer | asked for latest_at_or_before; it gives same_label_for_the_same_feature |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `predecessor_search` | undetermined | needs sorted_input, which the sentence does not declare |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `r_tree_search` | wrong_answer | asked for latest_at_or_before; it gives overlaps_the_query |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `recompute_on_request` | wrong_answer | asked for latest_at_or_before; it gives same_inputs_same_result |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `sort_merge_join` | wrong_answer | asked for latest_at_or_before; it gives exact_key_match |
| `pick_the_vintage_then_fold_it_in` | `which_reading_was_out_on_the_day` | `upwind_weighted_match` | wrong_answer | asked for latest_at_or_before; it gives one_partner_or_none |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `take_at_positions` | admitted |  |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `bloom_filter_membership` | wrong_answer | asked for one_value_per_row; it gives no_false_negatives |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `deduplicate_by_key` | wrong_answer | asked for one_value_per_row; it gives one_row_per_key |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `distance_anti_join` | wrong_answer | asked for one_value_per_row; it gives none_within_radius |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `exact_membership` | wrong_answer | asked for one_value_per_row; it gives no_false_negatives |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `flag_predicate` | wrong_answer | asked for one_value_per_row; it gives all_that_pass |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `index_range_scan` | wrong_answer | asked for one_value_per_row; it gives key_in_range |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `minimum_run_length` | wrong_answer | asked for one_value_per_row; it gives all_that_pass |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `morphological_opening` | wrong_answer | asked for one_value_per_row; it gives pieces_that_hold_the_shape |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `pruned_scan` | wrong_answer | asked for one_value_per_row; it gives key_in_range |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `range_pruning` | wrong_answer | asked for one_value_per_row; it gives may_hold_a_match |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `reservoir_sampling` | wrong_answer | asked for one_value_per_row; it gives uniform_sample |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `runs_declustering` | wrong_answer | asked for one_value_per_row; it gives one_per_cluster |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `uncertainty_sampling` | wrong_answer | asked for one_value_per_row; it gives most_informative_within_budget |
| `pick_the_vintage_then_fold_it_in` | `take_the_readings_that_were_out` | `visits_that_shrink_the_error` | wrong_answer | asked for one_value_per_row; it gives most_error_removed_by_the_visits |
| `pick_the_vintage_then_fold_it_in` | `fold_the_late_figures_in` | `nowcast_from_a_local_level` | admitted |  |
| `pick_the_vintage_then_fold_it_in` | `fold_the_late_figures_in` | `kalman_update` | unbound | no binding from the clause's nouns to its contract |
| `pick_the_vintage_then_fold_it_in` | `fold_the_late_figures_in` | `variational_assimilation` | wrong_answer | asked for minimum_variance_linear_estimate; it gives best_estimate |
| `pick_the_vintage_then_fold_it_in` | `fold_the_late_figures_in` | `variational_assimilation_laplace` | wrong_answer | asked for minimum_variance_linear_estimate; it gives calibrated_interval |
:::
