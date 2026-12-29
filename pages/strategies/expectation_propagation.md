# expectation_propagation

Also called: EP, moment matching.

Taught in: scientific ml (chapter 11).

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step gaussian family.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Map a hidden Gaussian field from readings that are not Gaussian, by replacing each reading with the Gaussian one that would move the rest of the field's estimate in the same way, one reading after another until they agree.

## What the name hides

That nothing promises it settles: with noise that allows outliers it can go round in circles, and it has to be damped.
That each pass needs the variance at every reading and an integral per reading, so it is dearer than Laplace's method for the same size.
What that buys is an answer that matches the mean and the spread and not only the peak, which is why it is the safer of the two with Student-t noise.
And that the kernel is taken as known.

## In maths

```text
each reading's density is replaced by exp(ν_n f_n − ½ τ_n f_n²);  Σ = (K_XX⁻¹ + diag(τ))⁻¹, m = Σ ν;  leave reading n out: v₋ₙ = (1/Σ_nn − τ_n)⁻¹, m₋ₙ = v₋ₙ (m_n/Σ_nn − ν_n);  the mean and variance (m̂, v̂) of p(y_n | f) 𝒩(f; m₋ₙ, v₋ₙ), by Gauss–Hermite quadrature;  τ_n = 1/v̂ − 1/v₋ₙ, ν_n = m̂/v̂ − m₋ₙ/v₋ₙ, damped by half;  then μ_* = K_*X (K_XX + diag(τ)⁻¹)⁻¹ (ν/τ), σ²_* = s² − diag(K_*X (K_XX + diag(τ)⁻¹)⁻¹ K_X*)
```

## Contract

The contract `latent_field_from_readings`, shared with [`laplace_latent_field`](laplace_latent_field.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `1` |
| input | `readings` | (sample) | `{reading}` |
| input | `queries` | (query, feature) | `1` |
| output | `mean` | (query) | `{value}` |
| output | `variance` | (query) | `{value}2` |

Settings: `kernel` = `squared_exponential`, `passes` = `100`, `nodes` = `40`, `damping` = `0.5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `approximate_posterior` | `input_noise_negligible` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*I*N**3 + M*N**2` | derived: in each of the I passes one factorisation and one triangular solve with N right-hand sides, for the variance at every reading, then one triangular solve of N² per query |
| memory | `2*N**2 + M*N` | derived: the kernel matrix and the solved N × N matrix, and the kernel between the queries and the readings |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: admitted. A feasible plan uses it, but a faster one was chosen.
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
- [`ExpectationPropagation`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-gp/src/pyrox_gp/_inference_nongauss.py#L1188) in `packages/pyrox-gp/src/pyrox_gp/_inference_nongauss.py`
- [`ExpectationPropagationMarkov`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-ssm/src/pyrox_ssm/_inference_nongauss_markov.py#L926) in `packages/pyrox-ssm/src/pyrox_ssm/_inference_nongauss_markov.py`

How the code differs from this entry:
Any kernel and any likelihood object, 20 quadrature nodes by default against the entry's 40, a stopping rule, and an evidence.
The second class is the same method on a time series, through a Kalman filter.

## Other notations

```tex
q(\vect{f}) \propto \mathcal{N}(\vect{f}; \vect{0}, \rPar{\mat{K}_{XX}}) \prod_n \exp(\nu_n f_n - \frac{1}{2} \tau_n f_n^2), \text{ with } \rEst{\gvect{\tau}} \text{ and } \rEst{\gvect{\nu}} \text{ standing in for the readings } \rIn{\vect{y}} \text{ at } \rIn{\mat{X}}
\tau_n, \nu_n \text{ such that } \rEst{q_{-n}}(f_n) \exp(\nu_n f_n - \frac{1}{2} \tau_n f_n^2) \text{ has the mean and variance of } \rPar{p(y_n \mid f_n)} \rEst{q_{-n}}(f_n)
\rOut{\gvect{\mu}_*} = \rPar{\mat{K}_{*X}} (\rPar{\mat{K}_{XX}} + \op{diag}(\rEst{\gvect{\tau}})^{-1})^{-1} (\rEst{\gvect{\nu}} / \rEst{\gvect{\tau}}), \text{ for the queries } \rIn{\mat{X}_*}
\rOut{\gvect{\sigma}^2_*} = \rPar{s^2} - \op{diag}(\rPar{\mat{K}_{*X}} (\rPar{\mat{K}_{XX}} + \op{diag}(\rEst{\gvect{\tau}})^{-1})^{-1} \rPar{\mat{K}_{*X}}^\top)
```

```jax
def expectation_propagation(
    features: Float[Array, "sample feature"],
    readings: Float[Array, "sample"],
    queries: Float[Array, "query feature"],
    *,
    log_density: Callable,
    lengthscale: float,
    amplitude: float,
    passes: int = 100,
    nodes: int = 40,
    damping: float = 0.5,
) -> tuple[Float[Array, "query"], Float[Array, "query"]]:
    # k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²)), with s² the amplitude
    def kernel(left, right):
        offset = einx.subtract("i d, j d -> i j d", left, right)
        distance = einx.sum("i j [d]", offset**2)
        return amplitude * jnp.exp(-distance / (2 * lengthscale**2))

    gram = kernel(features, features)
    points, weights = np.polynomial.hermite_e.hermegauss(nodes)

    def half_solve(precision, right):
        # L⁻¹ T^½ right, with L Lᵀ = I + T^½ K T^½ and T = diag(τ)
        root = jnp.sqrt(precision)
        inner = jnp.eye(readings.size) + root[:, None] * gram * root
        factor = jnp.linalg.cholesky(inner)
        return jax.scipy.linalg.solve_triangular(factor, root[:, None] * right, lower=True)

    def match(reading, mean, variance):
        # the mean and variance of p(y | f) 𝒩(f; mean, variance), by quadrature
        field = mean + jnp.sqrt(variance) * points
        log_weight = jnp.log(weights) + jax.vmap(log_density, (None, 0))(reading, field)
        share = jax.nn.softmax(log_weight)
        centre = jnp.sum(share * field)
        return centre, jnp.sum(share * (field - centre) ** 2)

    def one_pass(sites, _):
        precision, shift = sites
        # Σ = K − K T^½ B⁻¹ T^½ K, and m = Σ ν
        half = half_solve(precision, gram)
        covariance = gram - half.T @ half
        marginal, mean = jnp.diag(covariance), covariance @ shift
        # leave each reading out
        left_precision = 1 / marginal - precision
        left_shift = mean / marginal - shift
        centre, spread = jax.vmap(match)(readings, left_shift / left_precision, 1 / left_precision)
        # τ_n and ν_n that give the matched mean and variance
        new_precision = jnp.maximum(1 / spread - left_precision, 1e-9)
        new_shift = centre * (new_precision + left_precision) - left_shift
        precision = (1 - damping) * precision + damping * new_precision
        return (precision, (1 - damping) * shift + damping * new_shift), None

    start = (jnp.full(readings.size, 1e-9), jnp.zeros(readings.size))
    (precision, shift), _ = jax.lax.scan(one_pass, start, None, length=passes)
    cross = kernel(queries, features)
    half = half_solve(precision, cross.T)
    # μ_* = K_*X (ν − T^½ B⁻¹ T^½ K ν), and σ²_* = s² − diag(…)
    mean = cross @ shift - half.T @ half_solve(precision, (gram @ shift)[:, None])[:, 0]
    variance = amplitude - einx.sum("[n] m", half**2)
    return mean, variance
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Minka (2001), Expectation propagation for approximate Bayesian inference, UAI, [arXiv:1301.2294](https://arxiv.org/abs/1301.2294)
- Rasmussen and Williams (2006), Gaussian Processes for Machine Learning, MIT Press, §3.6, [doi:10.7551/mitpress/3206.001.0001](https://doi.org/10.7551/mitpress/3206.001.0001)
