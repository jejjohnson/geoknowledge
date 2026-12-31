# logistic_regression

Also called: logit model, probability of detection curve.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the probability of a yes-or-no outcome as an S-shaped function of one predictor, from many outcomes at known values of it.

## What the name hides

The shape of the S, which is assumed (a logistic link, or a probit, or another), and that the fit on the predictor alone assumes every other condition that matters has been folded into it.
A fit by maximum likelihood with its large-sample error, which is poor where few outcomes sit, at the two ends of the curve.

## In maths

```text
Pᵢ = σ(β₀ + β₁ log rᵢ);  β = argmax_β Σᵢ [dᵢ log Pᵢ + (1 − dᵢ) log(1 − Pᵢ)], by Newton's method
```

## Contract

The contract `weights_from_outcomes`, shared with [`binned_detection_fraction`](binned_detection_fraction.md), [`two_state_markov_chain`](two_state_markov_chain.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predictor` | ({sample}) | `{predictor}` |
| input | `outcome` | ({sample}) | `1` |
| output | `weights` | (param) | `one per parameter` |

Settings: `link` = `logistic`, `transform` = `log`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `probability_of_an_outcome` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `16.8*(I*n) + 7.03*(I*n*p)` | measured, `statsmodels` notation, in `geobench/costs/fourth_batch.json`, timed at I from 10 to 50, n from 20000 to 200000, p from 2 to 32 |
| memory | `3.9*(n*p)` | measured, `statsmodels` notation, in `geobench/costs/fourth_batch.json`, timed at n from 20000 to 200000, p from 2 to 32 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `detection_curve_from_overpasses_v1` | referee | elementwise_ratio → logistic_regression | largest gap to the true curve 0.07 to 0.17 over 10 years | `evidence/geobench/detection_curve_from_overpasses_v1.json` |
| `madrid_rain_tomorrow_v1` | real truth | logistic_regression | skill 0.04 (baseline), 0.04 (at_its_ends), 0.04 (fitted_in_winter) | `evidence/geobench/madrid_rain_tomorrow_v1.json` |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives probability_of_an_outcome).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: admitted. A feasible plan uses it, but a faster one was chosen.
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `estimate_detection_probability`, clause `fit_detection_curve`: admitted. It is in the plan selection chose.
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: admitted. A feasible plan uses it, but a faster one was chosen.
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives probability_of_an_outcome).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: admitted. It is in the plan selection chose.
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`LogisticPOD`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L241) in `src/plumax/population/_src/pod.py`
- [`LogLogisticPOD`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L296) in `src/plumax/population/_src/pod.py`
- [`run_mcmc`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/fitting.py#L174) in `src/plumax/population/_src/fitting.py`

How the code differs from this entry:
A family of probability-of-detection models (logistic in the rate, log-logistic, probit, complementary log-log, several covariates) whose parameters are sampled with NumPyro, not fitted by maximum likelihood.

## Other notations

```tex
\rEst{P_i} = \sigma(\rOut{\beta_0} + \rOut{\beta_1} \log \rIn{r_i})
\rOut{\gvect{\beta}} = \op{argmax}_{\gvect{\beta}} \sum_{i=1}^{N} \left[ \rIn{d_i} \log \rEst{P_i} + (1 - \rIn{d_i}) \log (1 - \rEst{P_i}) \right]
```

```statsmodels
weights = sm.Logit(outcome, sm.add_constant(np.log(predictors))).fit(method='newton', maxiter=I).params
```

```jax
def logistic_regression(
    predictor: Float[Array, "sample"],
    outcome: Bool[Array, "sample"],
    *,
    iterations: int = 50,
) -> Float[Array, "param"]:
    # the design: a column of ones and log rᵢ
    log_predictor = jnp.log(predictor)
    design = jnp.stack([jnp.ones_like(log_predictor), log_predictor], axis=-1)
    hits = outcome.astype(log_predictor.dtype)

    def newton(_, weights):
        # Pᵢ = σ(β₀ + β₁ log rᵢ)
        probability = jax.nn.sigmoid(
            einx.dot("sample param, param -> sample", design, weights)
        )
        # ∇ = Σᵢ (dᵢ − Pᵢ) xᵢ, the gradient of the log likelihood
        gradient = einx.dot("sample param, sample -> param", design, hits - probability)
        # −∇² = Σᵢ Pᵢ (1 − Pᵢ) xᵢ xᵢᵀ
        spread = probability * (1 - probability)
        weighted = einx.multiply("sample a, sample -> sample a", design, spread)
        curvature = einx.dot("sample a, sample b -> a b", weighted, design)
        operator = lx.MatrixLinearOperator(curvature, lx.positive_semidefinite_tag)
        # β ← β + (−∇²)⁻¹ ∇
        step = lx.linear_solve(operator, gradient).value
        return weights + step

    weights = jax.lax.fori_loop(
        0, iterations, newton, jnp.zeros(2, dtype=log_predictor.dtype)
    )
    return weights
```

```rust
fn logistic_regression(
    predictor: ArrayView1<f64>,
    outcome: ArrayView1<bool>,
    iterations: usize,
) -> Array1<f64> {
    let mut weights = Array1::<f64>::zeros(2);
    for _ in 0..iterations {
        let mut gradient = Array1::<f64>::zeros(2);
        let mut curvature = Array2::<f64>::zeros((2, 2));
        for (&rate, &hit) in predictor.iter().zip(outcome.iter()) {
            let row = [1.0, rate.ln()];
            // Pᵢ = σ(β₀ + β₁ log rᵢ)
            let probability = 1.0 / (1.0 + (-(weights[0] + weights[1] * row[1])).exp());
            let residual = if hit { 1.0 } else { 0.0 } - probability;
            for a in 0..2 {
                // ∇ = Σᵢ (dᵢ − Pᵢ) xᵢ and −∇² = Σᵢ Pᵢ (1 − Pᵢ) xᵢ xᵢᵀ
                gradient[a] += residual * row[a];
                for b in 0..2 {
                    curvature[[a, b]] += probability * (1.0 - probability) * row[a] * row[b];
                }
            }
        }
        // β ← β + (−∇²)⁻¹ ∇
        weights = &weights + &curvature.solve(&gradient).unwrap();
    }
    weights
}
```

## Principles it rests on

- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Conrad, Tyner and Johnson (2023), Remote Sens. Environ. 288, 113499, [doi:10.1016/j.rse.2023.113499](https://doi.org/10.1016/j.rse.2023.113499) (continuous probability-of-detection functions from controlled releases)
