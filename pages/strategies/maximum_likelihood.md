# maximum_likelihood

Also called: MLE.

Taught in: scientific ml (chapter 8).

Sits at: inference approximation (inference stack, spec tier), step laplace; inference solve (inference stack, execute tier), step gradient descent.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature.

## What the name hides

The distribution family and how its parameters depend on a covariate, which are settings.
That the error is a large-sample formula: the draws it returns come from the Gaussian its curvature gives.
And that for a heavy-tailed family the likelihood can have no maximum at all.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`negative_log_likelihood`](negative_log_likelihood.md) | `accumulation` | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| 2 | [`descent_update`](descent_update.md) | `inversion` | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |
| 3 | [`laplace_covariance`](laplace_covariance.md) | `estimation` | Error covariance of an estimate, from the curvature of the cost at its minimum. |

## In maths

```text
θ̂ = argmin_θ 𝒥(θ), 𝒥(θ) = − Σ_i log p(x_i; θ, u_i), by L-BFGS until the gradient has fallen by a tolerance; Σ_θ ≈ (∇²𝒥(θ̂))⁻¹, the Hessian by automatic differentiation and inverted through its Cholesky factor; θ_k ~ 𝒩(θ̂, Σ_θ), k = 1 … K
```

## Contract

The contract `parameter_draws_with_a_covariate`, shared with [`bootstrap_interval`](bootstrap_interval.md), [`posterior_sampling`](posterior_sampling.md), [`variational_inference`](variational_inference.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `asymptotic_regime` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*p*10*n` | derived: I iterations, each a gradient by finite differences: one pass over the n values for each of the p parameters, about ten operations per log density |
| memory | `p*n` | derived: the derivative of each of the n log densities in each of the p parameters |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `madrid_hottest_day_v1` | real truth | maximum_likelihood | skill 0.36 (baseline), 0.17 (last_fifteen_years) | `evidence/geobench/madrid_hottest_day_v1.json` |
| `large_leak_sizes_v1` | real truth | maximum_likelihood | skill -0.00 (baseline), 0.07 (against_a_light_tail), -0.06 (every_size), 0.00 (higher_threshold), -0.00 (mean_of_each_source), -0.00 (same_aircraft), -0.00 (same_season), -0.04 (ten_leaks), -0.01 (twenty_leaks) | `evidence/geobench/large_leak_sizes_v1.json` |

## Where it is used

A step of [`bootstrap_interval`](bootstrap_interval.md).

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (needs asymptotic_regime = True; declared False).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (needs asymptotic_regime = True; declared False).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (needs asymptotic_regime = True; declared False).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: admitted. It is in the plan selection chose.
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives best_estimate, calibrated_interval).
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: admitted. It is in the plan selection chose.
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives best_estimate, calibrated_interval).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`EnsembleMAP`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox/src/pyrox/inference/_ensemble.py#L246) in `packages/pyrox/src/pyrox/inference/_ensemble.py`

How the code differs from this entry:
It runs several optimisations of a NumPyro model from different starts and returns their best parameters.
It returns no draws; it was not checked whether it returns a covariance to draw from.

## Other notations

```tex
\rEst{\hat{\gvect{\theta}}} = \mathrm{argmin}_{\gvect{\theta}} \rEst{\mathcal{J}(\gvect{\theta})}, \ \rEst{\mathcal{J}(\gvect{\theta})} = -\sum_i \log \rPar{p(x; \gvect{\theta}, u)}|_{\rIn{x_i}, \rIn{u_i}}
\rEst{\gmat{\Sigma}_\theta} = (\nabla^2 \rEst{\mathcal{J}(\gvect{\theta})}|_{\rEst{\hat{\gvect{\theta}}}})^{-1}, \text{ and } \rOut{\gvect{\theta}^{(k)}} \sim \mathcal{N}(\rEst{\hat{\gvect{\theta}}}, \rEst{\gmat{\Sigma}_\theta})
```

```scipy
optimize.minimize(negative_log_likelihood, initial, args=(sample, covariate))
```

```jax
def maximum_likelihood(
    sample: Float[Array, "sample"],
    covariate: Float[Array, "sample"],
    *,
    log_density: Callable[[Float[Array, ""], Float[Array, ""], Float[Array, "param"]], Float[Array, ""]],
    initial: Float[Array, "param"],
    draws: int = 1000,
    tolerance: float = 1e-8,
    max_iterations: int = 500,
    key: PRNGKeyArray,
) -> Float[Array, "draw param"]:
    def fit(sample, covariate):
        # 𝒥(θ) = − Σ_i log p(x_i; θ, u_i)
        def cost(theta):
            return -jnp.sum(jax.vmap(log_density, in_axes=(0, 0, None))(sample, covariate, theta))

        # θ̂ = argmin 𝒥, by L-BFGS until the gradient has fallen by the tolerance
        optimiser = optax.lbfgs()
        value_and_gradient = optax.value_and_grad_from_state(cost)
        first_norm = jnp.linalg.norm(jax.grad(cost)(initial))

        def keep_going(carry):
            _, _, norm, taken = carry
            return jnp.logical_and(norm > tolerance * first_norm, taken < max_iterations)

        def iterate(carry):
            theta, state, _, taken = carry
            value, gradient = value_and_gradient(theta, state=state)
            updates, state = optimiser.update(gradient, state, theta, value=value, grad=gradient, value_fn=cost)
            theta = optax.apply_updates(theta, updates)
            _, gradient = value_and_gradient(theta, state=state)
            return theta, state, jnp.linalg.norm(gradient), taken + 1

        start = (initial, optimiser.init(initial), first_norm, 0)
        estimate, _, _, _ = jax.lax.while_loop(keep_going, iterate, start)
        return estimate, cost

    estimate, cost = fit(sample, covariate)
    # Σ_θ = (∇²𝒥(θ̂))⁻¹, through the Cholesky factor of the Hessian
    factor = jnp.linalg.cholesky(jax.hessian(cost)(estimate))
    # θ_k = θ̂ + L⁻ᵀ z_k, z_k standard normal, so that cov θ_k = (L Lᵀ)⁻¹
    noise = jax.random.normal(key, (draws, estimate.size))
    offsets = jax.scipy.linalg.solve_triangular(factor.T, noise.T, lower=False).T
    parameter_draws = estimate + offsets
    return parameter_draws
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Fisher (1922), On the mathematical foundations of theoretical statistics, Philosophical Transactions of the Royal Society A 222, 309–368, [doi:10.1098/rsta.1922.0009](https://doi.org/10.1098/rsta.1922.0009)
- Efron and Hinkley (1978), Assessing the accuracy of the maximum likelihood estimator: Observed versus expected Fisher information, Biometrika 65, 457–483, [doi:10.1093/biomet/65.3.457](https://doi.org/10.1093/biomet/65.3.457)
- Liu and Nocedal (1989), On the limited memory BFGS method for large scale optimization, Mathematical Programming 45, 503–528, [doi:10.1007/BF01589116](https://doi.org/10.1007/BF01589116)
