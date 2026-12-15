# posterior_sampling

Also called: MCMC, NUTS.

Taught in: scientific ml (chapter 11), algorithms (chapter 22).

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
θ_k ~ p(θ | x) ∝ p(θ) Π_i p(x_i; θ, u_i),  k = 1 … K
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
| time | `10.8*(K*L*n) + 0.0929*(K*L*n*p)` | measured, `numpyro` notation, in `geobench/costs/fourth_batch.json`, timed at K from 250 to 500, L from 40 to 80, n from 40000 to 80000, p from 16 to 64 |
| memory | `K*p + p*n` | derived: the K draws of p parameters, and the n by p data |
| accuracy | `data_dependent` | data dependent |
| approximation | `0` | cited: Robert and Casella (2004), Monte Carlo Statistical Methods, 2nd ed.: averages over an ergodic chain converge to the posterior's expectations as the draws grow, so more draws bring it as close as asked |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_annual_maxima`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: admitted. It is in the plan selection chose.
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GeneralizedExtremeValueDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py#L41) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py`
- [`GeneralizedParetoDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py#L33) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py`

How the code differs from this entry:
The library gives the two families as NumPyro distributions; the model that ties their parameters to a covariate and the sampler (NumPyro's NUTS) are the caller's.

## Other notations

```tex
\gvect{\theta}^{(k)} \sim p(\gvect{\theta} \mid \vect{x}) \propto p(\gvect{\theta}) \prod_i p(x_i; \gvect{\theta}, u_i)
```

```numpyro
MCMC(HMC(model, num_steps=L, trajectory_length=None), num_warmup=K // 4, num_samples=K).run(key, sample, covariate)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
