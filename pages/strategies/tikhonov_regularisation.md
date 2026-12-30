# tikhonov_regularisation

Also called: ridge regression, damped least squares.

Taught in: operators (chapter 14).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator while penalising large answers, so that directions the data cannot see are pulled to zero and not blown up.

## What the name hides

The weight of the penalty, which is chosen and decides the answer.
That it is a prior in disguise: a Gaussian one centred on zero, with the same width for every unknown.
And that the answer is biased towards zero everywhere, most where the data say least.

## In maths

```text
x̂ = argmin_x ‖y − A x‖² + λ² ‖x‖² = (AᵀA + λ² I)⁻¹ Aᵀ y
```

## Contract

The contract `stable_estimate_from_observations`, shared with [`truncated_svd_solve`](truncated_svd_solve.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `penalty` = `1.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `penalised_least_squares` | none |
| `point_value` | `stable_least_squares` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.0121*(m*n**2) + 0.117*(n**3)` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at m from 500 to 5000, n from 100 to 800 |
| memory | `0.783*(m*n) + 3.38*(n**2)` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at m from 500 to 5000, n from 100 to 800 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives penalised_least_squares, stable_least_squares).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: wrong answer (asked for partial_pressure_in_the_water; it gives penalised_least_squares, stable_least_squares).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives penalised_least_squares, stable_least_squares).
- `how_warm_would_the_planet_be_without_its_air`, clause `temperature_of_a_planet_without_its_air`: wrong answer (asked for temperature_of_a_black_body; it gives penalised_least_squares, stable_least_squares).
- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: wrong answer (asked for residual_below_tolerance; it gives penalised_least_squares, stable_least_squares).
- `recover_rates_from_pixels`, clause `recover_source_rates`: admitted. It is in the plan selection chose.
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`least_squares`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/project/_linear.py#L67) in `src/functax/_src/project/_linear.py`

**jejjohnson/gaussx** (Core), read.
- [`tikhonov_augment`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ensemble/_eki.py#L329) in `packages/gaussx-infer/src/gaussx_infer/_ensemble/_eki.py`

## Other notations

```tex
\rOut{\hat{\vect{x}}} = \mathrm{argmin}_{\vect{x}} \Vert \rIn{\vect{y}} - \rPar{\mat{A}} \vect{x} \Vert_2^2 + \rPar{\lambda}^2 \Vert \vect{x} \Vert_2^2 = (\rPar{\mat{A}}^\top \rPar{\mat{A}} + \rPar{\lambda}^2 \mat{I})^{-1} \rPar{\mat{A}}^\top \rIn{\vect{y}}
```

```numpy
estimate = np.linalg.solve(A.T @ A + penalty**2 * np.eye(A.shape[1]), A.T @ observed)
```

```jax
def tikhonov_regularisation(
    observed: Float[Array, "obs"],
    *,
    matrix: Float[Array, "obs unknown"],
    penalty: float,
) -> Float[Array, "unknown"]:
    # Aᵀ A + λ² I, the normal matrix with the penalty on its diagonal
    identity = jnp.eye(matrix.shape[1], dtype=matrix.dtype)
    normal = einx.dot("obs a, obs b -> a b", matrix, matrix) + penalty**2 * identity
    operator = lx.MatrixLinearOperator(normal, lx.positive_semidefinite_tag)
    # x̂ = (Aᵀ A + λ² I)⁻¹ Aᵀ y
    right_side = einx.dot("obs unknown, obs -> unknown", matrix, observed)
    estimate = lx.linear_solve(operator, right_side).value
    return estimate
```

```rust
fn tikhonov_regularisation(
    observed: ArrayView1<f64>,
    matrix: ArrayView2<f64>,
    penalty: f64,
) -> Array1<f64> {
    // Aᵀ A + λ² I, the normal matrix with the penalty on its diagonal
    let normal = matrix.t().dot(&matrix) + Array2::<f64>::eye(matrix.ncols()) * penalty.powi(2);
    // x̂ = (Aᵀ A + λ² I)⁻¹ Aᵀ y
    normal
        .factorizec(UPLO::Lower)
        .unwrap()
        .solvec(&matrix.t().dot(&observed))
        .unwrap()
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Phillips (1962), A Technique for the Numerical Solution of Certain Integral Equations of the First Kind, Journal of the ACM 9, 84–97, [doi:10.1145/321105.321114](https://doi.org/10.1145/321105.321114)
- Hansen (1998), Rank-Deficient and Discrete Ill-Posed Problems, SIAM, [doi:10.1137/1.9780898719697](https://doi.org/10.1137/1.9780898719697)
