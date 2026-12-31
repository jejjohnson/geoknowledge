# operator_splitting_step

Also called: Strang splitting.

Taught in: numerical methods (chapter 21), operators (chapter 9).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a model with several processes by stepping each process alone, one after another, each with the method that suits it.

## What the name hides

That the processes are not really sequential: the error of taking them in turn is set by how much they fail to commute, and it stays even when each sub-step is exact.
The order matters, and a symmetric order is one order of accuracy better.

## In maths

```text
x_{t+1} = Φ_A(Δt/2) ∘ Φ_B(Δt) ∘ Φ_A(Δt/2) x_t (Strang), which for linear parts is e^(Δt A / 2) e^(Δt B) e^(Δt A / 2) x_t
```

## Contract

The contract `one_step_on_cells`, shared with [`lie_trotter_step`](lie_trotter_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `second_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T*F*N` | derived: T steps, each three sub-steps (half a step_a, a step_b, half a step_a), taken to cost F operations for each of the N cells |
| memory | `2*N` | derived: the state and the result of a sub-step, N numbers each |
| accuracy | `h**2` | cited: Strang (1968), On the construction and comparison of difference schemes, SIAM J. Numer. Anal. 5(3), 506–517: the symmetric splitting has order 2 |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: admitted. It is in the plan selection chose.
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives second_order_in_the_step, state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives second_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives second_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: unbound (no binding from the clause's nouns to its contract).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives second_order_in_the_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives second_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`split_explicit_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_split_explicit.py#L88) in `src/integrix/_src/march/_split_explicit.py`

How the code differs from this entry:
It splits fast from slow terms and sub-steps the fast ones, which is one kind of splitting; it is not the symmetric three-part step of the entry.

## Other notations

```tex
\rOut{\vect{x}_{t+1}} = \rExt{\Phi_A}^{\rPar{\Delta t} / 2} \circ \rExt{\Phi_B}^{\rPar{\Delta t}} \circ \rExt{\Phi_A}^{\rPar{\Delta t} / 2} (\rIn{\vect{x}_t})
```

```jax
def operator_splitting_step(
    state: Float[Array, "cell"], *, step_a: Callable, step_b: Callable, step: float
) -> Float[Array, "cell"]:
    # x_{t+1} = Φ_A(Δt/2) ∘ Φ_B(Δt) ∘ Φ_A(Δt/2) x_t
    half = step_a(state, step / 2)
    full = step_b(half, step)
    next_state = step_a(full, step / 2)
    return next_state
```

```rust
fn operator_splitting_step(
    state: ArrayView1<f64>,
    step_a: impl Fn(ArrayView1<f64>, f64) -> Array1<f64>,
    step_b: impl Fn(ArrayView1<f64>, f64) -> Array1<f64>,
    step: f64,
) -> Array1<f64> {
    // x_{t+1} = Φ_A(Δt/2) ∘ Φ_B(Δt) ∘ Φ_A(Δt/2) x_t
    let half = step_a(state, step / 2.0);
    let full = step_b(half.view(), step);
    step_a(full.view(), step / 2.0)
}
```

## Sources

- Strang (1968), On the Construction and Comparison of Difference Schemes, SIAM Journal on Numerical Analysis 5, 506–517, [doi:10.1137/0705041](https://doi.org/10.1137/0705041)
