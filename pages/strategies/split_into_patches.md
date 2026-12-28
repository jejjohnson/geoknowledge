# split_into_patches

Taught in: orchestration (chapter 4).

Lives: in memory, distributed.

Verb: `tile`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Cut a large array into pieces that fit in memory, each with a margin of its neighbours' cells.

## What the name hides

The margin, which must be at least as wide as the reach of whatever is applied to a patch; too narrow and seams appear in the result with no error.
And the last patch on each side, which is short.

## In maths

```text
patch_p = x[i_p − h : i_p + n + h], the cores of side n tiling the grid from i_p = 0 in steps of n, each with a margin of h cells; the last patch on each side runs past the field and is padded with NaN to full size, so every patch is (n + 2h)²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `patches` | (patch, {patch_cell}) | `{value}` |

Settings: `size` = `256`, `margin` = `16`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `covering_with_margins` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `clean_a_basin_flood_mask`, clause `cut_mask_into_patches`: admitted. It is in the plan selection chose.
- `despeckle_a_basin_mosaic`, clause `cut_mosaic_into_patches`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`SlidingWindow`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L1215) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

**jejjohnson/pipekit** (Core), read.
- [`BatchAlong`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/operators/_map.py#L96) in `packages/pipekit-array/src/pipekit_array/operators/_map.py`

## Other notations

```tex
\rOut{\vect{x}^{(p)}} = \rIn{\vect{x}}[\rEst{i_p} - \rPar{h} : \rEst{i_p} + \rPar{n} + \rPar{h}], \text{ on rows and columns alike, with } \rEst{i_p} = 0, \rPar{n}, 2 \rPar{n}, \ldots \text{ and NaN past the field}
```

```numpy
patches = np.lib.stride_tricks.sliding_window_view(field, (size, size))[::step, ::step]
```

```jax
def split_into_patches(
    field: Float[Array, "cell"], *, shape: tuple[int, int], size: int, margin: int
) -> Float[Array, "patch patch_cell"]:
    rows, columns = shape
    side = size + 2 * margin
    # the cores tile the field: ⌈H/n⌉ by ⌈W/n⌉ patches starting at i_p = 0, n, 2n, …
    across = (-(-rows // size), -(-columns // size))
    padded_shape = (across[0] * size + 2 * margin, across[1] * size + 2 * margin)
    # the rows and columns of each patch, in the field padded by h on every side
    patch_rows = einx.add("pr, a -> pr a", jnp.arange(across[0]) * size, jnp.arange(side))
    patch_columns = einx.add("pc, b -> pc b", jnp.arange(across[1]) * size, jnp.arange(side))
    index = (patch_rows[:, None, :, None], patch_columns[None, :, None, :])
    # the field padded with NaN, h on every side and out to a whole number of cores
    grid = einx.rearrange("(row column) -> row column", field, row=rows)
    padding = ((margin, padded_shape[0] - rows - margin), (margin, padded_shape[1] - columns - margin))
    padded = jnp.pad(grid, padding, constant_values=jnp.nan)
    # x[i_p − h : i_p + n + h], every patch at once
    tiles = padded[index]
    patches = einx.rearrange("pr pc a b -> (pr pc) (a b)", tiles)
    return patches
```

```rust
fn split_into_patches(field: ArrayView1<f64>, shape: (usize, usize), size: usize, margin: usize) -> Array2<f64> {
    let (rows, columns) = shape;
    let side = size + 2 * margin;
    // the cores tile the field: ⌈H/n⌉ by ⌈W/n⌉ patches starting at i_p = 0, n, 2n, …
    let across = (rows.div_ceil(size), columns.div_ceil(size));
    let mut patches = Array2::from_elem((across.0 * across.1, side * side), f64::NAN);
    for pr in 0..across.0 {
        for pc in 0..across.1 {
            for a in 0..side {
                for b in 0..side {
                    // x[i_p − h : i_p + n + h], NaN past the field
                    let (i, j) = ((pr * size + a) as i64 - margin as i64, (pc * size + b) as i64 - margin as i64);
                    if i >= 0 && j >= 0 && (i as usize) < rows && (j as usize) < columns {
                        patches[[pr * across.1 + pc, a * side + b]] = field[i as usize * columns + j as usize];
                    }
                }
            }
        }
    }
    patches
}
```

## Sources

- Huang et al. (2018), Tiling and Stitching Segmentation Output for Remote Sensing: Basic Challenges and Recommendations, [arXiv:1805.12219](https://arxiv.org/abs/1805.12219)
