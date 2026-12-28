# extent_along_direction

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Length of a mask measured along one direction.

## What the name hides

That the direction has to be known, the wind as a rule, and that a mask with a gap or a stray cell far downwind gets a length set by the gap or the stray cell.

## In maths

```text
L = h · N_rows, N_rows the rows of the grid that the mask touches
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | ({element}) | `1` |
| output | `length` | scalar | `{length}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`plume_length`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume_array.py#L371) in `src/plumax/geo/_src/plume_array.py`

How the code differs from this entry:
It measures the largest distance between plume pixels, or the skeleton's length, with no direction given.
Nothing measures the extent along the wind.

## Other notations

```tex
\rEst{N_\text{rows}} = \vert \{ \text{rows holding a cell of } \rIn{\mathcal{M}} \} \vert
\rOut{L} = \rCon{h} \rEst{N_\text{rows}}
```

```numpy
cell_size * mask.any(axis=1).sum()
```

```jax
def extent_along_direction(mask: GeoArray["y x"]) -> Float[Array, ""]:
    _, b, _, _, e, _ = mask.transform
    # h, the height of one row
    row_height = jnp.hypot(b, e)
    # N_rows, the rows with a cell of the mask
    touched = einx.any("y [x]", jnp.asarray(mask.data))
    rows = jnp.sum(touched)
    # L = h N_rows
    length = row_height * rows
    return length
```

```rust
fn extent_along_direction(mask: &GeoArray<bool>) -> f64 {
    let [_, b, _, _, e, _] = mask.transform;
    // N_rows, the rows with a cell of the mask
    let rows = mask
        .data
        .rows()
        .into_iter()
        .filter(|row| row.iter().any(|&kept| kept))
        .count();
    // L = h N_rows, h the height of one row
    b.hypot(e) * rows as f64
}
```

## Sources

- Walton (1948), Feret's Statistical Diameter as a Measure of Particle Size, Nature 162, 329–330, [doi:10.1038/162329b0](https://doi.org/10.1038/162329b0) (the length of a shape measured along one fixed direction)
