# dijkstra_shortest_path

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

The cheapest route from one node to every other, when no edge has a negative cost.

## What the name hides

That no cost is negative; with one, the answer is wrong and nothing says so.
And what the cost is: length, time and resistance give different routes, and the route is only as good as the cost.

## In maths

```text
d(v) = min over paths from s to v of Σ_e w_e: settle the unsettled node u of least d(u), then d(v) ← min(d(v), d(u) + w_uv) for its edges, n times
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `cost` | ({edge}) | `{cost}` |
| output | `least_cost` | ({node}) | `{cost}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `cheapest_path_cost` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*M + 20*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives cheapest_path_cost).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives cheapest_path_cost).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives cheapest_path_cost).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives cheapest_path_cost).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives cheapest_path_cost).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives cheapest_path_cost).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dijkstra, shortest path, least cost.
Scipy's shortest_path is called inside manipy's Isomap.

## Other notations

```tex
\rOut{d(s)} = 0, \text{ every other } \rOut{d(v)} = \infty, \text{ with } \rEst{w_{uv}} = \min \{ \rIn{w_e} : e = (u, v) \in \rIn{\mathcal{E}} \}, \text{ from } s = \rPar{s}
\rEst{u} = \mathrm{argmin}_{v \text{ unsettled}} \rOut{d(v)}, \text{ then } \rOut{d(v)} \leftarrow \min(\rOut{d(v)}, \rOut{d(u)} + \rEst{w_{uv}}), \text{ } n \text{ times}
```

```scipy
cost = sparse.csgraph.dijkstra(graph, indices=start)
```

```jax
def dijkstra_shortest_path(
    edges: Int[Array, "edge end"], cost: Float[Array, "edge"], *, start: int, nodes: int
) -> Float[Array, "node"]:
    # w_uv, the cheapest edge from u to v, ∞ where there is none
    weights = jnp.full((nodes, nodes), jnp.inf).at[edges[:, 0], edges[:, 1]].min(cost)
    least = jnp.full(nodes, jnp.inf).at[start].set(0.0)
    settled = jnp.zeros(nodes, dtype=bool)

    def settle(_, state):
        least, settled = state
        # u, the unsettled node of least cost so far
        node = jnp.argmin(jnp.where(settled, jnp.inf, least))
        # d(v) ← min(d(v), d(u) + w_uv)
        least = jnp.minimum(least, least[node] + weights[node])
        return least, settled.at[node].set(True)

    least_cost, _ = jax.lax.fori_loop(0, nodes, settle, (least, settled))
    return least_cost
```

```rust
fn dijkstra_shortest_path(
    edges: ArrayView2<usize>,
    cost: ArrayView1<f64>,
    start: usize,
    nodes: usize,
) -> Array1<f64> {
    let mut outgoing = vec![Vec::new(); nodes];
    for (edge, &weight) in edges.rows().into_iter().zip(cost.iter()) {
        outgoing[edge[0]].push((edge[1], weight));
    }
    let mut least = Array1::from_elem(nodes, f64::INFINITY);
    least[start] = 0.0;
    // the frontier, least cost first (costs negated: the heap gives the largest)
    let mut frontier = BinaryHeap::from([(std::cmp::Reverse(0u64), start)]);
    while let Some((std::cmp::Reverse(bits), node)) = frontier.pop() {
        // u, settled once: a later, dearer entry for it is skipped
        if f64::from_bits(bits) > least[node] {
            continue;
        }
        for &(next, weight) in &outgoing[node] {
            // d(v) ← min(d(v), d(u) + w_uv)
            let through = least[node] + weight;
            if through < least[next] {
                least[next] = through;
                frontier.push((std::cmp::Reverse(through.to_bits()), next));
            }
        }
    }
    least
}
```

## Sources

- Dijkstra (1959), Numerische Mathematik 1, 269–271, [doi:10.1007/bf01386390](https://doi.org/10.1007/bf01386390)
