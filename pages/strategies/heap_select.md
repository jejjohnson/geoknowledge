# heap_select

Also called: priority queue.

Taught in: data structures (chapter 14).

Lives: in memory.

Verb: `ordering`.
Rung: primitive.
Layer: general.

Keep a collection so that its smallest element can always be taken next, while new elements keep arriving.

## What the name hides

That only the smallest is cheap to reach: the rest are in no order.
And that elements of equal priority come out in no promised order unless a counter is added to the key.

## In maths

```text
a binary heap of the items, each parent's priority at most its children's, built from the bottom up by sifting each parent down; the root is the item of least priority, and pop and push each move one item along one path of the tree
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `priority` | ({element}) | `{value}` |
| output | `next` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `smallest_next` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives smallest_next).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives smallest_next).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives smallest_next).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives smallest_next).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives smallest_next).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives smallest_next).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives smallest_next).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: heap, priority queue.
Heapq is called inline in geoops' labels.

## Other notations

```tex
\rIn{k_{H_t}} \leq \rIn{k_{H_u}} \text{ for each child } u = 2t + 1, 2t + 2 \text{ of every place } t \text{ of } \rEst{H_t}
\rOut{i^{*}} = \rEst{H_0} = \mathrm{argmin}_i \rIn{k_i}
```

```python
priority, item = heapq.heappop(heap)  # after heapq.heappush(heap, (priority, item))
```

```jax
def heap_select(priority: Float[Array, "element"]) -> Int[Array, ""]:
    size = priority.size

    def sift(start, heap):
        # move the item at start down until neither child has a smaller priority
        def step(state):
            node, heap, _ = state

            def key(place):
                return jnp.where(
                    place < size, priority[heap[jnp.minimum(place, size - 1)]], jnp.inf
                )

            smallest = jnp.where(key(2 * node + 1) < key(node), 2 * node + 1, node)
            smallest = jnp.where(
                key(2 * node + 2) < key(smallest), 2 * node + 2, smallest
            )
            moved = smallest != node
            swapped = heap.at[node].set(heap[smallest]).at[smallest].set(heap[node])
            return smallest, jnp.where(moved, swapped, heap), moved

        _, heap, _ = jax.lax.while_loop(
            lambda state: state[2], step, (start, heap, True)
        )
        return heap

    # H: built from the bottom up, each parent sifted down
    heap = jax.lax.fori_loop(
        0, size // 2, lambda k, heap: sift(size // 2 - 1 - k, heap), jnp.arange(size)
    )
    # i* = H_0, the item of least priority
    return heap[0]
```

```rust
fn heap_select(priority: ArrayView1<f64>) -> usize {
    let size = priority.len();
    let mut heap: Vec<usize> = (0..size).collect();
    // H: built from the bottom up, each parent sifted down
    for start in (0..size / 2).rev() {
        let mut node = start;
        loop {
            let mut smallest = node;
            for child in [2 * node + 1, 2 * node + 2] {
                if child < size && priority[heap[child]] < priority[heap[smallest]] {
                    smallest = child;
                }
            }
            if smallest == node {
                break;
            }
            heap.swap(node, smallest);
            node = smallest;
        }
    }
    // i* = H_0, the item of least priority
    heap[0]
}
```

## Sources

- Floyd (1964), Algorithm 245: Treesort, Communications of the ACM 7, 701, [doi:10.1145/355588.365103](https://doi.org/10.1145/355588.365103)
