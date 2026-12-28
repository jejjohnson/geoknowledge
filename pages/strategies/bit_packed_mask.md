# bit_packed_mask

Also called: bitmap, bit array.

Taught in: data structures (chapter 1).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Store a yes-or-no mask as one bit per cell, eight cells to a byte.

## What the name hides

That its size is fixed by the number of cells, however few of them are set: a mask with one small plume costs as much as one that is half water.
And that it holds two values only, so a mask with several labels needs a plane of bits for each.

## In maths

```text
byte_j = Σ_{b=0}^{7} 2^b x_{8j+b}, the first value in the lowest bit, the last byte padded with zeros
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `packed` | ({byte}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `lossless_recoding` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.17*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 4e+06 to 6.4e+07 |
| memory | `0.266*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 4e+06 to 6.4e+07 |
| accuracy | `0.0` | derived: lossless: one bit per boolean gives back every element |
| storage | `n/8` | derived: np.packbits keeps one bit per element: n/8 bytes, rounded up |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: admitted. It is in the plan selection chose.
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: wrong answer (asked for mostly_order_keeping; it gives lossless_recoding).
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: infeasible (declared storage 1.25e+05 bytes over 5e+04 bytes on its own).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: packbits, bit pack, bitmap.
Geotoolz's quality-flag counts read bits out of packed flags with a lookup table, but nothing stores a mask packed.

## Other notations

```tex
\rOut{y_j} = \sum_{b=0}^{7} 2^b \rIn{x_{8j+b}}, \text{ with } x = 0 \text{ past the end}
```

```numpy
packed = np.packbits(values.astype(bool), bitorder='little')
```

```jax
def bit_packed_mask(values: Bool[Array, "element"]) -> Int[Array, "byte"]:
    # the last byte padded with zeros
    padding = -values.size % 8
    bits = jnp.pad(values, (0, padding)).astype(jnp.uint8)
    # y_j = Σ_b 2^b x_{8j+b}
    weights = jnp.left_shift(jnp.uint8(1), jnp.arange(8, dtype=jnp.uint8))
    packed = einx.dot("(byte bit), bit -> byte", bits, weights, bit=8).astype(jnp.uint8)
    return packed
```

```rust
fn bit_packed_mask(values: ArrayView1<bool>) -> Vec<u8> {
    // y_j = Σ_b 2^b x_{8j+b}, the last byte padded with zeros; any stride will do
    let mut packed = vec![0u8; values.len().div_ceil(8)];
    for (i, &bit) in values.iter().enumerate() {
        packed[i / 8] |= (bit as u8) << (i % 8);
    }
    packed
}
```

## Sources

- Apache Arrow, Arrow columnar format: validity bitmaps, https://arrow.apache.org/docs/format/Columnar.html (one bit per element, eight to a byte)
