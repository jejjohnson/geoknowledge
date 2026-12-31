---
title: "Water in the ground"
subtitle: "Knowledge base · literature · 4 sentences"
short_title: "Water in the ground"
label: "literature-groundwater"
description: "The 4 sentences of the groundwater application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 4 sentences filed under `groundwater`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-far-will-the-water-table-fall-if-we-pump-this-much)=
## How far will the water table fall if we pump this much

> Say how much water each of the village's wells would stand in while the well field is pumped at a given rate, from a pumping test on the same ground and the height the water table holds out at the edge of the funnel.

```{include} parses/how_far_will_the_water_table_fall_if_we_pump_this_much.md
```

**The chosen plan.** `conductivity_from_a_pumping_test` → `steady_cone_around_a_well`: 5e-09 s, 32 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_edge_of_the_funnel`, `no_rain_inside_it`, `the_village_wells_pump_too`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `test_then_cone` | `how_easily_the_ground_passes_water_here` | `conductivity_from_a_pumping_test` | admitted |  |
| `test_then_cone` | `how_easily_the_ground_passes_water_here` | `band_ratio_index` | wrong_answer | asked for conductivity_of_the_ground; it gives relative_index |
| `test_then_cone` | `how_easily_the_ground_passes_water_here` | `iterative_least_squares` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_cone` | `how_easily_the_ground_passes_water_here` | `linear_amplitude_fit` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_cone` | `how_easily_the_ground_passes_water_here` | `matched_filter` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `steady_cone_around_a_well` | admitted |  |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `euler_maruyama_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives one_draw_of_the_path |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `explicit_euler_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives first_order_in_the_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `fourier_neural_operator` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `implicit_euler_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives stable_at_any_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `lie_trotter_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives first_order_in_the_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `linear_inverse_model` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives state_at_lead |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `operator_splitting_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives second_order_in_the_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `parallel_newton_integration` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `particle_advection` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives path_of_each_parcel |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `runge_kutta_step` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives fourth_order_in_the_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `semi_lagrangian_advection` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives stable_at_any_step, state_after_the_steps |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `spreading_cone_around_a_well` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives fall_of_the_table_as_the_funnel_spreads |
| `test_then_cone` | `where_the_table_would_stand_while_pumping` | `two_step_decay_chain` | wrong_answer | asked for height_of_the_table_at_a_distance; it gives state_after_the_steps |
:::

(sentence-how-much-of-the-river-came-from-the-volcano)=
## How much of the river came from the volcano

> Say what share of this glacial river came from the geothermal springs, from three tracers measured in the river and the same three measured in the meltwater, the spring water and the rain that feed it.

```{include} parses/how_much_of_the_river_came_from_the_volcano.md
```

**The chosen plan.** `end_member_mixing`: 9e-09 s, 72 bytes at most, an error that depends on the data.

**Set aside by the parse:** `a_tracer_that_does_not_survive`, `one_sample_for_each_water`, `a_fourth_water_left_out`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `unmix_the_river` | `what_share_each_water_supplied` | `end_member_mixing` | admitted |  |
| `unmix_the_river` | `what_share_each_water_supplied` | `analytical_bayesian_inversion` | wrong_answer | asked for shares_of_the_sources; it gives calibrated_interval |
| `unmix_the_river` | `what_share_each_water_supplied` | `mean_delay_shift` | wrong_answer | asked for shares_of_the_sources; it gives best_estimate |
| `unmix_the_river` | `what_share_each_water_supplied` | `richardson_lucy_deconvolution` | wrong_answer | asked for shares_of_the_sources; it gives best_estimate |
| `unmix_the_river` | `what_share_each_water_supplied` | `steady_mass_balance` | wrong_answer | asked for shares_of_the_sources; it gives best_estimate, calibrated_interval |
:::

(sentence-how-old-is-the-water-from-this-spring)=
## How old is the water from this spring

> Say how long the water leaving this spring has been underground, from a pumping test on the same ground, the share of the rock that is gaps, and how far and how much lower the spring is than where the rain soaks in.

```{include} parses/how_old_is_the_water_from_this_spring.md
```

**The chosen plan.** `conductivity_from_a_pumping_test` → `travel_time_through_the_pores`: 2e-09 s, 16 bytes at most, an error that depends on the data.

**Set aside by the parse:** `one_path_for_every_parcel`, `the_test_speaks_for_the_whole_hill`, `the_gaps_that_are_joined_up`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `test_then_age` | `how_easily_the_ground_passes_water_here` | `conductivity_from_a_pumping_test` | admitted |  |
| `test_then_age` | `how_easily_the_ground_passes_water_here` | `band_ratio_index` | wrong_answer | asked for conductivity_of_the_ground; it gives relative_index |
| `test_then_age` | `how_easily_the_ground_passes_water_here` | `iterative_least_squares` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_age` | `how_easily_the_ground_passes_water_here` | `linear_amplitude_fit` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_age` | `how_easily_the_ground_passes_water_here` | `matched_filter` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `travel_time_through_the_pores` | admitted |  |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `arrhenius_rate` | wrong_answer | asked for time_water_takes_to_travel; it gives rate_constant_at_a_temperature |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `continuous_ranked_probability_score` | wrong_answer | asked for time_water_takes_to_travel; it gives proper_score |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `elementwise_difference` | wrong_answer | asked for time_water_takes_to_travel; it gives difference |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `elementwise_ratio` | wrong_answer | asked for time_water_takes_to_travel; it gives ratio |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `front_displacement` | wrong_answer | asked for time_water_takes_to_travel; it gives distance_out_of_place |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `geodesic_distance` | wrong_answer | asked for time_water_takes_to_travel; it gives shortest_path_on_the_ellipsoid |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `mineral_saturation_state` | wrong_answer | asked for time_water_takes_to_travel; it gives saturation_with_a_mineral |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `mse_skill_score` | wrong_answer | asked for time_water_takes_to_travel; it gives beats_reference |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `sharpness_ratio` | wrong_answer | asked for time_water_takes_to_travel; it gives share_of_the_true_slope |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `spread_skill_ratio` | wrong_answer | asked for time_water_takes_to_travel; it gives spread_matches_error |
| `test_then_age` | `how_long_the_water_was_on_its_way` | `structural_similarity_index` | wrong_answer | asked for time_water_takes_to_travel; it gives pattern_similarity |
:::

(sentence-when-will-the-village-wells-feel-the-pump)=
## When will the village wells feel the pump

> Say how far the water has fallen in each of the village's wells at each time after the well field is switched on, from a pumping test on the same ground and the share of water that ground gives up.

```{include} parses/when_will_the_village_wells_feel_the_pump.md
```

**The chosen plan.** `conductivity_from_a_pumping_test` → `spreading_cone_around_a_well`: 2.41e-07 s, 1 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_ground_has_an_edge`, `rain_falls_meanwhile`, `the_pores_drip_for_days`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `test_then_spreading_cone` | `how_easily_the_ground_passes_water_here` | `conductivity_from_a_pumping_test` | admitted |  |
| `test_then_spreading_cone` | `how_easily_the_ground_passes_water_here` | `band_ratio_index` | wrong_answer | asked for conductivity_of_the_ground; it gives relative_index |
| `test_then_spreading_cone` | `how_easily_the_ground_passes_water_here` | `iterative_least_squares` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_spreading_cone` | `how_easily_the_ground_passes_water_here` | `linear_amplitude_fit` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_spreading_cone` | `how_easily_the_ground_passes_water_here` | `matched_filter` | wrong_answer | asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `spreading_cone_around_a_well` | admitted |  |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `euler_maruyama_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives one_draw_of_the_path |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `explicit_euler_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives first_order_in_the_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `fourier_neural_operator` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `implicit_euler_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives stable_at_any_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `lie_trotter_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives first_order_in_the_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `linear_inverse_model` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives state_at_lead |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `operator_splitting_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives second_order_in_the_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `parallel_newton_integration` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `particle_advection` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives path_of_each_parcel |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `runge_kutta_step` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives fourth_order_in_the_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `semi_lagrangian_advection` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives stable_at_any_step, state_after_the_steps |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `steady_cone_around_a_well` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives height_of_the_table_at_a_distance |
| `test_then_spreading_cone` | `when_the_funnel_gets_there` | `two_step_decay_chain` | wrong_answer | asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps |
:::
