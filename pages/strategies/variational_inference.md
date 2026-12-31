# variational_inference

Also called: VI, ELBO maximisation.

Taught in: scientific ml (chapter 11).

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step gaussian family.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Approximate a posterior by the member of a simple family that is closest to it, found by optimisation.

## What the name hides

The family, which the answer cannot leave: a Gaussian with independent parts reports no correlations because it has none to report.
The measure of closeness used makes the fit too narrow rather than too wide.
And that the optimiser reaching a plateau says nothing about how good the approximation is.

## In maths

```text
ν* = argmax_ν E_{q(θ; ν)}[log p(x, θ) − log q(θ; ν)], q a Gaussian with independent parts (ν its means and log standard deviations), the expectation by M reparameterised draws at each of K Adam steps; then θ_k ~ q(θ; ν*)
```

## Contract

The contract `parameter_draws_with_a_covariate`, shared with [`bootstrap_interval`](bootstrap_interval.md), [`maximum_likelihood`](maximum_likelihood.md), [`posterior_sampling`](posterior_sampling.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `closest_in_the_family` | none |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*n*F` | derived: K optimisation steps, each the model's log density over the n observations, F operations each |
| memory | `n` | derived: the n observations |
| accuracy | `data_dependent` | data dependent |
| approximation | `1` | cited: Blei, Kucukelbir and McAuliffe (2017), Variational inference: a review for statisticians, JASA 112(518), 859–877: the optimum is the member of the chosen family closest to the posterior, not the posterior, unless the family holds it |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (asked for best_estimate; it gives closest_in_the_family, approximate_posterior).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: admitted. It is in the plan selection chose.
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: wrong answer (asked for best_estimate; it gives closest_in_the_family, approximate_posterior).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives closest_in_the_family, approximate_posterior).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives closest_in_the_family, approximate_posterior).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`elbo`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py#L321) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py`
- [`variational_elbo_mc`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gp/_elbo.py#L111) in `packages/gaussx-infer/src/gaussx_infer/_gp/_elbo.py`

How the code differs from this entry:
It evaluates the objective; the optimisation over the family is NumPyro's or the caller's.

**jejjohnson/pyrox** (GeoML), read.
- [`svgp_elbo`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_inference.py#L164) in `packages/pyrox-gp/src/pyrox_gp/_inference.py`

How the code differs from this entry:
It evaluates the objective; the optimisation over the family is NumPyro's or the caller's.

## Other notations

```tex
\rEst{\gvect{\nu}} = \mathrm{argmax}_{\gvect{\nu}} \mathbb{E}_{\rEst{q(\gvect{\theta}; \gvect{\nu})}} [ \log \rPar{p(\gvect{\theta})} - \rEst{\mathcal{J}(\gvect{\theta})} - \log \rEst{q(\gvect{\theta}; \gvect{\nu})} ], \text{ by } \rPar{K} \text{ Adam steps on } \rPar{M} \text{ draws}
\rOut{\gvect{\theta}^{(k)}} \sim \rEst{q(\gvect{\theta}; \gvect{\nu})}, \text{ with } \rEst{\mathcal{J}(\gvect{\theta})} \text{ from } \rIn{x_i}, \rIn{u_i} \text{ and } \rPar{p(x; \gvect{\theta}, u)}
```

```numpyro
svi_result = SVI(model, AutoNormal(model), optax_to_numpyro(optimiser), Trace_ELBO()).run(key, steps, observed)
```

```jax
def variational_inference(
    sample: Float[Array, "sample"],
    covariate: Float[Array, "sample"],
    *,
    log_density: Callable[[Float[Array, ""], Float[Array, ""], Float[Array, "param"]], Float[Array, ""]],
    initial: Float[Array, "param"],
    log_prior: Callable[[Float[Array, "param"]], Float[Array, ""]],
    draws: int = 4000,
    steps: int = 20000,
    mc_draws: int = 8,
    learning_rate: float = 1e-3,
    key: PRNGKeyArray,
) -> Float[Array, "draw param"]:
    # log p(x, θ) = log p(θ) + Σ_i log p(x_i; θ, u_i)
    def log_joint(theta):
        return log_prior(theta) + jnp.sum(jax.vmap(log_density, in_axes=(0, 0, None))(sample, covariate, theta))

    def negative_elbo(nu, subkey):
        mean, log_scale = nu
        # θ = m + exp(s) ε, reparameterised so the gradient passes through the draws
        theta = mean + jnp.exp(log_scale) * jax.random.normal(subkey, (mc_draws, mean.size))
        # −E_q[log p(x, θ) − log q(θ; ν)], with E_q[−log q] = Σ s + const
        return -jnp.mean(jax.vmap(log_joint)(theta)) - jnp.sum(log_scale)

    optimiser = optax.adam(learning_rate)

    def update(carry, subkey):
        nu, state = carry
        changes, state = optimiser.update(jax.grad(negative_elbo)(nu, subkey), state)
        return (optax.apply_updates(nu, changes), state), None

    # ν* by K Adam steps, from q centred on the start with unit spread
    step_key, draw_key = jax.random.split(key)
    nu = (initial, jnp.zeros_like(initial))
    (nu, _), _ = jax.lax.scan(update, (nu, optimiser.init(nu)), jax.random.split(step_key, steps))
    # θ_k ~ q(θ; ν*)
    mean, log_scale = nu
    parameter_draws = mean + jnp.exp(log_scale) * jax.random.normal(draw_key, (draws, mean.size))
    return parameter_draws
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Blei, Kucukelbir and McAuliffe (2017), Variational Inference: A Review for Statisticians, Journal of the American Statistical Association 112, 859–877, [doi:10.1080/01621459.2017.1285773](https://doi.org/10.1080/01621459.2017.1285773)
- Kingma and Welling (2013), Auto-Encoding Variational Bayes, [arXiv:1312.6114](https://arxiv.org/abs/1312.6114)
