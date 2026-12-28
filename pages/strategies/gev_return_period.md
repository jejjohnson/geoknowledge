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
- `chance_of_a_hot_year`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).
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
    # ξ (y_level − μ_t) / σ
    scaled = shape * (level - location) / scale
    # inside the support, 1 + ξ (y_level − μ_t) / σ > 0
    inside = scaled > -1.0
    safe = jnp.where(inside, scaled, 0.0)
    # [1 + ξ (y_level − μ_t) / σ]^(−1/ξ), through log1p: accurate for ξ near 0
    tail_inside = jnp.exp(-jnp.log1p(safe) / shape)
    # outside it, every maximum exceeds a level below the lower end (ξ > 0)
    # and none exceeds one above the upper end (ξ < 0)
    tail_outside = jnp.where(shape > 0, jnp.inf, 0.0)
    tail_weight = jnp.where(inside, tail_inside, tail_outside)
    # 1 − F, written as −expm1(−…) so that it stays accurate for long periods
    exceedance = -jnp.expm1(-tail_weight)
    # R_t = 1 / (1 − F(y_level; μ_t, σ, ξ))
    period = 1.0 / exceedance
    return period
```

```rust
fn gev_return_period(
    parameters: ArrayView1<f64>,
    level: f64,
    covariate: ArrayView1<f64>,
) -> Array1<f64> {
    let (location_intercept, location_slope) = (parameters[0], parameters[1]);
    let (scale, shape) = (parameters[2], parameters[3]);
    covariate.mapv(|value| {
        // μ_t = μ₀ + μ₁ u_t
        let location = location_intercept + location_slope * value;
        // ξ (y_level − μ_t) / σ
        let scaled = shape * (level - location) / scale;
        // [1 + ξ (y_level − μ_t) / σ]₊^(−1/ξ), through ln_1p: accurate for ξ near 0;
        // outside the support, every maximum exceeds a level below the lower end
        // (ξ > 0) and none exceeds one above the upper end (ξ < 0)
        let tail_weight = if scaled > -1.0 {
            (-scaled.ln_1p() / shape).exp()
        } else if shape > 0.0 {
            f64::INFINITY
        } else {
            0.0
        };
        // 1 − F, written as −expm1(−…) so that it stays accurate for long periods
        let exceedance = -(-tail_weight).exp_m1();
        // R_t = 1 / (1 − F(y_level; μ_t, σ, ξ))
        1.0 / exceedance
    })
}
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.

## Sources

- Jenkinson (1955), The frequency distribution of the annual maximum (or minimum) values of meteorological elements, Quarterly Journal of the Royal Meteorological Society 81, 158–171, [doi:10.1002/qj.49708134804](https://doi.org/10.1002/qj.49708134804)
- Coles (2001), An Introduction to Statistical Modeling of Extreme Values, Springer, [doi:10.1007/978-1-4471-3675-0](https://doi.org/10.1007/978-1-4471-3675-0)
