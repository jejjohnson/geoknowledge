# bootstrap_interval

Also called: nonparametric bootstrap.

Taught in: maths (chapter 8).

Sits at: evaluation solve (evaluation stack, execute tier), step mean with interval.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error.

## What the name hides

That drawing members at random treats them as interchangeable.
A sample with a trend is not, and needs its residuals resampled instead.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`resample_with_replacement`](resample_with_replacement.md) | `simulation` | A new sample of the same size, drawn from the members of the sample with repeats allowed. |
| 2 | [`maximum_likelihood`](maximum_likelihood.md) | `fit_distribution` | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |

## In maths

```text
θ_b = fit(x*_b, u*_b), b = 1 … B: each resample draws n (value, covariate) pairs with replacement, and fit is maximum_likelihood's minimisation of 𝒥 by L-BFGS from the same start
```

## Contract

The contract `parameter_draws_with_a_covariate`, shared with [`maximum_likelihood`](maximum_likelihood.md), [`posterior_sampling`](posterior_sampling.md), [`variational_inference`](variational_inference.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `stationary` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*I*p*10*n` | illustrative |
| memory | `B*p + p*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (needs stationary = True; declared False).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: wrong answer (needs stationary = True; declared False).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (needs stationary = True; declared False).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (needs stationary = True; declared False).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives calibrated_interval).
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives calibrated_interval).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives calibrated_interval).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "bootstrap" (nothing) and "resampl" (resampling of images and grids only), and pyrox-xtreme at ef0ce2b.
Nothing resamples a sample to get an interval.

## Other notations

```tex
\rOut{\gvect{\theta}^{(b)}} = \mathrm{argmin}_{\gvect{\theta}} \rEst{\mathcal{J}(\gvect{\theta})}|_{(\rIn{\vect{x}}, \rIn{\vect{u}})_{\rEst{J_{b,i}}}}, \ b = 1, \ldots, \rPar{B}, \text{ each pair } (\rIn{x_i}, \rIn{u_i}) \text{ drawn with } \rPar{p(x; \gvect{\theta}, u)}
```

```scipy
stats.bootstrap((sample,), fit, n_resamples=1000)
```

```jax
def bootstrap_interval(
    sample: Float[Array, "sample"],
    covariate: Float[Array, "sample"],
    *,
    log_density: Callable[[Float[Array, ""], Float[Array, ""], Float[Array, "param"]], Float[Array, ""]],
    initial: Float[Array, "param"],
    resamples: int = 1000,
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

    def refit(subkey):
        # (x*, u*): n pairs drawn with replacement, then θ_b = fit(x*, u*)
        chosen = jax.random.randint(subkey, sample.shape, 0, sample.size)
        estimate, _ = fit(sample[chosen], covariate[chosen])
        return estimate

    parameter_draws = jax.vmap(refit)(jax.random.split(key, resamples))
    return parameter_draws
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Efron (1979), Bootstrap Methods: Another Look at the Jackknife, The Annals of Statistics 7, 1–26, [doi:10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
