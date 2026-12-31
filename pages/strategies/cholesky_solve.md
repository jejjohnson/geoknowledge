# cholesky_solve

Taught in: numerical methods (chapter 2), operators (chapter 1).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Solve a linear system with a symmetric positive definite matrix by writing the matrix as a triangle times its transpose, once, and then solving two triangular systems.

## What the name hides

That the matrix is positive definite in floating point too: a covariance that is nearly singular fails here, and the usual cure, a small number added to the diagonal, changes the problem.
The factor is the cost; every further right-hand side is cheap.

## In maths

```text
A = L Lᵀ;  L z = b;  Lᵀ x = z, each by substitution
```

## Contract

The contract `solution_of_a_linear_system`, shared with [`conjugate_gradient`](conjugate_gradient.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `right_side` | ({unknown}) | `{signal}` |
| output | `solution` | ({unknown}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_to_rounding` | none |
| `point_value` | `solves_a_positive_definite_system` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `22500 + 0.0163*(n**3)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 50 to 400 |
| memory | `3.02*(n**2)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 50 to 400 |
| accuracy | `0.0` | derived: no error of method: in exact arithmetic it solves A x = b exactly; in floating point it is backward stable, so the relative error is of order κ(A) u (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 10), which the claim leaves out |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives exact_to_rounding, solves_a_positive_definite_system).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: wrong answer (asked for partial_pressure_in_the_water; it gives exact_to_rounding, solves_a_positive_definite_system).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives exact_to_rounding, solves_a_positive_definite_system).
- `how_warm_would_the_planet_be_without_its_air`, clause `temperature_of_a_planet_without_its_air`: wrong answer (asked for temperature_of_a_black_body; it gives exact_to_rounding, solves_a_positive_definite_system).
- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: wrong answer (asked for residual_below_tolerance; it gives exact_to_rounding, solves_a_positive_definite_system).
- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives exact_to_rounding, solves_a_positive_definite_system).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: infeasible (declared time 16300000 s is over the budget on its own).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`cholesky`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py#L88) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py`
- [`solve`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py#L59) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py`

## Other notations

```numpy
solution = scipy.linalg.cho_solve(scipy.linalg.cho_factor(matrix), right_side)
```

```tex
\rPar{\mat{A}} = \rEst{\mat{L}} \rEst{\mat{L}}^\top
\rEst{\mat{L}} \rEst{\vect{z}} = \rIn{\vect{b}}
\rEst{\mat{L}}^\top \rOut{\vect{x}} = \rEst{\vect{z}}
```

```lineax
lx.linear_solve(lx.MatrixLinearOperator(matrix, lx.positive_semidefinite_tag), b, solver=lx.Cholesky()).value
```

```jax
def cholesky_solve(
    right_side: Float[Array, "unknown"], *, matrix: Float[Array, "unknown unknown"]
) -> Float[Array, "unknown"]:
    # A = L Lᵀ
    factor = jnp.linalg.cholesky(matrix)
    # L z = b, by forward substitution
    lower = lx.MatrixLinearOperator(factor, lx.lower_triangular_tag)
    forward = lx.linear_solve(lower, right_side, lx.Triangular()).value
    # Lᵀ x = z, by back substitution
    transposed = einx.rearrange("a b -> b a", factor)
    upper = lx.MatrixLinearOperator(transposed, lx.upper_triangular_tag)
    solution = lx.linear_solve(upper, forward, lx.Triangular()).value
    return solution
```

```rust
fn cholesky_solve(right_side: ArrayView1<f64>, matrix: ArrayView2<f64>) -> Array1<f64> {
    let size = right_side.len();
    // A = L Lᵀ
    let factor = matrix.to_owned().cholesky(UPLO::Lower).unwrap();
    // L z = b, by forward substitution
    let mut forward = Array1::<f64>::zeros(size);
    for i in 0..size {
        let known: f64 = (0..i).map(|k| factor[[i, k]] * forward[k]).sum();
        forward[i] = (right_side[i] - known) / factor[[i, i]];
    }
    // Lᵀ x = z, by back substitution
    let mut solution = Array1::<f64>::zeros(size);
    for i in (0..size).rev() {
        let known: f64 = ((i + 1)..size).map(|k| factor[[k, i]] * solution[k]).sum();
        solution[i] = (forward[i] - known) / factor[[i, i]];
    }
    solution
}
```

## Sources

- Higham (2009), Cholesky factorization, WIREs Computational Statistics 1, 251–254, [doi:10.1002/wics.18](https://doi.org/10.1002/wics.18)
