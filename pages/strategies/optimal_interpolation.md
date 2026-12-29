# optimal_interpolation

Also called: kriging, objective analysis, Gaussian process regression.

Taught in: scientific ml (chapter 3), numerical methods (chapter 7).

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `map`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance.

## What the name hides

The covariance of the field, whose form and length scale are chosen beforehand, and that the solve grows as the cube of the number of observations and its memory as the square, which is why a local version exists.

## In maths

```text
K_yy = [k(s_{y,i}, s_{y,j})];  k_c = [k(s_{x,c}, s_{y,i})]_i;  x̂_c = k_cᵀ (K_yy + σ_ε² I)⁻¹ y;  v_c = σ_x² − k_cᵀ (K_yy + σ_ε² I)⁻¹ k_c, with k Matérn-3/2: the gain form x⋆ = G y, G = Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹, with H picking the observed locations
```

## Contract

The contract `gridded_mean_and_variance_from_observations`, shared with [`learned_interpolator`](learned_interpolator.md), [`local_optimal_interpolation`](local_optimal_interpolation.md), [`sparse_precision_mapping`](sparse_precision_mapping.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `kernel` = `matern32`, `length_scale` = `None`, `prior_variance` = `None`, `noise_variance` = `None`.

## What it assumes as a model

It holds no physics, so it is described from the data alone.

| Slot | Says |
| --- | --- |
| data: sample | a point |
| data: family | undecided |
| data: hidden | a noisy truth |
| data: grouped by | ungrouped |
| data: given | place |
| data: joined | nearby samples inform |
| data: memory | no past |

Read by the script from what is said above: sits in: the observation.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_linear_estimate` | `prior_covariance_declared` = True |
| `distribution` | `calibrated_interval` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.00397*(M**3) + 0.0907*(N*M**2)` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at M from 500 to 2000, N from 2000 to 10000 |
| memory | `2*(M**2) + 7*(N*M)` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at M from 500 to 2000, N from 2000 to 10000 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `spain_mean_high_map_v1` | real truth | optimal_interpolation | skill 0.54 (baseline), 0.78 (far_from_the_line), -0.07 (range_ten_times_too_short), -3.70 (height_left_in), 0.34 (against_nearest_stations) | `evidence/geobench/spain_mean_high_map_v1.json` |

## Where it is used

A step of [`local_optimal_interpolation`](local_optimal_interpolation.md).

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: unbound (no binding from the clause's nouns to its contract).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: infeasible (declared time 211 s is over the budget on its own).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_linear_estimate, calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `map_methane_column`, clause `map_xch4`: infeasible (declared memory 63.8 GB is over the platform).
- `map_sea_surface_height`, clause `map_sla`: infeasible (declared memory 51.2 GB is over the platform).
- `map_the_mean_daytime_high`, clause `map_mean_high`: admitted. It is in the plan selection chose.
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/gaussx** (Core), run.
- [`linear_gaussian_update`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py#L44) in `packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py`
- [`conditional`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py#L143) in `packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py`

Run by the bench on `gulf_stream_like_field_v1` (referee rung), calling conditional; what it found is in `evidence/geobench/geostack/gulf_stream_like_field_v1.json`.

How the code differs from this entry:
linear_gaussian_update returns the posterior covariance in Joseph form, as an operator.
The bench calls conditional, on the joint Gaussian of a cell and its nearest observations: it is the same estimate written as a conditional, and needs no observation operator.

**jejjohnson/kernellib** (GeoML), run.
- [`Matern`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_kernels/_stationary.py#L391) in `src/kernellib/_kernels/_stationary.py`

Run by the bench on `gulf_stream_like_field_v1` (referee rung), calling Matern (nu = 1.5), gram; what it found is in `evidence/geobench/geostack/gulf_stream_like_field_v1.json`.

How the code differs from this entry:
This is the covariance function the strategy's kernel setting names, not the strategy.

**jejjohnson/vardax** (GeoML), read.
- [`OptimalInterpolation`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/optimal_interpolation.py#L30) in `src/vardax/_src/models/optimal_interpolation.py`

How the code differs from this entry:
The code takes any linear observation operator and a prior mean, not only point sampling of a zero-mean field.
It solves with conjugate gradients without forming the covariance, in observation space or in state space.
The error variance comes from a separate posterior adapter.

## Other notations

```tex
\rEst{\mat{K}_{yy}} = [k(\rIn{\vect{s}_{y,i}}, \rIn{\vect{s}_{y,j}})]_{i,j}, \text{ and } \rEst{\vect{k}_c} = [k(\rIn{\vect{s}_{x,c}}, \rIn{\vect{s}_{y,i}})]_{i}
\rOut{\hat{x}_c} = \rEst{\vect{k}_c}^\top (\rEst{\mat{K}_{yy}} + \rPar{\sigma_\varepsilon^2} \mat{I})^{-1} \rIn{\vect{y}}
\rOut{v_c} = \rPar{\sigma_x^2} - \rEst{\vect{k}_c}^\top (\rEst{\mat{K}_{yy}} + \rPar{\sigma_\varepsilon^2} \mat{I})^{-1} \rEst{\vect{k}_c}
k(\vect{s}, \vect{s}^\prime) = \rPar{\sigma_x^2} (1 + \sqrt{3} r / \rPar{\ell}) \exp(-\sqrt{3} r / \rPar{\ell}), \text{ with } r = \Vert \vect{s} - \vect{s}^\prime \Vert
```

```numpy
weights = solve(K_XX + noise * eye(M), K_Xg)
mean = weights.T @ y
variance = prior_variance - (K_Xg * weights).sum(axis=0)
```

```jax
def optimal_interpolation(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    length_scale: float,
    prior_variance: float,
    noise_variance: float,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
    def matern(first, second):
        # k = σ_x² (1 + √3 r / ℓ) exp(−√3 r / ℓ), r = ‖s − s′‖
        offset = einx.subtract("a coord, b coord -> a b coord", first, second)
        squared = einx.sum("a b [coord]", offset**2)
        # r, with a safe square root at r = 0 so the gradient stays finite there
        apart = squared > 0
        distance = jnp.where(apart, jnp.sqrt(jnp.where(apart, squared, 1.0)), 0.0)
        scaled = jnp.sqrt(3.0) * distance / length_scale
        return prior_variance * (1 + scaled) * jnp.exp(-scaled)

    # K_yy + σ_ε² I, and k_c for every cell
    identity = jnp.eye(obs_values.shape[0], dtype=obs_values.dtype)
    covariance = matern(obs_locations, obs_locations) + noise_variance * identity
    operator = lx.MatrixLinearOperator(covariance, lx.positive_semidefinite_tag)
    cross = matern(grid_locations, obs_locations)
    # x̂_c = k_cᵀ (K_yy + σ_ε² I)⁻¹ y
    weights = lx.linear_solve(operator, obs_values).value
    mean = einx.dot("cell obs, obs -> cell", cross, weights)
    # v_c = σ_x² − k_cᵀ (K_yy + σ_ε² I)⁻¹ k_c
    solved = jax.vmap(lambda row: lx.linear_solve(operator, row).value)(cross)
    variance = prior_variance - einx.dot("cell obs, cell obs -> cell", cross, solved)
    return mean, variance
```

```rust
fn optimal_interpolation(
    obs_values: ArrayView1<f64>,
    obs_locations: ArrayView2<f64>,
    grid_locations: ArrayView2<f64>,
    length_scale: f64,
    prior_variance: f64,
    noise_variance: f64,
) -> (Array1<f64>, Array1<f64>) {
    // k = σ_x² (1 + √3 r / ℓ) exp(−√3 r / ℓ), r = ‖s − s′‖
    let matern = |a: ArrayView1<f64>, b: ArrayView1<f64>| {
        let scaled = 3f64.sqrt() * (&a - &b).mapv(|v| v * v).sum().sqrt() / length_scale;
        prior_variance * (1.0 + scaled) * (-scaled).exp()
    };

    let count = obs_values.len();
    // K_yy + σ_ε² I
    let covariance = Array2::from_shape_fn((count, count), |(i, j)| {
        matern(obs_locations.row(i), obs_locations.row(j))
            + if i == j { noise_variance } else { 0.0 }
    });
    // factored once, then reused for the weights and every cell's variance
    let factor = covariance.factorizec(UPLO::Lower).unwrap();
    let weights = factor.solvec(&obs_values.to_owned()).unwrap();
    let cells = grid_locations.nrows();
    let (mut mean, mut variance) = (Array1::<f64>::zeros(cells), Array1::<f64>::zeros(cells));
    for c in 0..cells {
        // k_c, then x̂_c = k_cᵀ (K_yy + σ_ε² I)⁻¹ y and v_c = σ_x² − k_cᵀ (K_yy + σ_ε² I)⁻¹ k_c
        let cross = Array1::from_shape_fn(count, |i| {
            matern(grid_locations.row(c), obs_locations.row(i))
        });
        mean[c] = cross.dot(&weights);
        variance[c] = prior_variance - cross.dot(&factor.solvec(&cross).unwrap());
    }
    (mean, variance)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `representativeness_error`: A point measurement and an average over an area or a time window differ even with no instrument error, by the variability inside the area or the window.

## Sources

- Gandin (1963), Objective Analysis of Meteorological Fields
- Bretherton, Davis and Fandry (1976), Deep-Sea Res. 23, 559–582, [doi:10.1016/0011-7471(76)90001-2](https://doi.org/10.1016/0011-7471%2876%2990001-2)
