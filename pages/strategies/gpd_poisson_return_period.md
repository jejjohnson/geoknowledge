# gpd_poisson_return_period

Also called: peaks over threshold return period.

Taught in: maths (chapter 15).

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How long passes on average between two peaks above a level, from the rate of peaks over a threshold and a generalised Pareto distribution of their excess.

## What the name hides

The threshold, which is a fixed entry of the parameters here and is a choice: too low and the family does not hold, too high and few peaks are left.

## In maths

```text
ρ_t = exp(β₀ + β₁ u_t);  R_t = 1 / (ρ_t [1 + ξ (y_level − y_thr) / σ]₊^(−1/ξ)),  [a]₊ = max(a, 0)
```

## Contract

The contract `return_period_with_a_covariate`, shared with [`gev_return_period`](gev_return_period.md).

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
- `chance_of_a_hot_year`, clause `read_exceedance_return_period`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `read_block_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate). A feasible plan uses it, but a faster one was chosen.
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`gpd_return_level`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py#L246) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py`
- [`hpp_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py#L192) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py`

How the code differs from this entry:
The two halves exist apart: a level for a period from the Pareto part, and a waiting time from a constant rate.
Nothing joins them or moves the rate with a covariate.

## Other notations

```tex
\rPar{\gvect{\theta}} = (\rPar{y_\text{thr}}, \rPar{\sigma}, \rPar{\xi}, \rPar{\beta_0}, \rPar{\beta_1})
\rEst{\rho_t} = \exp(\rPar{\beta_0} + \rPar{\beta_1} \rExt{u_t})
\rOut{R_t} = \frac{1}{\rEst{\rho_t} \left[ 1 + \rPar{\xi} \frac{\rExt{y_\text{level}} - \rPar{y_\text{thr}}}{\rPar{\sigma}} \right]_+^{-1/\rPar{\xi}}}
```

```scipy
1 / (rate * stats.genpareto.sf(level - threshold, shape, scale=scale))
```

```jax
def gpd_poisson_return_period(
    parameters: Float[Array, "param"],
    level: Float[Array, ""],
    covariate: Float[Array, "epoch"],
) -> Float[Array, "epoch"]:
    threshold, scale, shape, rate_intercept, rate_slope = parameters
    # ρ_t = exp(β₀ + β₁ u_t)
    rate = jnp.exp(rate_intercept + rate_slope * covariate)
    # (y_level − y_thr) / σ, at least 0: every peak exceeds a level below the threshold
    excess = jnp.maximum((level - threshold) / scale, 0.0)
    # ξ (y_level − y_thr) / σ
    scaled = shape * excess
    # inside the support, 1 + ξ (y_level − y_thr) / σ > 0; above the upper end
    # (ξ < 0) no peak exceeds the level
    inside = scaled > -1.0
    safe = jnp.where(inside, scaled, 0.0)
    # [1 + ξ (y_level − y_thr) / σ]₊^(−1/ξ), through log1p: accurate for ξ near 0
    survival_inside = jnp.exp(-jnp.log1p(safe) / shape)
    excess_survival = jnp.where(inside, survival_inside, 0.0)
    # R_t = 1 / (ρ_t [1 + ξ (y_level − y_thr) / σ]₊^(−1/ξ))
    period = 1.0 / (rate * excess_survival)
    return period
```

```rust
fn gpd_poisson_return_period(
    parameters: ArrayView1<f64>,
    level: f64,
    covariate: ArrayView1<f64>,
) -> Array1<f64> {
    let (threshold, scale, shape) = (parameters[0], parameters[1], parameters[2]);
    let (rate_intercept, rate_slope) = (parameters[3], parameters[4]);
    // (y_level − y_thr) / σ, at least 0: every peak exceeds a level below the threshold
    let excess = ((level - threshold) / scale).max(0.0);
    // ξ (y_level − y_thr) / σ
    let scaled = shape * excess;
    // [1 + ξ (y_level − y_thr) / σ]₊^(−1/ξ), through ln_1p: accurate for ξ near 0;
    // above the upper end (ξ < 0) no peak exceeds the level
    let excess_survival = if scaled > -1.0 {
        (-scaled.ln_1p() / shape).exp()
    } else {
        0.0
    };
    covariate.mapv(|value| {
        // ρ_t = exp(β₀ + β₁ u_t)
        let rate = (rate_intercept + rate_slope * value).exp();
        // R_t = 1 / (ρ_t [1 + ξ (y_level − y_thr) / σ]₊^(−1/ξ))
        1.0 / (rate * excess_survival)
    })
}
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `independence_of_extremes`: Extreme values come in runs, so the values above a threshold are not independent until one is kept from each run.

## Sources

- Davison and Smith (1990), Models for Exceedances Over High Thresholds, Journal of the Royal Statistical Society B 52, 393–425, [doi:10.1111/j.2517-6161.1990.tb01796.x](https://doi.org/10.1111/j.2517-6161.1990.tb01796.x)
