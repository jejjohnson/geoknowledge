---
title: "The ice"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "The ice"
label: "literature-ice"
description: "The 3 sentences of the ice application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `ice`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-deep-did-the-ground-thaw-this-summer)=
## How deep did the ground thaw this summer

> Say how far down the thaw reached by each day of this summer, from the temperature at the top of the ground and what the ground is made of.

```{include} parses/how_deep_did_the_ground_thaw_this_summer.md
```

**The chosen plan.** `thaw_depth_from_the_summers_warmth`: 3.65e-07 s, 2 920 bytes at most, a relative error of 0.5.

**Set aside by the parse:** `heat_that_warms_rather_than_melts`, `the_cover_on_top`, `water_content_with_depth`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `front_through_the_season` | `the_front_through_the_season` | `thaw_depth_from_the_summers_warmth` | admitted |  |
| `front_through_the_season` | `the_front_through_the_season` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `front_through_the_season` | `the_front_through_the_season` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `front_through_the_season` | `the_front_through_the_season` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `front_through_the_season` | `the_front_through_the_season` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `front_through_the_season` | `the_front_through_the_season` | `yearly_wave_in_the_ground` | unbound | no binding from the clause's nouns to its contract |
:::

(sentence-how-deep-must-the-piles-go)=
## How deep must the piles go

> Say how deep a pile has to reach to stand in ground whose warmest day of the year is still below freezing, from the average and the swing at the top of the ground.

```{include} parses/how_deep_must_the_piles_go.md
```

**The chosen plan.** `yearly_wave_in_the_ground` → `first_crossing_of_a_level`: 4e-07 s, 1 600 bytes at most, an error that depends on the data.

**Set aside by the parse:** `melting_the_wave_ignores`, `warming_over_the_years`, `grip_below_the_front`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `yearly_wave_in_the_ground` | admitted |  |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `wave_then_cross_in_depth` | `how_close_each_depth_comes_to_thawing` | `thaw_depth_from_the_summers_warmth` | unbound | no binding from the clause's nouns to its contract |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `first_crossing_of_a_level` | admitted |  |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `cusum_change_point` | unbound | no binding from the clause's nouns to its contract |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `wave_then_cross_in_depth` | `depth_the_thawing_stops_at` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::

(sentence-when-will-the-thaw-reach-the-water-main)=
## When will the thaw reach the water main

> Say which day of the year the thaw is expected to reach the water main, from the temperature at the top of the ground and how deep the main is buried.

```{include} parses/when_will_the_thaw_reach_the_water_main.md
```

**The chosen plan.** `thaw_depth_from_the_summers_warmth` → `first_crossing_of_a_level`: 7.3e-07 s, 2 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `heat_from_the_pipe_itself`, `the_trench_backfill`, `spread_of_the_day`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `front_then_cross` | `the_front_through_the_season` | `thaw_depth_from_the_summers_warmth` | admitted |  |
| `front_then_cross` | `the_front_through_the_season` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `front_then_cross` | `the_front_through_the_season` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `front_then_cross` | `the_front_through_the_season` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `front_then_cross` | `the_front_through_the_season` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `front_then_cross` | `the_front_through_the_season` | `yearly_wave_in_the_ground` | unbound | no binding from the clause's nouns to its contract |
| `front_then_cross` | `day_the_front_reaches_the_main` | `first_crossing_of_a_level` | admitted |  |
| `front_then_cross` | `day_the_front_reaches_the_main` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `front_then_cross` | `day_the_front_reaches_the_main` | `cusum_change_point` | unbound | no binding from the clause's nouns to its contract |
| `front_then_cross` | `day_the_front_reaches_the_main` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `front_then_cross` | `day_the_front_reaches_the_main` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `front_then_cross` | `day_the_front_reaches_the_main` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `front_then_cross` | `day_the_front_reaches_the_main` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `front_then_cross` | `day_the_front_reaches_the_main` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `front_then_cross` | `day_the_front_reaches_the_main` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `front_then_cross` | `day_the_front_reaches_the_main` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::
