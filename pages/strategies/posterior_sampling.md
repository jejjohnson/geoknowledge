# posterior_sampling

Also called: MCMC, NUTS.

Taught in: scientific ml (chapter 11), algorithms (chapter 22).

Sits at: inference approximation (inference stack, spec tier), step samples.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error.

## What the name hides

The priors, which matter most when the sample is small, the sampler and its tuning, and whether the chains have converged.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`negative_log_likelihood`](negative_log_likelihood.md) | `accumulation` | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |

## In maths

```text
θ_k ~ p(θ | x) ∝ p(θ) Π_i p(x_i; θ, u_i), k = 1 … K, by Hamiltonian Monte Carlo: L leapfrog steps of size ε with an identity mass, a Metropolis test on the energy, K/4 draws discarded as warm-up, no adaptation of ε (numpyro tunes it during warm-up)
```

## Contract

The contract `parameter_draws_with_a_covariate`, shared with [`bootstrap_interval`](bootstrap_interval.md), [`maximum_likelihood`](maximum_likelihood.md), [`variational_inference`](variational_inference.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`, `draws` = `4000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `9.38*(K*L*n) + 0.144*(K*L*n*p)` | measured, `numpyro` notation, in `geobench/costs/fourth_batch.json`, timed at K from 250 to 500, L from 40 to 80, n from 40000 to 80000, p from 16 to 64 |
| memory | `K*p + p*n` | derived: the K draws of p parameters, and the n by p data |
| accuracy | `data_dependent` | data dependent |
| approximation | `0` | cited: Robert and Casella (2004), Monte Carlo Statistical Methods, 2nd ed.: averages over an ergodic chain converge to the posterior's expectations as the draws grow, so more draws bring it as close as asked |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: admitted. It is in the plan selection chose.
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: admitted. A feasible plan uses it, but a faster one was chosen.
- `estimate_heat_return_period`, clause `fit_annual_maxima`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: admitted. It is in the plan selection chose.
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (asked for best_estimate; it gives calibrated_interval, approximate_posterior).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: admitted. A feasible plan uses it, but a faster one was chosen.
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: wrong answer (asked for best_estimate; it gives calibrated_interval, approximate_posterior).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives calibrated_interval, approximate_posterior).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives calibrated_interval, approximate_posterior).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GeneralizedExtremeValueDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py#L41) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py`
- [`GeneralizedParetoDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py#L33) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py`

How the code differs from this entry:
The library gives the two families as NumPyro distributions; the model that ties their parameters to a covariate and the sampler (NumPyro's NUTS) are the caller's.

## Other notations

```tex
\rEst{U(\gvect{\theta})} = -\log \rPar{p(\gvect{\theta})} + \rEst{\mathcal{J}(\gvect{\theta})}, \text{ with } \rEst{\mathcal{J}(\gvect{\theta})} \text{ from } \rIn{x_i}, \rIn{u_i} \text{ and } \rPar{p(x; \gvect{\theta}, u)}
\rOut{\gvect{\theta}^{(k)}} \text{: } \rPar{L} \text{ leapfrog steps of size } \rPar{\varepsilon} \text{ on } \rEst{U(\gvect{\theta})} + \frac{1}{2} \Vert \vect{r} \Vert^2 \text{ from a fresh momentum } \vect{r}, \text{ kept with chance } \min(1, e^{-\Delta H})
```

```numpyro
MCMC(HMC(model, num_steps=L, trajectory_length=None), num_warmup=K // 4, num_samples=K).run(key, sample, covariate)
```

```jax
def posterior_sampling(
    sample: Float[Array, "sample"],
    covariate: Float[Array, "sample"],
    *,
    log_density: Callable[[Float[Array, ""], Float[Array, ""], Float[Array, "param"]], Float[Array, ""]],
    initial: Float[Array, "param"],
    log_prior: Callable[[Float[Array, "param"]], Float[Array, ""]],
    draws: int = 4000,
    leapfrog_steps: int = 20,
    step_size: float = 0.01,
    key: PRNGKeyArray,
) -> Float[Array, "draw param"]:
    # U(θ) = −log p(θ) − Σ_i log p(x_i; θ, u_i)
    def potential(theta):
        likelihood = jnp.sum(jax.vmap(log_density, in_axes=(0, 0, None))(sample, covariate, theta))
        return -log_prior(theta) - likelihood

    force = jax.grad(potential)

    def transition(theta, subkey):
        momentum_key, accept_key = jax.random.split(subkey)
        momentum = jax.random.normal(momentum_key, theta.shape)

        # L leapfrog steps of size ε
        def leapfrog(state, _):
            position, moment = state
            moment = moment - 0.5 * step_size * force(position)
            position = position + step_size * moment
            moment = moment - 0.5 * step_size * force(position)
            return (position, moment), None

        (proposal, moment), _ = jax.lax.scan(leapfrog, (theta, momentum), None, length=leapfrog_steps)
        # the Metropolis test on H = U + ½ ‖r‖²
        before = potential(theta) + 0.5 * jnp.sum(momentum**2)
        after = potential(proposal) + 0.5 * jnp.sum(moment**2)
        accept = jnp.log(jax.random.uniform(accept_key)) < before - after
        theta = jnp.where(accept, proposal, theta)
        return theta, theta

    # K/4 warm-up draws discarded, then K kept
    warmup = draws // 4
    _, chain = jax.lax.scan(transition, initial, jax.random.split(key, warmup + draws))
    return chain[warmup:]
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Duane et al. (1987), Hybrid Monte Carlo, Physics Letters B 195, 216–222, [doi:10.1016/0370-2693(87)91197-X](https://doi.org/10.1016/0370-2693%2887%2991197-X) (Hamiltonian Monte Carlo, first published as hybrid Monte Carlo)
