# local_optimal_interpolation

Taught in: scientific ml (chapter 3).

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Optimal interpolation of each cell from its m nearest observations only.

## What the name hides

That a cell's estimate jumps where its set of nearest observations changes, so the field is not smooth from one cell to the next, and that the number of neighbours trades accuracy against cost.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`nearest_observations`](nearest_observations.md) | `select` | The few points of a set that lie closest to a given location. |
| 2 | [`optimal_interpolation`](optimal_interpolation.md) | `map` | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |

## In maths

```text
𝒩_c = the m observations nearest cell c;  x̂_c = k_cᵀ (K_c + σ_ε² I)⁻¹ y_c;  v_c = σ_x² − k_cᵀ (K_c + σ_ε² I)⁻¹ k_c, each over 𝒩_c alone
```

## Contract

The contract `gridded_mean_and_variance_from_observations`, shared with [`learned_interpolator`](learned_interpolator.md), [`optimal_interpolation`](optimal_interpolation.md), [`sparse_precision_mapping`](sparse_precision_mapping.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `kernel` = `matern32`, `length_scale` = `None`, `prior_variance` = `None`, `noise_variance` = `None`, `neighbours` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_linear_estimate` | `prior_covariance_declared` = True |
| `distribution` | `calibrated_interval` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `228000*N + 0.145*(N*m**3)` | measured, `scipy` notation, in `geobench/costs/third_batch.json`, timed at N from 500 to 2000, m from 50 to 200 |
| memory | `3.55*(N*m)` | measured, `scipy` notation, in `geobench/costs/third_batch.json`, timed at N from 500 to 2000, m from 50 to 200 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: unbound (no binding from the clause's nouns to its contract).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: unbound (no binding from the clause's nouns to its contract).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_linear_estimate, calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `map_methane_column`, clause `map_xch4`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `map_sla`: admitted. It is in the plan selection chose.
- `map_the_mean_daytime_high`, clause `map_mean_high`: unbound (no binding from the clause's nouns to its contract).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

Searched for and not found.
Searched: vardax and gaussx at the commits above, for "local", "neighbour", "nearest", "patch" and "vecchia" among public functions and classes. vardax has patch utilities for time windows and no interpolation limited to the nearest observations.
The bench assembles one from kernellib's Matern, gaussx's conditional and a SciPy neighbour search (geokb/_src/bench/ssh_geostack.py), which is the function GeoStack lacks.

## Other notations

```tex
\rEst{\mathcal{N}_c} = \text{the } \rPar{m} \text{ observations nearest } \rIn{\vect{s}_{x,c}}
\rEst{\mat{K}_c} = [k(\rIn{\vect{s}_{y,i}}, \rIn{\vect{s}_{y,j}})]_{i,j \in \rEst{\mathcal{N}_c}}, \rEst{\vect{k}_c} = [k(\rIn{\vect{s}_{x,c}}, \rIn{\vect{s}_{y,i}})]_{i \in \rEst{\mathcal{N}_c}}, \rEst{\vect{y}_c} = (\rIn{y_i})_{i \in \rEst{\mathcal{N}_c}}
\rOut{\hat{x}_c} = \rEst{\vect{k}_c}^\top (\rEst{\mat{K}_c} + \rPar{\sigma_\varepsilon^2} \mat{I})^{-1} \rEst{\vect{y}_c}
\rOut{v_c} = \rPar{\sigma_x^2} - \rEst{\vect{k}_c}^\top (\rEst{\mat{K}_c} + \rPar{\sigma_\varepsilon^2} \mat{I})^{-1} \rEst{\vect{k}_c}
k(\vect{s}, \vect{s}^\prime) = \rPar{\sigma_x^2} (1 + \sqrt{3} r / \rPar{\ell}) \exp(-\sqrt{3} r / \rPar{\ell}), \text{ with } r = \Vert \vect{s} - \vect{s}^\prime \Vert
```

```scipy
nearest = spatial.cKDTree(obs_locations).query(grid_locations, k=m)[1]
for each cell g, with X = nearest[g]: w = solve(K_XX + noise * eye(m), k_Xg)
mean[g] = w @ y[X]
variance[g] = prior_variance - w @ k_Xg
```

```jax
def local_optimal_interpolation(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    length_scale: float,
    prior_variance: float,
    noise_variance: float,
    neighbours: int = 200,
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

    # at most the observations there are; none is an error, not an empty answer
    if neighbours < 1 or obs_values.shape[0] < 1:
        raise ValueError(
            "local optimal interpolation needs neighbours and observations"
        )
    neighbours = min(neighbours, obs_values.shape[0])

    def one_cell(location):
        # 𝒩_c: the m observations nearest the cell
        offset = einx.subtract("obs coord, coord -> obs coord", obs_locations, location)
        distance = einx.sum("obs [coord]", offset**2)
        _, nearest = jax.lax.top_k(-distance, neighbours)
        places = obs_locations[nearest]
        # K_c + σ_ε² I, k_c and y_c over 𝒩_c alone
        identity = jnp.eye(neighbours, dtype=obs_values.dtype)
        covariance = matern(places, places) + noise_variance * identity
        operator = lx.MatrixLinearOperator(covariance, lx.positive_semidefinite_tag)
        cross = matern(einx.rearrange("coord -> 1 coord", location), places)[0]
        # x̂_c = k_cᵀ (K_c + σ_ε² I)⁻¹ y_c and v_c = σ_x² − k_cᵀ (K_c + σ_ε² I)⁻¹ k_c
        mean = einx.dot(
            "n, n ->", cross, lx.linear_solve(operator, obs_values[nearest]).value
        )
        variance = prior_variance - einx.dot(
            "n, n ->", cross, lx.linear_solve(operator, cross).value
        )
        return mean, variance

    # one cell at a time, so memory holds one m-by-m covariance, not one per cell
    mean, variance = jax.lax.map(one_cell, grid_locations)
    return mean, variance
```

```rust
fn local_optimal_interpolation(
    obs_values: ArrayView1<f64>,
    obs_locations: ArrayView2<f64>,
    grid_locations: ArrayView2<f64>,
    length_scale: f64,
    prior_variance: f64,
    noise_variance: f64,
    neighbours: usize,
) -> (Array1<f64>, Array1<f64>) {
    // k = σ_x² (1 + √3 r / ℓ) exp(−√3 r / ℓ), r = ‖s − s′‖
    let matern = |a: ArrayView1<f64>, b: ArrayView1<f64>| {
        let scaled = 3f64.sqrt() * (&a - &b).mapv(|v| v * v).sum().sqrt() / length_scale;
        prior_variance * (1.0 + scaled) * (-scaled).exp()
    };

    // at most the observations there are; none is an error, not an empty answer
    assert!(
        neighbours >= 1 && !obs_values.is_empty(),
        "local optimal interpolation needs neighbours and observations"
    );
    let neighbours = neighbours.min(obs_values.len());
    let cells = grid_locations.nrows();
    let (mut mean, mut variance) = (Array1::<f64>::zeros(cells), Array1::<f64>::zeros(cells));
    for c in 0..cells {
        let location = grid_locations.row(c);
        // 𝒩_c: the m observations nearest the cell
        let mut order: Vec<usize> = (0..obs_values.len()).collect();
        let distance = |i: usize| (&obs_locations.row(i) - &location).mapv(|v| v * v).sum();
        order.sort_by(|&a, &b| distance(a).partial_cmp(&distance(b)).unwrap());
        let nearest = &order[..neighbours];
        // K_c + σ_ε² I, k_c and y_c over 𝒩_c alone
        let covariance = Array2::from_shape_fn((neighbours, neighbours), |(a, b)| {
            matern(obs_locations.row(nearest[a]), obs_locations.row(nearest[b]))
                + if a == b { noise_variance } else { 0.0 }
        });
        let cross = Array1::from_shape_fn(neighbours, |a| {
            matern(location, obs_locations.row(nearest[a]))
        });
        let values = Array1::from_shape_fn(neighbours, |a| obs_values[nearest[a]]);
        // x̂_c = k_cᵀ (K_c + σ_ε² I)⁻¹ y_c and v_c = σ_x² − k_cᵀ (K_c + σ_ε² I)⁻¹ k_c
        // factored once per cell, for the mean and the variance
        let factor = covariance.factorizec(UPLO::Lower).unwrap();
        mean[c] = cross.dot(&factor.solvec(&values).unwrap());
        variance[c] = prior_variance - cross.dot(&factor.solvec(&cross).unwrap());
    }
    (mean, variance)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Le Traon, Nadal and Ducet (1998), J. Atmos. Oceanic Technol. 15, 522–534, [doi:10.1175/1520-0426(1998)015<0522:AIMMOM>2.0.CO;2](https://doi.org/10.1175/1520-0426%281998%29015%3C0522%3AAIMMOM%3E2.0.CO%3B2)
