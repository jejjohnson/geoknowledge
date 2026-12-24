# space_filling_key

Also called: Morton code, Z-order, geohash, quadkey.

Taught in: data structures (chapter 15), geospatial (chapter 15), geo apps (chapter 7).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn a position in two or more dimensions into one number, so that places close together mostly get numbers close together.

## What the name hides

The word mostly: neighbours across some cell edges get numbers far apart, so a range of keys is not a region.
The resolution is fixed when the key is made.
And nearness in the key is nearness in the grid's coordinates, not on the Earth.

## In maths

```text
i_x = ⌊(x − x₀)/Δ⌋ and i_y = ⌊(y − y₀)/Δ⌋, held in 0 … 2^B − 1; key = Σ_b bit_b(i_x) 2^(2b) + bit_b(i_y) 2^(2b+1): the bits of the cell indices interleaved (a Morton key), so nearby cells mostly get nearby keys
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, coord) | `{length}` |
| output | `key` | ({element}) | `1` |

Settings: `bits_per_axis` = `16`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mostly_order_keeping` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: wrong answer (asked for lossless_recoding; it gives mostly_order_keeping).
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: admitted. It is in the plan selection chose.
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: wrong answer (asked for lossless_recoding; it gives mostly_order_keeping).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: morton, z-order, geohash, quadkey, hilbert.
Functax has a HEALPix grid, which is a grid and not a key.

## Other notations

```tex
\rEst{\vect{c}_i} = \lfloor (\rIn{\vect{x}_i} - \rPar{\vect{x}_0}) / \rPar{\Delta} \rfloor, \text{ held in } 0, \ldots, 2^{\rPar{B}} - 1
\rOut{z_i} = \sum_{b < \rPar{B}} \text{bit}_b(\rEst{\vect{c}_i}_x) 2^{2b} + \text{bit}_b(\rEst{\vect{c}_i}_y) 2^{2b+1}
```

```numpy
key = sum(((ix >> b) & 1) << (2 * b) | ((iy >> b) & 1) << (2 * b + 1) for b in range(16))
```

```jax
def space_filling_key(
    position: Float[Array, "element coord"],
    *,
    origin: Float[Array, "coord"],
    cell: float,
    bits: int = 16,
) -> Int[Array, "element"]:
    # c_i = ⌊(x_i − x₀)/Δ⌋, held in 0 … 2^B − 1
    index = jnp.clip(jnp.floor((position - origin) / cell), 0, 2**bits - 1).astype(
        jnp.uint32
    )
    key = jnp.zeros(position.shape[0], dtype=jnp.uint32)
    for b in range(bits):
        # bit b of i_x to place 2b, of i_y to place 2b + 1
        key = (
            key
            | (((index[:, 0] >> b) & 1) << (2 * b))
            | (((index[:, 1] >> b) & 1) << (2 * b + 1))
        )
    return key
```

```rust
fn space_filling_key(
    position: ArrayView2<f64>,
    origin: [f64; 2],
    cell: f64,
    bits: u32,
) -> Array1<u32> {
    // c_i = ⌊(x_i − x₀)/Δ⌋, held in 0 … 2^B − 1
    let index = |value: f64, start: f64| {
        ((value - start) / cell)
            .floor()
            .clamp(0.0, ((1u32 << bits) - 1) as f64) as u32
    };
    Array1::from_shape_fn(position.nrows(), |i| {
        let (x, y) = (
            index(position[[i, 0]], origin[0]),
            index(position[[i, 1]], origin[1]),
        );
        // bit b of i_x to place 2b, of i_y to place 2b + 1
        (0..bits).fold(0u32, |key, b| {
            key | (((x >> b) & 1) << (2 * b)) | (((y >> b) & 1) << (2 * b + 1))
        })
    })
}
```

## Sources

- Orenstein and Merrett (1984), A class of data structures for associative searching, Proceedings of the 3rd ACM SIGACT-SIGMOD symposium on Principles of database systems, 181–190, [doi:10.1145/588011.588037](https://doi.org/10.1145/588011.588037)
