---
title: "Cooking a joint of meat"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "Cooking a joint of meat"
label: "literature-cooking"
description: "The 3 sentences of the cooking application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `cooking`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-what-is-the-temperature-at-the-centre)=
## What is the temperature at the centre

> Give the temperature at the centre of this piece of food at each minute of the cook, from its size, how fast heat spreads through it, the temperature it went in at and the temperature of the oven.

```{include} parses/what_is_the_temperature_at_the_centre.md
```

**The chosen plan.** `conduction_to_the_centre`: 9.62e-06 s, 3 890 bytes at most, an error that depends on the data.

**Set aside by the parse:** `surface_resistance`, `water_leaving`, `error_of_the_centre`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `run_it` | `centre_over_the_cook` | `conduction_to_the_centre` | admitted |  |
| `run_it` | `centre_over_the_cook` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `run_it` | `centre_over_the_cook` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `run_it` | `centre_over_the_cook` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `run_it` | `centre_over_the_cook` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_it` | `centre_over_the_cook` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
:::

(sentence-when-will-it-be-done)=
## When will it be done

> Say when this piece of food will be done, as the first minute its centre reaches the safe temperature for food of its kind.

```{include} parses/when_will_it_be_done.md
```

**The chosen plan.** `conduction_to_the_centre` → `first_crossing_of_a_level`: 1.01e-05 s, 3 890 bytes at most, an error that depends on the data.

**Set aside by the parse:** `surface_resistance`, `rest_after_the_oven`, `error_of_the_done_time`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `run_then_cross` | `centre_over_the_cook` | `conduction_to_the_centre` | admitted |  |
| `run_then_cross` | `centre_over_the_cook` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `run_then_cross` | `centre_over_the_cook` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `run_then_cross` | `centre_over_the_cook` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `run_then_cross` | `centre_over_the_cook` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_then_cross` | `centre_over_the_cook` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_then_cross` | `first_minute_it_is_safe` | `first_crossing_of_a_level` | admitted |  |
| `run_then_cross` | `first_minute_it_is_safe` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `run_then_cross` | `first_minute_it_is_safe` | `cusum_change_point` | unbound | no binding from the clause's nouns to its contract |
| `run_then_cross` | `first_minute_it_is_safe` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `run_then_cross` | `first_minute_it_is_safe` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `run_then_cross` | `first_minute_it_is_safe` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `run_then_cross` | `first_minute_it_is_safe` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `run_then_cross` | `first_minute_it_is_safe` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `run_then_cross` | `first_minute_it_is_safe` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `run_then_cross` | `first_minute_it_is_safe` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::

(sentence-which-oven-setting-avoids-a-burnt-crust)=
## Which oven setting avoids a burnt crust

> Say how hot to set the oven for this piece of food: the hottest setting whose crust is still not burnt by the time the centre reaches the safe temperature.

```{include} parses/which_oven_setting_avoids_a_burnt_crust.md
```

**The chosen plan.** `hottest_oven_within_the_browning_limit`: 0.000303 s, 3 910 bytes at most, an error that depends on the data.

**Set aside by the parse:** `browning_while_the_surface_warms`, `changing_the_setting_part_way`, `the_recipe_itself`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `search_the_setting` | `choose_the_oven_setting` | `hottest_oven_within_the_browning_limit` | admitted |  |
| `search_the_setting` | `choose_the_oven_setting` | `expected_loss_decision` | wrong_answer | asked for most_within_a_limit; it gives least_expected_loss |
| `search_the_setting` | `choose_the_oven_setting` | `fixed_threshold_decision` | wrong_answer | asked for most_within_a_limit; it gives least_expected_loss |
:::
