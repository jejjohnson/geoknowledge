# fourier_neural_operator

Also called: FNO, neural operator.

Taught in: operators (chapter 12).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Map a field to the field some time later with a network whose layers multiply the field's lowest Fourier modes by learned weights, trained on pairs from a model.

## What the name hides

The training pairs and the model and regimes they came from: a state unlike them is extrapolation.
That the Fourier layers treat the domain as periodic, so a coast or an open boundary needs padding.
That only the modes it keeps are learned, so detail finer than them is left to the pointwise layers.
And an error that is a property of the training, known only from held-out runs.

## In maths

```text
v₀ = P x_t;  v_{l+1} = σ(W_l v_l + 𝔉⁻¹(R_l · 𝔉v_l)), R_l acting on the lowest M modes only;  x_{t+1} = Q v_L
```

## Contract

The contract `one_step_of_a_state`, shared with [`crank_nicolson_step`](crank_nicolson_step.md), [`explicit_euler_step`](explicit_euler_step.md), [`implicit_euler_step`](implicit_euler_step.md), [`parallel_newton_integration`](parallel_newton_integration.md), [`runge_kutta_step`](runge_kutta_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

Settings: `modes` = `16`, `width` = `32`, `layers` = `4`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `state_after_the_steps` | `trained_model_available` = True, `periodic_domain` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8000*N` | illustrative |
| memory | `20*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs trained_model_available, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: undetermined (needs trained_model_available, which the sentence does not declare).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: admitted. It is in the plan selection chose.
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
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: undetermined (needs trained_model_available, which the sentence does not declare).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: undetermined (needs trained_model_available, which the sentence does not declare).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: undetermined (needs trained_model_available, which the sentence does not declare).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: undetermined (needs trained_model_available, which the sentence does not declare).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps).

## In GeoStack

**jejjohnson/geonnax** (GeoML), read.
- [`FNO`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/operators/_fno.py#L186) in `src/geonnax/_src/operators/_fno.py`
- [`DomainPadding`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/operators/_fno.py#L21) in `src/geonnax/_src/operators/_fno.py`

How the code differs from this entry:
The network alone, with optional factorised spectral weights and padding for a domain that is not periodic; training it on a model's pairs is the caller's (or pipekit-train's).

## Other notations

```tex
\rEst{\vect{v}_0} = \rPar{\mat{P}} \rIn{\vect{x}_t}
\rEst{\vect{v}_{l+1}} = \sigma ( \rPar{\mat{W}_l} \rEst{\vect{v}_l} + \mathfrak{F}^{-1} ( \rPar{\mat{R}_l} \cdot \mathfrak{F} \rEst{\vect{v}_l} ) )
\rOut{\vect{x}_{t+1}} = \rPar{\mat{Q}} \rEst{\vect{v}_L}
```

```geonnax
next_state = fno(state)
```

```jax
def fourier_neural_operator(
    state: Float[Array, "element"], *, params: dict
) -> Float[Array, "element"]:
    count = state.size
    # v₀ = P x_t: one value per element lifted to C channels
    hidden = einx.multiply("element, channel -> element channel", state, params["lift"])
    for mixing, spectral in zip(params["mixing"], params["spectral"]):
        modes = spectral.shape[0]
        # 𝔉 v_l, and R_l · 𝔉 v_l on the lowest M modes, the rest dropped
        transformed = jnp.fft.rfft(hidden, axis=0)
        kept = einx.dot("mode a, mode a b -> mode b", transformed[:modes], spectral)
        filtered = jnp.zeros_like(transformed).at[:modes].set(kept)
        global_part = jnp.fft.irfft(filtered, n=count, axis=0)
        # v_{l+1} = σ(W_l v_l + 𝔉⁻¹(R_l · 𝔉 v_l))
        local_part = einx.dot("element a, a b -> element b", hidden, mixing)
        hidden = jax.nn.gelu(local_part + global_part)
    # x_{t+1} = Q v_L
    next_state = einx.dot(
        "element channel, channel -> element", hidden, params["project"]
    )
    return next_state
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `train_inference_shift`: A model trained on one product and run on another sees inputs from a different distribution, so the skill measured on the first does not carry over to the second.
- `regression_to_the_mean`: A model fitted by its average squared error gives little weight to rare extremes, so it predicts them closer to the mean than they were.

## Sources

- Li et al. (2021), Fourier neural operator for parametric partial differential equations, ICLR
