# sparse_precision_mapping

Also called: Gaussian Markov random field, GMRF, SPDE approach, precision-form Gaussian process.

Taught in: scientific ml (chapter 5), numerical methods (chapter 7).

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Map a field from tens of thousands of scattered readings, by writing a Matérn covariance as the equation it solves on a lattice, where each cell depends only on its neighbours, so the matrix to solve is almost all zeros.

## What the name hides

The lattice: a field that varies over less than a few cells cannot be drawn, and its print can show in the map of the uncertainty.
The edge, where the field varies more than it should, so the lattice must run past the data by about one range.
And the smoothness, fixed at the Matérn covariance whose equation is a whole number of diffusion steps.
A single term that touches every cell, such as an unknown mean, fills the matrix in and takes the speed away.

## In maths

```text
τ (κ² − ∇²) x = 𝒲, with κ = √8 / ρ, τ² = 1 / (4π κ² σ_x²);  on cells of side h, Q = τ² h² (κ² I − L)², L the five-point Laplacian;  P = Q + σ_ε⁻² AᵀA;  x̂ = σ_ε⁻² P⁻¹ Aᵀ y, v = diag(P⁻¹), with A picking the cell of each reading
```

## Contract

The contract `gridded_mean_and_variance_from_observations`, shared with [`learned_interpolator`](learned_interpolator.md), [`local_optimal_interpolation`](local_optimal_interpolation.md), [`optimal_interpolation`](optimal_interpolation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `smoothness` = `1`, `range` = `None`, `prior_variance` = `None`, `noise_variance` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_linear_estimate` | `prior_covariance_declared` = True |
| `distribution` | `calibrated_interval` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*N**1.5 + M` | derived: a sparse Cholesky factorisation of a two-dimensional lattice of N cells in nested-dissection order, whose operations grow as N to the power 3/2 (George (1973), doi:10.1137/0710032); the constant of ten is the order of magnitude and was not measured; the readings only add to its diagonal |
| memory | `100*N + M` | derived: the factor, which grows as N times the logarithm of N, written here as a hundred numbers a cell, and the cell of each reading |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: unbound (no binding from the clause's nouns to its contract).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_linear_estimate, calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate, calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives best_linear_estimate, calibrated_interval).
- `map_methane_column`, clause `map_xch4`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `map_sla`: unbound (no binding from the clause's nouns to its contract).
- `map_the_mean_daytime_high`, clause `map_mean_high`: unbound (no binding from the clause's nouns to its contract).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives best_linear_estimate, calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`SPDE`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-lgm/src/pyrox_lgm/_components/_spde.py#L38) in `packages/pyrox-lgm/src/pyrox_lgm/_components/_spde.py`
- [`LGM`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-lgm/src/pyrox_lgm/_model.py#L742) in `packages/pyrox-lgm/src/pyrox_lgm/_model.py`

How the code differs from this entry:
On a triangle mesh as well as a lattice, at any whole order, with the readings interpolated between nodes instead of given to the nearest, and with any likelihood through Laplace's method.
The range and the variance are fitted, not given.

## Other notations

```tex
\rEst{\mat{Q}} = \frac{\rPar{h}^2}{4 \pi \rEst{\kappa}^2 \rPar{\sigma_x^2}} (\rEst{\kappa}^2 \mat{I} - \rEst{\mat{L}})^2, \text{ with } \rEst{\kappa} = \sqrt{8} / \rPar{\rho} \text{ on the cells } \rIn{\mat{S}_x}
\mat{P} = \rEst{\mat{Q}} + \rEst{\mat{A}}^\top \rEst{\mat{A}} / \rPar{\sigma_\varepsilon^2}, \text{ with } \rEst{\mat{A}} \text{ from the places } \rIn{\mat{S}_y}
\rOut{\hat{\vect{x}}} = \mat{P}^{-1} \rEst{\mat{A}}^\top \rIn{\vect{y}} / \rPar{\sigma_\varepsilon^2}, \text{ and } \rOut{\vect{v}} = \op{diag}(\mat{P}^{-1})
```

```scipy
kappa = np.sqrt(8) / field_range
operator = kappa**2 * sparse.eye(cells) - laplacian
precision = spacing**2 / (4 * np.pi * kappa**2 * prior_variance) * operator.T @ operator
factor = splu((precision + pick.T @ pick / noise_variance).tocsc())
mean = factor.solve(pick.T @ obs_values / noise_variance)
```

```jax
def sparse_precision_mapping(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    shape: tuple[int, int],
    spacing: float,
    field_range: float,
    prior_variance: float,
    noise_variance: float,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
    # κ = √8 / ρ, and τ² h² = h² / (4π κ² σ_x²)
    kappa = jnp.sqrt(8.0) / field_range
    weight = spacing**2 / (4 * jnp.pi * kappa**2 * prior_variance)
    # A: the cell of each reading, the cells in row order from the first corner
    steps = jnp.round((obs_locations - grid_locations[0]) / spacing).astype(int)
    index = steps[:, 0] * shape[1] + steps[:, 1]
    counts = jnp.zeros(grid_locations.shape[0]).at[index].add(1.0)

    def diffuse(field):
        # (κ² I − L) x, five points a cell, no flux through the edge
        grid = jnp.pad(field.reshape(shape), 1, mode="edge")
        around = grid[2:, 1:-1] + grid[:-2, 1:-1] + grid[1:-1, 2:] + grid[1:-1, :-2]
        laplacian = (around - 4 * grid[1:-1, 1:-1]) / spacing**2
        return kappa**2 * field - laplacian.reshape(-1)

    def precision(field):
        # P x = Q x + Aᵀ A x / σ_ε²
        return weight * diffuse(diffuse(field)) + counts * field / noise_variance

    solve = lambda right: jax.scipy.sparse.linalg.cg(precision, right, tol=1e-8, maxiter=5000)[0]
    # x̂ = P⁻¹ Aᵀ y / σ_ε²
    pulled = jnp.zeros(grid_locations.shape[0]).at[index].add(obs_values)
    mean = solve(pulled / noise_variance)
    # v = diag(P⁻¹), one cell at a time
    one_cell = lambda cell: solve(jnp.zeros_like(mean).at[cell].set(1.0))[cell]
    variance = jax.lax.map(one_cell, jnp.arange(mean.size))
    return mean, variance
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `representativeness_error`: A point measurement and an average over an area or a time window differ even with no instrument error, by the variability inside the area or the window.

## Sources

- Lindgren, Rue and Lindström (2011), An explicit link between Gaussian fields and Gaussian Markov random fields: the stochastic partial differential equation approach, J. R. Stat. Soc. B 73, 423–498, [doi:10.1111/j.1467-9868.2011.00777.x](https://doi.org/10.1111/j.1467-9868.2011.00777.x)
- Rue and Held (2005), Gaussian Markov Random Fields: Theory and Applications, Chapman & Hall/CRC, [doi:10.1201/9780203492024](https://doi.org/10.1201/9780203492024)
