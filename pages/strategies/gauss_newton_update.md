# gauss_newton_update

Taught in: numerical methods (chapter 25).

Verb: `inversion`.
Rung: primitive.
Layer: general.

Solve the linearised least-squares problem for the next state.

## What the name hides

That it drops the second derivatives of the model, which is right only near the solution or for a model that is nearly linear, and that a step can overshoot without a damping term.

## In maths

```text
x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x)), with ŷ = h(x) and J the two steps before it; Σ_ε⁻¹ applied by solves, never formed
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| input | `predicted` | (obs) | `{signal}` |
| input | `jacobian` | (obs, cell) | `{signal} {value}-1` |
| input | `observed` | (obs) | `{signal}` |
| output | `updated` | (cell) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M**2*N + M*N**2 + N**3` | illustrative |
| memory | `M**2 + M*N + N**2` | illustrative |

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md).

## In GeoStack

**jejjohnson/argminax** (Core), read.
- [`GaussNewtonCG`](https://github.com/jejjohnson/argminax/blob/d4f410afc6bf4858f3e988d386e5d9de5a5ff822/src/argminax/_src/solve/_gauss_newton.py#L29) in `src/argminax/_src/solve/_gauss_newton.py`

How the code differs from this entry:
Each step is solved by conjugate gradients without forming the matrix, and Levenberg–Marquardt damping is an option. radtrax calls optimistix's Gauss–Newton instead (src/radtrax/retrieval/var3d/solve.py, run_gauss_newton, line 103).

## Other notations

```tex
\rOut{\vect{x}^+} = \rIn{\vect{x}} + (\rIn{\mat{J}}^\top \rPar{\gmat{\Sigma}_\varepsilon}^{-1} \rIn{\mat{J}})^{-1} \rIn{\mat{J}}^\top \rPar{\gmat{\Sigma}_\varepsilon}^{-1} (\rIn{\vect{y}} - \rIn{\hat{\vect{y}}})
```

```numpy
weighted = jacobian.T @ noise_precision
step = np.linalg.solve(weighted @ jacobian, weighted @ (observed - observe(state)))
state = state + step
```

```jax
def gauss_newton_update(
    state: Float[Array, "cell"],
    predicted: Float[Array, "obs"],
    jacobian: Float[Array, "obs cell"],
    observed: Float[Array, "obs"],
    *,
    noise_covariance: Float[Array, "obs obs"],
) -> Float[Array, "cell"]:
    noise = lx.MatrixLinearOperator(noise_covariance, lx.positive_semidefinite_tag)
    # Σ_ε⁻¹ J and Σ_ε⁻¹ (y − ŷ), by solves
    whitened_jacobian = jax.vmap(lambda column: lx.linear_solve(noise, column).value, in_axes=1, out_axes=1)(jacobian)
    whitened_misfit = lx.linear_solve(noise, observed - predicted).value
    # Jᵀ Σ_ε⁻¹ J and Jᵀ Σ_ε⁻¹ (y − ŷ)
    normal_matrix = einx.dot("obs row, obs col -> row col", jacobian, whitened_jacobian)
    gradient = einx.dot("obs cell, obs -> cell", jacobian, whitened_misfit)
    # Δx = (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − ŷ)
    normal = lx.MatrixLinearOperator(normal_matrix, lx.positive_semidefinite_tag)
    step = lx.linear_solve(normal, gradient).value
    # x⁺ = x + Δx
    updated = state + step
    return updated
```

```rust
fn gauss_newton_update(
    state: ArrayView1<f64>,
    predicted: ArrayView1<f64>,
    jacobian: ArrayView2<f64>,
    observed: ArrayView1<f64>,
    noise_covariance: ArrayView2<f64>,
) -> Array1<f64> {
    let noise = noise_covariance.to_owned();
    // Σ_ε⁻¹ J, column by column, and Σ_ε⁻¹ (y − ŷ), by solves
    let mut whitened_jacobian = Array2::zeros(jacobian.dim());
    for (j, column) in jacobian.columns().into_iter().enumerate() {
        whitened_jacobian.column_mut(j).assign(&noise.solve(&column.to_owned()).unwrap());
    }
    let whitened_misfit = noise.solve(&(&observed - &predicted)).unwrap();
    // Jᵀ Σ_ε⁻¹ J and Jᵀ Σ_ε⁻¹ (y − ŷ)
    let normal_matrix = jacobian.t().dot(&whitened_jacobian);
    let gradient = jacobian.t().dot(&whitened_misfit);
    // x⁺ = x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − ŷ)
    &state + &normal_matrix.solve(&gradient).unwrap()
}
```

## Sources

- Rodgers (2000), Inverse Methods for Atmospheric Sounding: Theory and Practice, World Scientific, [doi:10.1142/3171](https://doi.org/10.1142/3171)
- Björck (1996), Numerical Methods for Least Squares Problems, SIAM, [doi:10.1137/1.9781611971484](https://doi.org/10.1137/1.9781611971484)
