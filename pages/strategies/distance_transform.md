# distance_transform

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

For every cell, the distance to the nearest cell of a mask.

## What the name hides

Which distance.
Counting steps to neighbours gives diamonds or squares, not circles; the exact straight-line version is a different algorithm.
And cell distances are metres only on a grid of equal cells.

## In maths

```text
d_i = min_{j ∈ mask} ‖s_i − s_j‖, exactly: squared distances are separable, so take g(p) = min_q (p − q)² + f(q) along every column of f (0 on the mask, ∞ off it), then along every row, and d = h √g for cells h apart
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `distance` | (cell) | `{length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `distance_to_nearest` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives distance_to_nearest).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: admitted. It is in the plan selection chose.
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives distance_to_nearest).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives distance_to_nearest).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives distance_to_nearest).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives distance_to_nearest).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: distance_transform, distance to.
Scipy's is called inline in geoops (qa, sar) and is nobody's function.

## Other notations

```tex
\rOut{d_i} = \rPar{h} \min_{j : \rIn{m_j}} \Vert \rCon{\vect{s}_i} - \rCon{\vect{s}_j} \Vert
\rEst{g}(p) = \min_q (p - q)^2 + f(q) \text{ along each of the } \rPar{W} \text{ columns, then each of the } \rPar{H} \text{ rows, from } f = 0 \text{ on the mask and } \infty \text{ off it; } \rOut{d_i} = \rPar{h} \sqrt{\rEst{g}}
```

```scipy
ndimage.distance_transform_edt(~mask) * cell_size
```

```jax
def distance_transform(
    mask: Bool[Array, "cell"], *, shape: tuple[int, int], spacing: float
) -> Float[Array, "cell"]:
    # f: 0 on the mask, ∞ off it
    grid = einx.rearrange("(row column) -> row column", mask, row=shape[0])
    cost = jnp.where(grid, 0.0, jnp.inf)

    def lower_envelope(line):
        # g(p) = min_q (p − q)² + f(q), along one line
        place = jnp.arange(line.size, dtype=cost.dtype)
        squares = einx.subtract("p, q -> p q", place, place) ** 2
        return einx.min("p [q]", squares + line[None, :])

    # squared distances are separable: the columns, then the rows
    columns = jax.vmap(lower_envelope, in_axes=1, out_axes=1)(cost)
    squared = jax.vmap(lower_envelope)(columns)
    # d = h √g
    distance = spacing * jnp.sqrt(einx.rearrange("row column -> (row column)", squared))
    return distance
```

```rust
fn distance_transform(mask: ArrayView1<bool>, shape: (usize, usize), spacing: f64) -> Array1<f64> {
    // g(p) = min_q (p − q)² + f(q) along one line, by its lower envelope of parabolas
    fn lower_envelope(f: &[f64]) -> Vec<f64> {
        let n = f.len();
        let (mut apex, mut bound, mut k) = (vec![0usize; n], vec![0.0f64; n + 1], 0usize);
        let first = (0..n).find(|&q| f[q].is_finite());
        let Some(first) = first else {
            return vec![f64::INFINITY; n];
        };
        apex[0] = first;
        bound[0] = f64::NEG_INFINITY;
        bound[1] = f64::INFINITY;
        for q in first + 1..n {
            if !f[q].is_finite() {
                continue;
            }
            // where the parabola from q overtakes the last one on the envelope
            let cross = |v: usize| {
                ((f[q] + (q * q) as f64) - (f[v] + (v * v) as f64)) / (2.0 * (q as f64 - v as f64))
            };
            let mut s = cross(apex[k]);
            while s <= bound[k] {
                k -= 1;
                s = cross(apex[k]);
            }
            k += 1;
            apex[k] = q;
            bound[k] = s;
            bound[k + 1] = f64::INFINITY;
        }
        let mut j = 0;
        (0..n)
            .map(|p| {
                while bound[j + 1] < p as f64 {
                    j += 1;
                }
                (p as f64 - apex[j] as f64).powi(2) + f[apex[j]]
            })
            .collect()
    }
    let (rows, columns) = shape;
    // f: 0 on the mask, ∞ off it
    let mut squared = Array2::from_shape_fn(shape, |(r, c)| {
        if mask[r * columns + c] {
            0.0
        } else {
            f64::INFINITY
        }
    });
    // squared distances are separable: the columns, then the rows
    for c in 0..columns {
        let line = lower_envelope(&squared.column(c).to_vec());
        squared.column_mut(c).assign(&Array1::from(line));
    }
    for r in 0..rows {
        let line = lower_envelope(&squared.row(r).to_vec());
        squared.row_mut(r).assign(&Array1::from(line));
    }
    // d = h √g
    Array1::from_iter(squared.iter().map(|g| spacing * g.sqrt()))
}
```

## Sources

- Felzenszwalb and Huttenlocher (2012), Distance transforms of sampled functions, Theory of Computing 8, 415–428, [doi:10.4086/toc.2012.v008a019](https://doi.org/10.4086/toc.2012.v008a019)
