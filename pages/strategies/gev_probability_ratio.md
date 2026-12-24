# gev_probability_ratio

Also called: probability ratio, risk ratio.

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many times more likely a block maximum above a level is at one value of the covariate than at another, from the parameters of a generalised extreme value distribution whose location moves with the covariate.

## What the name hides

That the other climate is the fitted one with its covariate set lower, so the answer is only as good as the linear shift with the covariate.
When the level lies beyond the upper end of one distribution the ratio is infinite.
One set of parameters, one answer: its error comes from applying it to every draw.

## In maths

```text
PR = p₁ / p₀, p_k = 1 − G(z; μ₀ + μ₁ u_k, σ, ξ), G the GEV distribution exp(−(1 + ξ (z − μ)/σ)^{−1/ξ}) (exp(−e^{−(z − μ)/σ}) at ξ = 0), the parameters (μ₀, μ₁, σ, ξ) with ξ > 0 a heavy upper tail (scipy's c = −ξ), u₀ the earlier epoch's covariate and u₁ the later; a level past the support has chance 1 below it and 0 above it; 1 − G as −expm1 so small chances keep their digits
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `level` | scalar | `{value}` |
| input | `covariate` | ({epoch}) | `{covariate}` |
| output | `ratio` | scalar | `1` |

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

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `heatwave_attribution_v1` | referee | posterior_sampling → gev_probability_ratio | error of the log ratio -1.24 to 3.90 over 60 records; the 90% interval held 85% | `evidence/geobench/heatwave_attribution_v1.json` |

## Where it is used

- `attribute_heatwave_to_warming`, clause `read_probability_ratio`: admitted. It is in the plan selection chose.
- `chance_of_a_hot_year`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `read_block_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`nonstationary_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py#L137) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py`

How the code differs from this entry:
It gives return periods at given values of the covariate; the probability ratio is the inverse ratio of two of them, not a function of its own.

## Other notations

```tex
\rEst{p_k} = 1 - \rEst{G(z; \mu, \sigma, \xi)}|_{z = \rIn{z}, \mu = \mu_0 + \mu_1 \rIn{u_k}}, \text{ with } (\mu_0, \mu_1, \sigma, \xi) = \rIn{\gvect{\theta}} \text{ and } \rEst{G(z; \mu, \sigma, \xi)} = \exp(-(1 + \xi (z - \mu)/\sigma)^{-1/\xi})
\rOut{PR} = \rEst{p_1} / \rEst{p_0}
```

```scipy
ratio = stats.genextreme.sf(level, -shape, loc=loc0 + slope * now, scale=scale) / stats.genextreme.sf(level, -shape, loc=loc0 + slope * then, scale=scale)
```

```jax
def gev_probability_ratio(parameters: Float[Array, "param"], level: Float[Array, ""], covariate: Float[Array, "epoch"]) -> Float[Array, ""]:
    location0, slope, scale, shape = parameters

    def exceedance(location):
        # 1 − G(z; μ, σ, ξ), past the support 1 below it and 0 above it
        standard = (level - location) / scale
        inside = 1 + shape * standard
        safe = jnp.where(inside > 0, inside, 1.0)
        tail = jnp.where(shape == 0, jnp.exp(-standard), safe ** (-1 / jnp.where(shape == 0, 1.0, shape)))
        chance = -jnp.expm1(-tail)
        return jnp.where((shape == 0) | (inside > 0), chance, jnp.where(shape > 0, 1.0, 0.0))

    # p_k at μ = μ₀ + μ₁ u_k, and PR = p₁ / p₀
    then, now = covariate[0], covariate[1]
    ratio = exceedance(location0 + slope * now) / exceedance(location0 + slope * then)
    return ratio
```

```rust
fn gev_probability_ratio(parameters: ArrayView1<f64>, level: f64, covariate: ArrayView1<f64>) -> f64 {
    let (location0, slope, scale, shape) = (parameters[0], parameters[1], parameters[2], parameters[3]);
    // 1 − G(z; μ, σ, ξ), past the support 1 below it and 0 above it
    let exceedance = |location: f64| {
        let standard = (level - location) / scale;
        if shape == 0.0 {
            return -(-(-standard).exp()).exp_m1();
        }
        let inside = 1.0 + shape * standard;
        if inside <= 0.0 {
            return if shape > 0.0 { 1.0 } else { 0.0 };
        }
        -(-inside.powf(-1.0 / shape)).exp_m1()
    };
    // p_k at μ = μ₀ + μ₁ u_k, and PR = p₁ / p₀
    exceedance(location0 + slope * covariate[1]) / exceedance(location0 + slope * covariate[0])
}
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `counterfactual`: A statement that something became more likely compares the world observed with one never observed, so it rests on a model of how the second differs.

## Sources

- Philip et al. (2020), Adv. Stat. Clim. Meteorol. Oceanogr. 6, 177–203, [doi:10.5194/ascmo-6-177-2020](https://doi.org/10.5194/ascmo-6-177-2020)
