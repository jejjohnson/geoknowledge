# auxiliary_kalman_sampler

Also called: auxiliary Kalman MCMC.

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step samples.

Verb: `smooth`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw whole hidden paths given readings that are not Gaussian, by replacing the readings with noisy copies of the current path, smoothing those exactly, and accepting or refusing the new path.

## What the name hides

That each new path stays close to the last: the step that keeps half the proposals shrinks as the series gets longer, so tens to hundreds of steps make one independent draw and the count grows with the series.
In geobench it gave one and a half to two times fewer independent draws than sampling the kicks for the same number of passes over the series, at the median day, and seven to fifteen times fewer at the worst day, where one step size for the whole series suits it least.
Each of its passes is also dearer, a Kalman filter's matrix products against one product with a vector.
Its case is a series long enough to fill a graphics card, since a pass can be split over time, or a density too rough for long leapfrog paths; the bench has tried neither.

## In maths

```text
one step from f: u = f + √(δ/2) ξ, ξ ~ 𝒩(0, I);  v(f) = u + (δ/2) ∇ log p(y | f);  f′ ~ q(· | v(f)) ∝ p(f′) 𝒩(v(f); f′, (δ/2) I), a Kalman filter and a backward draw;  accept f′ with chance min(1, [p(y | f′) 𝒩(u; f′, (δ/2) I) p(f′) q(f | v(f′))] / [p(y | f) 𝒩(u; f, (δ/2) I) p(f) q(f′ | v(f))]);  δ tuned to accept half during the warm-up
```

## Contract

The contract `path_draws_given_readings`, shared with [`hamiltonian_path_sampler`](hamiltonian_path_sampler.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `readings` | ({element}) | `{reading}` |
| output | `draws` | (draw, {element}) | `{value}` |

Settings: `warmup` = `2000`, `acceptance` = `0.5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*K*I*N*D**3` | derived: K independent draws of I steps each, every step two Kalman filters and one backward draw over the N times, about 20 D³ operations a time in each; the warm-up is left out |
| memory | `K*N` | derived: the K paths of N values |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `cell_count_path_v1` | referee | hamiltonian_path_sampler | independent draws per 1000 passes 7.3 (500_days), 2.2 (2000_days) | `evidence/geobench/cell_count_path_v1.json` |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: wrong answer (asked for robust_local_value; it gives approximate_posterior).
- `florida_current_in_the_days_ahead`, clause `follow_transport`: wrong answer (asked for recency_weighted_mean; it gives approximate_posterior).
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: wrong answer (asked for recency_weighted_mean; it gives approximate_posterior).
- `hidden_bloom_from_cell_counts`, clause `draw_log_concentration`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

Searched for and not found.
Searched: pyrox, gaussx, filterax and argminax at the commits geostack pins, for: auxiliary, Metropolis, particle Gibbs. gaussx's kalman_filter and rts_sample are the two passes it needs; nothing joins them.
Not planned: see what the bench found.

## Other notations

```tex
\rEst{\vect{u}} = \vect{f} + \sqrt{\rPar{\delta} / 2} \gvect{\xi}, \text{ and } \rEst{\vect{v}}(\vect{f}) = \rEst{\vect{u}} + \frac{\rPar{\delta}}{2} \nabla_{\vect{f}} \log \rPar{p(\vect{y} \mid \vect{f})}
\vect{f}^{\prime} \sim \rEst{q}(\cdot \mid \rEst{\vect{v}}(\vect{f})) \propto \rPar{p(\vect{f})} \mathcal{N}(\rEst{\vect{v}}; \vect{f}, \frac{\rPar{\delta}}{2} \mat{I}) \text{ taken at } \vect{f}^{\prime}
\rOut{\mat{F}} \text{ gains } \vect{f}^{\prime} \text{ with chance } \min(1, a(\vect{f}^{\prime}, \vect{f}) / a(\vect{f}, \vect{f}^{\prime})), \text{ and } \vect{f} \text{ again otherwise, with } a(\vect{f}^{\prime}, \vect{f}) = p(\vect{y} \mid \vect{f}^{\prime}) \mathcal{N}(\rEst{\vect{u}}; \vect{f}^{\prime}, \frac{\rPar{\delta}}{2} \mat{I}) p(\vect{f}^{\prime}) \rEst{q}(\vect{f} \mid \rEst{\vect{v}}(\vect{f}^{\prime})) \text{ for the readings } \rIn{\vect{y}}
```

```jax
def auxiliary_kalman_sampler(
    readings: Float[Array, "element"],
    *,
    log_density: Callable,
    kalman_filter: Callable,
    backward_draw: Callable,
    draws: int,
    warmup: int = 2000,
    acceptance: float = 0.5,
    key: PRNGKeyArray,
) -> Float[Array, "draw element"]:
    # kalman_filter(v, h): the filtered moments and log evidence of v = f + noise of
    # variance h under the prior; backward_draw(moments, key): one path from them
    likelihood = lambda path: jnp.sum(log_density(readings, path))
    slope = jax.grad(likelihood)
    normal = lambda x, mean, h: -jnp.sum((x - mean) ** 2) / (2 * h)

    def step(carry, inputs):
        path, log_h = carry
        subkey, tuning = inputs
        noise_key, path_key, accept_key = jax.random.split(subkey, 3)
        h = jnp.exp(log_h)
        # u = f + √h ξ and v(f) = u + h ∇ log p(y | f), with h = δ/2
        near = path + jnp.sqrt(h) * jax.random.normal(noise_key, path.shape)
        ahead = near + h * slope(path)
        moments, evidence = kalman_filter(ahead, h)
        proposal = backward_draw(moments, path_key)
        back = near + h * slope(proposal)
        _, back_evidence = kalman_filter(back, h)
        # q(f′ | v) = p(f′) 𝒩(v; f′, h) / evidence(v), so the priors cancel
        gain = likelihood(proposal) + normal(near, proposal, h) - likelihood(path)
        gain = gain - normal(near, path, h) + normal(back, path, h) - back_evidence
        gain = gain - normal(ahead, proposal, h) + evidence
        accept = jnp.log(jax.random.uniform(accept_key)) < gain
        path = jnp.where(accept, proposal, path)
        log_h = log_h + jnp.where(tuning, 0.1 * (accept - acceptance), 0.0)
        return (path, log_h), path

    total = warmup + draws
    inputs = (jax.random.split(key, total), jnp.arange(total) < warmup)
    start = (jnp.zeros(readings.shape), jnp.log(0.25))
    _, paths = jax.lax.scan(step, start, inputs)
    return paths[warmup:]
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Corenflos and Särkkä (2023), Auxiliary MCMC and particle Gibbs samplers for parallelisable inference in latent dynamical systems, [arXiv:2303.00301](https://arxiv.org/abs/2303.00301)
