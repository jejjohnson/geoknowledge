# topological_sort

Taught in: orchestration (chapter 12).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Put the tasks of a workflow in an order in which every task comes after the tasks it needs.

## What the name hides

That there is usually more than one valid order, and which comes out is an accident of storage unless ties are broken on purpose.
And that an order exists only when nothing depends on itself: a cycle is an error to report, not to resolve.

## In maths

```text
an order π with π(u) < π(v) for every edge u → v, by Kahn's method: take a node with no edge left into it, drop its edges out, repeat; ties broken on purpose by taking the lowest-numbered ready node; a cycle leaves no node ready and is an error
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depends_on` | ({edge}, end) | `1` |
| output | `order` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `dependencies_first` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives dependencies_first).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives dependencies_first).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives dependencies_first).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives dependencies_first).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives dependencies_first).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives dependencies_first).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: admitted. It is in the plan selection chose.
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives dependencies_first).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`_topological_sort`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/core/_graph.py#L170) in `packages/pipekit-ops/src/pipekit_ops/core/_graph.py`

How the code differs from this entry:
It is a private method of the pipeline graph, used to order its nodes before running them, not a public function.

## Other notations

```tex
\rOut{\pi_k} = \min \{ v \text{ not yet placed} : \rEst{d_v} = 0 \}, \text{ then } \rEst{d_w} \leftarrow \rEst{d_w} - 1 \text{ for every edge } (\rOut{\pi_k}, w) \in \rIn{E}
```

```python
order = list(graphlib.TopologicalSorter(depends_on).static_order())
```

```jax
def topological_sort(depends_on: Int[Array, "edge end"], *, nodes: int) -> Int[Array, "node"]:
    # d_v, the edges into each node
    indegree = jnp.zeros(nodes, dtype=int).at[depends_on[:, 1]].add(1)

    def step(state, _):
        indegree, placed = state
        # the lowest-numbered node with no edge left into it
        ready = (indegree == 0) & ~placed
        node = jnp.argmax(ready)
        # a cycle leaves no node ready
        node = eqx.error_if(node, ~jnp.any(ready), "the dependencies hold a cycle")
        # its edges out no longer hold anything back
        leaving = (depends_on[:, 0] == node).astype(int)
        indegree = indegree.at[depends_on[:, 1]].add(-leaving)
        return (indegree, placed.at[node].set(True)), node

    _, order = jax.lax.scan(step, (indegree, jnp.zeros(nodes, dtype=bool)), None, length=nodes)
    return order
```

```rust
fn topological_sort(depends_on: ArrayView2<usize>, nodes: usize) -> Result<Vec<usize>, String> {
    // d_v, the edges into each node, and the edges out of each
    let mut indegree = vec![0usize; nodes];
    let mut out: Vec<Vec<usize>> = vec![Vec::new(); nodes];
    for edge in depends_on.rows() {
        indegree[edge[1]] += 1;
        out[edge[0]].push(edge[1]);
    }
    // the ready nodes, lowest-numbered first
    let mut ready: BinaryHeap<std::cmp::Reverse<usize>> =
        (0..nodes).filter(|&v| indegree[v] == 0).map(std::cmp::Reverse).collect();
    let mut order = Vec::with_capacity(nodes);
    while let Some(std::cmp::Reverse(node)) = ready.pop() {
        order.push(node);
        // its edges out no longer hold anything back
        for &w in &out[node] {
            indegree[w] -= 1;
            if indegree[w] == 0 {
                ready.push(std::cmp::Reverse(w));
            }
        }
    }
    // a cycle leaves nodes never ready
    if order.len() < nodes {
        return Err("the dependencies hold a cycle".to_string());
    }
    Ok(order)
}
```

## Sources

- Kahn (1962), Topological sorting of large networks, Communications of the ACM 5, 558–562, [doi:10.1145/368996.369025](https://doi.org/10.1145/368996.369025)
