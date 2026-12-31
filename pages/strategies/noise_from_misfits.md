# noise_from_misfits

Also called: learning the model error, innovation likelihood, evidence maximisation, adaptive filtering.

Lives: in memory.

Sits at: inference target (inference stack, spec tier), step model error; model uncertainty (model stack, spec tier), word the step.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Learn how unpredictable each part of a system is from the misfits of a Kalman filter.
Run the filter over the record with a guess of the noise, score every forecast against the data before using them, and move the guess until the data were as probable as they can be.

## What the name hides

That everything else in the filter is right: whatever the model gets wrong is booked as noise.
That a better noise hardly helps by itself.
On real sea level across the Gulf Stream, read on a fixed round, the map missed by 18.6 cm with the noise learned and by 18.7 cm with one size everywhere, and even the noise measured on the full maps gave 18.6 cm.
It pays once the filter uses it to choose where to look: 14.9 against 17.2 cm.
That the score has to be the misfits of data not yet used, and never the filter's own error bars: tuned on those, the filter reported an error of 1.2 cm where the real one was 21.7 cm.
And that a part seldom seen is set by the prior.

## In maths

```text
σ̂ = σ₀ exp(θ̂), θ̂ = argmin_θ 𝒥(θ) = ½ Σ_t (r_tᵀ Σ_{y,t}⁻¹ r_t + log|2π Σ_{y,t}|) + ½ θᵀ Λ θ, by BFGS from θ = 0; r_t = y_t − μ_t[a_t] and Σ_{y,t} = P_t[a_t, a_t] + σ_ε² I, at the cells a_t seen at time t, come from a Kalman filter run with the model F and the noise Σ_η = diag(σ) C diag(σ), C the correlation of the noise between cells, from a start covariance P₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (time, obs) | `{value}` |
| input | `visited` | (time, obs) | `1` |
| output | `noise` | (cell) | `{value}` |

Settings: `first_guess` = `4`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `noise_that_explains_the_misfits` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*I*T*(4*N**3 + 2*N**2*M + M**3)` | derived: I iterations, each a gradient by automatic differentiation, about four runs of the filter; a time step carries the covariance forward with two products of N by N matrices, 2 N³ operations each, takes the product of the M columns seen off it, 2 N² M, and factors the M by M covariance of the misfits |
| memory | `T*(2*N**2 + 2*N*M + M**2)` | derived: the reverse sweep keeps, for every time step, the covariance before and after the update, its M columns as they are and divided by the factor, and that factor |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_noise_learned_v1` | real truth | noise_from_misfits | skill 0.01 (baseline), 0.01 (against_the_spread_of_the_readings), -0.00 (against_the_noise_of_the_full_maps), -0.35 (tuned_on_its_own_error_bars), 0.00 (a_model_that_forgets_nothing), 0.01 (first_guess_of_4_cm), 0.01 (one_year_of_readings) | `evidence/geobench/gulf_stream_noise_learned_v1.json` |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives noise_that_explains_the_misfits).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives noise_that_explains_the_misfits).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives noise_that_explains_the_misfits).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives noise_that_explains_the_misfits).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (asked for best_estimate; it gives noise_that_explains_the_misfits).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives noise_that_explains_the_misfits).
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: wrong answer (asked for best_estimate; it gives noise_that_explains_the_misfits).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives noise_that_explains_the_misfits).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack 15a49f3, for "innovation", "desroziers", "evidence" and "adaptive". filterax has the pieces: desroziers_R_estimate and desroziers_innovation_cov check the size of the assumed errors from the misfits (src/filterax/_diagnostics.py), and its ensemble filters return each cycle's log likelihood. gaussx_infer's kalman_filter is nearest: an exact, differentiable filter that takes the process noise and returns the log likelihood, so the fit is an optimiser away.
None fits the noise of a model to it.

## Other notations

```tex
\rEst{\vect{r}_t} = \rIn{\vect{y}_t} - \rEst{\gvect{\mu}_t(\gvect{\theta})}[\rIn{\vect{a}_t}], \ \rEst{\gmat{\Sigma}_{y,t}} = \rEst{\mat{P}_t(\gvect{\theta})}[\rIn{\vect{a}_t}, \rIn{\vect{a}_t}] + \rPar{\sigma_\varepsilon^2} \mat{I}
\rEst{\mathcal{J}(\gvect{\theta})} = \frac{1}{2} \sum_t (\rEst{\vect{r}_t}^\top \rEst{\gmat{\Sigma}_{y,t}}^{-1} \rEst{\vect{r}_t} + \log \vert 2 \pi \rEst{\gmat{\Sigma}_{y,t}} \vert) + \frac{1}{2} \gvect{\theta}^\top \rPar{\gmat{\Lambda}} \gvect{\theta}
\rOut{\gvect{\sigma}_\eta} = \rPar{\sigma_0} \exp(\rEst{\hat{\gvect{\theta}}}), \ \rEst{\hat{\gvect{\theta}}} = \mathrm{argmin}_{\gvect{\theta}} \rEst{\mathcal{J}(\gvect{\theta})}
```

```scipy
noise = first_guess * np.exp(optimize.minimize(cost, np.zeros(N), args=(observed, visited), method='BFGS').x)
```

```jax
def noise_from_misfits(
    observed: Float[Array, "time obs"],
    visited: Int[Array, "time obs"],
    *,
    model: Float[Array, "cell cell"],
    correlation: Float[Array, "cell cell"],
    prior_precision: Float[Array, "cell cell"],
    start_covariance: Float[Array, "cell cell"],
    noise_variance: float,
    first_guess: float,
) -> Float[Array, "cell"]:
    identity = jnp.eye(observed.shape[1], dtype=observed.dtype)

    def cost(theta, _):
        # Σ_η = diag(σ) C diag(σ), σ = σ₀ exp(θ)
        sigma = first_guess * jnp.exp(theta)
        model_noise = einx.multiply("i, i j, j -> i j", sigma, correlation, sigma)

        def cycle(belief, record):
            mean, covariance = belief
            data, cells = record
            # μ_t = F μ, P_t = F P Fᵀ + Σ_η
            mean = model @ mean
            covariance = model @ covariance @ model.T + model_noise
            # r_t = y_t − μ_t[a_t], Σ_y = P_t[a_t, a_t] + σ_ε² I, before the data are used
            misfit = data - mean[cells]
            cross = covariance[:, cells]
            factor = jnp.linalg.cholesky(cross[cells] + noise_variance * identity)
            white = jax.scipy.linalg.solve_triangular(factor, misfit, lower=True)
            half = jax.scipy.linalg.solve_triangular(factor, cross.T, lower=True)
            # −log 𝒩(r_t; 0, Σ_y) = ½ (rᵀ Σ_y⁻¹ r + log|2π Σ_y|)
            log_det = 2 * jnp.sum(jnp.log(jnp.diagonal(factor))) + data.size * jnp.log(2 * jnp.pi)
            surprise = 0.5 * (white @ white + log_det)
            # the analysis, from the same factor of Σ_y
            return (mean + half.T @ white, covariance - half.T @ half), surprise

        start = (jnp.zeros(theta.shape), start_covariance)
        _, surprise = jax.lax.scan(cycle, start, (observed, visited))
        # 𝒥(θ) = Σ_t −log 𝒩(r_t; 0, Σ_y) + ½ θᵀ Λ θ
        return jnp.sum(surprise) + 0.5 * theta @ prior_precision @ theta

    # θ̂ = argmin 𝒥, from the first guess
    start = jnp.zeros(model.shape[0], dtype=observed.dtype)
    solution = optx.minimise(cost, optx.BFGS(rtol=1e-4, atol=1e-4), start)
    noise = first_guess * jnp.exp(solution.value)
    return noise
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `marking_its_own_work`: A method that changes its own settings improves whatever score it is given, so the score has to come from data it has not used yet, and a rule that chooses the data is judged on data it did not choose; scored by its own error bars, a method learns to report small ones.

## Sources

- Schweppe (1965), Evaluation of likelihood functions for Gaussian signals, IEEE Transactions on Information Theory 11, 61–70, [doi:10.1109/TIT.1965.1053737](https://doi.org/10.1109/TIT.1965.1053737) (the likelihood of a record from the one-step misfits)
- Dee (1995), On-line Estimation of Error Covariance Parameters for Atmospheric Data Assimilation, Monthly Weather Review 123, 1128–1145, [doi:10.1175/1520-0493(1995)123<1128:OLEOEC>2.0.CO;2](https://doi.org/10.1175/1520-0493%281995%29123%3C1128%3AOLEOEC%3E2.0.CO%3B2) (the noise of a model fitted to the misfits by maximum likelihood)
- Tandeo et al. (2020), A Review of Innovation-Based Methods to Jointly Estimate Model and Observation Error Covariance Matrices in Ensemble Data Assimilation, Monthly Weather Review 148, 3973–3994, [doi:10.1175/MWR-D-19-0240.1](https://doi.org/10.1175/MWR-D-19-0240.1) (a review of ways to learn the model and observation errors)
