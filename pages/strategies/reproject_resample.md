# reproject_resample

Also called: regrid, warp.

Taught in: geospatial (chapter 11), operators (chapter 5).

Lives: in memory, distributed.

Verb: `regrid`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Put a field on another grid: for each cell of the new grid, find where it falls on the old one and estimate a value there.

## What the name hides

The estimate: nearest keeps categories and shifts features by up to half a cell, bilinear smooths and invents values between classes, and only an area-weighted average keeps totals.
And that a field resampled twice is not the field resampled once.

## In maths

```text
y_i = Σ_j w_ij x_j, here bilinear: new cell i's centre, given in the old grid's coordinates, placed among the centres of the old cells of a north-up grid (transform a, c, e, f), and the four around it weighted by the opposite rectangles' areas; a centre outside the old cells' centres gets NaN; the new centres in the old grid's coordinates come from the projection, as map_projection or its inverse gives them
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `regridded` | ({new_cell}) | `{value}` |

Settings: `method` = `bilinear`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `value_on_the_new_grid` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `coarsen_a_plume_to_a_model_grid`, clause `coarsen_to_model_grid`: wrong answer (asked for conserves_the_total; it gives value_on_the_new_grid).
- `next_zoom_level_of_a_mosaic`, clause `next_zoom_level`: wrong answer (asked for block_mean; it gives value_on_the_new_grid).
- `swir_on_the_visible_grid`, clause `put_swir_on_the_visible_grid`: admitted. It is in the plan selection chose.

## In GeoStack

**spaceml-org/georeader** (GeoStack), read.
- [`read_reproject`](https://github.com/spaceml-org/georeader/blob/6065dd4311f63cefce7a7a712cca0b3f0f65e89b/georeader/read.py#L1348) in `georeader/read.py`

How the code differs from this entry:
georeader is spaceml-org's library, which GeoStack pins and does not own.

**jejjohnson/geotoolz** (GeoStack), read.
- [`Reproject`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L294) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

## Other notations

```tex
\rEst{w_{ij}} = (1 - \vert u_i - c_j \vert)(1 - \vert v_i - r_j \vert) \text{ for the four cells } j \text{ around } (u_i, v_i) = ((\rPar{(X_i, Y_i)} - (c, f)) / (a, e)) - 1/2, \text{ with } \rPar{(a, c, e, f)}
\rOut{y_i} = \sum_j \rEst{w_{ij}} \rIn{x_j}
```

```rioxarray
regridded = field.rio.reproject('EPSG:32630', resampling=Resampling.bilinear)
```

```jax
def reproject_resample(
    field: Float[Array, "cell"],
    *,
    shape: tuple[int, int],
    transform: tuple[float, float, float, float],
    locations: Float[Array, "new_cell coord"],
) -> Float[Array, "new_cell"]:
    rows, columns = shape
    a, c, e, f = transform
    grid = einx.rearrange("(row column) -> row column", field, row=rows)
    # (u, v): the new centres in the old cells' indices, centres at whole numbers
    u = (locations[:, 0] - c) / a - 0.5
    v = (locations[:, 1] - f) / e - 0.5
    j = jnp.clip(jnp.floor(u).astype(int), 0, columns - 2)
    i = jnp.clip(jnp.floor(v).astype(int), 0, rows - 2)
    s, t = u - j, v - i
    # y = Σ_j w_ij x_j over the four around, by the opposite rectangles' areas
    value = (1 - t) * ((1 - s) * grid[i, j] + s * grid[i, j + 1]) + t * ((1 - s) * grid[i + 1, j] + s * grid[i + 1, j + 1])
    # NaN outside the old cells' centres
    inside = (u >= 0) & (u <= columns - 1) & (v >= 0) & (v <= rows - 1)
    regridded = jnp.where(inside, value, jnp.nan)
    return regridded
```

```rust
fn reproject_resample(field: ArrayView1<f64>, shape: (usize, usize), transform: [f64; 4], locations: ArrayView2<f64>) -> Array1<f64> {
    let (rows, columns) = shape;
    let [a, c, e, f] = transform;
    let at = |i: usize, j: usize| field[i * columns + j];
    Array1::from_shape_fn(locations.nrows(), |k| {
        // (u, v): the new centre in the old cells' indices, centres at whole numbers
        let u = (locations[[k, 0]] - c) / a - 0.5;
        let v = (locations[[k, 1]] - f) / e - 0.5;
        // NaN outside the old cells' centres
        if !(u >= 0.0 && u <= (columns - 1) as f64 && v >= 0.0 && v <= (rows - 1) as f64) {
            return f64::NAN;
        }
        let j = (u.floor() as usize).min(columns - 2);
        let i = (v.floor() as usize).min(rows - 2);
        let (s, t) = (u - j as f64, v - i as f64);
        // y = Σ_j w_ij x_j over the four around, by the opposite rectangles' areas
        (1.0 - t) * ((1.0 - s) * at(i, j) + s * at(i, j + 1)) + t * ((1.0 - s) * at(i + 1, j) + s * at(i + 1, j + 1))
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Parker, Kenyon and Troxel (1983), Comparison of Interpolating Methods for Image Resampling, IEEE Transactions on Medical Imaging 2, 31–39, [doi:10.1109/TMI.1983.4307610](https://doi.org/10.1109/TMI.1983.4307610)
