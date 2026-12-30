# implicit_euler_step

Also called: backward Euler.

Taught in: numerical methods (chapter 23).

Lives: in memory.

Sits at: model solve (model stack, execute tier), step implicit.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step.

## What the name hides

That it is stable at any step, and that stable is not accurate: a step far past the explicit limit damps fast motions that were really there.
The solve, linear or not, is the cost and usually the method.

## In maths

```text
(I − Δt L) x_{t+1} = x_t for a linear tendency f = L, solved by BiCGStab from products with L alone
```

## Contract

The contract `one_step_of_a_state`, shared with [`crank_nicolson_step`](crank_nicolson_step.md), [`explicit_euler_step`](explicit_euler_step.md), [`fourier_neural_operator`](fourier_neural_operator.md), [`parallel_newton_integration`](parallel_newton_integration.md), [`runge_kutta_step`](runge_kutta_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*T*N` | illustrative |
| memory | `5*N` | derived: the state, and the solution, residual, search direction and operator product of the iterative solve, N numbers each |
| accuracy | `h` | cited: Hairer and Wanner (1996), Solving Ordinary Differential Equations II, 2nd ed.: the implicit Euler method has order 1, so the error after a fixed time falls like h |

## Where it is used

A step of [`crank_nicolson_step`](crank_nicolson_step.md).

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: unbound (no binding from the clause's nouns to its contract).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: admitted. A feasible plan uses it, but a faster one was chosen.
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives stable_at_any_step, state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives stable_at_any_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: admitted. It is in the plan selection chose.
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: admitted. A feasible plan uses it, but a faster one was chosen.
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives stable_at_any_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`IMEX_SSP2`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_imex.py#L36) in `src/integrix/_src/march/_imex.py`

How the code differs from this entry:
It is an implicit–explicit pair of second order, which treats only the stiff term implicitly; there is no plain backward Euler step.

## Other notations

```tex
(\mat{I} - \rPar{\Delta t} \rExt{\mat{L}}) \rOut{\vect{x}_{t+1}} = \rIn{\vect{x}_t}
```

```jax
def implicit_euler_step(
    state: Float[Array, "element"],
    *,
    operator: Callable,
    step: float,
    rtol: float = 1e-10,
    max_steps: int = 1000,
) -> Float[Array, "element"]:
    # (I − Δt L) v, from products with L alone
    def system(vector):
        return vector - step * operator(vector)

    structure = jax.ShapeDtypeStruct(state.shape, state.dtype)
    matrix = lx.FunctionLinearOperator(system, structure)
    # (I − Δt L) x_{t+1} = x_t, by BiCGStab, which needs no symmetry; it raises if it fails
    solver = lx.BiCGStab(rtol=rtol, atol=rtol, max_steps=max_steps)
    next_state = lx.linear_solve(matrix, state, solver).value
    return next_state
```

```rust
fn implicit_euler_step(
    state: ArrayView1<f64>,
    operator: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    step: f64,
    rtol: f64,
    max_steps: usize,
) -> Array1<f64> {
    // (I − Δt L) v, from products with L alone
    let system = |v: ArrayView1<f64>| &v - &(step * &operator(v));
    // (I − Δt L) x_{t+1} = x_t by BiCGStab, from x_t as the first guess
    let mut solution = state.to_owned();
    let mut residual = &state - &system(solution.view());
    let shadow = residual.clone();
    let (mut rho, mut alpha, mut omega) = (1.0, 1.0, 1.0);
    let mut direction = Array1::<f64>::zeros(state.len());
    let mut pushed = Array1::<f64>::zeros(state.len());
    let target = rtol * state.dot(&state).sqrt();
    for _ in 0..max_steps {
        if residual.dot(&residual).sqrt() <= target {
            return solution;
        }
        let next_rho = shadow.dot(&residual);
        let beta = (next_rho / rho) * (alpha / omega);
        rho = next_rho;
        direction = &residual + &(beta * &(&direction - &(omega * &pushed)));
        pushed = system(direction.view());
        alpha = rho / shadow.dot(&pushed);
        let half = &residual - &(alpha * &pushed);
        // converged at the half step: the second half would divide zero by zero
        if half.dot(&half).sqrt() <= target {
            return solution + alpha * &direction;
        }
        let turned = system(half.view());
        omega = turned.dot(&half) / turned.dot(&turned);
        solution = solution + alpha * &direction + omega * &half;
        residual = &half - &(omega * &turned);
    }
    assert!(
        residual.dot(&residual).sqrt() <= target,
        "BiCGStab did not converge"
    );
    solution
}
```

## Sources

- Curtiss and Hirschfelder (1952), Integration of Stiff Equations, Proceedings of the National Academy of Sciences 38, 235–243, [doi:10.1073/pnas.38.3.235](https://doi.org/10.1073/pnas.38.3.235)
- van der Vorst (1992), Bi-CGSTAB: A Fast and Smoothly Converging Variant of Bi-CG for the Solution of Nonsymmetric Linear Systems, SIAM Journal on Scientific and Statistical Computing 13, 631–644, [doi:10.1137/0913035](https://doi.org/10.1137/0913035) (the linear solver used here)
