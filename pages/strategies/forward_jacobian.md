# forward_jacobian

Taught in: operators (chapter 6), numerical methods (chapter 1).

Verb: `transformation`.
Rung: primitive.
Layer: general.

How much each predicted measurement changes per unit change of each state element.

## What the name hides

That it is the slope at one state only, so a non-linear model behaves differently far from that state, and that it costs one model run per element of the state by finite differences, or one forward pass per element by automatic differentiation.

## In maths

```text
J = ∂h / ∂x at the current state, one forward-mode pass per state element (jax.jacfwd); the Rust form has no automatic differentiation and uses central differences, step ε^⅓ max(1, |x_j|), error of order the step squared
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `jacobian` | (obs, cell) | `{signal} {value}-1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*M` | illustrative |
| memory | `N*M` | illustrative |

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`obs_tangent`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/tangent.py#L11) in `src/vardax/_src/obs_operators/tangent.py`

How the code differs from this entry:
It returns the tangent-linear as an operator, not a matrix. radtrax builds a matched-filter target the same way (src/radtrax/retrieval/matched_filter/target.py, linear_target_from_obs, line 135).

## Other notations

```tex
\rOut{J_{kj}} = \frac{\partial \rExt{h}_k}{\partial x_j}(\rIn{\vect{x}})
```

```numpy
jacobian = np.stack([(observe(state + h * unit) - observe(state - h * unit)) / (2 * h) for unit in np.eye(state.size)], axis=1)
```

```jax
def forward_jacobian(
    state: Float[Array, "cell"], *, observe: Callable
) -> Float[Array, "obs cell"]:
    # J = ∂h/∂x at x, one forward-mode pass per state element
    jacobian = jax.jacfwd(observe)(state)
    return jacobian
```

```rust
fn forward_jacobian(
    state: ArrayView1<f64>,
    observe: impl Fn(ArrayView1<f64>) -> Array1<f64>,
) -> Array2<f64> {
    let columns: Vec<Array1<f64>> = (0..state.len())
        .map(|j| {
            // step ε^⅓ max(1, |x_j|), which balances truncation against rounding
            let step = f64::EPSILON.cbrt() * state[j].abs().max(1.0);
            let (mut ahead, mut behind) = (state.to_owned(), state.to_owned());
            ahead[j] += step;
            behind[j] -= step;
            // J_{:j} ≈ (h(x + δ e_j) − h(x − δ e_j)) / 2δ
            (observe(ahead.view()) - observe(behind.view())) / (2.0 * step)
        })
        .collect();
    let views: Vec<ArrayView1<f64>> = columns.iter().map(|column| column.view()).collect();
    ndarray::stack(Axis(1), &views).unwrap()
}
```

## Sources

- Griewank and Walther (2008), Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation, second edition, SIAM, [doi:10.1137/1.9780898717761](https://doi.org/10.1137/1.9780898717761)
