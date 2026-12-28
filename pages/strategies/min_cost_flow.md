# min_cost_flow

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `flow`.
Rung: algorithm.
Layer: general.

Send a required amount through a network at the least total cost, within the capacity of each edge.

## What the name hides

That the cost of an edge is proportional to what flows on it.
A fixed cost for using an edge, or a cost that falls with volume, makes it a much harder problem.

## In maths

```text
min Σ_e c_e f_e with 0 ≤ f_e ≤ u_e and, at every node, flow out − flow in = b_v: from a super source feeding every supply and a super sink draining every demand, send flow along the cheapest path with room (Bellman–Ford, backward arcs at −c_e) until all supply is sent; the supply must balance and no cost be negative, and the network must carry it, or it is an error
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `capacity` | ({edge}) | `{rate}` |
| input | `unit_cost` | ({edge}) | `{cost}` |
| input | `supply` | ({node}) | `{rate}` |
| output | `flow` | ({edge}) | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_total_cost` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*N*20` | illustrative |
| memory | `4*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `plan_tomorrows_tasking`, clause `assign_slots_to_sites`: admitted. It is in the plan selection chose.
- `send_gliders_to_eddies`, clause `assign_gliders_to_eddies`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: min cost flow, transport plan, optimal transport.

## Other notations

```tex
\rEst{P} = \text{the cheapest path over } \rIn{\mathcal{E}} \text{ from the super source to the super sink with room, costs } \rIn{c_e} \text{ forwards and } -\rIn{c_e} \text{ backwards}
\rEst{\delta} = \min_{\text{arcs of } \rEst{P}} \text{room, with } \rIn{u_e} - \rOut{f_e} \text{ forwards, } \rOut{f_e} \text{ backwards, and the } \rIn{b_v} \text{ left at the ends}
\rOut{f_e} \leftarrow \rOut{f_e} \pm \rEst{\delta} \text{ along } \rEst{P}, \text{ until every supply is sent: } \min \sum_e \rIn{c_e} \rOut{f_e}
```

```networkx
flow = nx.min_cost_flow(graph)
```

```jax
def min_cost_flow(
    edges: Int[Array, "edge end"],
    capacity: Float[Array, "edge"],
    unit_cost: Float[Array, "edge"],
    supply: Float[Array, "node"],
) -> Float[Array, "edge"]:
    nodes, count = supply.size, capacity.size
    # the supply must balance, and no cost may be negative: a negative cycle would
    # pay to circulate, which paths from the source never find
    scale = jnp.sum(jnp.abs(supply))
    imbalance = jnp.abs(jnp.sum(supply)) > 1e-9 * scale
    supply = eqx.error_if(supply, imbalance, "supply and demand do not balance")
    supply = eqx.error_if(supply, jnp.any(unit_cost < 0), "a unit cost is negative")
    # a super source n feeds each supply, a super sink n + 1 drains each demand
    source, sink = nodes, nodes + 1
    every = jnp.arange(nodes)
    tails = jnp.concatenate([edges[:, 0], jnp.full(nodes, source), every])
    heads = jnp.concatenate([edges[:, 1], every, jnp.full(nodes, sink)])
    limits = jnp.concatenate(
        [capacity, jnp.maximum(supply, 0.0), jnp.maximum(-supply, 0.0)]
    )
    costs = jnp.concatenate([unit_cost, jnp.zeros(2 * nodes)])
    # the residual graph: each arc forwards at c_e, then backwards at −c_e
    arc_tails = jnp.concatenate([tails, heads])
    arc_heads = jnp.concatenate([heads, tails])
    arc_costs = jnp.concatenate([costs, -costs])
    arcs = arc_tails.size

    def room(flow):
        return jnp.concatenate([limits - flow, flow])

    def cheapest(flow):
        return residual_path(
            arc_tails, arc_heads, room(flow), source, nodes + 2, arc_costs
        )

    def reachable(state):
        _, parent = state
        return parent[sink] < arcs

    def augment(state):
        flow, parent = state
        # P, the cheapest path with room, and δ, its tightest arc
        on_path = path_arcs(parent, arc_tails, source, sink, arcs)
        delta = jnp.min(jnp.where(on_path, room(flow), jnp.inf))
        # f_e ± δ along P
        half = arcs // 2
        flow = flow + delta * (on_path[:half].astype(flow.dtype) - on_path[half:])
        return flow, cheapest(flow)

    flow = jnp.zeros_like(limits)
    flow, _ = jax.lax.while_loop(reachable, augment, (flow, cheapest(flow)))
    # every supply sent, or the network cannot carry it
    unsent = jnp.sum(jnp.maximum(supply, 0.0)) - jnp.sum(flow[count : count + nodes])
    flow = eqx.error_if(
        flow,
        unsent > 1e-9 * jnp.sum(jnp.abs(supply)),
        "the network cannot carry the supply",
    )
    return flow[:count]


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
        arc = (
            jnp.full(nodes, arcs)
            .at[heads]
            .min(jnp.where(offer == best[heads], jnp.arange(arcs), arcs))
        )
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
fn min_cost_flow(
    edges: ArrayView2<usize>,
    capacity: ArrayView1<f64>,
    unit_cost: ArrayView1<f64>,
    supply: ArrayView1<f64>,
) -> Array1<f64> {
    let (nodes, count) = (supply.len(), capacity.len());
    // the supply must balance, and no cost may be negative: a negative cycle would
    // pay to circulate, which paths from the source never find
    let scale: f64 = supply.iter().map(|b| b.abs()).sum();
    assert!(
        supply.sum().abs() <= 1e-9 * scale,
        "supply and demand do not balance"
    );
    assert!(
        unit_cost.iter().all(|&c| c >= 0.0),
        "a unit cost is negative"
    );
    // a super source n feeds each supply, a super sink n + 1 drains each demand
    let (source, sink) = (nodes, nodes + 1);
    let mut arcs: Vec<(usize, usize, f64, f64)> = (0..count)
        .map(|e| (edges[[e, 0]], edges[[e, 1]], capacity[e], unit_cost[e]))
        .collect();
    arcs.extend((0..nodes).map(|v| (source, v, supply[v].max(0.0), 0.0)));
    arcs.extend((0..nodes).map(|v| (v, sink, (-supply[v]).max(0.0), 0.0)));
    let half = arcs.len();
    let mut flow = vec![0.0; half];
    // the residual graph: arc a forwards at c_e, arc half + a backwards at −c_e
    let arc = |a: usize| {
        if a < half {
            (arcs[a].0, arcs[a].1, arcs[a].3)
        } else {
            (arcs[a - half].1, arcs[a - half].0, -arcs[a - half].3)
        }
    };
    let room = |flow: &Vec<f64>, a: usize| {
        if a < half {
            arcs[a].2 - flow[a]
        } else {
            flow[a - half]
        }
    };
    loop {
        // P, the cheapest path with room, by Bellman–Ford
        let mut distance = vec![f64::INFINITY; nodes + 2];
        let mut parent = vec![usize::MAX; nodes + 2];
        distance[source] = 0.0;
        for _ in 0..nodes + 2 {
            let mut changed = false;
            for a in 0..2 * half {
                let (tail, head, cost) = arc(a);
                if room(&flow, a) > 0.0 && distance[tail] + cost < distance[head] {
                    distance[head] = distance[tail] + cost;
                    parent[head] = a;
                    changed = true;
                }
            }
            if !changed {
                break;
            }
        }
        if distance[sink].is_infinite() {
            break;
        }
        // δ, the tightest arc of P, then f_e ± δ along it
        let mut path = Vec::new();
        let mut node = sink;
        while node != source {
            path.push(parent[node]);
            node = arc(parent[node]).0;
        }
        let delta = path
            .iter()
            .map(|&a| room(&flow, a))
            .fold(f64::INFINITY, f64::min);
        for &a in &path {
            if a < half {
                flow[a] += delta
            } else {
                flow[a - half] -= delta
            }
        }
    }
    // every supply sent, or the network cannot carry it
    let unsent: f64 = (0..nodes)
        .map(|v| supply[v].max(0.0) - flow[count + v])
        .sum();
    assert!(
        unsent <= 1e-9 * supply.iter().map(|b| b.abs()).sum::<f64>(),
        "the network cannot carry the supply"
    );
    Array1::from(flow[..count].to_vec())
}
```

## Sources

- Edmonds and Karp (1972), Theoretical Improvements in Algorithmic Efficiency for Network Flow Problems, Journal of the ACM 19, 248–264, [doi:10.1145/321694.321699](https://doi.org/10.1145/321694.321699)
