---
title: "A drug in the blood"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "A drug in the blood"
label: "literature-drug"
description: "The 3 sentences of the drug application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `drug`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-fast-does-this-person-clear-it)=
## How fast does this person clear it

> From the three blood samples taken in the first two and a half hours after one dose, and the rates the other eleven people of the study turned out to have, estimate how fast this person takes the drug up and how fast they clear it.

```{include} parses/how_fast_does_this_person_clear_it.md
```

**The chosen plan.** `population_prior_fit`: 2.01e-06 s, 360 bytes at most, an error that depends on the data.

**Set aside by the parse:** `weight_and_age`, `other_drugs_taken`, `error_of_the_rates`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `fit_it` | `fit_the_persons_rates` | `population_prior_fit` | admitted |  |
| `fit_it` | `fit_the_persons_rates` | `binned_detection_fraction` | wrong_answer | asked for penalised_least_squares; it gives probability_of_an_outcome |
| `fit_it` | `fit_the_persons_rates` | `difference_in_differences` | wrong_answer | asked for penalised_least_squares; it gives effect_against_a_comparison_group |
| `fit_it` | `fit_the_persons_rates` | `error_propagated_gaussian_process` | wrong_answer | asked for penalised_least_squares; it gives calibrated_interval |
| `fit_it` | `fit_the_persons_rates` | `expectation_propagation` | wrong_answer | asked for penalised_least_squares; it gives approximate_posterior |
| `fit_it` | `fit_the_persons_rates` | `gaussian_process_regression` | wrong_answer | asked for penalised_least_squares; it gives calibrated_interval |
| `fit_it` | `fit_the_persons_rates` | `laplace_latent_field` | wrong_answer | asked for penalised_least_squares; it gives approximate_posterior |
| `fit_it` | `fit_the_persons_rates` | `logistic_regression` | wrong_answer | asked for penalised_least_squares; it gives probability_of_an_outcome |
| `fit_it` | `fit_the_persons_rates` | `multilayer_perceptron_regression` | wrong_answer | asked for penalised_least_squares; it gives best_estimate |
| `fit_it` | `fit_the_persons_rates` | `ordinary_least_squares` | wrong_answer | asked for penalised_least_squares; it gives least_squared_misfit, calibrated_interval |
| `fit_it` | `fit_the_persons_rates` | `residual_block_bootstrap` | wrong_answer | asked for penalised_least_squares; it gives calibrated_interval |
| `fit_it` | `fit_the_persons_rates` | `stochastic_gradient_descent` | wrong_answer | asked for penalised_least_squares; it gives low_loss_on_held_out_data, least_squared_misfit |
| `fit_it` | `fit_the_persons_rates` | `two_state_markov_chain` | wrong_answer | asked for penalised_least_squares; it gives probability_of_an_outcome |
:::

(sentence-how-much-is-in-the-blood-at-six-hours)=
## How much is in the blood at six hours

> Give the level of the drug in this person's blood at each hour of the day after one dose, six hours included, from the dose swallowed and this person's own rates.

```{include} parses/how_much_is_in_the_blood_at_six_hours.md
```

**The chosen plan.** `gut_and_blood_model`: 1.75e-07 s, 424 bytes at most, an error that depends on the data.

**Set aside by the parse:** `slow_tissues`, `food_in_the_gut`, `error_of_the_level`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `run_it` | `level_over_the_day` | `gut_and_blood_model` | admitted |  |
| `run_it` | `level_over_the_day` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `run_it` | `level_over_the_day` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_it` | `level_over_the_day` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `run_it` | `level_over_the_day` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `run_it` | `level_over_the_day` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `run_it` | `level_over_the_day` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `run_it` | `level_over_the_day` | `two_step_decay_chain` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
:::

(sentence-which-dose-stays-in-the-safe-range)=
## Which dose stays in the safe range

> Choose how much of the drug to give this person each time, and how many hours apart, as little as possible in total over the week, so that once the levels have settled they stay at or above 10 mg per litre and never reach 20.

```{include} parses/which_dose_stays_in_the_safe_range.md
```

**The chosen plan.** `smallest_dose_in_the_window`: 5.04e-07 s, 1 540 bytes at most, an error that depends on the data.

**Set aside by the parse:** `the_first_day`, `doses_missed`, `error_of_the_rates`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `plan_it` | `choose_the_dose` | `smallest_dose_in_the_window` | admitted |  |
| `plan_it` | `choose_the_dose` | `expected_loss_decision` | wrong_answer | asked for least_total_cost; it gives least_expected_loss |
| `plan_it` | `choose_the_dose` | `fixed_threshold_decision` | wrong_answer | asked for least_total_cost; it gives least_expected_loss |
:::
