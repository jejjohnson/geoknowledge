---
title: "The solid Earth"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "The solid Earth"
label: "literature-solid_earth"
description: "The 3 sentences of the solid_earth application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `solid_earth`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-much-magma-is-under-the-field)=
## How much magma is under the field

> Say how much magma has come back into the body under the field since it last emptied, from how far the stations above it have risen.

```{include} parses/how_much_magma_is_under_the_field.md
```

**The chosen plan.** `magma_volume_from_uplift`: 4e-08 s, 80 bytes at most, a relative error of 0.

**Set aside by the parse:** `spread_of_the_volume`, `horizontal_motion`, `the_rift_pulling_apart`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `kernel_then_fit` | `volume_from_the_uplift` | `magma_volume_from_uplift` | admitted |  |
| `kernel_then_fit` | `volume_from_the_uplift` | `analytical_bayesian_inversion` | wrong_answer | asked for least_squared_misfit; it gives calibrated_interval |
| `kernel_then_fit` | `volume_from_the_uplift` | `end_member_mixing` | wrong_answer | asked for least_squared_misfit; it gives shares_of_the_sources |
| `kernel_then_fit` | `volume_from_the_uplift` | `mean_delay_shift` | wrong_answer | asked for least_squared_misfit; it gives best_estimate |
| `kernel_then_fit` | `volume_from_the_uplift` | `richardson_lucy_deconvolution` | wrong_answer | asked for least_squared_misfit; it gives best_estimate |
| `kernel_then_fit` | `volume_from_the_uplift` | `steady_mass_balance` | wrong_answer | asked for least_squared_misfit; it gives best_estimate, calibrated_interval |
:::

(sentence-when-will-it-be-ready-to-erupt-again)=
## When will it be ready to erupt again

> Say when the body will hold again the volume the last dikes of this episode began at, if magma keeps arriving as fast as it has been.

```{include} parses/when_will_it_be_ready_to_erupt_again.md
```

**The chosen plan.** `magma_refill_at_a_steady_rate` → `first_crossing_of_a_level`: 2.7e-07 s, 720 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_rate_changes`, `the_level_changes`, `spread_of_the_day`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `refill_then_cross` | `refill_from_here` | `magma_refill_at_a_steady_rate` | admitted |  |
| `refill_then_cross` | `refill_from_here` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `refill_then_cross` | `refill_from_here` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `refill_then_cross` | `refill_from_here` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `refill_then_cross` | `refill_from_here` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `refill_then_cross` | `refill_from_here` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `first_crossing_of_a_level` | admitted |  |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `connected_excess_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `cusum_change_point` | unbound | no binding from the clause's nouns to its contract |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `gain_beyond_spread` | wrong_answer | asked for first_crossing; it gives gain_beyond_its_spread |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `learned_scene_classifier` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `mcnemar_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `peak_exceedance_test` | wrong_answer | asked for first_crossing; it gives false_alarm_rate_at_most |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `residual_structure_test` | wrong_answer | asked for first_crossing; it gives residuals_are_not_noise |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `standard_error_bound_test` | wrong_answer | asked for first_crossing; it gives within_sampling_error |
| `refill_then_cross` | `day_it_reaches_the_eruption_level` | `two_proportion_z_test` | wrong_answer | asked for first_crossing; it gives difference_at_significance |
:::

(sentence-whether-to-empty-the-town)=
## Whether to empty the town

> For each of the next thirty days, decide whether the town above the field is kept empty of people, given the chance that a dike reaches it that day and what each choice costs.

```{include} parses/whether_to_empty_the_town.md
```

**The chosen plan.** `expected_loss_decision`: 6e-08 s, 240 bytes at most, a relative error of 0.

**Set aside by the parse:** `calibration_of_the_chances`, `who_writes_the_table`, `how_bad_it_would_be`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `decide_each_day` | `decide_whether_the_town_stays_empty` | `expected_loss_decision` | admitted |  |
| `decide_each_day` | `decide_whether_the_town_stays_empty` | `fixed_threshold_decision` | wrong_answer | needs losses_symmetric = True; declared False |
:::
