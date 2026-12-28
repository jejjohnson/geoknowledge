# hamiltonian_path_sampler

Also called: NUTS on the innovations, whitened Markov Gaussian process sampling.

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step samples.

Verb: `smooth`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw whole hidden paths given readings that are not Gaussian, by sampling the independent kicks that drive the path with Hamiltonian Monte Carlo.

## What the name hides

The change of variables: the kicks are independent beforehand, which is what lets the sampler take long steps; sampling the path itself is far slower.
That very sharp readings make the kicks depend on each other again and undo this.
The warm-up, and whether the chains have converged.
That a draw takes more steps as the series gets longer.
As written a step runs through the series one time after another; the path is a linear recursion of the kicks, so it could be split over time, which the bench has not tried.

## In maths

```text
z₁ = L_∞ ε₁, z_n = A z_{n−1} + L_Q ε_n, f_n = z_{n,1};  ε_n ~ 𝒩(0, I) beforehand;  ε⁽ᵏ⁾ ~ p(ε | y) ∝ 𝒩(ε; 0, I) Π_n p(y_n | f_n(ε)), k = 1 … K, by the no-U-turn sampler;  F_kn = f_n(ε⁽ᵏ⁾)
```

## Contract

The contract `path_draws_given_readings`, shared with [`auxiliary_kalman_sampler`](auxiliary_kalman_sampler.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `readings` | ({element}) | `{reading}` |
| output | `draws` | (draw, {element}) | `{value}` |

Settings: `draws` = `1000`, `warmup` = `300`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*K*L*N*D**2` | derived: K draws of L leapfrog steps, each one pass over the N times with its gradient (three times the pass), about 20 D² operations a time; the warm-up is left out |
| memory | `K*N` | derived: the K paths of N values |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `cell_count_path_v1` | referee | hamiltonian_path_sampler | independent draws per 1000 passes 10 (500_days), 4.8 (2000_days) | `evidence/geobench/cell_count_path_v1.json` |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: wrong answer (asked for robust_local_value; it gives approximate_posterior).
- `florida_current_in_the_days_ahead`, clause `follow_transport`: wrong answer (asked for recency_weighted_mean; it gives approximate_posterior).
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: wrong answer (asked for recency_weighted_mean; it gives approximate_posterior).
- `hidden_bloom_from_cell_counts`, clause `draw_log_concentration`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`markov_gp_from_innovations`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-ssm/src/pyrox_ssm/_markov.py#L1022) in `packages/pyrox-ssm/src/pyrox_ssm/_markov.py`
- [`markov_gp_innovations_sample`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-ssm/src/pyrox_ssm/_markov.py#L1154) in `packages/pyrox-ssm/src/pyrox_ssm/_markov.py`

How the code differs from this entry:
The walk from the kicks to the path, as a NumPyro site; the sampler is NumPyro's, called by the user, who can sample the covariance's parameters with it.

## Other notations

```tex
\rEst{\gvect{\varepsilon}_n} \sim \mathcal{N}(\vect{0}, \mat{I}), \text{ and } \vect{z}_n = \rPar{\mat{A}} \vect{z}_{n-1} + \mat{L}_Q \rEst{\gvect{\varepsilon}_n}, \text{ from } \vect{z}_1 = \mat{L}_\infty \gvect{\varepsilon}_1, \text{ with } \rPar{\mat{Q}} = \mat{L}_Q \mat{L}_Q^\top \text{ and } \rPar{\mat{P}_\infty} = \mat{L}_\infty \mat{L}_\infty^\top
\rOut{F_{kn}} = z_{n,1}(\gvect{\varepsilon}^{(k)}), \text{ with } \gvect{\varepsilon}^{(k)} \sim p(\gvect{\varepsilon} \mid \rIn{\vect{y}}) \propto \mathcal{N}(\gvect{\varepsilon}; \vect{0}, \mat{I}) \prod_n \rPar{p(y_n \mid f_n)}
```

```numpyro
def model(readings):
    kicks = numpyro.sample("kicks", dist.Normal(0, 1).expand([readings.size, state_size]).to_event(2))
    path = numpyro.deterministic("path", walk(kicks))
    numpyro.factor("readings", log_density(readings, path).sum())
MCMC(NUTS(model), num_warmup=warmup, num_samples=draws).run(key, readings)
```

```jax
def hamiltonian_path_sampler(
    readings: Float[Array, "element"],
    *,
    log_density: Callable,
    transition: Float[Array, "state state"],
    kick_covariance: Float[Array, "state state"],
    stationary_covariance: Float[Array, "state state"],
    draws: int = 1000,
    warmup: int = 300,
    key: PRNGKeyArray,
) -> Float[Array, "draw element"]:
    kick_factor = jnp.linalg.cholesky(kick_covariance)
    start_factor = jnp.linalg.cholesky(stationary_covariance)

    def walk(kicks):
        # z₁ = L_∞ ε₁, z_n = A z_{n−1} + L_Q ε_n, and f_n the first of z_n
        def advance(state, kick):
            state = transition @ state + kick_factor @ kick
            return state, state[0]

        first = start_factor @ kicks[0]
        _, later = jax.lax.scan(advance, first, kicks[1:])
        return jnp.concatenate([first[:1], later])

    def model():
        shape = (readings.size, transition.shape[0])
        normal = dist.Normal(0.0, 1.0).expand(shape).to_event(2)
        path = numpyro.deterministic("path", walk(numpyro.sample("kicks", normal)))
        numpyro.factor("readings", jnp.sum(log_density(readings, path)))

    sampler = MCMC(
        NUTS(model), num_warmup=warmup, num_samples=draws, progress_bar=False
    )
    sampler.run(key)
    return sampler.get_samples()["path"]
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hoffman and Gelman (2014), The No-U-Turn sampler, J. Mach. Learn. Res. 15, 1593–1623
- Papaspiliopoulos, Roberts and Sköld (2007), A general framework for the parametrization of hierarchical models, Statist. Sci. 22, 59–73, [doi:10.1214/088342307000000014](https://doi.org/10.1214/088342307000000014)
