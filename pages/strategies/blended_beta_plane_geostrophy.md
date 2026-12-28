# blended_beta_plane_geostrophy

Also called: equatorial geostrophy.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Geostrophy that holds across the equator: the f-plane form away from it, a form with the second derivative of height and the latitudinal change of f at it, blended with a weight that falls off over about two degrees.

## What the name hides

The width of the blend, fitted to drifters in the tropical Pacific and taken to hold elsewhere.
The second derivative needs a smoother map than the first, so the equatorial currents are noisier still.
And the wind-driven part is still left out.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`finite_difference_derivative`](finite_difference_derivative.md) | `differentiate` | Estimate a derivative on a grid from the difference between neighbouring values. |

## In maths

```text
u = W(φ) u_β + (1 − W(φ)) u_f, v likewise, with u_f = −(g/f) ∂η/∂y, v_f = (g/f) ∂η/∂x (zero where f = 0), u_β = −(g/β) ∂²η/∂y², v_β = (g/β) ∂²η/∂x∂y, β = 2Ω cos φ / a, W(φ) = exp(−(φ/φ₀)²); each derivative np.gradient of np.gradient along y; the variances carried exactly from independent height errors, σ²_u = Σ_k (∂u/∂η_k)² σ²_{η,k}, the coefficients read off by applying the currents to 25 combs of period 5 (no cell reads farther than two cells)
```

## Contract

The contract `geostrophic_velocity_from_height`, shared with [`f_plane_geostrophy`](f_plane_geostrophy.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | (cell) | `{height}` |
| input | `height_variance` | (cell) | `{height}2` |
| output | `velocity` | (cell, axis) | `{speed}` |
| output | `velocity_variance` | (cell, axis) | `{speed}2` |

Settings: `gravity` = `9.81`, `blend_width_degrees` = `2.2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*N` | illustrative |
| memory | `18.1*N` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at N from 10000 to 2.56e+06 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `geostrophic_currents_from_a_map_v1` | referee | blended_beta_plane_geostrophy | skill 0.76 (baseline), 0.52 (across_the_equator) | `evidence/geobench/geostrophic_currents_from_a_map_v1.json` |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives calibrated_interval).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: admitted. A feasible plan uses it, but a faster one was chosen.
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives calibrated_interval).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives calibrated_interval).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives calibrated_interval).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives calibrated_interval).

## In GeoStack

Searched for and not found.
Searched: xrops (geotoolz) at the commit above, for "geostroph", "equator" and "beta". geostrophic_velocities takes a β-plane f but keeps the first-derivative form, which still divides by f; no second-derivative equatorial form and no blend.

## Other notations

```tex
\rEst{f_c} = 2 \rCon{\Omega} \sin \rPar{\phi_c}, \ \rEst{\beta_c} = 2 \rCon{\Omega} \cos \rPar{\phi_c} / \rCon{a}, \ \rEst{W_c} = \exp(-(\rPar{\phi_c} / \rPar{\phi_0})^2)
\rOut{\vect{v}_c} = \rEst{W_c} \frac{\rPar{g}}{\rEst{\beta_c}} \left( -\partial_{yy} \rIn{\eta_c}, \ \partial_{xy} \rIn{\eta_c} \right) + (1 - \rEst{W_c}) \frac{\rPar{g}}{\rEst{f_c}} \left( -\partial_y \rIn{\eta_c}, \ \partial_x \rIn{\eta_c} \right), \text{ each derivative a centred difference over } \rPar{h_x} \text{ or } \rPar{h_y}
\rOut{\vect{s}_c} = \sum_k \left( \frac{\partial \rOut{\vect{v}_c}}{\partial \rIn{\eta_k}} \right)^{2} \rIn{\sigma^2_{\eta,k}}, \text{ the square taken component by component}
```

```numpy
slope_y, slope_x = np.gradient(eta, dy, dx)
u_f = np.divide(-g * slope_y, f, out=np.zeros_like(slope_y), where=f != 0)
u_beta = -g / beta * np.gradient(slope_y, dy, axis=0)
weight = np.exp(-(latitude / blend_width) ** 2)
u = weight * u_beta + (1 - weight) * u_f
```

```jax
def blended_beta_plane_geostrophy(
    height: Float[Array, "cell"],
    height_variance: Float[Array, "cell"],
    *,
    latitude: Float[Array, "cell"],
    shape: tuple[int, int],
    spacing: tuple[float, float],
    gravity: float = 9.81,
    blend_width: float = 2.2,
    rotation: float = 7.2921e-5,
    radius: float = 6.371e6,
) -> tuple[Float[Array, "cell axis"], Float[Array, "cell axis"]]:
    rows, columns = shape
    phi = einx.rearrange("(row column) -> row column", jnp.radians(latitude), row=rows)
    # f = 2Ω sin φ, β = 2Ω cos φ / a, W = exp(−(φ/φ₀)²)
    coriolis = 2 * rotation * jnp.sin(phi)
    beta = 2 * rotation * jnp.cos(phi) / radius
    weight = jnp.exp(-((jnp.degrees(phi) / blend_width) ** 2))

    def currents(eta):
        # the slopes, and the curvatures as the slopes' slopes along y
        slope_y, slope_x = jnp.gradient(eta, spacing[1], spacing[0])
        curvature_y = jnp.gradient(slope_y, spacing[1], axis=0)
        curvature_xy = jnp.gradient(slope_x, spacing[1], axis=0)
        # u_f, v_f: zero where f = 0, where the blend gives them no weight
        on_plane = coriolis != 0
        safe = jnp.where(on_plane, coriolis, 1.0)
        u_f = jnp.where(on_plane, -gravity * slope_y / safe, 0.0)
        v_f = jnp.where(on_plane, gravity * slope_x / safe, 0.0)
        # u_β = −(g/β) ∂²η/∂y², v_β = (g/β) ∂²η/∂x∂y
        u_beta = -gravity / beta * curvature_y
        v_beta = gravity / beta * curvature_xy
        # u = W u_β + (1 − W) u_f
        return jnp.stack([weight * u_beta + (1 - weight) * u_f, weight * v_beta + (1 - weight) * v_f], axis=-1)

    grid = einx.rearrange("(row column) -> row column", height, row=rows)
    variance = einx.rearrange("(row column) -> row column", height_variance, row=rows)
    velocity = currents(grid)
    # σ²_u = Σ_k (∂u/∂η_k)² σ²_k: each comb of period 5 lights one cell of every stencil
    row, column = jnp.arange(rows)[:, None], jnp.arange(columns)[None, :]
    velocity_variance = jnp.zeros_like(velocity)
    for a in range(5):
        for b in range(5):
            comb = ((row - a) % 5 == 0) & ((column - b) % 5 == 0)
            coefficient = currents(comb.astype(grid.dtype))
            # the lit cell within two of each cell, its index kept in the grid
            source_row = jnp.clip(row + (a - row + 2) % 5 - 2, 0, rows - 1)
            source_column = jnp.clip(column + (b - column + 2) % 5 - 2, 0, columns - 1)
            lit = variance[source_row, source_column]
            velocity_variance = velocity_variance + coefficient**2 * lit[..., None]
    flat = "row column axis -> (row column) axis"
    return einx.rearrange(flat, velocity), einx.rearrange(flat, velocity_variance)
```

```rust
fn blended_beta_plane_geostrophy(
    height: ArrayView1<f64>,
    height_variance: ArrayView1<f64>,
    latitude: ArrayView1<f64>,
    shape: (usize, usize),
    spacing: (f64, f64),
    gravity: f64,
    blend_width: f64,
    rotation: f64,
    radius: f64,
) -> (Array2<f64>, Array2<f64>) {
    let (rows, columns) = shape;
    // np.gradient along one axis of a grid: centred, one-sided at the edges
    let gradient = |field: &Array2<f64>, axis: usize, step: f64| {
        let n = field.shape()[axis];
        Array2::from_shape_fn(field.dim(), |(i, j)| {
            let k = if axis == 0 { i } else { j };
            let read = |m: usize| if axis == 0 { field[[m, j]] } else { field[[i, m]] };
            if k == 0 {
                (read(1) - read(0)) / step
            } else if k == n - 1 {
                (read(n - 1) - read(n - 2)) / step
            } else {
                (read(k + 1) - read(k - 1)) / (2.0 * step)
            }
        })
    };
    let currents = |eta: &Array2<f64>| {
        // the slopes, and the curvatures as the slopes' slopes along y
        let slope_y = gradient(eta, 0, spacing.1);
        let slope_x = gradient(eta, 1, spacing.0);
        let curvature_y = gradient(&slope_y, 0, spacing.1);
        let curvature_xy = gradient(&slope_x, 0, spacing.1);
        Array3::from_shape_fn((rows, columns, 2), |(i, j, axis)| {
            let phi = latitude[i * columns + j].to_radians();
            // f = 2Ω sin φ, β = 2Ω cos φ / a, W = exp(−(φ/φ₀)²)
            let coriolis = 2.0 * rotation * phi.sin();
            let beta = 2.0 * rotation * phi.cos() / radius;
            let weight = (-(phi.to_degrees() / blend_width).powi(2)).exp();
            // u_f, v_f: zero where f = 0; u_β = −(g/β) ∂²η/∂y², v_β = (g/β) ∂²η/∂x∂y
            let (plane, beta_plane) = if axis == 0 {
                (-gravity * slope_y[[i, j]], -gravity / beta * curvature_y[[i, j]])
            } else {
                (gravity * slope_x[[i, j]], gravity / beta * curvature_xy[[i, j]])
            };
            let on_plane = if coriolis != 0.0 { plane / coriolis } else { 0.0 };
            // u = W u_β + (1 − W) u_f
            weight * beta_plane + (1.0 - weight) * on_plane
        })
    };
    let grid = Array2::from_shape_fn(shape, |(i, j)| height[i * columns + j]);
    let velocity = currents(&grid);
    // σ²_u = Σ_k (∂u/∂η_k)² σ²_k: each comb of period 5 lights one cell of every stencil
    let mut velocity_variance = Array3::<f64>::zeros((rows, columns, 2));
    for a in 0..5 {
        for b in 0..5 {
            let comb = Array2::from_shape_fn(shape, |(i, j)| ((i % 5 == a) && (j % 5 == b)) as u8 as f64);
            let coefficient = currents(&comb);
            for ((i, j, axis), value) in velocity_variance.indexed_iter_mut() {
                // the lit cell within two of each cell, its index kept in the grid
                let near = |k: usize, r: usize, n: usize| (k as i64 + ((r as i64 - k as i64 + 2).rem_euclid(5)) - 2).clamp(0, n as i64 - 1) as usize;
                let (si, sj) = (near(i, a, rows), near(j, b, columns));
                *value += coefficient[[i, j, axis]].powi(2) * height_variance[si * columns + sj];
            }
        }
    }
    let flat = |field: Array3<f64>| field.into_shape_with_order((rows * columns, 2)).unwrap();
    (flat(velocity), flat(velocity_variance))
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326, [doi:10.1029/1999jc900197](https://doi.org/10.1029/1999jc900197)
