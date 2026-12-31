# parallel_newton_integration

Also called: parallel-in-time Newton's method, all-at-once time stepping.

Lives: in memory.

Sits at: model solve (model stack, execute tier), step explicit.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Guess every step of a run at once and correct all of them together until each follows from the one before, so that the work of a run can be spread over time.

## What the name hides

The guess, and that the correction multiplies the model's error growth over the whole window: for a chaotic model it converges only while the window is short beside the time in which errors grow, and past that it blows up and returns nothing of use.
A guess from a coarse run buys a window or two more, not a long one.
That it lands on the same numbers as stepping, no better, for several times the arithmetic, so without many processors it is slower.
And the Jacobians, a state-by-state matrix at every step, which keep it to small models.

## In maths

```text
find x_1 … x_T with x_t = Φ(x_{t−1}), Φ one Runge–Kutta step;  from a guess x̂, F_t = ∂Φ/∂x (x̂_{t−1}), c_t = Φ(x̂_{t−1}) − x̂_t, δ_t = F_t δ_{t−1} + c_t from δ_0 = 0, x̂_t ← x̂_t + δ_t, until max_t |c_t| < tol; δ by an associative scan: (F₂, c₂) ∘ (F₁, c₁) = (F₂ F₁, F₂ c₁ + c₂)
```

## Contract

The contract `one_step_of_a_state`, shared with [`crank_nicolson_step`](crank_nicolson_step.md), [`explicit_euler_step`](explicit_euler_step.md), [`fourier_neural_operator`](fourier_neural_operator.md), [`implicit_euler_step`](implicit_euler_step.md), [`runge_kutta_step`](runge_kutta_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `state_after_the_steps` | `step_within_stability_limit` = True, `nearby_trajectories_converge` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*T*(4*F*N*(N + 1) + 4*N**3)` | derived: K corrections, each T steps of four stages with the Jacobian (N more evaluations of the tendency, F operations a cell), and a scan of about 2T products of N by N matrices, 2 N³ operations each |
| memory | `T*(N**2 + 2*N)` | derived: the guess, the misfit and the Jacobian of every step |
| accuracy | `h**4` | cited: Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I, 2nd ed.: the classical Runge–Kutta method has order 4; the corrections end on that scheme's own trajectory |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `chaotic_trajectory_v1` | referee | parallel_newton_integration | error at the end of the run 2.4e+02 (all_at_once), 2.2e+07 (all_at_once_from_a_coarse_run), 1.6e-07 (one_time_unit_at_once), 2.8e+04 (two_time_units_at_once), 5.8e-07 (four_time_units_from_a_coarse_run), 5.5e-10 (settling_oscillator_from_a_coarse_run), 45 (settling_oscillator) | `evidence/geobench/chaotic_trajectory_v1.json` |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs step_within_stability_limit, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: undetermined (needs nearby_trajectories_converge, which the sentence does not declare).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (needs step_within_stability_limit = True; declared False).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: undetermined (needs nearby_trajectories_converge, which the sentence does not declare).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: wrong answer (needs nearby_trajectories_converge = True; declared False).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps).

## In GeoStack

Searched for and not found.
Searched: integrix, gaussx, spectraldiffx and filterax at the commits geostack pins, for: parallel in time, parareal, newton over the trajectory, associative scan. gaussx scans Kalman filters over time this way; no time stepper does.
Planned in jejjohnson/integrix#165 and #166.

## Other notations

```tex
\rEst{\mat{F}_j} = \frac{\partial \rExt{\Phi}}{\partial \vect{x}}(\rEst{\hat{\vect{x}}_{j-1}}), \text{ and } \rEst{\vect{c}_j} = \rExt{\Phi}(\rEst{\hat{\vect{x}}_{j-1}}) - \rEst{\hat{\vect{x}}_j}, \text{ with } \rEst{\hat{\vect{x}}_0} = \rIn{\vect{x}_t} \text{ and } \rExt{\Phi} \text{ one step } \rPar{\Delta t} \text{ of } \rExt{f}
\rEst{\gvect{\delta}_j} = \rEst{\mat{F}_j} \rEst{\gvect{\delta}_{j-1}} + \rEst{\vect{c}_j}, \text{ and } \rEst{\hat{\vect{x}}_j} \leftarrow \rEst{\hat{\vect{x}}_j} + \rEst{\gvect{\delta}_j}, \text{ until every } \rEst{\vect{c}_j} \text{ vanishes}
\rOut{\vect{x}_{t+1}} = \rEst{\hat{\vect{x}}_j} \text{ at } j = \rPar{T}
```

```numpy
while np.abs(misfit := scheme(previous := np.vstack([start, guess[:-1]])) - guess).max() > tolerance:
    correction = np.zeros(start.size)
    for t, jacobian in enumerate(jacobians(previous)):
        correction = jacobian @ correction + misfit[t]
        guess[t] += correction
```

```jax
def parallel_newton_integration(
    state: Float[Array, "element"],
    *,
    tendency: Callable,
    step: float,
    guess: Float[Array, "time element"],
    tolerance: float = 1e-10,
    most_updates: int = 30,
) -> Float[Array, "element"]:
    def scheme(x):
        # Φ(x) = x + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
        k1 = tendency(x)
        k2 = tendency(x + 0.5 * step * k1)
        k3 = tendency(x + 0.5 * step * k2)
        k4 = tendency(x + step * k3)
        return x + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

    def misfit(path):
        # c_t = Φ(x̂_{t−1}) − x̂_t
        previous = jnp.concatenate([state[None], path[:-1]])
        return jax.vmap(scheme)(previous) - path, previous

    def join(first, second):
        # (F₂, c₂) ∘ (F₁, c₁) = (F₂ F₁, F₂ c₁ + c₂)
        matrix = einx.dot("... i j, ... j k -> ... i k", second[0], first[0])
        moved = einx.dot("... i j, ... j -> ... i", second[0], first[1])
        return matrix, moved + second[1]

    def correct(carry):
        path, gap, updates = carry
        previous = jnp.concatenate([state[None], path[:-1]])
        slopes = jax.vmap(jax.jacfwd(scheme))(previous)
        # δ_t = F_t δ_{t−1} + c_t for every t, by an associative scan
        _, corrections = jax.lax.associative_scan(join, (slopes, gap))
        path = path + corrections
        return path, misfit(path)[0], updates + 1

    def unfinished(carry):
        # a gap that is not finite ends the loop: the corrections diverged
        worst = jnp.max(jnp.abs(carry[1]))
        return jnp.isfinite(worst) & (worst > tolerance) & (carry[2] < most_updates)

    path, gap, _ = jax.lax.while_loop(unfinished, correct, (guess, misfit(guess)[0], 0))
    # x_T, or no number at all where the corrections did not converge
    return jnp.where(jnp.max(jnp.abs(gap)) <= tolerance, path[-1], jnp.nan)
```

## Sources

- Iacob, Razavi and Särkkä (2025), A parallel-in-time Newton's method-based ODE solver, [arXiv:2511.01465](https://arxiv.org/abs/2511.01465)
