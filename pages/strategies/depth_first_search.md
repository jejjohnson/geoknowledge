# depth_first_search

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `traversal`.
Rung: primitive.
Layer: general.

Visit the nodes of a graph by following one path as far as it goes before backing up.

## What the name hides

That the order depends on which neighbour is taken first, so the same graph stored in another order gives another answer.
And that the path it finds to a node is not a short one.

## In maths

```text
visit(u): mark u and add it to the order, then visit each unmarked neighbour of u in order of number; from s, unreached nodes get −1
```

## Contract

The contract `order_of_a_traversal`, shared with [`breadth_first_search`](breadth_first_search.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | scalar | `1` |
| input | `edges` | ({edge}, end) | `1` |
| output | `order` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `by_discovery` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives by_discovery).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives by_discovery).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives by_discovery).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives by_discovery).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives by_discovery).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives by_discovery).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: depth first, dfs.

## Other notations

```tex
\text{visit}(u) \text{: append } u \text{ to } \rOut{\vect{o}}, \text{ then visit}(v) \text{ for each } v \in \rEst{N(u)} \text{ not yet in } \rOut{\vect{o}}, \text{ in order of number}
\rOut{\vect{o}} = \text{the order of visit}(\rIn{s}), \text{ over the edges } \rIn{\mathcal{E}}, \text{ the rest of the } \rPar{n} \text{ nodes marked } -1
```

```scipy
order, parent = sparse.csgraph.depth_first_order(graph, start)
```

```jax
def depth_first_search(
    start: Int[Array, ""], edges: Int[Array, "edge end"], *, nodes: int
) -> Int[Array, "node"]:
    # N(u): a_uv when an edge runs from u to v
    adjacency = jnp.zeros((nodes, nodes), dtype=bool).at[edges[:, 0], edges[:, 1]].set(True)
    order = jnp.full(nodes, -1).at[0].set(start)
    seen = jnp.zeros(nodes, dtype=bool).at[start].set(True)
    # the path from s to the node being visited, as a stack
    stack = jnp.full(nodes, -1).at[0].set(start)

    def open_path(state):
        depth = state[0]
        return depth > 0

    def step(state):
        depth, count, order, seen, stack = state
        # the first unmarked neighbour of the node on top
        fresh = adjacency[stack[depth - 1]] & ~seen
        found = jnp.any(fresh)
        nxt = jnp.argmax(fresh)
        # visit it and go down, or, with none left, go back up
        order = jnp.where(found, order.at[count].set(nxt), order)
        stack = jnp.where(found, stack.at[depth].set(nxt), stack)
        seen = seen.at[nxt].set(seen[nxt] | found)
        return jnp.where(found, depth + 1, depth - 1), count + found, order, seen, stack

    _, _, order, _, _ = jax.lax.while_loop(open_path, step, (1, 1, order, seen, stack))
    return order
```

```rust
fn depth_first_search(start: usize, edges: ArrayView2<usize>, nodes: usize) -> Array1<isize> {
    // N(u), in order of number
    let mut neighbours = vec![Vec::new(); nodes];
    for edge in edges.rows() {
        neighbours[edge[0]].push(edge[1]);
    }
    neighbours.iter_mut().for_each(|list| list.sort_unstable());
    let mut seen = vec![false; nodes];
    seen[start] = true;
    // the path from s to the node being visited, as a stack
    let (mut order, mut stack) = (vec![start], vec![start]);
    while let Some(&top) = stack.last() {
        // the first unmarked neighbour of the node on top: visit it and go down, or go back up
        match neighbours[top].iter().find(|&&next| !seen[next]) {
            Some(&next) => {
                seen[next] = true;
                order.push(next);
                stack.push(next);
            }
            None => {
                stack.pop();
            }
        }
    }
    // the nodes never reached are marked −1
    Array1::from_shape_fn(nodes, |k| order.get(k).map_or(-1, |&node| node as isize))
}
```

## Sources

- Tarjan (1972), Depth-First Search and Linear Graph Algorithms, SIAM Journal on Computing 1, 146–160, [doi:10.1137/0201010](https://doi.org/10.1137/0201010)
