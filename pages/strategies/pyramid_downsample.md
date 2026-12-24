# pyramid_downsample

Taught in: data structures (chapter 18), operators (chapter 10).

Lives: in memory.

Verb: `regrid`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Build coarser copies of a grid by averaging blocks of cells, each level at half the resolution of the one below.

## What the name hides

What is done with a block that is partly missing or partly masked, which decides whether coasts and cloud edges bleed.
And that the average of a quantity is not the quantity of the average: a threshold or a ratio taken after coarsening differs from one taken before.

## In maths

```text
c^(ℓ+1)_{i,j} = ¼ (c^(ℓ)_{2i,2j} + c^(ℓ)_{2i+1,2j} + c^(ℓ)_{2i,2j+1} + c^(ℓ)_{2i+1,2j+1})
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `coarse` | ({coarse_cell}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `block_mean` | none |
| `point_value` | `conserves_the_total` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `coarsen_a_plume_to_a_model_grid`, clause `coarsen_to_model_grid`: admitted. It is in the plan selection chose.
- `next_zoom_level_of_a_mosaic`, clause `next_zoom_level`: admitted. It is in the plan selection chose.
- `swir_on_the_visible_grid`, clause `put_swir_on_the_visible_grid`: wrong answer (asked for value_on_the_new_grid; it gives block_mean, conserves_the_total).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`SpatialPool`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/einx/_src/operators.py#L483) in `packages/geotoolz-ops/src/geoops/einx/_src/operators.py`
- [`Coarsen`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/interpolate/operators.py#L565) in `packages/xrtoolz-ops/src/xrops/interpolate/operators.py`

How the code differs from this entry:
It reduces blocks once, by a given factor and with a named reduction; it does not build the whole stack of levels.

**jejjohnson/pipekit** (Core), read.
- [`coarsen`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_window.py#L119) in `packages/pipekit-array/src/pipekit_array/named/_window.py`

How the code differs from this entry:
It reduces blocks once, by a given factor and with a named reduction; it does not build the whole stack of levels.

## Other notations

```tex
\rOut{c^{(\ell+1)}_{i,j}} = \frac{1}{4} (\rIn{c^{(\ell)}_{2i,2j}} + \rIn{c^{(\ell)}_{2i+1,2j}} + \rIn{c^{(\ell)}_{2i,2j+1}} + \rIn{c^{(\ell)}_{2i+1,2j+1}}), \text{ on the } \lfloor \rPar{H} / 2 \rfloor \times \lfloor \rPar{W} / 2 \rfloor \text{ grid}
```

```xarray
coarse = field.coarsen(x=2, y=2, boundary='trim').mean()
```

```jax
def pyramid_downsample(
    field: Float[Array, "cell"], *, shape: tuple[int, int]
) -> Float[Array, "coarse_cell"]:
    rows, columns = shape[0] // 2 * 2, shape[1] // 2 * 2
    grid = einx.rearrange("(row column) -> row column", field, row=shape[0])
    # c^(ℓ+1)_{i,j}, the mean of each 2 × 2 block; a last odd row or column dropped
    coarse = einx.mean("(row [2]) (column [2]) -> row column", grid[:rows, :columns])
    return einx.rearrange("row column -> (row column)", coarse)
```

```rust
fn pyramid_downsample(field: ArrayView1<f64>, shape: (usize, usize)) -> Array1<f64> {
    let (rows, columns) = (shape.0 / 2, shape.1 / 2);
    let at = |r: usize, c: usize| field[r * shape.1 + c];
    // c^(ℓ+1)_{i,j}, the mean of each 2 × 2 block; a last odd row or column dropped
    Array1::from_shape_fn(rows * columns, |k| {
        let (i, j) = (k / columns, k % columns);
        (at(2 * i, 2 * j) + at(2 * i + 1, 2 * j) + at(2 * i, 2 * j + 1) + at(2 * i + 1, 2 * j + 1))
            / 4.0
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Tanimoto and Pavlidis (1975), A hierarchical data structure for picture processing, Computer Graphics and Image Processing 4, 104–119, [doi:10.1016/S0146-664X(75)80003-7](https://doi.org/10.1016/S0146-664X%2875%2980003-7)
