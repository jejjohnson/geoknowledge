# laplace_covariance

Taught in: scientific ml (chapter 11).

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an estimate, from the curvature of the cost at its minimum.

## What the name hides

That it is exact only for a Gaussian, and good only when the sample is large: with few data the cost is not a parabola around its minimum.

## In maths

```text
H = ∇²𝒥(x⋆);  Σ_x|y ≈ H⁻¹;  vᵢ = [Σ_x|y]ᵢᵢ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `analysis` | ({unknown}) | `{value}` |
| output | `variance` | ({unknown}) | `{value}2` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `Kp*Kc*2*T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`maximum_likelihood`](maximum_likelihood.md), [`variational_assimilation_laplace`](variational_assimilation_laplace.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`
- [`GaussNewtonHessian`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/gauss_newton.py#L21) in `src/vardax/_src/posterior/gauss_newton.py`

How the code differs from this entry:
It returns the covariance as a lazy operator applied by conjugate gradients, not as a variance per cell.

## Other notations

```tex
\rEst{\mat{H}} = \nabla^2 \rExt{\mathcal{J}}(\rIn{\vect{x}^\star})
\rEst{\gmat{\Sigma}_{x \mid y}} \approx \rEst{\mat{H}}^{-1}
\rOut{v_i} = [\rEst{\gmat{\Sigma}_{x \mid y}}]_{ii}
```

```jax
def laplace_covariance(
    analysis: Float[Array, "unknown"], *, cost: Callable
) -> Float[Array, "unknown"]:
    # H = ∇²𝒥(x⋆)
    hessian = jax.hessian(cost)(analysis)
    operator = lx.MatrixLinearOperator(hessian, lx.positive_semidefinite_tag)
    identity = jnp.eye(analysis.size, dtype=analysis.dtype)
    # Σ_x|y ≈ H⁻¹, one column at a time: H Σ = I
    covariance = jax.vmap(lambda unit: lx.linear_solve(operator, unit).value, 1, 1)(
        identity
    )
    # vᵢ = [Σ_x|y]ᵢᵢ
    variance = jnp.diagonal(covariance)
    return variance
```

```rust
fn laplace_covariance(
    analysis: ArrayView1<f64>,
    hessian: impl Fn(ArrayView1<f64>) -> Array2<f64>,
) -> Array1<f64> {
    // H = ∇²𝒥(x⋆)
    let curvature = hessian(analysis);
    let size = analysis.len();
    // vᵢ = [H⁻¹]ᵢᵢ, from H z = eᵢ for each unit vector eᵢ
    Array1::from_shape_fn(size, |i| {
        let mut unit = Array1::<f64>::zeros(size);
        unit[i] = 1.0;
        curvature.solve(&unit).unwrap()[i]
    })
}
```

## Sources

- Tierney and Kadane (1986), Accurate Approximations for Posterior Moments and Marginal Densities, Journal of the American Statistical Association 81, 82–86, [doi:10.1080/01621459.1986.10478240](https://doi.org/10.1080/01621459.1986.10478240)
