# threshold_mask

Taught in: algorithms (chapter 6).

Verb: `mask`, a kind of `classification`.
Rung: algorithm.
Layer: general.

A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells.

## What the name hides

Three choices: how the threshold is set (k background standard deviations here; Otsu's method or a percentile elsewhere), which groups are kept (the largest here; every group above a minimum area elsewhere), and whether the mask is grown.
The middle step is a traversal of a graph, not a classification.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`threshold_above_background`](threshold_above_background.md) | `mask` | Mark the cells that stand more than k background standard deviations above the median. |
| 2 | [`connected_components`](connected_components.md) | `traversal` | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| 3 | [`binary_dilation`](binary_dilation.md) | `transformation` | Grow a mask by n cells in every direction. |

## In maths

```text
σ = 1.4826 median(|a − median(a)|);  ℰ = {n : aₙ > median(a) + k σ};  m = dilate_r(largest(ℰ))
```

## Contract

The contract `mask_on_a_field`, shared with [`learned_segmentation`](learned_segmentation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `mask` | ({element}) | `1` |

Settings: `k` = `2.0`, `dilate` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `chance_of_a_hot_year`, clause `mark_exceedances`: unbound (no binding from the clause's nouns to its contract).
- `estimate_heat_return_period`, clause `mark_exceedances`: unbound (no binding from the clause's nouns to its contract).
- `estimate_methane_flux`, clause `mask_plume`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `mark_hot_days`: unbound (no binding from the clause's nouns to its contract).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability; it gives one_label).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: unbound (no binding from the clause's nouns to its contract).
- `track_ocean_eddies`, clause `mark_eddy_cells`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`plume_mask`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume_array.py#L89) in `src/plumax/geo/_src/plume_array.py`
- [`PlumeMask`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L376) in `src/plumax/geo/_src/plume.py`
- [`dilate`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/vetting/_src/morphology.py#L51) in `src/plumax/vetting/_src/morphology.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling plume_mask, dilate; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The threshold is an absolute number, Otsu's, or a percentile, not k background standard deviations.
The code keeps every connected group above a minimum area (50 pixels by default), not only the largest.
Dilation is a separate function, used for vetting.
The mask is NumPy (PlumeMask declares `backends = ("numpy",)`); only dilate, from the vetting module, is JAX.

## Other notations

```tex
\rEst{\sigma} = 1.4826 \op{median}(\vert \rIn{\vect{a}} - \op{median}(\rIn{\vect{a}}) \vert)
\mathcal{E} = \{ n : \rIn{a_n} > \op{median}(\rIn{\vect{a}}) + \rPar{k} \rEst{\sigma} \}
\rOut{\vect{m}} = \op{dilate}_{\rPar{r}}(\op{largest}(\mathcal{E}))
```

```scipy
labels, n = ndimage.label(a > k * sigma)
```

```jax
def threshold_mask(
    field: GeoArray["y x"], *, k: float = 2.0, dilate: int = 3
) -> GeoArray["y x"]:
    values = jnp.asarray(field.data)
    centre = jnp.median(values)
    # σ = 1.4826 median(|a − median(a)|)
    spread = 1.4826 * jnp.median(jnp.abs(values - centre))
    # ℰ = {n : aₙ > median(a) + k σ}
    excess = values > centre + k * spread
    # each group of excess cells that touch, labelled by its largest cell number
    labels = connected_labels(excess)
    flat_labels = einx.rearrange("y x -> (y x)", labels)
    # largest(ℰ): the label the most cells hold (0 marks no group)
    counts = jnp.bincount(flat_labels, length=flat_labels.size + 1)
    counts = counts.at[0].set(0)
    # no group when nothing is in excess: then the mask is empty
    largest = jnp.logical_and(labels == jnp.argmax(counts), labels > 0)
    # m = dilate_r(largest(ℰ)), one cell through each face at a time
    mask = jax.lax.fori_loop(0, dilate, lambda _, grown: face_max(grown), largest)
    return geoops.carrier.wrap_like(field, mask)


def face_max(values):
    """The largest of each cell and its four face neighbours, zero beyond the edge."""
    padded = jnp.pad(values, 1)
    vertical = jnp.maximum(padded[:-2, 1:-1], padded[2:, 1:-1])
    horizontal = jnp.maximum(padded[1:-1, :-2], padded[1:-1, 2:])
    return jnp.maximum(values, jnp.maximum(vertical, horizontal))


def connected_labels(excess):
    """Label each group of touching cells with the largest cell number in it."""
    height, width = excess.shape
    numbers = einx.rearrange(
        "(y x) -> y x", jnp.arange(1, height * width + 1), y=height
    )
    start = jnp.where(excess, numbers, 0)

    def spread(state):
        labels, _ = state
        merged = jnp.where(excess, face_max(labels), 0)
        return merged, jnp.any(merged != labels)

    labels, _ = jax.lax.while_loop(lambda state: state[1], spread, (start, True))
    return labels
```

```rust
fn threshold_mask(field: &GeoArray<f64>, k: f64, dilate: usize) -> GeoArray<bool> {
    let values = &field.data;
    let centre = median(values.iter().copied().collect());
    // σ = 1.4826 median(|a − median(a)|)
    let spread = 1.4826 * median(values.iter().map(|v| (v - centre).abs()).collect());
    // ℰ = {n : aₙ > median(a) + k σ}
    let excess = values.mapv(|v| v > centre + k * spread);
    // largest(ℰ), by a flood fill through the faces from each unvisited excess cell
    let mut mask = largest_group(&excess);
    // m = dilate_r(largest(ℰ)), one cell through each face at a time
    for _ in 0..dilate {
        mask = grow(&mask);
    }
    GeoArray {
        data: mask,
        transform: field.transform,
    }
}

fn median(mut values: Vec<f64>) -> f64 {
    values.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let middle = values.len() / 2;
    if values.len() % 2 == 0 {
        (values[middle - 1] + values[middle]) / 2.0
    } else {
        values[middle]
    }
}

fn faces(row: usize, col: usize, shape: (usize, usize)) -> Vec<(usize, usize)> {
    let mut found = Vec::new();
    if row > 0 {
        found.push((row - 1, col));
    }
    if row + 1 < shape.0 {
        found.push((row + 1, col));
    }
    if col > 0 {
        found.push((row, col - 1));
    }
    if col + 1 < shape.1 {
        found.push((row, col + 1));
    }
    found
}

fn largest_group(excess: &Array2<bool>) -> Array2<bool> {
    let shape = excess.dim();
    let mut group = Array2::<usize>::zeros(shape);
    let (mut count, mut best, mut best_size) = (0, 0, 0);
    for start in excess
        .indexed_iter()
        .filter(|&(_, &on)| on)
        .map(|(index, _)| index)
    {
        if group[start] != 0 {
            continue;
        }
        count += 1;
        let (mut size, mut queue) = (0, VecDeque::from([start]));
        group[start] = count;
        while let Some((row, col)) = queue.pop_front() {
            size += 1;
            for next in faces(row, col, shape) {
                if excess[next] && group[next] == 0 {
                    group[next] = count;
                    queue.push_back(next);
                }
            }
        }
        if size > best_size {
            best = count;
            best_size = size;
        }
    }
    group.mapv(|label| label != 0 && label == best)
}

fn grow(mask: &Array2<bool>) -> Array2<bool> {
    let shape = mask.dim();
    Array2::from_shape_fn(shape, |(row, col)| {
        mask[(row, col)] || faces(row, col, shape).into_iter().any(|next| mask[next])
    })
}
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Rousseeuw and Croux (1993), Alternatives to the Median Absolute Deviation, Journal of the American Statistical Association 88, 1273–1283, [doi:10.1080/01621459.1993.10476408](https://doi.org/10.1080/01621459.1993.10476408) (the median absolute deviation as a robust spread)
- Rosenfeld and Pfaltz (1966), Sequential Operations in Digital Picture Processing, Journal of the ACM 13, 471–494, [doi:10.1145/321356.321357](https://doi.org/10.1145/321356.321357) (the groups of cells that touch)
- Haralick, Sternberg and Zhuang (1987), Image Analysis Using Mathematical Morphology, IEEE Transactions on Pattern Analysis and Machine Intelligence PAMI-9, 532–550, [doi:10.1109/TPAMI.1987.4767941](https://doi.org/10.1109/TPAMI.1987.4767941) (the dilation)
