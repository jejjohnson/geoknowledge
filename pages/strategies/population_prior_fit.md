# population_prior_fit

Also called: Bayesian feedback, maximum a posteriori fit, shrinkage to the population, empirical Bayes fit of one case.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit a model's parameters to a few readings of one case by balancing the misfit against the mean and spread of the parameters the other cases turned out to have.

## What the name hides

That the other cases are taken to be like this one: the answer is pulled towards their mean, and a case that is genuinely unlike them is fitted worst of all.
That their mean and spread are treated as known, though they were estimated from as few cases as there are.
That the readings are taken to be independent with one error each, and that the pull is a Gaussian prior on the parameters as they are written, so writing a rate as its logarithm is a different prior.

## In maths

```text
θ̂ = argmin_θ Σᵢ ((yᵢ − fᵢ(θ)) / σ)² + Σⱼ ((θⱼ − mⱼ) / sⱼ)², with mⱼ and sⱼ the mean and spread over the K other cases of Θ; I Gauss–Newton steps from θ = m, the slopes by central differences of one hundredth of sⱼ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `readings` | (obs) | `{value}` |
| input | `others` | (sample, param) | `{parameter}` |
| output | `parameters` | (param) | `{parameter}` |

Settings: `steps` = `20`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `penalised_least_squares` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*p + I*(2*p*N + 2*p**2*N + p**3)` | derived: the mean and spread of K rows of p parameters, then I steps, each 2 p answers of N readings by central differences, their p by p normal matrix and its factorisation |
| memory | `K*p + p**2 + N` | derived: the other cases, the normal matrix of the p parameters, and the readings |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives penalised_least_squares).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives penalised_least_squares).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives penalised_least_squares).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives penalised_least_squares).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives penalised_least_squares).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives penalised_least_squares).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives penalised_least_squares).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives penalised_least_squares).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives penalised_least_squares).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: admitted. It is in the plan selection chose.
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives penalised_least_squares).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives penalised_least_squares).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives penalised_least_squares).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives penalised_least_squares).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives penalised_least_squares).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives penalised_least_squares).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives penalised_least_squares).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives penalised_least_squares).

## In GeoStack

Searched for and not found.
Searched: The same ten libraries, for: shrinkage, population_prior, hierarchical, and argminax and gaussx for a Gauss-Newton solve. argminax has the solve (GaussNewtonCG, an optimistix Gauss-Newton) and gaussx a Ledoit-Wolf shrinkage of an ensemble covariance; neither fits one case against the mean and spread of the other cases it is handed.

## Other notations

```tex
\rEst{\vect{m}} = \frac{1}{K} \sum_{k} \rIn{\gvect{\theta}_k}
\rEst{\vect{s}}^2 = \frac{1}{K - 1} \sum_{k} (\rIn{\gvect{\theta}_k} - \rEst{\vect{m}})^2
\rOut{\hat{\gvect{\theta}}} = \mathrm{argmin}_{\gvect{\theta}} \sum_i \left( \frac{\rIn{y_i} - \rEst{\vect{f}}(\gvect{\theta})_i}{\rPar{\sigma}} \right)^2 + \sum_j \left( \frac{\theta_j - \rEst{\vect{m}}_j}{\rEst{\vect{s}}_j} \right)^2, \text{ in } \rPar{I} \text{ steps}
```

```numpy
fitted = scipy.optimize.least_squares(lambda t: np.r_[(answer(t) - readings) / noise, (t - others.mean(0)) / others.std(0, ddof=1)], others.mean(0)).x
```

```jax
def population_prior_fit(
    readings: Float[Array, "obs"],
    others: Float[Array, "sample param"],
    *,
    answer: Callable[[Float[Array, "param"]], Float[Array, "obs"]],
    noise: float,
    steps: int = 20,
) -> Float[Array, "param"]:
    # m and s: what the other cases turned out to be
    mean = einx.mean("[sample] param", others)
    spread = jnp.std(others, axis=0, ddof=1)

    def misfit(parameters: Float[Array, "param"]) -> Float[Array, "obs+param"]:
        # the readings in errors, then the parameters in spreads of the others
        return jnp.concatenate([
            (answer(parameters) - readings) / noise,
            (parameters - mean) / spread,
        ])

    def step(parameters, _):
        # J by central differences of a hundredth of each parameter's spread
        nudge = jnp.diag(spread / 100.0)
        up = jax.vmap(lambda d: misfit(parameters + d))(nudge)
        down = jax.vmap(lambda d: misfit(parameters - d))(nudge)
        jacobian = einx.rearrange("param row -> row param", (up - down) / (spread[:, None] / 50.0))
        # Δ = (JᵀJ)⁻¹ Jᵀ r, one Gauss–Newton step
        normal = einx.dot("row a, row b -> a b", jacobian, jacobian)
        gradient = einx.dot("row param, row -> param", jacobian, misfit(parameters))
        operator = lx.MatrixLinearOperator(normal, lx.positive_semidefinite_tag)
        return parameters - lx.linear_solve(operator, gradient).value, None

    parameters, _ = jax.lax.scan(step, mean, None, length=steps)
    return parameters
```

```rust
fn population_prior_fit(
    readings: ArrayView1<f64>,
    others: ArrayView2<f64>,
    answer: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    noise: f64,
    steps: usize,
) -> Array1<f64> {
    // m and s: what the other cases turned out to be
    let mean = others.mean_axis(Axis(0)).unwrap();
    let spread = others.std_axis(Axis(0), 1.0);
    // the readings in errors, then the parameters in spreads of the others
    let misfit = |theta: ArrayView1<f64>| {
        let mut all = (&answer(theta) - &readings) / noise;
        all.append(Axis(0), ((&theta.to_owned() - &mean) / &spread).view()).unwrap();
        all
    };
    let mut theta = mean.clone();
    for _ in 0..steps {
        let residual = misfit(theta.view());
        let mut jacobian = Array2::zeros((residual.len(), theta.len()));
        for j in 0..theta.len() {
            // central differences of a hundredth of this parameter's spread
            let (mut up, mut down) = (theta.clone(), theta.clone());
            up[j] += spread[j] / 100.0;
            down[j] -= spread[j] / 100.0;
            let slope = (&misfit(up.view()) - &misfit(down.view())) / (spread[j] / 50.0);
            jacobian.column_mut(j).assign(&slope);
        }
        // Δ = (JᵀJ)⁻¹ Jᵀ r, one Gauss–Newton step
        let normal = jacobian.t().dot(&jacobian);
        let gradient = jacobian.t().dot(&residual);
        let delta = normal.factorizec(UPLO::Lower).unwrap().solvec(&gradient).unwrap();
        theta = &theta - &delta;
    }
    theta
}
```

## Principles it rests on

- `regression_to_the_mean`: A model fitted by its average squared error gives little weight to rare extremes, so it predicts them closer to the mean than they were.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sheiner, Beal, Rosenberg and Marathe (1979), Forecasting individual pharmacokinetics, Clinical Pharmacology & Therapeutics 26, 294–305, [doi:10.1002/cpt1979263294](https://doi.org/10.1002/cpt1979263294)

Last looked up on 2026-12-29.
