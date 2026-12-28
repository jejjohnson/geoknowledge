# weighted_misfit_cost

Taught in: modelling (chapter 6).

Verb: `accumulation`.
Rung: primitive.
Layer: general.

One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance.

## What the name hides

The two covariances, of the prior and of the observations, which weigh one against the other: with a prior covariance that is too small, the observations are ignored.

## In maths

```text
𝒥 = ½ (x₀ − μ_x)ᵀ Σ_x⁻¹ (x₀ − μ_x) + ½ (y − ŷ)ᵀ Σ_ε⁻¹ (y − ŷ), with y and ŷ the observations of every time, stacked
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `initial_state` | (cell) | `{value}` |
| input | `predicted` | (obs) | `{signal}` |
| input | `observed` | (obs) | `{signal}` |
| output | `cost` | scalar | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N + M` | illustrative |
| memory | `N + M` | illustrative |

## Where it is used

A step of [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`point_obs_cost`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/point.py#L62) in `src/vardax/_src/obs_operators/point.py`
- [`strong_variational_cost`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/costs.py#L397) in `src/vardax/_src/costs.py`

How the code differs from this entry:
The covariance-weighted cost is built inside StrongFourDVar.
The functions in costs.py are mean-square costs in the style of 4DVarNet, weighted by two scalars, not by covariances.

## Other notations

```tex
\rOut{\mathcal{J}} = \frac{1}{2} (\rIn{\vect{x}_0} - \rCon{\gvect{\mu}_x})^\top \rPar{\gmat{\Sigma}_x}^{-1} (\rIn{\vect{x}_0} - \rCon{\gvect{\mu}_x}) + \frac{1}{2} (\rIn{\vect{y}} - \rIn{\hat{\vect{y}}})^\top \rPar{\gmat{\Sigma}_\varepsilon}^{-1} (\rIn{\vect{y}} - \rIn{\hat{\vect{y}}})
```

```numpy
prior = initial_state - prior_mean
misfit = observed - predicted
cost = 0.5 * prior @ prior_precision @ prior + 0.5 * misfit @ noise_precision @ misfit
```

```jax
def weighted_misfit_cost(
    initial_state: Float[Array, "cell"],
    predicted: Float[Array, "obs"],
    observed: Float[Array, "obs"],
    *,
    prior_mean: Float[Array, "cell"],
    prior_covariance: Float[Array, "cell cell"],
    noise_covariance: Float[Array, "obs obs"],
) -> Float[Array, ""]:
    prior = lx.MatrixLinearOperator(prior_covariance, lx.positive_semidefinite_tag)
    noise = lx.MatrixLinearOperator(noise_covariance, lx.positive_semidefinite_tag)
    # x₀ − μ_x and y − ŷ
    departure = initial_state - prior_mean
    misfit = observed - predicted
    # ½ (x₀ − μ_x)ᵀ Σ_x⁻¹ (x₀ − μ_x)
    background = 0.5 * einx.dot(
        "cell, cell ->", departure, lx.linear_solve(prior, departure).value
    )
    # ½ (y − ŷ)ᵀ Σ_ε⁻¹ (y − ŷ)
    observation = 0.5 * einx.dot(
        "obs, obs ->", misfit, lx.linear_solve(noise, misfit).value
    )
    # 𝒥, the two together
    cost = background + observation
    return cost
```

```rust
fn weighted_misfit_cost(
    initial_state: ArrayView1<f64>,
    predicted: ArrayView1<f64>,
    observed: ArrayView1<f64>,
    prior_mean: ArrayView1<f64>,
    prior_covariance: ArrayView2<f64>,
    noise_covariance: ArrayView2<f64>,
) -> f64 {
    // x₀ − μ_x and y − ŷ
    let departure = &initial_state - &prior_mean;
    let misfit = &observed - &predicted;
    // ½ (x₀ − μ_x)ᵀ Σ_x⁻¹ (x₀ − μ_x)
    let background = 0.5 * departure.dot(&prior_covariance.to_owned().solve(&departure).unwrap());
    // ½ (y − ŷ)ᵀ Σ_ε⁻¹ (y − ŷ)
    let observation = 0.5 * misfit.dot(&noise_covariance.to_owned().solve(&misfit).unwrap());
    background + observation
}
```

## Sources

- Lorenc (1986), Analysis methods for numerical weather prediction, Quarterly Journal of the Royal Meteorological Society 112, 1177–1194, [doi:10.1002/qj.49711247414](https://doi.org/10.1002/qj.49711247414)
