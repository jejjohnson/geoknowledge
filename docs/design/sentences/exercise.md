---
title: "A person in training"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "A person in training"
label: "literature-exercise"
description: "The 3 sentences of the exercise application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `exercise`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-much-training-this-week)=
## How much training this week

> Choose how hard this person should train in the coming week, as hard as possible, so that the fatigue they carry into the race eleven days later stays under the one they have raced well with before.

```{include} parses/how_much_training_this_week.md
```

**The chosen plan.** `hardest_week_within_the_fatigue_limit`: 3.56e-05 s, 1 640 bytes at most, a relative error of 9.31e-10.

**Set aside by the parse:** `which_days_are_hard`, `error_of_the_limit`, `sleep_food_and_illness`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `search_the_week` | `choose_the_week_load` | `hardest_week_within_the_fatigue_limit` | admitted |  |
| `search_the_week` | `choose_the_week_load` | `expected_loss_decision` | wrong_answer | asked for most_within_a_limit; it gives least_expected_loss |
| `search_the_week` | `choose_the_week_load` | `fixed_threshold_decision` | wrong_answer | asked for most_within_a_limit; it gives least_expected_loss |
:::

(sentence-how-they-will-do-on-race-day)=
## How they will do on race day

> From this person's training diary for the season and their fitted gains and fading times, give the power they will hold in the time trial on race day.

```{include} parses/how_they_will_do_on_race_day.md
```

**The chosen plan.** `fitness_fatigue_model`: 1.08e-06 s, 1 500 bytes at most, an error that depends on the data.

**Set aside by the parse:** `parameters_not_fitted_here`, `kind_of_training`, `error_of_the_forecast`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `run_the_model` | `power_on_race_day` | `fitness_fatigue_model` | admitted |  |
| `run_the_model` | `power_on_race_day` | `euler_maruyama_step` | wrong_answer | asked for sum_of_unit_responses; it gives one_draw_of_the_path |
| `run_the_model` | `power_on_race_day` | `explicit_euler_step` | wrong_answer | asked for sum_of_unit_responses; it gives first_order_in_the_step, state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `fourier_neural_operator` | wrong_answer | asked for sum_of_unit_responses; it gives state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `implicit_euler_step` | wrong_answer | asked for sum_of_unit_responses; it gives stable_at_any_step, state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `lie_trotter_step` | wrong_answer | asked for sum_of_unit_responses; it gives first_order_in_the_step, state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `linear_inverse_model` | wrong_answer | asked for sum_of_unit_responses; it gives state_at_lead |
| `run_the_model` | `power_on_race_day` | `operator_splitting_step` | wrong_answer | asked for sum_of_unit_responses; it gives second_order_in_the_step, state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `parallel_newton_integration` | wrong_answer | asked for sum_of_unit_responses; it gives state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `particle_advection` | wrong_answer | asked for sum_of_unit_responses; it gives path_of_each_parcel |
| `run_the_model` | `power_on_race_day` | `runge_kutta_step` | wrong_answer | asked for sum_of_unit_responses; it gives fourth_order_in_the_step, state_after_the_steps |
| `run_the_model` | `power_on_race_day` | `semi_lagrangian_advection` | wrong_answer | asked for sum_of_unit_responses; it gives stable_at_any_step, state_after_the_steps |
:::

(sentence-is-this-person-getting-stronger)=
## Is this person getting stronger

> From the dozen time trials this person has done this season, say whether the power they hold is rising, and how far the rise could be from what the tests show.

```{include} parses/is_this_person_getting_stronger.md
```

**The chosen plan.** `residual_block_bootstrap`: 0.000192 s, 32 200 bytes at most, an error that depends on the data.

**Set aside by the parse:** `cause_of_the_rise`, `sleep_food_and_illness`, `conditions_on_the_day`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit_the_line` | `fit_the_power_trend` | `residual_block_bootstrap` | admitted |  |
| `fit_the_line` | `fit_the_power_trend` | `binned_detection_fraction` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `fit_the_line` | `fit_the_power_trend` | `difference_in_differences` | wrong_answer | asked for calibrated_interval; it gives effect_against_a_comparison_group |
| `fit_the_line` | `fit_the_power_trend` | `error_propagated_gaussian_process` | undetermined | needs input_noise_covariance_known, which the sentence does not declare |
| `fit_the_line` | `fit_the_power_trend` | `expectation_propagation` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `fit_the_line` | `fit_the_power_trend` | `gaussian_process_regression` | undetermined | needs input_noise_negligible, which the sentence does not declare |
| `fit_the_line` | `fit_the_power_trend` | `laplace_latent_field` | wrong_answer | asked for calibrated_interval; it gives approximate_posterior |
| `fit_the_line` | `fit_the_power_trend` | `logistic_regression` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
| `fit_the_line` | `fit_the_power_trend` | `multilayer_perceptron_regression` | wrong_answer | asked for calibrated_interval; it gives best_estimate |
| `fit_the_line` | `fit_the_power_trend` | `ordinary_least_squares` | undetermined | needs independent_errors, which the sentence does not declare |
| `fit_the_line` | `fit_the_power_trend` | `population_prior_fit` | wrong_answer | asked for calibrated_interval; it gives penalised_least_squares |
| `fit_the_line` | `fit_the_power_trend` | `stochastic_gradient_descent` | wrong_answer | asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit |
| `fit_the_line` | `fit_the_power_trend` | `two_state_markov_chain` | wrong_answer | asked for calibrated_interval; it gives probability_of_an_outcome |
:::
