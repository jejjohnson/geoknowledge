# finite_time_lyapunov_exponent

Also called: FTLE, Lagrangian coherent structures.

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

How fast two parcels released side by side at each point separate over a fixed time: the logarithm of the largest stretching of the flow map, over the time.

## What the name hides

The duration, which sets which structures show; forward in time the ridges repel and backward they attract.
That it differentiates the flow map, so the noise of a learned velocity field and the jumps of a linear read between cells show in the ridges.

## In maths

```text
Λ(x₀) = (1 / |τ|) ln √λ_max(∇Φᵀ ∇Φ), Φ the flow map over τ: each particle carried by T steps of fourth-order Runge–Kutta through the steady gridded velocity, read bilinearly (linearly past the grid's edge), and ∇Φ carried with it by the same steps
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (particle, coord) | `m` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `exponent` | (particle) | `s-1` |

Settings: `duration_days` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `stretching` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T*N` | illustrative |
| memory | `N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives stretching).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives stretching).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives stretching).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: admitted. It is in the plan selection chose.
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives stretching).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives stretching).

## In GeoStack

**jejjohnson/tracerax** (GeoNumerics), read.
- [`ftle`](https://github.com/jejjohnson/tracerax/blob/102c6ded6f72d2dcd3cab9b6313ace710c1743dd/src/tracerax/_src/analysis/ftle.py#L61) in `src/tracerax/_src/analysis/ftle.py`

How the code differs from this entry:
Pushes tangents through the run by forward mode instead of differencing neighbouring seeds, and splits a long duration into windows so that the product does not overflow.

## Other notations

```tex
\rEst{\Phi(\vect{x}_{0,p})} = \text{the end of } \frac{\mathrm{d}\vect{x}}{\mathrm{d}t} = \rEst{\vect{u}(\vect{x})}, \ \vect{x}(0) = \rIn{\vect{x}_{0,p}}, \text{ by } \rPar{T} \text{ steps of size } \rPar{\tau} / \rPar{T}, \text{ with } \rEst{\vect{u}(\vect{x})} \text{ read bilinearly from } \rIn{\vect{u}_c}
\rOut{\Lambda_p} = \frac{1}{\vert \rPar{\tau} \vert} \ln \sqrt{\lambda_{\max}(\rEst{\nabla\Phi_p}^\top \rEst{\nabla\Phi_p})}
```

```numpy
exponent = np.log(np.sqrt(np.linalg.eigvalsh(np.einsum('nji,njk->nik', jacobian, jacobian))[:, -1])) / abs(duration)
```

```jax
def finite_time_lyapunov_exponent(
    position: Float[Array, "particle coord"],
    velocity: Float[Array, "cell coord"],
    *,
    origin: tuple[float, float],
    spacing: tuple[float, float],
    shape: tuple[int, int],
    duration: float,
    steps: int,
) -> Float[Array, "particle"]:
    rows, columns = shape
    grid = einx.rearrange("(row column) coord -> row column coord", velocity, row=rows)

    def read(point):
        # u(x), bilinear between the four cells round x (linear past the edge)
        column = (point[0] - origin[0]) / spacing[0]
        row = (point[1] - origin[1]) / spacing[1]
        j = jnp.clip(jnp.floor(column).astype(int), 0, columns - 2)
        i = jnp.clip(jnp.floor(row).astype(int), 0, rows - 2)
        s, t = column - j, row - i
        return (1 - t) * ((1 - s) * grid[i, j] + s * grid[i, j + 1]) + t * ((1 - s) * grid[i + 1, j] + s * grid[i + 1, j + 1])

    def flow_map(start):
        step = duration / steps

        def rk4(point, _):
            k1 = read(point)
            k2 = read(point + step / 2 * k1)
            k3 = read(point + step / 2 * k2)
            k4 = read(point + step * k3)
            return point + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4), None

        end, _ = jax.lax.scan(rk4, start, None, length=steps)
        return end

    # ∇Φ at each release point, by forward differentiation through the steps
    jacobian = jax.vmap(jax.jacfwd(flow_map))(position)
    # λ_max(∇Φᵀ ∇Φ)
    stretching = einx.dot("particle i j, particle i k -> particle j k", jacobian, jacobian)
    largest = jnp.linalg.eigvalsh(stretching)[:, -1]
    # Λ = ln √λ_max / |τ|
    exponent = jnp.log(jnp.sqrt(largest)) / jnp.abs(duration)
    return exponent
```

```rust
fn finite_time_lyapunov_exponent(
    position: ArrayView2<f64>,
    velocity: ArrayView2<f64>,
    origin: (f64, f64),
    spacing: (f64, f64),
    shape: (usize, usize),
    duration: f64,
    steps: usize,
) -> Array1<f64> {
    let (rows, columns) = shape;
    // u(x) and ∇u(x), bilinear between the four cells round x (linear past the edge)
    let read = |x: f64, y: f64| -> ([f64; 2], [[f64; 2]; 2]) {
        let column = (x - origin.0) / spacing.0;
        let row = (y - origin.1) / spacing.1;
        let j = (column.floor() as i64).clamp(0, columns as i64 - 2) as usize;
        let i = (row.floor() as i64).clamp(0, rows as i64 - 2) as usize;
        let (s, t) = (column - j as f64, row - i as f64);
        let mut u = [0.0; 2];
        let mut grad = [[0.0; 2]; 2];
        for a in 0..2 {
            let (c00, c01) = (velocity[[i * columns + j, a]], velocity[[i * columns + j + 1, a]]);
            let (c10, c11) = (velocity[[(i + 1) * columns + j, a]], velocity[[(i + 1) * columns + j + 1, a]]);
            u[a] = (1.0 - t) * ((1.0 - s) * c00 + s * c01) + t * ((1.0 - s) * c10 + s * c11);
            grad[a][0] = ((1.0 - t) * (c01 - c00) + t * (c11 - c10)) / spacing.0;
            grad[a][1] = ((1.0 - s) * (c10 - c00) + s * (c11 - c01)) / spacing.1;
        }
        (u, grad)
    };
    // one stage: dx/dt = u(x), dJ/dt = ∇u(x) J
    let rate = |x: [f64; 2], jac: [[f64; 2]; 2]| {
        let (u, g) = read(x[0], x[1]);
        let mut dj = [[0.0; 2]; 2];
        for a in 0..2 {
            for b in 0..2 {
                dj[a][b] = g[a][0] * jac[0][b] + g[a][1] * jac[1][b];
            }
        }
        (u, dj)
    };
    let step = duration / steps as f64;
    Array1::from_shape_fn(position.nrows(), |p| {
        // Φ and ∇Φ carried together by the same fourth-order Runge–Kutta steps
        let mut x = [position[[p, 0]], position[[p, 1]]];
        let mut jac = [[1.0, 0.0], [0.0, 1.0]];
        let shift = |x: [f64; 2], j: [[f64; 2]; 2], k: ([f64; 2], [[f64; 2]; 2]), h: f64| {
            let mut jn = j;
            for a in 0..2 {
                for b in 0..2 {
                    jn[a][b] += h * k.1[a][b];
                }
            }
            ([x[0] + h * k.0[0], x[1] + h * k.0[1]], jn)
        };
        for _ in 0..steps {
            let k1 = rate(x, jac);
            let (x2, j2) = shift(x, jac, k1, step / 2.0);
            let k2 = rate(x2, j2);
            let (x3, j3) = shift(x, jac, k2, step / 2.0);
            let k3 = rate(x3, j3);
            let (x4, j4) = shift(x, jac, k3, step);
            let k4 = rate(x4, j4);
            for a in 0..2 {
                x[a] += step / 6.0 * (k1.0[a] + 2.0 * k2.0[a] + 2.0 * k3.0[a] + k4.0[a]);
                for b in 0..2 {
                    jac[a][b] += step / 6.0 * (k1.1[a][b] + 2.0 * k2.1[a][b] + 2.0 * k3.1[a][b] + k4.1[a][b]);
                }
            }
        }
        // λ_max(∇Φᵀ ∇Φ), the larger root of a 2 × 2 symmetric matrix
        let c = |a: usize, b: usize| jac[0][a] * jac[0][b] + jac[1][a] * jac[1][b];
        let (m, d) = ((c(0, 0) + c(1, 1)) / 2.0, ((c(0, 0) - c(1, 1)) / 2.0).hypot(c(0, 1)));
        // Λ = ln √λ_max / |τ|
        (m + d).sqrt().ln() / duration.abs()
    })
}
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- Haller (2015), Annu. Rev. Fluid Mech. 47, 137–162, [doi:10.1146/annurev-fluid-010313-141322](https://doi.org/10.1146/annurev-fluid-010313-141322)
- Alvera-Azcárate et al. (2026), EGUsphere, [doi:10.5194/egusphere-2026-7469](https://doi.org/10.5194/egusphere-2026-7469)
