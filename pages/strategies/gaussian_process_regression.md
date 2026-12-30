# gaussian_process_regression

Also called: GP regression, kriging in feature space.

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Predict a target from features as the mean of a Gaussian process conditioned on the training pairs, with a predictive variance at every query.

## What the name hides

The kernel and its hyperparameters, which set how smooth the function may be.
That the features are taken as exact: the variance counts the noise of the targets and the distance from the training data, not errors in the features themselves.
That exact training is cubic in the number of samples.

## In maths

```text
μ_* = K_*X (K_XX + σ² I)⁻¹ y, σ²_* = k_** − K_*X (K_XX + σ² I)⁻¹ K_X*, with the squared-exponential kernel k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²)) (so k_** = s²) and the solves by one Cholesky factor; σ²_* the variance of the function, without the targets' noise
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `1` |
| input | `targets` | (sample) | `{value}` |
| input | `queries` | (query, feature) | `1` |
| output | `mean` | (query) | `{value}` |
| output | `variance` | (query) | `{value}2` |

Settings: `kernel` = `squared_exponential`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `input_noise_negligible` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N**3 + M*N**2` | derived: one factorisation of the N × N kernel matrix, then one triangular solve of N² per query for its variance |
| memory | `N**2 + M*N` | derived: the kernel matrix and its factor, and the cross-kernel between the queries and the training samples |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `spain_yearly_rain_v1` | real truth | gaussian_process_regression | skill 0.19 (baseline), 0.19 (interval_away), 0.28 (interval_nearby), 0.05 (temperature_against_none), -0.51 (length_scale_too_short); the 90% interval held 87% | `evidence/geobench/spain_yearly_rain_v1.json` |
| `argo_lost_salinity_v1` | real truth | gaussian_process_regression | skill -0.96 (baseline), -0.96 (interval_in_other_water), 0.21 (interval_in_the_same_water), -6.50 (length_scale_too_short), 0.61 (below_200), -1.24 (interval_in_the_upper_200); the 90% interval held 92% | `evidence/geobench/argo_lost_salinity_v1.json` |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives calibrated_interval).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: undetermined (needs input_noise_negligible, which the sentence does not declare).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives calibrated_interval).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: undetermined (needs input_noise_negligible, which the sentence does not declare).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: admitted. It is in the plan selection chose.
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (needs input_noise_negligible = True; declared False).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GPPrior`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L81) in `packages/pyrox-gp/src/pyrox_gp/_models.py`
- [`ConditionedGP`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L623) in `packages/pyrox-gp/src/pyrox_gp/_models.py`

How the code differs from this entry:
The prior holds the kernel, the training inputs and the solver; conditioning on the targets (GPPrior.condition) gives the ConditionedGP that predicts.

## Other notations

```tex
\rEst{\gvect{\alpha}} = (\rEst{\mat{K}_{XX}} + \rPar{\sigma^2} \mat{I})^{-1} \rIn{\vect{y}}, \text{ and } \rOut{\gvect{\mu}_*} = \rEst{\mat{K}_{*X}} \rEst{\gvect{\alpha}}, \text{ with } \rEst{k(\vect{x}, \vect{x}^{\prime})} = \rPar{s^2} \exp(-\Vert \vect{x} - \vect{x}^{\prime} \Vert^2 / (2 \rPar{\ell}^2)) \text{ between } \rIn{\mat{X}} \text{ and } \rIn{\mat{X}_*}
\rOut{\gvect{\sigma}^2_*} = \rPar{s^2} - \op{diag}(\rEst{\mat{K}_{*X}} (\rEst{\mat{K}_{XX}} + \rPar{\sigma^2} \mat{I})^{-1} \rEst{\mat{K}_{*X}}^\top)
```

```numpy
mean = cross @ np.linalg.solve(gram + noise * np.eye(len(targets)), targets)
```

```jax
def gaussian_process_regression(
    features: Float[Array, "sample feature"],
    targets: Float[Array, "sample"],
    queries: Float[Array, "query feature"],
    *,
    lengthscale: float,
    amplitude: float,
    noise: float,
) -> tuple[Float[Array, "query"], Float[Array, "query"]]:
    # k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²))
    def kernel(left, right):
        distance = einx.sum("i j [d]", einx.subtract("i d, j d -> i j d", left, right) ** 2)
        return amplitude * jnp.exp(-distance / (2 * lengthscale**2))

    # K_XX + σ² I, factored once
    gram = kernel(features, features) + noise * jnp.eye(targets.size)
    factor = jax.scipy.linalg.cho_factor(gram, lower=True)
    # α = (K_XX + σ² I)⁻¹ y, and μ_* = K_*X α
    cross = kernel(queries, features)
    weights = jax.scipy.linalg.cho_solve(factor, targets)
    mean = cross @ weights
    # σ²_* = s² − diag(K_*X (K_XX + σ² I)⁻¹ K_X*)
    reduction = einx.sum("m [n]", cross * jax.scipy.linalg.cho_solve(factor, cross.T).T)
    variance = amplitude - reduction
    return mean, variance
```

```rust
fn gaussian_process_regression(
    features: ArrayView2<f64>,
    targets: ArrayView1<f64>,
    queries: ArrayView2<f64>,
    lengthscale: f64,
    amplitude: f64,
    noise: f64,
) -> (Array1<f64>, Array1<f64>) {
    // k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²))
    let kernel = |a: ArrayView1<f64>, b: ArrayView1<f64>| {
        amplitude * (-(&a - &b).mapv(|d| d * d).sum() / (2.0 * lengthscale * lengthscale)).exp()
    };
    let n = targets.len();
    // K_XX + σ² I, factored once
    let gram = Array2::from_shape_fn((n, n), |(i, j)| {
        kernel(features.row(i), features.row(j)) + if i == j { noise } else { 0.0 }
    });
    let factor = gram.factorizec(UPLO::Lower).unwrap();
    // α = (K_XX + σ² I)⁻¹ y
    let weights = factor.solvec(&targets.to_owned()).unwrap();
    let queries_count = queries.nrows();
    let mut mean = Array1::zeros(queries_count);
    let mut variance = Array1::zeros(queries_count);
    for m in 0..queries_count {
        let cross = Array1::from_shape_fn(n, |j| kernel(queries.row(m), features.row(j)));
        // μ_* = K_*X α, and σ²_* = s² − K_*X (K_XX + σ² I)⁻¹ K_X*
        mean[m] = cross.dot(&weights);
        variance[m] = amplitude - cross.dot(&factor.solvec(&cross).unwrap());
    }
    (mean, variance)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Rasmussen and Williams (2006), Gaussian Processes for Machine Learning, MIT Press, [doi:10.7551/mitpress/3206.001.0001](https://doi.org/10.7551/mitpress/3206.001.0001)
