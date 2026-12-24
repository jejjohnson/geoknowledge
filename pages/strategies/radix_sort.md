# radix_sort

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Put integer keys in order by sorting on one digit at a time, never comparing two keys.

## What the name hides

That the keys must be integers, or map to integers in a way that keeps their order: floats, negative numbers and strings each need their own mapping.
And that the work grows with the number of digits, so wide keys lose the advantage.

## In maths

```text
π = the stable counting sort on byte 1 of the keys, then on byte 2, …, then on byte d: each pass puts a key after every key with a smaller digit and after the keys before it with the same digit
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `1` |
| output | `order` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `ascending_by_key` | `integer_keys` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*n` | illustrative |
| memory | `3.25*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 1e+06 to 1.6e+07 |
| accuracy | `0.0` | derived: a sort moves the keys and computes nothing from them, so the order it returns is the exact order |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives ascending_by_key).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives ascending_by_key).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives ascending_by_key).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: admitted. It is in the plan selection chose.
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives ascending_by_key).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives ascending_by_key).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives ascending_by_key).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives ascending_by_key).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: radix, sort.
Pipekit's SortBy is the comparison sort of sort_by_key.

## Other notations

```tex
\rEst{\delta_{m}(v)} = \lfloor v / \rPar{b}^{m-1} \rfloor \bmod \rPar{b}, \text{ for } m = 1, \ldots, \rPar{d}
\rOut{\gvect{\pi}} = \text{the stable sort of } \rIn{\vect{v}} \text{ by } \rEst{\delta_{1}(v)}, \text{ then by } \rEst{\delta_{2}(v)}, \ldots, \text{ then by } \rEst{\delta_{d}(v)}
```

```numpy
np.argsort(keys.astype(np.uint16), kind='stable')
```

```jax
def radix_sort(
    keys: Int[Array, "element"], *, digits: int = 2
) -> Int[Array, "element"]:
    order = jnp.arange(keys.size)
    for m in range(digits):
        # δ_m(v), the byte m of each key in the current order
        digit = (keys[order] >> (8 * m)) & 255
        # how many keys hold each digit, and where each digit's run starts
        counts = jnp.bincount(digit, length=256)
        starts = jnp.cumsum(counts) - counts
        # each key's place among those with its digit, keeping their order: stable
        seen = jnp.cumsum(jax.nn.one_hot(digit, 256, dtype=int), axis=0)
        within = jnp.take_along_axis(seen, digit[:, None], axis=1)[:, 0] - 1
        # the counting sort's pass, written into the new order
        order = jnp.zeros_like(order).at[starts[digit] + within].set(order)
    return order
```

```rust
fn radix_sort(keys: ArrayView1<u16>, digits: usize) -> Array1<usize> {
    let mut order: Vec<usize> = (0..keys.len()).collect();
    for m in 0..digits {
        // δ_m(v), the byte m of each key
        let digit = |i: usize| ((keys[i] >> (8 * m)) & 255) as usize;
        // where each digit's run starts
        let mut starts = [0usize; 257];
        for &i in &order {
            starts[digit(i) + 1] += 1;
        }
        for d in 0..256 {
            starts[d + 1] += starts[d];
        }
        // the counting sort's pass: keys placed in turn, so equal digits keep their order
        let mut next = vec![0; order.len()];
        for &i in &order {
            next[starts[digit(i)]] = i;
            starts[digit(i)] += 1;
        }
        order = next;
    }
    Array1::from(order)
}
```

## Sources

- Satish, Harris and Garland (2009), Designing efficient sorting algorithms for manycore GPUs, 2009 IEEE International Symposium on Parallel & Distributed Processing, 1–10, [doi:10.1109/IPDPS.2009.5161005](https://doi.org/10.1109/IPDPS.2009.5161005)
