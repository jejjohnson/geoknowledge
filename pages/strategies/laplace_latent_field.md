# laplace_latent_field

Also called: Laplace approximation, Laplace's method, GP classification, latent Gaussian model.

Taught in: scientific ml (chapter 11).

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step laplace; inference solve (inference stack, execute tier), step gradient descent.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Map a hidden Gaussian field from readings that are wet or dry, counts, yearly maxima or otherwise not Gaussian: find the most likely field, and read its uncertainty from how sharply the probability falls away around it.

## What the name hides

That one peak and its curvature stand for the whole posterior.
That is good for counts and for many wet or dry readings, and poor when the posterior leans to one side.
With noise that allows outliers, such as the Student-t, the curvature of a reading far from the field points the wrong way, so the steps can leave the peak and the answer has to be damped or found by another method.
And that the kernel is taken as known.

## In maths

```text
f̂ = argmax_f log p(y | f) − ½ fᵀ K_XX⁻¹ f, by Newton steps f ← K_XX (K_XX + W⁻¹)⁻¹ (f + W⁻¹ ∇ log p(y | f)), W = −∇∇ log p(y | f);  μ_* = K_*X ∇ log p(y | f̂), σ²_* = s² − diag(K_*X (K_XX + W⁻¹)⁻¹ K_X*), with the squared-exponential kernel
```

## Contract

The contract `latent_field_from_readings`, shared with [`expectation_propagation`](expectation_propagation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `1` |
| input | `readings` | (sample) | `{reading}` |
| input | `queries` | (query, feature) | `1` |
| output | `mean` | (query) | `{value}` |
| output | `variance` | (query) | `{value}2` |

Settings: `kernel` = `squared_exponential`, `steps` = `30`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `approximate_posterior` | `input_noise_negligible` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*N**3 + M*N**2` | derived: one factorisation of an N × N matrix in each of the I Newton steps, then one triangular solve of N² per query for its variance |
| memory | `N**2 + M*N` | derived: the kernel matrix and its factor, and the kernel between the queries and the readings |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: admitted. It is in the plan selection chose.
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives approximate_posterior).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives approximate_posterior).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives approximate_posterior).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives approximate_posterior).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives approximate_posterior).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives approximate_posterior).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives approximate_posterior).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives approximate_posterior).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives approximate_posterior).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives approximate_posterior).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives approximate_posterior).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives approximate_posterior).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives approximate_posterior).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives approximate_posterior).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives approximate_posterior).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives approximate_posterior).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives approximate_posterior).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`LaplaceInference`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-gp/src/pyrox_gp/_inference_nongauss.py#L616) in `packages/pyrox-gp/src/pyrox_gp/_inference_nongauss.py`
- [`LaplaceMarkovInference`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-ssm/src/pyrox_ssm/_inference_nongauss_markov.py#L390) in `packages/pyrox-ssm/src/pyrox_ssm/_inference_nongauss_markov.py`

How the code differs from this entry:
Any kernel and any likelihood object, with damped steps, a stopping rule instead of a fixed count, and the evidence for fitting the kernel.
The second class is the same method on a time series, through a Kalman filter.

## Other notations

```tex
\rEst{\hat{\vect{f}}} = \arg\max_{\vect{f}} \log \rPar{p(\vect{y} \mid \vect{f})} - \frac{1}{2} \vect{f}^\top \rPar{\mat{K}_{XX}}^{-1} \vect{f}, \text{ for the readings } \rIn{\vect{y}} \text{ at } \rIn{\mat{X}}
\rEst{\mat{W}} = -\nabla \nabla \log \rPar{p(\vect{y} \mid \vect{f})} \text{ at } \rEst{\hat{\vect{f}}}
\rOut{\gvect{\mu}_*} = \rPar{\mat{K}_{*X}} \nabla \log \rPar{p(\vect{y} \mid \vect{f})} \text{ at } \rEst{\hat{\vect{f}}}, \text{ for the queries } \rIn{\mat{X}_*}
\rOut{\gvect{\sigma}^2_*} = \rPar{s^2} - \op{diag}(\rPar{\mat{K}_{*X}} (\rPar{\mat{K}_{XX}} + \rEst{\mat{W}}^{-1})^{-1} \rPar{\mat{K}_{*X}}^\top)
```

```jax
def laplace_latent_field(
    features: Float[Array, "sample feature"],
    readings: Float[Array, "sample"],
    queries: Float[Array, "query feature"],
    *,
    log_density: Callable,
    lengthscale: float,
    amplitude: float,
    steps: int = 30,
) -> tuple[Float[Array, "query"], Float[Array, "query"]]:
    # k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²)), with s² the amplitude
    def kernel(left, right):
        offset = einx.subtract("i d, j d -> i j d", left, right)
        distance = einx.sum("i j [d]", offset**2)
        return amplitude * jnp.exp(-distance / (2 * lengthscale**2))

    # log_density(y, f) is log p(y | f) of one reading
    slope = jax.vmap(jax.grad(log_density, argnums=1))
    bend = jax.vmap(jax.grad(jax.grad(log_density, argnums=1), argnums=1))
    gram = kernel(features, features)

    def curvature(field):
        # W^½ and the factor of B = I + W^½ K W^½, never K⁻¹
        weight = jnp.maximum(-bend(readings, field), 1e-9)
        root = jnp.sqrt(weight)
        inner = jnp.eye(readings.size) + root[:, None] * gram * root
        return weight, root, jnp.linalg.cholesky(inner)

    def newton(field, _):
        weight, root, factor = curvature(field)
        # b = W f + ∇ log p, and f ← K (b − W^½ B⁻¹ W^½ K b)
        pull = weight * field + slope(readings, field)
        solved = jax.scipy.linalg.cho_solve((factor, True), root * (gram @ pull))
        return gram @ (pull - root * solved), None

    field, _ = jax.lax.scan(newton, jnp.zeros(readings.size), None, length=steps)
    _, root, factor = curvature(field)
    cross = kernel(queries, features)
    # μ_* = K_*X ∇ log p(y | f̂)
    mean = cross @ slope(readings, field)
    # σ²_* = s² − diag(K_*X (K_XX + W⁻¹)⁻¹ K_X*)
    half = jax.scipy.linalg.solve_triangular(factor, (cross * root).T, lower=True)
    variance = amplitude - einx.sum("[n] m", half**2)
    return mean, variance
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Rasmussen and Williams (2006), Gaussian Processes for Machine Learning, MIT Press, §3.4, [doi:10.7551/mitpress/3206.001.0001](https://doi.org/10.7551/mitpress/3206.001.0001)
- Rue, Martino and Chopin (2009), Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations, J. R. Stat. Soc. B 71, 319–392, [doi:10.1111/j.1467-9868.2008.00700.x](https://doi.org/10.1111/j.1467-9868.2008.00700.x)
