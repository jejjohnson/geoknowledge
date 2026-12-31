# lie_trotter_step

Also called: Lie splitting, sequential splitting.

Taught in: operators (chapter 9).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a model with two processes by a full step of one and then a full step of the other, over and over.

## What the name hides

That the processes do not commute, so taking them in turn leaves an error of the order of the step itself, however exact each sub-step.
That the symmetric order costs one more half-step per step and removes that order of error.
And which process goes first, which shifts the answer.

## In maths

```text
x_{t+1} = Φ_B(Δt) ∘ Φ_A(Δt) x_t, which for linear parts is e^(Δt B) e^(Δt A) x_t
```

## Contract

The contract `one_step_on_cells`, shared with [`operator_splitting_step`](operator_splitting_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `first_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T*F*N` | derived: T steps, each two sub-steps (step_a, then step_b), taken to cost F operations for each of the N cells |
| memory | `2*N` | derived: the state and the result of a sub-step, N numbers each |
| accuracy | `h` | cited: McLachlan and Quispel (2002), Splitting methods, Acta Numerica 11, 341–434: Lie–Trotter splitting has order 1 |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: unbound (no binding from the clause's nouns to its contract).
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
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: unbound (no binding from the clause's nouns to its contract).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives first_order_in_the_step, state_after_the_steps).

## In GeoStack

Searched for and not found.
Searched: integrix's march and pipekit-cycle, for "trotter", "lie" and "split"; integrix's split_explicit_step sub-steps the fast terms of one model, and no step takes two processes in turn.

## Other notations

```tex
\rOut{\vect{x}_{t+1}} = \rExt{\Phi_B}^{\rPar{\Delta t}} \circ \rExt{\Phi_A}^{\rPar{\Delta t}} (\rIn{\vect{x}_t})
```

```jax
def lie_trotter_step(
    state: Float[Array, "cell"], *, step_a: Callable, step_b: Callable, step: float
) -> Float[Array, "cell"]:
    # x_{t+1} = Φ_B(Δt) ∘ Φ_A(Δt) x_t
    next_state = step_b(step_a(state, step), step)
    return next_state
```

```rust
fn lie_trotter_step(
    state: ArrayView1<f64>,
    step_a: impl Fn(ArrayView1<f64>, f64) -> Array1<f64>,
    step_b: impl Fn(ArrayView1<f64>, f64) -> Array1<f64>,
    step: f64,
) -> Array1<f64> {
    // x_{t+1} = Φ_B(Δt) ∘ Φ_A(Δt) x_t
    step_b(step_a(state, step).view(), step)
}
```

## Sources

- Trotter (1959), Proc. Amer. Math. Soc. 10(4), 545–551, [doi:10.1090/s0002-9939-1959-0108732-6](https://doi.org/10.1090/s0002-9939-1959-0108732-6)
