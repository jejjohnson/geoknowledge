# connected_components

Taught in: algorithms (chapter 6).

Verb: `traversal`.
Rung: primitive.
Layer: general.

Group the marked elements that touch each other, by visiting neighbours from each unvisited element.

## What the name hides

What "touch" means: along which dims two elements are neighbours, and whether diagonals count.
On a grid over time, a neighbour may be the same cell on the next day.

## In maths

```text
ℓᵢ = ℓⱼ ⟺ a path of marked neighbours joins i and j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `above` | ({element}) | `1` |
| output | `labels` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_group_per_connected_region` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md), [`threshold_mask`](threshold_mask.md).

- `find_heatwave_events`, clause `join_into_heatwaves`: admitted. It is in the plan selection chose.
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives one_group_per_connected_region).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives one_group_per_connected_region).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives one_group_per_connected_region).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives one_group_per_connected_region).
- `track_ocean_eddies`, clause `label_eddies_each_day`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`label_components`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/_src/labels.py#L99) in `packages/geotoolz-ops/src/geoops/_src/labels.py`

How the code differs from this entry:
It drops groups below a minimum area; choosing the largest group is left to the caller.
It takes a two-dimensional mask only, so it cannot join cells from one day to the next.

## Other notations

```tex
\rOut{\ell_i} = \rOut{\ell_j} \iff \rIn{b_i} = \rIn{b_j} = 1 \text{ and a path of marked neighbours joins } i \text{ and } j
\rOut{\ell_i} = 0 \iff \rIn{b_i} = 0
```

```scipy
labels, count = ndimage.label(above)
```

```jax
def connected_components(above: Bool[Array, "*element"]) -> Int[Array, "*element"]:
    # number the marked elements 1, 2, …; the others 0
    numbers = jnp.arange(1, above.size + 1).reshape(above.shape)
    start = jnp.where(above, numbers, 0)

    def spread(state):
        labels, _ = state
        # each marked element takes the largest label among itself and its
        # face neighbours
        merged = jnp.where(above, face_max(labels), 0)
        return merged, jnp.any(merged != labels)

    # ℓᵢ = ℓⱼ when a path of marked neighbours joins i and j: spread until
    # nothing changes
    labels, _ = jax.lax.while_loop(lambda state: state[1], spread, (start, True))
    return labels


def face_max(values):
    """The largest of each element and its two neighbours along every axis."""
    result = values
    for axis in range(values.ndim):
        size = values.shape[axis]
        widths = [(1, 1) if other == axis else (0, 0) for other in range(values.ndim)]
        padded = jnp.pad(values, widths)
        before = jax.lax.slice_in_dim(padded, 0, size, axis=axis)
        after = jax.lax.slice_in_dim(padded, 2, size + 2, axis=axis)
        result = jnp.maximum(result, jnp.maximum(before, after))
    return result
```

```rust
fn connected_components(above: ArrayViewD<bool>) -> ArrayD<i64> {
    let shape = above.shape().to_vec();
    let mut labels = ArrayD::<i64>::zeros(IxDyn(&shape));
    let mut next = 0;
    // ℓᵢ = ℓⱼ when a path of marked neighbours joins i and j: a flood fill from each
    // marked element not yet labelled, through the neighbours along every axis
    for (start, &marked) in above.indexed_iter() {
        let start = start.slice().to_vec();
        if !marked || labels[IxDyn(&start)] != 0 {
            continue;
        }
        next += 1;
        labels[IxDyn(&start)] = next;
        let mut queue = VecDeque::from([start]);
        while let Some(index) = queue.pop_front() {
            for axis in 0..shape.len() {
                for step in [-1i64, 1] {
                    let position = index[axis] as i64 + step;
                    if position < 0 || position >= shape[axis] as i64 {
                        continue;
                    }
                    let mut neighbour = index.clone();
                    neighbour[axis] = position as usize;
                    if above[IxDyn(&neighbour)] && labels[IxDyn(&neighbour)] == 0 {
                        labels[IxDyn(&neighbour)] = next;
                        queue.push_back(neighbour);
                    }
                }
            }
        }
    }
    labels
}
```

## Sources

- Rosenfeld and Pfaltz (1966), Sequential Operations in Digital Picture Processing, Journal of the ACM 13, 471–494, [doi:10.1145/321356.321357](https://doi.org/10.1145/321356.321357)
- Hopcroft and Tarjan (1973), Algorithm 447: efficient algorithms for graph manipulation, Communications of the ACM 16, 372–378, [doi:10.1145/362248.362272](https://doi.org/10.1145/362248.362272)
