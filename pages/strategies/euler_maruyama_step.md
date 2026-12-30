# euler_maruyama_step

Taught in: numerical methods (chapter 22).

Lives: in memory.

Sits at: model solve (model stack, execute tier), step explicit.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state that is pushed by noise: one deterministic step, plus a random kick that grows with the square root of the step.

## What the name hides

The square root: a kick proportional to the step is a different, noiseless model.
That single paths converge only with the square root of the step.
And which reading of the noise, Itô or Stratonovich, the model was written in.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t) + √Δt g(x_t) ⊙ ξ_t, ξ_t standard normal, for T steps from the given state
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `path` | (time, {element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `one_draw_of_the_path` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T*F*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives one_draw_of_the_path).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives one_draw_of_the_path).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: admitted. It is in the plan selection chose.
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives one_draw_of_the_path).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives one_draw_of_the_path).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: maruyama, sde, stochastic step.
Plumax steps its Ornstein–Uhlenbeck offsets with the exact transition instead, and filterax and gaussx name the scheme only in comments.

## Other notations

```tex
\rOut{\vect{x}_{t+1}} = \rOut{\vect{x}_t} + \rPar{\Delta t} \rExt{f}(\rOut{\vect{x}_t}) + \sqrt{\rPar{\Delta t}} \rExt{g}(\rOut{\vect{x}_t}) \odot \rEst{\gvect{\xi}_t}, \text{ from } \rOut{\vect{x}_0} = \rIn{\vect{x}}, \text{ for } t < \rPar{T} - 1
```

```jax
def euler_maruyama_step(
    state: Float[Array, "element"],
    *,
    drift: Callable,
    diffusion: Callable,
    step: float,
    steps: int,
    key: PRNGKeyArray,
) -> Float[Array, "time element"]:
    def advance(current, subkey):
        # ξ_t standard normal, and x_{t+1} = x_t + Δt f(x_t) + √Δt g(x_t) ⊙ ξ_t
        noise = jax.random.normal(subkey, current.shape, dtype=current.dtype)
        shock = jnp.sqrt(step) * diffusion(current) * noise
        following = current + step * drift(current) + shock
        return following, current

    # the path: x₀, x₁, …, x_{T−1}
    _, path = jax.lax.scan(advance, state, jax.random.split(key, steps))
    return path
```

```rust
fn euler_maruyama_step(
    state: ArrayView1<f64>,
    drift: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    diffusion: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    step: f64,
    steps: usize,
    seed: u64,
) -> Array2<f64> {
    let mut rng = StdRng::seed_from_u64(seed);
    let mut path = Array2::<f64>::zeros((steps, state.len()));
    let mut current = state.to_owned();
    for t in 0..steps {
        path.row_mut(t).assign(&current);
        // ξ_t standard normal, and x_{t+1} = x_t + Δt f(x_t) + √Δt g(x_t) ⊙ ξ_t
        let noise: Array1<f64> =
            Array1::from_shape_simple_fn(state.len(), || StandardNormal.sample(&mut rng));
        let shock = step.sqrt() * diffusion(current.view()) * noise;
        current = &current + &(step * &drift(current.view())) + shock;
    }
    path
}
```

## Sources

- Higham (2001), An Algorithmic Introduction to Numerical Simulation of Stochastic Differential Equations, SIAM Review 43, 525–546, [doi:10.1137/S0036144500378302](https://doi.org/10.1137/S0036144500378302)
