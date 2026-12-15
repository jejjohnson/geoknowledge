# gev_return_period

Also called: return period, recurrence interval.

Taught in: maths (chapter 15).

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution.

## What the name hides

That with a trend the answer is a different number for every block.
It reads one set of parameters and gives one answer; its error comes from applying it to every draw.

## In maths

```text
μ_t = μ₀ + μ₁ u_t;  R_t = 1 / (1 − F(y_level; μ_t, σ, ξ)),  F(y) = exp(−[1 + ξ (y − μ_t) / σ]₊^(−1/ξ))
```

## Contract

The contract `return_period_with_a_covariate`, shared with [`gpd_poisson_return_period`](gpd_poisson_return_period.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `level` | scalar | `{value}` |
| input | `covariate` | ({epoch}) | `{covariate}` |
| output | `period` | ({epoch}) | `{time}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*p` | illustrative |
| memory | `p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `read_probability_ratio`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `read_block_return_period`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate). It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`nonstationary_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py#L137) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py`
- [`gev_return_level`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py#L279) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py`

How the code differs from this entry:
With a trend it gives one effective period over a run of blocks, from their average chance of exceeding the level, not a period at each time asked.

## Other notations

```tex
\rPar{\gvect{\theta}} = (\rPar{\mu_0}, \rPar{\mu_1}, \rPar{\sigma}, \rPar{\xi})
\rEst{\mu_t} = \rPar{\mu_0} + \rPar{\mu_1} \rExt{u_t}
F(y; \rEst{\mu_t}, \rPar{\sigma}, \rPar{\xi}) = \exp\left( -\left[ 1 + \rPar{\xi} \frac{y - \rEst{\mu_t}}{\rPar{\sigma}} \right]_+^{-1/\rPar{\xi}} \right)
\rOut{R_t} = \frac{1}{1 - F(\rExt{y_\text{level}}; \rEst{\mu_t}, \rPar{\sigma}, \rPar{\xi})}
```

```scipy
1 / stats.genextreme.sf(level, -shape, loc=location, scale=scale)
```

```jax
def gev_return_period(
    parameters: Float[Array, "param"],
    level: Float[Array, ""],
    covariate: Float[Array, "epoch"],
) -> Float[Array, "epoch"]:
    location_intercept, location_slope, scale, shape = parameters
    # μ_t = μ₀ + μ₁ u_t
    location = location_intercept + location_slope * covariate
    # [1 + ξ (y_level − μ_t) / σ]₊
    reduced = 1.0 + shape * (level - location) / scale
    positive = jnp.maximum(reduced, 0.0)
    # [1 + ξ (y_level − μ_t) / σ]₊^(−1/ξ)
    tail_weight = positive ** (-1.0 / shape)
    # 1 − F, written as −expm1(−…) so that it stays accurate for long periods
    exceedance = -jnp.expm1(-tail_weight)
    # R_t = 1 / (1 − F(y_level; μ_t, σ, ξ))
    period = 1.0 / exceedance
    return period
```

```rust
fn gev_return_period(parameters: ArrayView1<f64>, level: f64, covariate: ArrayView1<f64>) -> Array1<f64> {
    let (location_intercept, location_slope) = (parameters[0], parameters[1]);
    let (scale, shape) = (parameters[2], parameters[3]);
    covariate.mapv(|value| {
        // μ_t = μ₀ + μ₁ u_t
        let location = location_intercept + location_slope * value;
        // [1 + ξ (y_level − μ_t) / σ]₊
        let positive = (1.0 + shape * (level - location) / scale).max(0.0);
        // 1 − F, written as −expm1(−…) so that it stays accurate for long periods
        let exceedance = -(-positive.powf(-1.0 / shape)).exp_m1();
        // R_t = 1 / (1 − F(y_level; μ_t, σ, ξ))
        1.0 / exceedance
    })
}
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
