# eigen_decomposition

Taught in: numerical methods (chapter 2), maths (chapter 11), operators (chapter 1).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the directions a symmetric matrix only stretches, and by how much.

## What the name hides

That the matrix is symmetric; without that the values can be complex and the vectors not perpendicular, and a different routine is needed.
That vectors belonging to equal values are not unique.
And the sign of each vector, which is arbitrary.

## In maths

```text
A v_k = λ_k v_k, with the v_k orthonormal and λ₁ ≤ λ₂ ≤ …, for a symmetric A
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `matrix` | ({row}, {column}) | `{value}` |
| output | `eigenvalues` | ({mode}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `orthonormal_modes` | none |
| `point_value` | `condition_number` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60.2*(n**2) + 0.0625*(n**3)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 50 to 400 |
| memory | `5.09*(n**2)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 50 to 400 |
| accuracy | `0.0` | derived: no error of method: the symmetric QR algorithm is backward stable (Golub and Van Loan (2013), Matrix Computations, 4th ed., §8.3), so an eigenvalue's error is of order u ‖A‖, which the claim leaves out; an eigenvector's grows as its eigenvalue's gap shrinks |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: wrong answer (asked for covariance_as_a_product_of_features; it gives orthonormal_modes, condition_number).
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: admitted. It is in the plan selection chose.
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (needs symmetric_positive_definite = True; declared False).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives orthonormal_modes, condition_number).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`eig`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_eig.py#L38) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_eig.py`

## Other notations

```tex
\rIn{\mat{A}} \rEst{\vect{v}_k} = \rOut{\lambda_k} \rEst{\vect{v}_k}, \text{ with } \rEst{\vect{v}_j}^\top \rEst{\vect{v}_k} = [j = k]
\rOut{\lambda_1} \le \rOut{\lambda_2} \le \ldots \le \rOut{\lambda_N}
```

```numpy
eigenvalues, eigenvectors = np.linalg.eigh(matrix)
```

```jax
def eigen_decomposition(matrix: Float[Array, "row column"]) -> Float[Array, "mode"]:
    # A v_k = λ_k v_k for a symmetric A, λ in increasing order; the v_k are not kept
    eigenvalues = jnp.linalg.eigvalsh(matrix)
    return eigenvalues
```

```rust
fn eigen_decomposition(matrix: ArrayView2<f64>) -> Array1<f64> {
    // A v_k = λ_k v_k for a symmetric A, λ in increasing order; the v_k are not kept
    let (eigenvalues, _) = matrix.to_owned().eigh(UPLO::Lower).unwrap();
    eigenvalues
}
```

## Sources

- Golub and van der Vorst (2000), Eigenvalue computation in the 20th century, Journal of Computational and Applied Mathematics 123, 35–65, [doi:10.1016/S0377-0427(00)00413-1](https://doi.org/10.1016/S0377-0427%2800%2900413-1)
