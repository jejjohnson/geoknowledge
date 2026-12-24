# hillshade

Taught in: visualisation (chapter 3).

Lives: in memory.

Verb: `visualise`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Shade a terrain as if lit from one side, from the slope and aspect of each cell.

## What the name hides

The direction of the light, by convention from the upper left, which is where no sun stands in the northern hemisphere; lit from below, valleys read as ridges.
And the vertical exaggeration, which is rarely stated.

## In maths

```text
I_i = n_i · ℓ, n_i = (−∂z/∂x, −∂z/∂y, 1) / |·| from centred differences (one-sided at the edges), y growing up the rows with the first row the top, ℓ = (cos a cos h, sin a cos h, sin h) with a = 90° − azimuth and h the altitude; shade_i = (I_i − min I) / (max I − min I), the stretch skipped when the range is under 10⁻⁶ and clipped to [0, 1] (as matplotlib's LightSource.hillshade)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `elevation` | (cell) | `m` |
| output | `shade` | (cell) | `1` |

Settings: `azimuth` = `315.0`, `altitude` = `45.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `illumination` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `colour_a_column_for_the_viewer`, clause `colour_the_column`: wrong answer (asked for colour; it gives illumination).
- `contours_of_the_gulf_stream`, clause `contour_ssh_every_10_cm`: wrong answer (asked for where_the_field_equals_the_level; it gives illumination).
- `hillshade_under_the_flood_map`, clause `shade_the_basin`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`hillshade`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/array.py#L246) in `packages/geotoolz-ops/src/geoops/viz/_src/array.py`
- [`Hillshade`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/operators.py#L634) in `packages/geotoolz-ops/src/geoops/viz/_src/operators.py`

## Other notations

```tex
\rEst{\vect{n}_{i,j}} \propto (-\partial_x \rIn{z_{i,j}}, -\partial_y \rIn{z_{i,j}}, 1), \text{ and } \rEst{I_{i,j}} = \rEst{\vect{n}_{i,j}} \cdot \rPar{\gvect{\ell}}
\rOut{S_{i,j}} = \frac{\rEst{I_{i,j}} - \min_{i,j} \rEst{I_{i,j}}}{\max_{i,j} \rEst{I_{i,j}} - \min_{i,j} \rEst{I_{i,j}}}
```

```matplotlib
shade = LightSource(azdeg=315, altdeg=45).hillshade(elevation, vert_exag=1, dx=cell, dy=cell)
```

```jax
def hillshade(
    elevation: Float[Array, "cell"], *, shape: tuple[int, int], spacing: tuple[float, float], azimuth: float = 315.0, altitude: float = 45.0
) -> Float[Array, "cell"]:
    surface = einx.rearrange("(row column) -> row column", elevation, row=shape[0])
    # ∂z/∂x along the columns, ∂z/∂y up the rows (the first row the top): centred, one-sided at the edges
    slope_y, slope_x = jnp.gradient(surface, -spacing[1], spacing[0])
    # n ∝ (−∂z/∂x, −∂z/∂y, 1)
    length = jnp.sqrt(slope_x**2 + slope_y**2 + 1.0)
    # ℓ = (cos a cos h, sin a cos h, sin h), a = 90° − azimuth
    a, h = jnp.radians(90.0 - azimuth), jnp.radians(altitude)
    light = jnp.array([jnp.cos(a) * jnp.cos(h), jnp.sin(a) * jnp.cos(h), jnp.sin(h)])
    # I = n · ℓ
    intensity = (-slope_x * light[0] - slope_y * light[1] + light[2]) / length
    # the stretch to [0, 1], skipped on a flat range
    low, high = jnp.min(intensity), jnp.max(intensity)
    stretched = jnp.where(high - low > 1e-6, (intensity - low) / jnp.where(high - low > 1e-6, high - low, 1.0), intensity)
    shade = einx.rearrange("row column -> (row column)", jnp.clip(stretched, 0.0, 1.0))
    return shade
```

```rust
fn hillshade(
    elevation: ArrayView1<f64>,
    shape: (usize, usize),
    spacing: (f64, f64),
    azimuth: f64,
    altitude: f64,
) -> Array1<f64> {
    let (rows, columns) = shape;
    let z = |i: usize, j: usize| elevation[i * columns + j];
    // centred differences, one-sided at the edges
    let derivative = |n: usize, k: usize, at: &dyn Fn(usize) -> f64, h: f64| {
        if k == 0 {
            (at(1) - at(0)) / h
        } else if k == n - 1 {
            (at(n - 1) - at(n - 2)) / h
        } else {
            (at(k + 1) - at(k - 1)) / (2.0 * h)
        }
    };
    // ℓ = (cos a cos h, sin a cos h, sin h), a = 90° − azimuth
    let (a, h) = ((90.0 - azimuth).to_radians(), altitude.to_radians());
    let light = [a.cos() * h.cos(), a.sin() * h.cos(), h.sin()];
    // I = n · ℓ, n ∝ (−∂z/∂x, −∂z/∂y, 1)
    let intensity = Array1::from_shape_fn(rows * columns, |c| {
        let (i, j) = (c / columns, c % columns);
        let slope_x = derivative(columns, j, &|k| z(i, k), spacing.0);
        // the first row the top, so y grows up the rows
        let slope_y = -derivative(rows, i, &|k| z(k, j), spacing.1);
        (-slope_x * light[0] - slope_y * light[1] + light[2]) / (slope_x * slope_x + slope_y * slope_y + 1.0).sqrt()
    });
    // the stretch to [0, 1], skipped on a flat range
    let low = intensity.fold(f64::INFINITY, |m, &v| m.min(v));
    let high = intensity.fold(f64::NEG_INFINITY, |m, &v| m.max(v));
    intensity.mapv(|v| {
        let s = if high - low > 1e-6 { (v - low) / (high - low) } else { v };
        s.clamp(0.0, 1.0)
    })
}
```

## Sources

- Horn (1981), Hill shading and the reflectance map, Proceedings of the IEEE 69, 14–47, [doi:10.1109/PROC.1981.11918](https://doi.org/10.1109/PROC.1981.11918)
