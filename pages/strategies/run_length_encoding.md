# run_length_encoding

Taught in: data structures (chapter 1).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Store a sequence as its values and how many times each repeats in a row.

## What the name hides

That it pays only when values come in runs, as masks and flags do; on noisy data it doubles the size.
And that reaching the n-th element now means adding up runs.

## In maths

```text
x = (v_1 repeated n_1 times, v_2 repeated n_2 times, …): a run starts where a value differs from the one before it; in JAX the runs come first, then runs of length 0 up to the length of the input
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `run_value` | ({run}) | `1` |
| output | `run_length` | ({run}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `lossless_recoding` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.2*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 4e+06 to 6.4e+07 |
| memory | `0.425*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 4e+06 to 6.4e+07 |
| accuracy | `0.0` | derived: lossless: the run values and lengths give back every element |
| storage | `16*r` | derived: each run keeps its value and its length, 8 bytes each as the notation computes them (a float64 value, an int64 length) |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: infeasible (declared storage 8e+07 bytes over 2e+07 bytes on its own).
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: wrong answer (asked for mostly_order_keeping; it gives lossless_recoding).
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`_run_lengths`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/mask/base.py#L49) in `packages/gridax/src/gridax/_src/mask/base.py`

How the code differs from this entry:
A private helper that measures runs along a mask; it is not exported.

## Other notations

```tex
\rEst{s_r} = \text{the } r\text{th place } i \text{ with } i = 0 \text{ or } \rIn{x_i} \neq \rIn{x_{i-1}}
\rOut{v_r} = \rIn{x_{s_r}}, \text{ and } \rOut{n_r} = \rEst{s_{r+1}} - \rEst{s_r}, \text{ with } s_R = N
```

```numpy
starts = np.flatnonzero(np.r_[True, values[1:] != values[:-1]])
lengths = np.diff(np.r_[starts, values.size])
```

```jax
def run_length_encoding(
    values: Float[Array, "element"],
) -> tuple[Float[Array, "run"], Int[Array, "run"]]:
    size = values.size
    # s_r: the first place, and every place whose value differs from the one before
    starts_here = jnp.concatenate([jnp.ones(1, dtype=bool), values[1:] != values[:-1]])
    # at most N runs; the room past the last one holds the end, N
    starts = jnp.nonzero(starts_here, size=size, fill_value=size)[0]
    # n_r = s_{r+1} − s_r, 0 past the last run
    run_length = jnp.diff(jnp.concatenate([starts, jnp.full(1, size)]))
    # v_r = x_{s_r}
    run_value = jnp.where(run_length > 0, values[jnp.minimum(starts, size - 1)], 0)
    return run_value, run_length
```

```rust
fn run_length_encoding(values: ArrayView1<f64>) -> (Vec<f64>, Vec<usize>) {
    let (mut run_value, mut run_length) = (Vec::new(), Vec::<usize>::new());
    for &value in values {
        // a run continues while the value repeats, and starts where it changes
        if run_value.last() == Some(&value) {
            *run_length.last_mut().unwrap() += 1;
        } else {
            run_value.push(value);
            run_length.push(1);
        }
    }
    (run_value, run_length)
}
```

## Sources

- Golomb (1966), Run-length encodings, IEEE Transactions on Information Theory 12, 399–401, [doi:10.1109/TIT.1966.1053907](https://doi.org/10.1109/TIT.1966.1053907)
