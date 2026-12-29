---
title: "The epidemic"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "The epidemic"
label: "literature-epidemic"
description: "The 3 sentences of the epidemic application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `epidemic`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-many-ill-next-week)=
## How many ill next week

> Forecast what share of a town will be ill a week from today, from the share ill on each of the 42 days since the outbreak began.

```{include} parses/how_many_ill_next_week.md
```

**The chosen plan.** `epidemic_ensemble_forecast`: 0.000515 s, 6 400 bytes at most, an error that depends on the data.

**Set aside by the parse:** `ages_and_households`, `humidity_and_season`, `error_of_the_forecast`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `forecast_it` | `forecast_the_ill_next_week` | `epidemic_ensemble_forecast` | admitted |  |
| `forecast_it` | `forecast_the_ill_next_week` | `euler_maruyama_step` | wrong_answer | asked for state_at_lead; it gives one_draw_of_the_path |
| `forecast_it` | `forecast_the_ill_next_week` | `explicit_euler_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `fourier_neural_operator` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `implicit_euler_step` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `lie_trotter_step` | wrong_answer | asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `linear_inverse_model` | unbound | no binding from the clause's nouns to its contract |
| `forecast_it` | `forecast_the_ill_next_week` | `operator_splitting_step` | wrong_answer | asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `parallel_newton_integration` | wrong_answer | asked for state_at_lead; it gives state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `particle_advection` | wrong_answer | asked for state_at_lead; it gives path_of_each_parcel |
| `forecast_it` | `forecast_the_ill_next_week` | `runge_kutta_step` | wrong_answer | asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps |
| `forecast_it` | `forecast_the_ill_next_week` | `semi_lagrangian_advection` | wrong_answer | asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps |
:::

(sentence-stay-home-so-the-beds-suffice)=
## Stay home so the beds suffice

> Choose how much of their usual contact people give up on each day of the next year, as little as possible in total, so that the ill who need a bed never outnumber the beds.

```{include} parses/stay_home_so_the_beds_suffice.md
```

**The chosen plan.** `suppression_at_the_limit`: 0.000282 s, 2 920 bytes at most, an error that depends on the data.

**Set aside by the parse:** `harm_below_the_limit`, `vaccine_on_the_way`, `error_of_the_state_today`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `plan_it` | `plan_the_days_at_home` | `suppression_at_the_limit` | admitted |  |
| `plan_it` | `plan_the_days_at_home` | `expected_loss_decision` | wrong_answer | asked for least_total_cost; it gives least_expected_loss |
| `plan_it` | `plan_the_days_at_home` | `fixed_threshold_decision` | wrong_answer | asked for least_total_cost; it gives least_expected_loss |
:::

(sentence-when-were-the-dead-of-1918-infected)=
## When were the dead of 1918 infected

> From the influenza deaths of each day in a city in the autumn of 1918, and how long after infection people died, find how many of them were infected on each day, to within 10 %.

```{include} parses/when_were_the_dead_of_1918_infected.md
```

**The chosen plan.** `richardson_lucy_deconvolution`: 0.00192 s, 4 160 bytes at most, an error that depends on the data.

**Set aside by the parse:** `infections_that_did_not_kill`, `delay_that_changes_with_time`, `error_of_each_day`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `date_them` | `date_the_infections` | `mean_delay_shift` | admitted |  |
| `date_them` | `date_the_infections` | `richardson_lucy_deconvolution` | admitted |  |
| `date_them` | `date_the_infections` | `analytical_bayesian_inversion` | wrong_answer | asked for best_estimate; it gives calibrated_interval |
| `date_them` | `date_the_infections` | `steady_mass_balance` | unbound | no binding from the clause's nouns to its contract |
:::
