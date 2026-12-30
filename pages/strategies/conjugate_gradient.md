# conjugate_gradient

Taught in: algorithms (chapter 19), numerical methods (chapter 23).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step.

## What the name hides

That the matrix is symmetric and positive definite; without that it can fail quietly.
That the number of steps grows with the square root of the condition number, so the preconditioner is usually the real method.
And the rule for stopping.

## In maths

```text
r₀ = b − A x₀, p₀ = r₀;  α_k = r_kᵀ r_k / p_kᵀ A p_k;  x_{k+1} = x_k + α_k p_k;  r_{k+1} = r_k − α_k A p_k;  p_{k+1} = r_{k+1} + (r_{k+1}ᵀ r_{k+1} / r_kᵀ r_k) p_k, until ‖r_k‖ ≤ ε ‖b‖
```

## Contract

The contract `solution_of_a_linear_system`, shared with [`cholesky_solve`](cholesky_solve.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `right_side` | ({unknown}) | `{signal}` |
| output | `solution` | ({unknown}) | `{value}` |

Settings: `rtol` = `1e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `residual_below_tolerance` | none |
| `point_value` | `solves_a_positive_definite_system` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*n` | illustrative |
| memory | `5*n` | derived: the solution, the right side, the residual, the search direction and the operator's product, n numbers each |
| accuracy | `0.000001` | illustrative |

## Where it is used

A step of [`implicit_differentiation`](implicit_differentiation.md).

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: wrong answer (asked for partial_pressure_in_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `how_warm_would_the_planet_be_without_its_air`, clause `temperature_of_a_planet_without_its_air`: wrong answer (asked for temperature_of_a_black_body; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: unbound (no binding from the clause's nouns to its contract).
- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: admitted. It is in the plan selection chose.
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`PreconditionedCGSolver`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_strategies/_precond_cg.py#L33) in `packages/gaussx-linalg/src/gaussx_linalg/_strategies/_precond_cg.py`

How the code differs from this entry:
It comes with a preconditioner, a pivoted partial Cholesky, which the entry names as the real method and does not include.

## Other notations

```tex
\rEst{\vect{r}_0} = \rIn{\vect{b}}, \text{ and } \rEst{\vect{p}_0} = \rEst{\vect{r}_0}, \text{ from } \rEst{\vect{x}_0} = \vect{0}
\rEst{\alpha_k} = \frac{\rEst{\vect{r}_k}^\top \rEst{\vect{r}_k}}{\rEst{\vect{p}_k}^\top \rPar{\mat{A}} \rEst{\vect{p}_k}}
\rEst{\vect{x}_{k+1}} = \rEst{\vect{x}_k} + \rEst{\alpha_k} \rEst{\vect{p}_k}, \text{ and } \rEst{\vect{r}_{k+1}} = \rEst{\vect{r}_k} - \rEst{\alpha_k} \rPar{\mat{A}} \rEst{\vect{p}_k}
\rEst{\vect{p}_{k+1}} = \rEst{\vect{r}_{k+1}} + \frac{\rEst{\vect{r}_{k+1}}^\top \rEst{\vect{r}_{k+1}}}{\rEst{\vect{r}_k}^\top \rEst{\vect{r}_k}} \rEst{\vect{p}_k}
\rOut{\vect{x}} = \rEst{\vect{x}_k} \text{ at the first } k \text{ with } \Vert \rEst{\vect{r}_k} \Vert \le \rPar{\varepsilon} \Vert \rIn{\vect{b}} \Vert
```

```lineax
lx.linear_solve(operator, b, solver=lx.CG(rtol=1e-6, atol=1e-6)).value
```

```jax
def conjugate_gradient(
    right_side: Float[Array, "unknown"],
    *,
    operator: Callable,
    rtol: float = 1e-6,
    max_steps: int = 1000,
) -> Float[Array, "unknown"]:
    target = rtol * jnp.linalg.norm(right_side)

    def keep_going(carry):
        _, residual, _, taken = carry
        return jnp.logical_and(jnp.linalg.norm(residual) > target, taken < max_steps)

    def step(carry):
        solution, residual, direction, taken = carry
        # α_k = r_kᵀ r_k / p_kᵀ A p_k
        pushed = operator(direction)
        length = jnp.vdot(residual, residual) / jnp.vdot(direction, pushed)
        # x_{k+1} = x_k + α_k p_k, and r_{k+1} = r_k − α_k A p_k
        solution = solution + length * direction
        updated = residual - length * pushed
        # p_{k+1} = r_{k+1} + (r_{k+1}ᵀ r_{k+1} / r_kᵀ r_k) p_k
        ratio = jnp.vdot(updated, updated) / jnp.vdot(residual, residual)
        return solution, updated, updated + ratio * direction, taken + 1

    # x₀ = 0, so r₀ = p₀ = b
    start = (jnp.zeros_like(right_side), right_side, right_side, 0)
    solution, residual, _, _ = jax.lax.while_loop(keep_going, step, start)
    # a solve that did not reach the tolerance is not returned as if it did
    solution = eqx.error_if(
        solution, jnp.linalg.norm(residual) > target, "CG did not converge"
    )
    return solution
```

```rust
fn conjugate_gradient(
    right_side: ArrayView1<f64>,
    operator: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    rtol: f64,
    max_steps: usize,
) -> Array1<f64> {
    let target = rtol * right_side.dot(&right_side).sqrt();
    // x₀ = 0, so r₀ = p₀ = b
    let mut solution = Array1::<f64>::zeros(right_side.len());
    let mut residual = right_side.to_owned();
    let mut direction = residual.clone();
    for _ in 0..max_steps {
        if residual.dot(&residual).sqrt() <= target {
            return solution;
        }
        // α_k = r_kᵀ r_k / p_kᵀ A p_k
        let pushed = operator(direction.view());
        let length = residual.dot(&residual) / direction.dot(&pushed);
        // x_{k+1} = x_k + α_k p_k, and r_{k+1} = r_k − α_k A p_k
        solution = solution + length * &direction;
        let updated = &residual - &(length * &pushed);
        // p_{k+1} = r_{k+1} + (r_{k+1}ᵀ r_{k+1} / r_kᵀ r_k) p_k
        let ratio = updated.dot(&updated) / residual.dot(&residual);
        direction = &updated + &(ratio * &direction);
        residual = updated;
    }
    assert!(
        residual.dot(&residual).sqrt() <= target,
        "CG did not converge"
    );
    solution
}
```

## Sources

- Hestenes and Stiefel (1952), J. Res. Natl. Bur. Stand. 49, 409–436, [doi:10.6028/jres.049.044](https://doi.org/10.6028/jres.049.044)
