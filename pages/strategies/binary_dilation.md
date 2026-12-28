# binary_dilation

Taught in: algorithms (chapter 6).

Verb: `transformation`.
Rung: primitive.
Layer: general.

Grow a mask by n cells in every direction.

## What the name hides

That the n cells are counted on the grid and not in metres, so the same setting grows a mask further on a coarse grid than on a fine one, and that the neighbourhood (four or eight neighbours) decides the shape it grows into.

## In maths

```text
ℳ₀ = ℳ;  ℳ_{s+1} = ℳ_s ∪ 𝒩(ℳ_s);  the output is ℳ_r
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | ({element}) | `1` |
| output | `mask` | ({element}) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`threshold_mask`](threshold_mask.md).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`dilate_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/mask/_src/array.py#L118) in `packages/geotoolz-ops/src/geoops/mask/_src/array.py`

How the code differs from this entry:
plumax has a second implementation, in JAX, at src/plumax/vetting/_src/morphology.py (dilate, line 51).

## Other notations

```tex
\rEst{\mathcal{M}_0} = \rIn{\mathcal{M}}
\rEst{\mathcal{M}_{s+1}} = \rEst{\mathcal{M}_s} \cup \mathcal{N}(\rEst{\mathcal{M}_s}), \text{ for } s = 0, \ldots, \rPar{r} - 1
\rOut{\mathcal{M}_r} \text{ is the last}
```

```scipy
mask = ndimage.binary_dilation(mask, iterations=n)
```

```jax
def binary_dilation(mask: GeoArray["y x"], *, iterations: int) -> GeoArray["y x"]:
    grown = jnp.asarray(mask.data)
    # ℳ_{s+1} = ℳ_s ∪ 𝒩(ℳ_s), r times
    grown = jax.lax.fori_loop(
        0, iterations, lambda _, current: face_max(current), grown
    )
    return geoops.carrier.wrap_like(mask, grown)


def face_max(values):
    """The largest of each cell and its four face neighbours, zero beyond the edge."""
    padded = jnp.pad(values, 1)
    vertical = jnp.maximum(padded[:-2, 1:-1], padded[2:, 1:-1])
    horizontal = jnp.maximum(padded[1:-1, :-2], padded[1:-1, 2:])
    return jnp.maximum(values, jnp.maximum(vertical, horizontal))
```

```rust
fn binary_dilation(mask: &GeoArray<bool>, iterations: usize) -> GeoArray<bool> {
    let shape = mask.data.dim();
    let mut grown = mask.data.clone();
    // ℳ_{s+1} = ℳ_s ∪ 𝒩(ℳ_s), r times
    for _ in 0..iterations {
        grown = Array2::from_shape_fn(shape, |(row, col)| {
            grown[(row, col)]
                || (row > 0 && grown[(row - 1, col)])
                || (row + 1 < shape.0 && grown[(row + 1, col)])
                || (col > 0 && grown[(row, col - 1)])
                || (col + 1 < shape.1 && grown[(row, col + 1)])
        });
    }
    GeoArray {
        data: grown,
        transform: mask.transform,
    }
}
```

## Sources

- Haralick, Sternberg and Zhuang (1987), Image Analysis Using Mathematical Morphology, IEEE Transactions on Pattern Analysis and Machine Intelligence 9, 532–550, [doi:10.1109/TPAMI.1987.4767941](https://doi.org/10.1109/TPAMI.1987.4767941)
