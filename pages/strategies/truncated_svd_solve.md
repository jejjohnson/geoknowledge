# truncated_svd_solve

Taught in: operators (chapter 14).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator using only the directions it stretches enough to rise above the noise, and leave the rest at zero.

## What the name hides

The number of directions kept, which trades noise against what is thrown away.
That what is thrown away is the fine detail: a sharp source comes back smeared.
And that the part set to zero is an assumption, not a measurement.

## In maths

```text
x̂ = Σ_{i ≤ k} (u_iᵀ y / σ_i) v_i
```

## Contract

The contract `stable_estimate_from_observations`, shared with [`tikhonov_regularisation`](tikhonov_regularisation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `rank` = `100`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squares_in_the_kept_directions` | none |
| `point_value` | `stable_least_squares` | `spectral_gap` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*m*n**2` | illustrative |
| memory | `4.97*(m*n)` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at m from 500 to 5000, n from 100 to 800 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: wrong answer (asked for partial_pressure_in_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `how_warm_would_the_planet_be_without_its_air`, clause `temperature_of_a_planet_without_its_air`: wrong answer (asked for temperature_of_a_black_body; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: wrong answer (asked for residual_below_tolerance; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `recover_rates_from_pixels`, clause `recover_source_rates`: undetermined (needs spectral_gap, which the sentence does not declare).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`randomized_svd`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py#L28) in `packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py`

How the code differs from this entry:
It gives the truncated factors only; applying them as an inverse is left to the caller.

## Other notations

```tex
\rPar{\mat{A}} = \sum_i \rEst{\sigma_i} \rEst{\vect{u}_i} \rEst{\vect{v}_i}^\top
\rOut{\hat{\vect{x}}} = \sum_{i=1}^{\rPar{k}} \frac{\rEst{\vect{u}_i}^\top \rIn{\vect{y}}}{\rEst{\sigma_i}} \rEst{\vect{v}_i}
```

```numpy
left, stretch, patterns = np.linalg.svd(A, full_matrices=False)
estimate = (left[:, :k].T @ observed / stretch[:k]) @ patterns[:k]
```

```jax
def truncated_svd_solve(
    observed: Float[Array, "obs"], *, matrix: Float[Array, "obs unknown"], rank: int
) -> Float[Array, "unknown"]:
    # A = U S Vᵀ
    left, stretch, right = jnp.linalg.svd(matrix, full_matrices=False)
    # uᵢᵀ y / σᵢ for the first k
    projected = einx.dot("obs k, obs -> k", left[:, :rank], observed)
    coefficients = projected / stretch[:rank]
    # x̂ = Σ_{i ≤ k} (uᵢᵀ y / σᵢ) vᵢ
    estimate = einx.dot("k unknown, k -> unknown", right[:rank], coefficients)
    return estimate
```

```rust
fn truncated_svd_solve(
    observed: ArrayView1<f64>,
    matrix: ArrayView2<f64>,
    rank: usize,
) -> Array1<f64> {
    // A = U S Vᵀ
    let (left, stretch, right) = matrix.to_owned().svd(true, true).unwrap();
    let (left, right) = (left.unwrap(), right.unwrap());
    // x̂ = Σ_{i ≤ k} (uᵢᵀ y / σᵢ) vᵢ
    (0..rank).fold(Array1::<f64>::zeros(matrix.ncols()), |estimate, i| {
        estimate + &right.row(i) * (left.column(i).dot(&observed) / stretch[i])
    })
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Hansen (2010), Discrete Inverse Problems, SIAM, [doi:10.1137/1.9780898718836](https://doi.org/10.1137/1.9780898718836)
