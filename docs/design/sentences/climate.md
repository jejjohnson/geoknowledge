---
title: "The climate"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "The climate"
label: "literature-climate"
description: "The 3 sentences of the climate application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `climate`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-much-more-carbon-before-one-and-a-half-degrees)=
## How much more carbon before one and a half degrees

> Say how much carbon the air may hold before the warming first passes one and a half degrees, from a path for that carbon, how much heat the planet radiates for each degree it warms and how much heat it takes to warm it.

```{include} parses/how_much_more_carbon_before_one_and_a_half_degrees.md
```

**The chosen plan.** `forcing_from_carbon_dioxide` → `one_box_energy_balance` → `first_crossing_of_a_level`: 2.4e-07 s, 640 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_share_that_stays_in_the_air`, `the_path_as_a_choice`, `one_year_against_a_decade`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `forcing_from_carbon_dioxide` | admitted |  |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `continuous_ranked_probability_score` | wrong_answer | asked for heating_from_a_gas_concentration; it gives proper_score |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `elementwise_difference` | wrong_answer | asked for heating_from_a_gas_concentration; it gives difference |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `elementwise_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives ratio |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `front_displacement` | wrong_answer | asked for heating_from_a_gas_concentration; it gives distance_out_of_place |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `geodesic_distance` | wrong_answer | asked for heating_from_a_gas_concentration; it gives shortest_path_on_the_ellipsoid |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `mse_skill_score` | wrong_answer | asked for heating_from_a_gas_concentration; it gives beats_reference |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `sharpness_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives share_of_the_true_slope |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `spread_skill_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives spread_matches_error |
| `forcing_then_warming_then_cross` | `the_heat_the_carbon_holds_back` | `structural_similarity_index` | wrong_answer | asked for heating_from_a_gas_concentration; it gives pattern_similarity |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `one_box_energy_balance` | admitted |  |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_warming_along_the_path` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `first_crossing_of_a_level` | admitted |  |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `cusum_change_point` | unbound | no binding from the clause's nouns to its contract |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `forcing_then_warming_then_cross` | `the_carbon_it_passes_the_level_at` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::

(sentence-how-much-warming-is-still-in-the-pipeline)=
## How much warming is still in the pipeline

> Say how much warmer it gets over the next decades if the carbon in the air stops rising today, from that carbon, how much heat the planet radiates for each degree it warms and how much heat it takes to warm it.

```{include} parses/how_much_warming_is_still_in_the_pipeline.md
```

**The chosen plan.** `forcing_from_carbon_dioxide` → `one_box_energy_balance`: 1.6e-07 s, 640 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_deep_ocean_behind_the_box`, `the_other_gases_and_the_aerosols`, `spread_of_the_warming`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `forcing_from_carbon_dioxide` | admitted |  |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `continuous_ranked_probability_score` | wrong_answer | asked for heating_from_a_gas_concentration; it gives proper_score |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `elementwise_difference` | wrong_answer | asked for heating_from_a_gas_concentration; it gives difference |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `elementwise_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives ratio |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `front_displacement` | wrong_answer | asked for heating_from_a_gas_concentration; it gives distance_out_of_place |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `geodesic_distance` | wrong_answer | asked for heating_from_a_gas_concentration; it gives shortest_path_on_the_ellipsoid |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `mse_skill_score` | wrong_answer | asked for heating_from_a_gas_concentration; it gives beats_reference |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `sharpness_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives share_of_the_true_slope |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `spread_skill_ratio` | wrong_answer | asked for heating_from_a_gas_concentration; it gives spread_matches_error |
| `forcing_then_warming` | `the_heat_the_carbon_holds_back` | `structural_similarity_index` | wrong_answer | asked for heating_from_a_gas_concentration; it gives pattern_similarity |
| `forcing_then_warming` | `the_warming_along_the_path` | `one_box_energy_balance` | admitted |  |
| `forcing_then_warming` | `the_warming_along_the_path` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `forcing_then_warming` | `the_warming_along_the_path` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `forcing_then_warming` | `the_warming_along_the_path` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `forcing_then_warming` | `the_warming_along_the_path` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `forcing_then_warming` | `the_warming_along_the_path` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
:::

(sentence-how-warm-would-the-planet-be-without-its-air)=
## How warm would the planet be without its air

> Say how warm the planet would be if the heat it takes in from the Sun left again with nothing in the way, from the sunlight arriving and the share the planet reflects.

```{include} parses/how_warm_would_the_planet_be_without_its_air.md
```

**The chosen plan.** `radiative_equilibrium_temperature`: 1e-09 s, 8 bytes at most, a relative error of 0.

**Set aside by the parse:** `the_spread_of_temperature_over_the_globe`, `the_reflectivity_as_an_answer`, `everything_the_air_does`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `bare_planet` | `temperature_of_a_planet_without_its_air` | `radiative_equilibrium_temperature` | admitted |  |
| `bare_planet` | `temperature_of_a_planet_without_its_air` | `cholesky_solve` | wrong_answer | asked for temperature_of_a_black_body; it gives exact_to_rounding, solves_a_positive_definite_system |
| `bare_planet` | `temperature_of_a_planet_without_its_air` | `conjugate_gradient` | wrong_answer | asked for temperature_of_a_black_body; it gives residual_below_tolerance, solves_a_positive_definite_system |
| `bare_planet` | `temperature_of_a_planet_without_its_air` | `tikhonov_regularisation` | wrong_answer | asked for temperature_of_a_black_body; it gives penalised_least_squares, stable_least_squares |
| `bare_planet` | `temperature_of_a_planet_without_its_air` | `truncated_svd_solve` | wrong_answer | asked for temperature_of_a_black_body; it gives least_squares_in_the_kept_directions, stable_least_squares |
:::
