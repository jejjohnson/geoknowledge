# runge_kutta_step

Also called: RK4.

Taught in: numerical methods (chapter 20).

Lives: in memory.

Sits at: model solve (model stack, execute tier), step explicit.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step.

## What the name hides

That it is still explicit, with a step limit only a little larger than the simplest scheme's, at four times the cost per step.
And that it conserves nothing by itself: energy or mass drift unless the scheme in space keeps them.

## In maths

```text
x_{t+1} = x_t + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
```

## Contract

The contract `one_step_of_a_state`, shared with [`crank_nicolson_step`](crank_nicolson_step.md), [`explicit_euler_step`](explicit_euler_step.md), [`fourier_neural_operator`](fourier_neural_operator.md), [`implicit_euler_step`](implicit_euler_step.md), [`parallel_newton_integration`](parallel_newton_integration.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `fourth_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | `step_within_stability_limit` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*T*F*N` | derived: T steps, each four evaluations of the tendency (k1 to k4), F operations for each of the N cells; the combination of the stages is left out |
| memory | `5*N` | derived: the state and its four stages, N numbers each |
| accuracy | `h**4` | cited: Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I, 2nd ed.: the classical Runge–Kutta method has order 4, so the error after a fixed time falls like h⁴ |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `chaotic_trajectory_v1` | referee | runge_kutta_step | error at the end of the run 3.2e-05 (baseline), 0.0014 (twice_the_step) | `evidence/geobench/chaotic_trajectory_v1.json` |

## Where it is used

A step of [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md), [`suppression_at_the_limit`](suppression_at_the_limit.md).

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs step_within_stability_limit, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: infeasible (declared time 15099 s is over the budget on its own).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives fourth_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (needs step_within_stability_limit = True; declared False).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives fourth_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. It is in the plan selection chose.
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: admitted. It is in the plan selection chose.
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives fourth_order_in_the_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives fourth_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`rk4_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L384) in `src/integrix/_src/march/_erk.py`
- [`RK4Classic`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L176) in `src/integrix/_src/march/_erk.py`

## Other notations

```tex
\rEst{\vect{k}_1} = \rExt{f}(\rIn{\vect{x}_t}), \text{ and } \rEst{\vect{k}_2} = \rExt{f}(\rIn{\vect{x}_t} + \frac{\rPar{\Delta t}}{2} \rEst{\vect{k}_1})
\rEst{\vect{k}_3} = \rExt{f}(\rIn{\vect{x}_t} + \frac{\rPar{\Delta t}}{2} \rEst{\vect{k}_2}), \text{ and } \rEst{\vect{k}_4} = \rExt{f}(\rIn{\vect{x}_t} + \rPar{\Delta t} \rEst{\vect{k}_3})
\rOut{\vect{x}_{t+1}} = \rIn{\vect{x}_t} + \frac{\rPar{\Delta t}}{6} (\rEst{\vect{k}_1} + 2 \rEst{\vect{k}_2} + 2 \rEst{\vect{k}_3} + \rEst{\vect{k}_4})
```

```numpy
next_state = state + step / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
```

```jax
def runge_kutta_step(
    state: Float[Array, "element"], *, tendency: Callable, step: float
) -> Float[Array, "element"]:
    # k₁ = f(x_t), k₂ = f(x_t + Δt k₁ / 2), k₃ = f(x_t + Δt k₂ / 2), k₄ = f(x_t + Δt k₃)
    first = tendency(state)
    second = tendency(state + 0.5 * step * first)
    third = tendency(state + 0.5 * step * second)
    fourth = tendency(state + step * third)
    # x_{t+1} = x_t + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
    next_state = state + step / 6 * (first + 2 * second + 2 * third + fourth)
    return next_state
```

```rust
fn runge_kutta_step(
    state: ArrayView1<f64>,
    tendency: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    step: f64,
) -> Array1<f64> {
    // k₁ = f(x_t), k₂ = f(x_t + Δt k₁ / 2), k₃ = f(x_t + Δt k₂ / 2), k₄ = f(x_t + Δt k₃)
    let first = tendency(state);
    let second = tendency((&state + &(0.5 * step * &first)).view());
    let third = tendency((&state + &(0.5 * step * &second)).view());
    let fourth = tendency((&state + &(step * &third)).view());
    // x_{t+1} = x_t + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
    &state + &(step / 6.0 * (first + 2.0 * second + 2.0 * third + fourth))
}
```

## Sources

- Butcher (1996), A history of Runge-Kutta methods, Applied Numerical Mathematics 20, 247–260, [doi:10.1016/0168-9274(95)00108-5](https://doi.org/10.1016/0168-9274%2895%2900108-5)
