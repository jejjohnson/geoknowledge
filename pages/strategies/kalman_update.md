# kalman_update

Also called: Kalman filter analysis, Bayesian linear update.

Taught in: numerical methods (chapter 28), scientific ml (chapter 5), operators (chapter 8), physical engineering (chapter 22).

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Correct a forecast with a new observation, weighting each by how uncertain it is.

## What the name hides

That forecast and observation errors are Gaussian, unbiased and unrelated to each other, and that both covariances are known; they rarely are, and the weight is only as good as they are.
The observation operator is taken as linear.

## In maths

```text
G = P Hᵀ (H P Hᵀ + σ_ε² I)⁻¹, H picking the observed cells;  μ⁺ = μ + G (y − H μ);  v = diag((I − G H) P)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forecast_mean` | (cell) | `{value}` |
| input | `observed` | (obs) | `{signal}` |
| output | `analysis_mean` | (cell) | `{value}` |
| output | `analysis_variance` | (cell) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `minimum_variance_linear_estimate` | none |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M**3 + N*M**2` | illustrative |
| memory | `1*(N**2) + 3*(N*M + M**2)` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at M from 100 to 500, N from 1000 to 4000 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`nowcast_from_a_local_level`](nowcast_from_a_local_level.md).

- `map_sea_surface_height`, clause `assimilate_sla`: undetermined (needs linear_regime, which the sentence does not declare).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: admitted. It is in the plan selection chose.
- `where_does_unemployment_stand_now`, clause `fold_the_late_figures_in`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`kalman_gain`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py#L729) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py`
- [`etkf_analysis`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ensemble/_etkf.py#L205) in `packages/gaussx-infer/src/gaussx_infer/_ensemble/_etkf.py`

## Other notations

```tex
\rEst{\mat{G}} = \rPar{\gmat{\Sigma}_x} \rPar{\mat{H}}^\top (\rPar{\mat{H}} \rPar{\gmat{\Sigma}_x} \rPar{\mat{H}}^\top + \rPar{\sigma_\varepsilon^2} \mat{I})^{-1}
\rOut{\gvect{\mu}_{x \mid y}} = \rIn{\gvect{\mu}_x} + \rEst{\mat{G}} (\rIn{\vect{y}} - \rPar{\mat{H}} \rIn{\gvect{\mu}_x})
\rOut{\vect{v}} = \op{diag}((\mat{I} - \rEst{\mat{G}} \rPar{\mat{H}}) \rPar{\gmat{\Sigma}_x})
```

```numpy
cross = P[:, obs_index]
gain = np.linalg.solve(cross[obs_index] + R, cross.T).T
analysis = forecast + gain @ (observed - forecast[obs_index])
```

```jax
def kalman_update(
    forecast_mean: Float[Array, "cell"],
    observed: Float[Array, "obs"],
    *,
    forecast_covariance: Float[Array, "cell cell"],
    observed_cells: Int[Array, "obs"],
    noise_variance: float,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
    # P Hᵀ and H P Hᵀ + σ_ε² I: H picks the observed cells, so no H is formed
    cross = forecast_covariance[:, observed_cells]
    identity = jnp.eye(observed.size, dtype=observed.dtype)
    innovation = cross[observed_cells] + noise_variance * identity
    operator = lx.MatrixLinearOperator(innovation, lx.positive_semidefinite_tag)
    # G = P Hᵀ (H P Hᵀ + σ_ε² I)⁻¹, one solve per cell's row of P Hᵀ
    gain = jax.vmap(lambda row: lx.linear_solve(operator, row).value)(cross)
    # μ⁺ = μ + G (y − H μ)
    residual = observed - forecast_mean[observed_cells]
    analysis_mean = forecast_mean + einx.dot("cell obs, obs -> cell", gain, residual)
    # v = diag(P) − diag(G H P), and diag(G H P)_i = Σ_j G_ij (P Hᵀ)_ij
    analysis_variance = jnp.diagonal(forecast_covariance) - einx.sum(
        "cell [obs]", gain * cross
    )
    return analysis_mean, analysis_variance
```

```rust
fn kalman_update(
    forecast_mean: ArrayView1<f64>,
    observed: ArrayView1<f64>,
    forecast_covariance: ArrayView2<f64>,
    observed_cells: &[usize],
    noise_variance: f64,
) -> (Array1<f64>, Array1<f64>) {
    let (cells, count) = (forecast_mean.len(), observed.len());
    // P Hᵀ and H P Hᵀ + σ_ε² I: H picks the observed cells, so no H is formed
    let cross = Array2::from_shape_fn((cells, count), |(i, j)| {
        forecast_covariance[[i, observed_cells[j]]]
    });
    let innovation = Array2::from_shape_fn((count, count), |(a, b)| {
        cross[[observed_cells[a], b]] + if a == b { noise_variance } else { 0.0 }
    });
    let factor = innovation.factorizec(UPLO::Lower).unwrap();
    // y − H μ, and μ⁺ = μ + G (y − H μ) with G = P Hᵀ (H P Hᵀ + σ_ε² I)⁻¹
    let residual = Array1::from_shape_fn(count, |j| observed[j] - forecast_mean[observed_cells[j]]);
    let weights = factor.solvec(&residual).unwrap();
    let analysis_mean = &forecast_mean + &cross.dot(&weights);
    // v_i = P_ii − (P Hᵀ)_i (H P Hᵀ + σ_ε² I)⁻¹ (P Hᵀ)_iᵀ
    let analysis_variance = Array1::from_shape_fn(cells, |i| {
        let row = cross.row(i).to_owned();
        forecast_covariance[[i, i]] - row.dot(&factor.solvec(&row).unwrap())
    });
    (analysis_mean, analysis_variance)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Kalman (1960), J. Basic Eng. 82, 35–45, [doi:10.1115/1.3662552](https://doi.org/10.1115/1.3662552)
