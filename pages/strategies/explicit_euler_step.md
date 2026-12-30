# explicit_euler_step

Also called: forward Euler.

Taught in: numerical methods (chapter 20), maths (chapter 13).

Lives: in memory.

Sits at: model solve (model stack, execute tier), step explicit.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state by one step using its rate of change now.

## What the name hides

The step limit set by the fastest process in the model: past it the solution grows without bound, and nothing else warns.
And that the error is proportional to the step, so halving the step only halves it.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t)
```

## Contract

The contract `one_step_of_a_state`, shared with [`crank_nicolson_step`](crank_nicolson_step.md), [`fourier_neural_operator`](fourier_neural_operator.md), [`implicit_euler_step`](implicit_euler_step.md), [`parallel_newton_integration`](parallel_newton_integration.md), [`runge_kutta_step`](runge_kutta_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `first_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | `step_within_stability_limit` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | derived: T steps, each one evaluation of the tendency, F operations for each of the N cells; the update itself is left out |
| memory | `2*N` | derived: the state and its tendency, N numbers each |
| accuracy | `h` | cited: Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I, 2nd ed.: Euler's method has order 1, so the error after a fixed time falls like h |

## Where it is used

A step of [`crank_nicolson_step`](crank_nicolson_step.md).

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs step_within_stability_limit, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives first_order_in_the_step, state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives first_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (needs step_within_stability_limit = True; declared False).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: admitted. No plan with it is feasible: error 0.01 over 0.001.
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives first_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`euler_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L294) in `src/integrix/_src/march/_erk.py`
- [`ForwardEulerDfx`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L56) in `src/integrix/_src/march/_erk.py`

## Other notations

```tex
\rOut{\vect{x}_{t+1}} = \rIn{\vect{x}_t} + \rPar{\Delta t} \rExt{f}(\rIn{\vect{x}_t})
```

```numpy
next_state = state + step * tendency(state)
```

```jax
def explicit_euler_step(
    state: Float[Array, "element"], *, tendency: Callable, step: float
) -> Float[Array, "element"]:
    # x_{t+1} = x_t + Δt f(x_t)
    next_state = state + step * tendency(state)
    return next_state
```

```rust
fn explicit_euler_step(
    state: ArrayView1<f64>,
    tendency: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    step: f64,
) -> Array1<f64> {
    // x_{t+1} = x_t + Δt f(x_t)
    &state + &(step * &tendency(state))
}
```

## Sources

- Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I: Nonstiff Problems, 2nd ed., Springer, [doi:10.1007/978-3-540-78862-1](https://doi.org/10.1007/978-3-540-78862-1)
