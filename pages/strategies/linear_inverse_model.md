# linear_inverse_model

Also called: LIM, empirical linear forecast.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Fit a linear operator that carries the leading patterns of the field from one day to the next, from the record itself, and apply it for as many days as the lead.

## What the name hides

That the field's evolution is linear in a few patterns, with the rest as noise, so a feature that the patterns do not hold (a new eddy) is not forecast.
The number of patterns and the lag the operator is fitted at.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
z_{t+τ} = exp(L τ) z_t, exp(L τ₀) = C(τ₀) C(0)⁻¹, z_t = Eᵀ (x_t − x̄) the leading E EOF amplitudes of the record's anomalies; C(τ₀) = Σ_t z_{t+τ₀} z_tᵀ and C(0) = Σ_t z_t z_tᵀ over the same pairs; the forecast x̂ = x̄ + E G^{τ/τ₀} z_T, the lead a whole number of fitting lags
```

## Contract

The contract `forecast_from_history`, shared with [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md), [`persistence_forecast`](persistence_forecast.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `history` | (time, cell) | `{value}` |
| output | `forecast` | (cell) | `{value}` |

Settings: `modes` = `30`, `fit_lag_days` = `1`, `lead_days` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*E*N + E**3` | illustrative |
| memory | `E*N + T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_temperature_forecast_v1` | real truth | linear_inverse_model | skill 0.11 (baseline), -0.10 (against_a_fading_departure), -0.09 (along_the_front), -2.40 (one_day_ahead), -0.61 (three_months_to_learn_from), -0.14 (ten_patterns), -0.20 (sixty_patterns) | `evidence/geobench/gulf_stream_temperature_forecast_v1.json` |
| `gulf_stream_temperature_forecast_v1` | real truth | linear_inverse_model → sharpness_ratio | share of the true slope kept 0.70, its rival 1.00 (baseline); 0.70, its rival 0.70 (against_a_fading_departure); 0.81, its rival 1.00 (one_day_ahead); 0.87, its rival 1.00 (three_months_to_learn_from); 0.67, its rival 0.70 (ten_patterns); 0.72, its rival 0.70 (sixty_patterns) | `evidence/geobench/diagnostics/gulf_stream_temperature_forecast_v1.json` |
| `climate_indices_forecast_v1` | real truth | linear_inverse_model | skill 0.20 (baseline), -0.15 (against_a_fading_departure), -0.04 (el_nino), -0.20 (pacific_decadal), -0.54 (global_temperature), -0.01 (north_atlantic_and_arctic), -0.08 (el_nino_across_spring), -0.25 (a_year_ahead), -0.72 (one_pattern), -0.25 (five_years_to_learn_from), -0.06 (fitted_at_three_months), -0.12 (global_temperature_at_three_months), -0.08 (pacific_decadal_at_three_months), -0.05 (the_other_four), -0.03 (without_global_temperature) | `evidence/geobench/climate_indices_forecast_v1.json` |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: admitted. It is in the plan selection chose.
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: admitted. It is in the plan selection chose.
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: admitted. It is in the plan selection chose.
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: unbound (no binding from the clause's nouns to its contract).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: unbound (no binding from the clause's nouns to its contract).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives state_at_lead).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: unbound (no binding from the clause's nouns to its contract).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: unbound (no binding from the clause's nouns to its contract).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: unbound (no binding from the clause's nouns to its contract).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: unbound (no binding from the clause's nouns to its contract).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives state_at_lead).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives state_at_lead).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_at_lead).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: unbound (no binding from the clause's nouns to its contract).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: admitted. It is in the plan selection chose.
- `when_will_it_be_done`, clause `centre_over_the_cook`: unbound (no binding from the clause's nouns to its contract).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: unbound (no binding from the clause's nouns to its contract).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: unbound (no binding from the clause's nouns to its contract).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives state_at_lead).

## In GeoStack

Searched for and not found.
Searched: xrops, vardax and filterax, for "linear_inverse", "propagator" and "lagged". xrops decomposes a field into EOFs; nothing fits an operator that carries their amplitudes forward.

## Other notations

```tex
\rEst{\vect{z}_t} = \rEst{\mat{E}}^\top (\rIn{\vect{x}_t} - \rEst{\bar{\vect{x}}}), \text{ and } \rEst{\mat{G}} = \Big( \sum_t \rEst{\vect{z}_{t+\tau_0}} \rEst{\vect{z}_t}^\top \Big) \Big( \sum_t \rEst{\vect{z}_t} \rEst{\vect{z}_t}^\top \Big)^{-1}
\rOut{\hat{\vect{x}}_{T+\tau}} = \rEst{\bar{\vect{x}}} + \rEst{\mat{E}} \rEst{\mat{G}}^{\rPar{\tau} / \rPar{\tau_0}} \rEst{\vect{z}_T}
```

```numpy
propagator = lagged_cov @ np.linalg.inv(cov)
forecast = patterns @ np.linalg.matrix_power(propagator, lead) @ amplitudes[-1]
```

```jax
def linear_inverse_model(history: Float[Array, "time cell"], *, modes: int, lag: int, lead: int) -> Float[Array, "cell"]:
    # x̄, and the leading E EOFs of the anomalies
    mean = einx.mean("[time] cell", history)
    anomalies = einx.subtract("time cell, cell -> time cell", history, mean)
    _, _, right = jnp.linalg.svd(anomalies, full_matrices=False)
    patterns = right[:modes]
    # z_t = Eᵀ (x_t − x̄)
    amplitudes = einx.dot("time cell, mode cell -> time mode", anomalies, patterns)
    # C(τ₀) and C(0) over the same pairs, and G = C(τ₀) C(0)⁻¹ (C(0) symmetric)
    later, earlier = amplitudes[lag:], amplitudes[:-lag]
    lagged = einx.dot("time i, time j -> i j", later, earlier)
    zero = einx.dot("time i, time j -> i j", earlier, earlier)
    propagator = jnp.linalg.solve(zero, lagged.T).T
    # x̂ = x̄ + E G^{τ/τ₀} z_T
    advanced = jnp.linalg.matrix_power(propagator, lead // lag) @ amplitudes[-1]
    forecast = mean + einx.dot("mode cell, mode -> cell", patterns, advanced)
    return forecast
```

```rust
fn linear_inverse_model(history: ArrayView2<f64>, modes: usize, lag: usize, lead: usize) -> Array1<f64> {
    // x̄, and the leading E EOFs of the anomalies
    let mean = history.mean_axis(Axis(0)).unwrap();
    let anomalies = &history - &mean;
    let (_, _, right) = anomalies.svd(false, true).unwrap();
    let patterns = right.unwrap().slice(s![..modes, ..]).to_owned();
    // z_t = Eᵀ (x_t − x̄)
    let amplitudes = anomalies.dot(&patterns.t());
    // C(τ₀) and C(0) over the same pairs
    let steps = amplitudes.nrows();
    let later = amplitudes.slice(s![lag.., ..]);
    let earlier = amplitudes.slice(s![..steps - lag, ..]);
    let lagged = later.t().dot(&earlier);
    let zero = earlier.t().dot(&earlier);
    // G = C(τ₀) C(0)⁻¹, a row at a time (C(0) symmetric)
    let mut propagator = Array2::zeros((modes, modes));
    for r in 0..modes {
        propagator.row_mut(r).assign(&zero.solve(&lagged.row(r).to_owned()).unwrap());
    }
    // x̂ = x̄ + E G^{τ/τ₀} z_T
    let mut advanced = amplitudes.row(steps - 1).to_owned();
    for _ in 0..lead / lag {
        advanced = propagator.dot(&advanced);
    }
    mean + patterns.t().dot(&advanced)
}
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.

## Sources

- Penland and Sardeshmukh (1995), The Optimal Growth of Tropical Sea Surface Temperature Anomalies, Journal of Climate 8, 1999–2024, [doi:10.1175/1520-0442(1995)008<1999:TOGOTS>2.0.CO;2](https://doi.org/10.1175/1520-0442%281995%29008%3C1999%3ATOGOTS%3E2.0.CO%3B2)
