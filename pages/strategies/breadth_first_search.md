# breadth_first_search

Also called: recursive query, transitive closure.

Taught in: algorithms (chapter 7), databases (chapter 10).

Lives: in memory, at rest.

Verb: `traversal`.
Rung: primitive.
Layer: general.

Visit the nodes of a graph in order of how many edges they are from the start; on a table of links it is a recursive query that finds everything reachable.

## What the name hides

That every edge counts the same: it finds the fewest hops, not the shortest length.
And that it holds the whole current frontier in memory, which can be most of the graph.
At rest, a loop in the links makes the query run for ever unless the rows already visited are remembered.

## In maths

```text
o₀ = s; take the nodes from the front of the order in turn, and add each one's unseen neighbours N(u), in order of number, at the back: the nodes in order of the fewest edges from s, d(v); unreached nodes get −1
```

## Contract

The contract `order_of_a_traversal`, shared with [`depth_first_search`](depth_first_search.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | scalar | `1` |
| input | `edges` | ({edge}, end) | `1` |
| output | `order` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `by_hops_from_start` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives by_hops_from_start).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives by_hops_from_start).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: admitted. It is in the plan selection chose.
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: admitted. It is in the plan selection chose.
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives by_hops_from_start).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives by_hops_from_start).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: breadth first, bfs.

## Other notations

```tex
\rOut{o_0} = \rIn{s}, \text{ and for } k = 0, 1, \ldots \text{: append to } \rOut{\vect{o}} \text{ the nodes of } \rEst{N(o_k)} \text{ not yet in it, in order of number}
\text{so } \rOut{\vect{o}} \text{ lists the nodes reached by } \rIn{\mathcal{E}} \text{ in order of } d(v) = \text{the fewest edges from } \rIn{s} \text{ to } v, \text{ the rest of the } \rPar{n} \text{ nodes marked } -1
```

```scipy
order, parent = sparse.csgraph.breadth_first_order(graph, start)
```

```sql
WITH RECURSIVE up(id) AS (SELECT :start UNION SELECT r.upstream FROM reaches r JOIN up ON r.id = up.id) SELECT id FROM up
```

```jax
def breadth_first_search(
    start: Int[Array, ""], edges: Int[Array, "edge end"], *, nodes: int
) -> Int[Array, "node"]:
    # N(u): a_uv when an edge runs from u to v
    adjacency = jnp.zeros((nodes, nodes), dtype=bool).at[edges[:, 0], edges[:, 1]].set(True)
    # the order is the queue: nodes before head are taken, before tail are found
    order = jnp.full(nodes, -1).at[0].set(start)
    seen = jnp.zeros(nodes, dtype=bool).at[start].set(True)

    def queued(state):
        head, tail, _, _ = state
        return head < tail

    def take(state):
        head, tail, order, seen = state
        # the unseen neighbours of o_head, in order of number, join the back
        fresh = adjacency[order[head]] & ~seen
        slots = jnp.where(fresh, tail + jnp.cumsum(fresh) - 1, nodes)
        order = order.at[slots].set(jnp.arange(nodes), mode="drop")
        return head + 1, tail + jnp.sum(fresh), order, seen | fresh

    _, _, order, _ = jax.lax.while_loop(queued, take, (0, 1, order, seen))
    return order
```

```rust
fn breadth_first_search(start: usize, edges: ArrayView2<usize>, nodes: usize) -> Array1<isize> {
    // N(u), in order of number
    let mut neighbours = vec![Vec::new(); nodes];
    for edge in edges.rows() {
        neighbours[edge[0]].push(edge[1]);
    }
    neighbours.iter_mut().for_each(|list| list.sort_unstable());
    let mut seen = vec![false; nodes];
    seen[start] = true;
    let (mut order, mut queue) = (Vec::new(), VecDeque::from([start]));
    // take from the front; the unseen neighbours join the back
    while let Some(node) = queue.pop_front() {
        order.push(node);
        for &next in &neighbours[node] {
            if !seen[next] {
                seen[next] = true;
                queue.push_back(next);
            }
        }
    }
    // the nodes never reached are marked −1
    Array1::from_shape_fn(nodes, |k| order.get(k).map_or(-1, |&node| node as isize))
}
```

## Sources

- Lee (1961), An Algorithm for Path Connections and Its Applications, IEEE Transactions on Electronic Computers EC-10, 346–365, [doi:10.1109/TEC.1961.5219222](https://doi.org/10.1109/TEC.1961.5219222)
