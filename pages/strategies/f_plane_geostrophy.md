# f_plane_geostrophy

Also called: geostrophic currents.

Taught in: physics (chapter 7).

Verb: `differentiate`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn the slope of the sea surface into the surface current that balances it, with gravity and the Coriolis parameter at each latitude, and carry the error of the height through the same slope.

## What the name hides

That the flow is steady and the Coriolis force balances the pressure gradient, which leaves out the wind-driven part and anything faster than a few days.
The Coriolis parameter goes to zero at the equator, so the current blows up there.
The error of a slope is the error of two heights over the spacing, so a smooth map with a small error still has noisy currents.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`finite_difference_derivative`](finite_difference_derivative.md) | `differentiate` | Estimate a derivative on a grid from the difference between neighbouring values. |

## In maths

```text
u = −(g/f) ∂η/∂y, v = (g/f) ∂η/∂x, f = 2Ω sin φ, the slopes by centred differences (one-sided at the edges, as np.gradient); with independent height errors, σ²_u = (g/f)² (σ²_{η,i+1} + σ²_{η,i−1}) / (2h_y)² inside, (σ²_{η,1} + σ²_{η,0}) / h_y² at an edge, and σ²_v likewise along x; the currents blow up on the equator
```

## Contract

The contract `geostrophic_velocity_from_height`, shared with [`blended_beta_plane_geostrophy`](blended_beta_plane_geostrophy.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | (cell) | `{height}` |
| input | `height_variance` | (cell) | `{height}2` |
| output | `velocity` | (cell, axis) | `{speed}` |
| output | `velocity_variance` | (cell, axis) | `{speed}2` |

Settings: `gravity` = `9.81`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `away_from_equator` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4.37*N` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at N from 10000 to 640000 |
| memory | `5*N` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at N from 10000 to 640000 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `geostrophic_currents_from_a_map_v1` | referee | f_plane_geostrophy | skill 0.76 (baseline), -31.21 (across_the_equator) | `evidence/geobench/geostrophic_currents_from_a_map_v1.json` |
| `currents_seen_by_buoys_v1` | real truth | f_plane_geostrophy | skill 0.43 (baseline), 0.45 (buoys_with_their_drogue), 0.42 (buoys_without_a_drogue), 0.42 (six_hours_at_a_time), 0.65 (the_fastest_tenth), 0.52 (where_the_height_says_fast), -0.43 (height_of_ten_days_before), -0.98 (height_of_thirty_days_before), 0.32 (without_the_mean_current) | `evidence/geobench/currents_seen_by_buoys_v1.json` |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives calibrated_interval).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: admitted. It is in the plan selection chose.
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives calibrated_interval).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives calibrated_interval).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives calibrated_interval).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives calibrated_interval).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`geostrophic_velocities`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py#L164) in `packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py`

How the code differs from this entry:
No error is carried from the height to the current.
The Coriolis parameter is used wherever it is given, so nothing stops the division near the equator; an (f₀, β) tuple gives a β-plane f, not the equatorial form.

## Other notations

```tex
\rEst{f_c} = 2 \rCon{\Omega} \sin \rPar{\phi_c}, \text{ and } \rOut{\vect{v}_c} = \frac{\rPar{g}}{\rEst{f_c}} \left( -\rEst{\partial_y \eta_c}, \ \partial_x \rIn{\eta_c} \right), \text{ the slopes by centred differences over } 2 \rPar{h_y} \text{ and } 2 \rPar{h_x}
\rEst{\varsigma^2_{y,c}} = \frac{\rIn{\sigma^2_{\eta,c'}} + \rIn{\sigma^2_{\eta,c''}}}{(2 \rPar{h_y})^2}, \ c', c'' \text{ the cells beside } c \text{ along } y \text{ (one-sided, over } \rPar{h_y} \text{, at an edge)}, \text{ and } \rEst{\varsigma^2_{x,c}} \text{ likewise along } x
\rOut{\vect{s}_c} = \left( \frac{\rPar{g}}{\rEst{f_c}} \right)^2 \left( \rEst{\varsigma^2_{y,c}}, \ \rEst{\varsigma^2_{x,c}} \right)
```

```numpy
slope_y, slope_x = np.gradient(height, spacing_y, spacing_x)
u = -gravity / coriolis * slope_y
v = gravity / coriolis * slope_x
```

```jax
def f_plane_geostrophy(
    height: Float[Array, "cell"],
    height_variance: Float[Array, "cell"],
    *,
    latitude: Float[Array, "cell"],
    shape: tuple[int, int],
    spacing: tuple[float, float],
    gravity: float = 9.81,
    rotation: float = 7.2921e-5,
) -> tuple[Float[Array, "cell axis"], Float[Array, "cell axis"]]:
    grid = einx.rearrange("(row column) -> row column", height, row=shape[0])
    variance = einx.rearrange("(row column) -> row column", height_variance, row=shape[0])
    # f = 2Ω sin φ, and g / f
    coriolis = 2 * rotation * jnp.sin(jnp.radians(latitude))
    scale = einx.rearrange("(row column) -> row column", gravity / coriolis, row=shape[0])
    # ∂η/∂y and ∂η/∂x: centred, one-sided at the edges
    slope_y, slope_x = jnp.gradient(grid, spacing[1], spacing[0])
    # u = −(g/f) ∂η/∂y, v = (g/f) ∂η/∂x
    velocity = jnp.stack([-scale * slope_y, scale * slope_x], axis=-1)

    def slope_variance(column_variance, step):
        # the variance of np.gradient's difference of independent errors, along the first axis
        inner = (column_variance[2:] + column_variance[:-2]) / (2 * step) ** 2
        first = (column_variance[1:2] + column_variance[:1]) / step**2
        last = (column_variance[-1:] + column_variance[-2:-1]) / step**2
        return jnp.concatenate([first, inner, last])

    # σ²_u = (g/f)² var(∂η/∂y), σ²_v = (g/f)² var(∂η/∂x)
    variance_y = slope_variance(variance, spacing[1])
    variance_x = slope_variance(variance.T, spacing[0]).T
    velocity_variance = jnp.stack([scale**2 * variance_y, scale**2 * variance_x], axis=-1)
    flat = "row column axis -> (row column) axis"
    return einx.rearrange(flat, velocity), einx.rearrange(flat, velocity_variance)
```

```rust
fn f_plane_geostrophy(
    height: ArrayView1<f64>,
    height_variance: ArrayView1<f64>,
    latitude: ArrayView1<f64>,
    shape: (usize, usize),
    spacing: (f64, f64),
    gravity: f64,
    rotation: f64,
) -> (Array2<f64>, Array2<f64>) {
    let (rows, columns) = shape;
    let at = |field: &ArrayView1<f64>, i: usize, j: usize| field[i * columns + j];
    // a centred difference and its variance along one axis, one-sided at the edges
    let difference = |count: usize, k: usize, read: &dyn Fn(usize) -> (f64, f64), step: f64| {
        let (low, high, width) = if k == 0 {
            (0, 1, step)
        } else if k == count - 1 {
            (count - 2, count - 1, step)
        } else {
            (k - 1, k + 1, 2.0 * step)
        };
        let ((a, va), (b, vb)) = (read(low), read(high));
        ((b - a) / width, (va + vb) / (width * width))
    };
    let mut velocity = Array2::zeros((rows * columns, 2));
    let mut velocity_variance = Array2::zeros((rows * columns, 2));
    for i in 0..rows {
        for j in 0..columns {
            let c = i * columns + j;
            // f = 2Ω sin φ, and g / f
            let scale = gravity / (2.0 * rotation * latitude[c].to_radians().sin());
            let (slope_y, var_y) = difference(rows, i, &|k| (at(&height, k, j), at(&height_variance, k, j)), spacing.1);
            let (slope_x, var_x) = difference(columns, j, &|k| (at(&height, i, k), at(&height_variance, i, k)), spacing.0);
            // u = −(g/f) ∂η/∂y, v = (g/f) ∂η/∂x, and their variances
            velocity[[c, 0]] = -scale * slope_y;
            velocity[[c, 1]] = scale * slope_x;
            velocity_variance[[c, 0]] = scale * scale * var_y;
            velocity_variance[[c, 1]] = scale * scale * var_x;
        }
    }
    (velocity, velocity_variance)
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326, [doi:10.1029/1999jc900197](https://doi.org/10.1029/1999jc900197)
