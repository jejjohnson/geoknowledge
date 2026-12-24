# max_flow

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `flow`.
Rung: algorithm.
Layer: general.

The most that can be sent from a source to a sink through a network whose edges have capacities.

## What the name hides

That what flows is conserved at every node in between, and capacities are hard limits; a network that leaks or stores is another problem.
The answer equals the capacity of the tightest cut, and the cut is often what was wanted.

## In maths

```text
max Σ_{e out of s} f_e with 0 ≤ f_e ≤ c_e and flow in = flow out at every other node: send the room left δ along the path P of fewest arcs with room (Edmonds–Karp) until the sink is out of reach
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `capacity` | ({edge}) | `{rate}` |
| output | `throughput` | scalar | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `maximum_throughput` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*N` | illustrative |
| memory | `3*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `plan_tomorrows_tasking`, clause `assign_slots_to_sites`: wrong answer (asked for least_total_cost; it gives maximum_throughput).
- `send_gliders_to_eddies`, clause `assign_gliders_to_eddies`: wrong answer (asked for least_total_cost; it gives maximum_throughput).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: max flow, min cut, maximum_flow.

## Other notations

```tex
\rEst{P} = \text{the path of fewest arcs from } \rPar{s} \text{ to } \rPar{t} \text{ with } \rIn{c_e} - \rEst{f_e} > 0 \text{ forwards or } \rEst{f_e} > 0 \text{ backwards, over } \rIn{\mathcal{E}}
\rEst{\delta} = \min_{\text{arcs of } \rEst{P}} \text{room}, \text{ then } \rEst{f_e} \leftarrow \rEst{f_e} \pm \rEst{\delta} \text{ along } \rEst{P}, \text{ until there is no path}
\rOut{\phi} = \sum_{e \text{ out of } \rPar{s}} \rEst{f_e} - \sum_{e \text{ into } \rPar{s}} \rEst{f_e}
```

```scipy
sparse.csgraph.maximum_flow(capacity, source, sink).flow_value
```

```jax
def max_flow(
    edges: Int[Array, "edge end"], capacity: Float[Array, "edge"], *, source: int, sink: int, nodes: int
) -> Float[Array, ""]:
    count = capacity.size
    # the residual graph: each edge forwards, then each edge backwards
    tails = jnp.concatenate([edges[:, 0], edges[:, 1]])
    heads = jnp.concatenate([edges[:, 1], edges[:, 0]])

    def room(flow):
        # c_e − f_e on the forward arcs, f_e on the backward ones
        return jnp.concatenate([capacity - flow, flow])

    def reachable(state):
        _, parent = state
        return parent[sink] < 2 * count

    def augment(state):
        flow, parent = state
        # P, the path of fewest arcs with room, and δ, its tightest arc
        on_path = path_arcs(parent, tails, source, sink, 2 * count)
        delta = jnp.min(jnp.where(on_path, room(flow), jnp.inf))
        # f_e ± δ along P
        flow = flow + delta * (on_path[:count].astype(flow.dtype) - on_path[count:])
        return flow, residual_path(tails, heads, room(flow), source, nodes)

    flow = jnp.zeros_like(capacity)
    start = (flow, residual_path(tails, heads, room(flow), source, nodes))
    flow, _ = jax.lax.while_loop(reachable, augment, start)
    # φ, what leaves the source less what comes back to it
    throughput = jnp.sum(jnp.where(edges[:, 0] == source, flow, 0.0)) - jnp.sum(
        jnp.where(edges[:, 1] == source, flow, 0.0)
    )
    return throughput


def residual_path(tails, heads, room, start, nodes, cost=None):
    """The arcs of a path from start with room on every arc: fewest arcs, or, with costs, the cheapest (Bellman–Ford)."""
    arcs = tails.size
    weights = jnp.ones(arcs) if cost is None else cost
    distance = jnp.full(nodes, jnp.inf).at[start].set(0.0)
    parent = jnp.full(nodes, arcs)

    def relax(_, state):
        distance, parent = state
        # d(tail) + cost over every arc with room
        offer = jnp.where(room > 0, distance[tails] + weights, jnp.inf)
        best = jnp.full(nodes, jnp.inf).at[heads].min(offer)
        # the lowest-numbered arc giving the best offer, taken only on a strict improvement
        arc = jnp.full(nodes, arcs).at[heads].min(jnp.where(offer == best[heads], jnp.arange(arcs), arcs))
        better = best < distance
        return jnp.where(better, best, distance), jnp.where(better, arc, parent)

    _, parent = jax.lax.fori_loop(0, nodes, relax, (distance, parent))
    return parent


def path_arcs(parent, tails, start, end, arcs):
    """The arcs on the path the parents give, from end back to start, as a mask."""
    def back(state):
        node, on_path = state
        arc = parent[node]
        return tails[arc], on_path.at[arc].set(True)

    _, on_path = jax.lax.while_loop(
        lambda state: state[0] != start, back, (end, jnp.zeros(arcs, dtype=bool))
    )
    return on_path
```

```rust
fn max_flow(
    edges: ArrayView2<usize>,
    capacity: ArrayView1<f64>,
    source: usize,
    sink: usize,
    nodes: usize,
) -> f64 {
    let count = capacity.len();
    // the residual graph: arc e forwards, arc count + e backwards, both kept by each node
    let mut arcs_at = vec![Vec::new(); nodes];
    for e in 0..count {
        arcs_at[edges[[e, 0]]].push(e);
        arcs_at[edges[[e, 1]]].push(count + e);
    }
    let ends = |arc: usize| {
        if arc < count {
            (edges[[arc, 0]], edges[[arc, 1]])
        } else {
            (edges[[arc - count, 1]], edges[[arc - count, 0]])
        }
    };
    let mut flow = vec![0.0; count];
    // c_e − f_e forwards, f_e backwards
    let room = |flow: &Vec<f64>, arc: usize| {
        if arc < count {
            capacity[arc] - flow[arc]
        } else {
            flow[arc - count]
        }
    };
    loop {
        // P, the path of fewest arcs with room, by breadth-first search
        let mut parent = vec![usize::MAX; nodes];
        let mut queue = VecDeque::from([source]);
        let mut reached = vec![false; nodes];
        reached[source] = true;
        while let Some(node) = queue.pop_front() {
            for &arc in &arcs_at[node] {
                let (_, next) = ends(arc);
                if !reached[next] && room(&flow, arc) > 0.0 {
                    reached[next] = true;
                    parent[next] = arc;
                    queue.push_back(next);
                }
            }
        }
        if !reached[sink] {
            break;
        }
        // δ, the tightest arc of P, then f_e ± δ along it
        let mut path = Vec::new();
        let mut node = sink;
        while node != source {
            path.push(parent[node]);
            node = ends(parent[node]).0;
        }
        let delta = path
            .iter()
            .map(|&arc| room(&flow, arc))
            .fold(f64::INFINITY, f64::min);
        for &arc in &path {
            if arc < count {
                flow[arc] += delta
            } else {
                flow[arc - count] -= delta
            }
        }
    }
    // φ, what leaves the source less what comes back to it
    (0..count)
        .map(|e| {
            if edges[[e, 0]] == source {
                flow[e]
            } else if edges[[e, 1]] == source {
                -flow[e]
            } else {
                0.0
            }
        })
        .sum()
}
```

## Sources

- Edmonds and Karp (1972), Theoretical Improvements in Algorithmic Efficiency for Network Flow Problems, Journal of the ACM 19, 248–264, [doi:10.1145/321694.321699](https://doi.org/10.1145/321694.321699)
