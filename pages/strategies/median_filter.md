# median_filter

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `smooth`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Replace each cell by the middle value of its neighbourhood.

## What the name hides

The window size.
That it is not linear: the median of a sum is not the sum of the medians, so it cannot be swapped with an average or undone.
It keeps edges, and it removes anything narrower than half the window, signal included.

## In maths

```text
y_i = median{ x_j : j ∈ N(i) }, N(i) the k × k cells centred on cell i (k odd), the field mirrored past its edges (d c b a | a b c d)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `smoothed` | (cell) | `{value}` |

Settings: `size` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `robust_local_value` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `despeckle_a_basin_mosaic`, clause `despeckle_each_patch`: admitted. It is in the plan selection chose.
- `florida_current_in_the_days_ahead`, clause `follow_transport`: wrong answer (asked for recency_weighted_mean; it gives robust_local_value).
- `follow_a_buoy_as_days_arrive`, clause `follow_buoy_sst`: wrong answer (asked for recency_weighted_mean; it gives robust_local_value).
- `hidden_bloom_from_cell_counts`, clause `draw_log_concentration`: wrong answer (asked for approximate_posterior; it gives robust_local_value).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`median_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_window.py#L304) in `src/functax/_src/filter/_window.py`

How the code differs from this entry:
It ignores the missing values in each window.

**jejjohnson/geotoolz** (GeoStack), read.
- [`MedianDenoise`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/restore/_src/operators.py#L560) in `packages/geotoolz-ops/src/geoops/restore/_src/operators.py`

How the code differs from this entry:
An operator on a GeoArray, over its two trailing axes.

## Other notations

```tex
\rOut{y_i} = \op{median} \{ \rIn{x_j} : j \in \rEst{N(i)} \}, \text{ the } \rPar{k} \times \rPar{k} \text{ window mirrored past the edges of the } \rPar{H} \times \rPar{W} \text{ grid}
```

```scipy
ndimage.median_filter(field, size=5)
```

```jax
def median_filter(
    field: Float[Array, "cell"], *, shape: tuple[int, int], size: int
) -> Float[Array, "cell"]:
    grid = einx.rearrange("(row column) -> row column", field, row=shape[0])
    # mirrored past the edges, d c b a | a b c d
    half = size // 2
    padded = jnp.pad(grid, half, mode="symmetric")
    # N(i): the k × k cells round each cell, one shifted copy per offset
    windows = jnp.stack(
        [
            padded[dy : dy + shape[0], dx : dx + shape[1]]
            for dy in range(size)
            for dx in range(size)
        ]
    )
    # y_i = median{x_j : j ∈ N(i)}
    smoothed = einx.rearrange("row column -> (row column)", jnp.median(windows, axis=0))
    return smoothed
```

```rust
fn median_filter(field: ArrayView1<f64>, shape: (usize, usize), size: usize) -> Array1<f64> {
    let (rows, columns) = shape;
    let half = (size / 2) as isize;
    // mirrored past the edges, d c b a | a b c d
    let mirror = |i: isize, n: usize| {
        // folded over 2n first, so a window wider than the grid still lands in it
        let n = n as isize;
        let folded = i.rem_euclid(2 * n);
        (if folded >= n {
            2 * n - 1 - folded
        } else {
            folded
        }) as usize
    };
    Array1::from_shape_fn(rows * columns, |cell| {
        let (r, c) = ((cell / columns) as isize, (cell % columns) as isize);
        // N(i): the k × k cells round cell i
        let mut window: Vec<f64> = (-half..=half)
            .flat_map(|dy| (-half..=half).map(move |dx| (dy, dx)))
            .map(|(dy, dx)| field[mirror(r + dy, rows) * columns + mirror(c + dx, columns)])
            .collect();
        // y_i = median{x_j : j ∈ N(i)}
        window.sort_by(|a, b| a.partial_cmp(b).unwrap());
        window[window.len() / 2]
    })
}
```

## Sources

- Huang, Yang and Tang (1979), A fast two-dimensional median filtering algorithm, IEEE Transactions on Acoustics, Speech, and Signal Processing 27, 13–18, [doi:10.1109/TASSP.1979.1163188](https://doi.org/10.1109/TASSP.1979.1163188)
