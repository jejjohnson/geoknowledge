# implicit_differentiation

Also called: implicit function theorem, implicit adjoint, hypergradient.

Taught in: operators (chapter 15).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate the minimiser of an inner cost with respect to its parameters from the condition that its gradient vanishes there, with one linear solve and no memory of the iterations.

## What the name hides

That the minimiser has converged: stopped early, the gradient vanishes nowhere and the answer is biased however exact the solve.
A solve with the inner Hessian, which must be invertible at the minimum.
And which minimum, when there are several.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`conjugate_gradient`](conjugate_gradient.md) | `solve` | Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step. |

## In maths

```text
ẑ(ν) = argmin_z 𝒥(z; ν);  w = (∂²_zz 𝒥)⁻¹ ∂_z ℒ at ẑ;  dℒ/dν = ∂_ν ℒ − (∂²_zν 𝒥)ᵀ w
```

## Contract

The contract `gradient_of_hyperparameters`, shared with [`unrolled_differentiation`](unrolled_differentiation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `hyperparameters` | ({param}) | `1` |
| output | `gradient` | ({param}) | `{loss}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gradient_through_a_minimiser` | `converged_to_optimum` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*F*N` | illustrative |
| memory | `4*N` | derived: the solution, residual, search direction and Hessian-vector product of the linear solve, N numbers each |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives gradient_through_a_minimiser).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives gradient_through_a_minimiser).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives gradient_through_a_minimiser).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives gradient_through_a_minimiser).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives gradient_through_a_minimiser).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/argminax** (GeoNumerics), read.
- [`hypergradient`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_bilevel.py#L82) in `src/argminax/_src/adjoint/_bilevel.py`
- [`safe_implicit_adjoint`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_safe_implicit.py#L17) in `src/argminax/_src/adjoint/_safe_implicit.py`

How the code differs from this entry:
A bilevel problem around optimistix's implicit adjoint, with any optimistix minimiser inside; safe_implicit_adjoint turns a failed solve into a value a sampler can reject.

## Other notations

```tex
\rEst{\hat{\vect{z}}} = \mathrm{argmin}_{\vect{z}} \rExt{\mathcal{J}}(\vect{z}; \rIn{\gvect{\nu}}), \text{ from } \rPar{\mathring{\vect{z}}}
\rEst{\vect{w}} = (\partial^2_{\vect{z}\vect{z}} \rExt{\mathcal{J}})^{-1} \partial_{\vect{z}} \rExt{\mathcal{L}}, \text{ at } \rEst{\hat{\vect{z}}}
\rOut{\nabla_{\gvect{\nu}} \mathcal{L}} = \partial_{\gvect{\nu}} \rExt{\mathcal{L}} - (\partial^2_{\vect{z}\gvect{\nu}} \rExt{\mathcal{J}})^\top \rEst{\vect{w}}
```

```argminax
solution = hypergradient(outer, inner, solver, z0, nu)
```

```jax
def implicit_differentiation(
    hyperparameters: Float[Array, "param"],
    *,
    inner: Callable,
    outer: Callable,
    initial: Float[Array, "state"],
) -> Float[Array, "param"]:
    # ẑ(ν) = argmin_z 𝒥(z; ν), held fixed: only the implicit function theorem differentiates it
    solver = optx.BFGS(rtol=1e-10, atol=1e-10)
    solution = optx.minimise(inner, solver, initial, args=hyperparameters)
    optimum = jax.lax.stop_gradient(solution.value)
    # ∂_z 𝒥, whose Jacobian in z at ẑ is the Hessian ∂²_zz 𝒥
    inner_gradient = jax.grad(inner)
    hessian = lx.JacobianLinearOperator(
        inner_gradient, optimum, hyperparameters, tags=lx.symmetric_tag
    )
    # w = (∂²_zz 𝒥)⁻¹ ∂_z ℒ
    outer_gradient = jax.grad(outer)(optimum, hyperparameters)
    carried = lx.linear_solve(hessian, outer_gradient).value
    # (∂²_zν 𝒥)ᵀ w, as the gradient in ν of ⟨∂_z 𝒥, w⟩
    mixed = jax.grad(lambda nu: jnp.vdot(inner_gradient(optimum, nu), carried))(
        hyperparameters
    )
    # dℒ/dν = ∂_ν ℒ − (∂²_zν 𝒥)ᵀ w
    gradient = jax.grad(outer, argnums=1)(optimum, hyperparameters) - mixed
    return gradient
```

```rust
fn implicit_differentiation(
    hyperparameters: ArrayView1<f64>,
    solve_inner: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    inner_hessian: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> Array2<f64>,
    inner_mixed: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> Array2<f64>,
    outer_gradients: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> (Array1<f64>, Array1<f64>),
) -> Array1<f64> {
    // ẑ(ν) = argmin_z 𝒥(z; ν), by the caller's solver
    let optimum = solve_inner(hyperparameters);
    // ∂_z ℒ and ∂_ν ℒ at ẑ
    let (by_state, by_parameter) = outer_gradients(optimum.view(), hyperparameters);
    // w = (∂²_zz 𝒥)⁻¹ ∂_z ℒ
    let carried = inner_hessian(optimum.view(), hyperparameters)
        .solve(&by_state)
        .unwrap();
    // dℒ/dν = ∂_ν ℒ − (∂²_zν 𝒥)ᵀ w, with ∂²_zν 𝒥 of shape (state, parameter)
    by_parameter
        - inner_mixed(optimum.view(), hyperparameters)
            .t()
            .dot(&carried)
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Blondel et al. (2022), Efficient and modular implicit differentiation, NeurIPS
