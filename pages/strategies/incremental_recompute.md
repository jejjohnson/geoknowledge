# incremental_recompute

Taught in: orchestration (chapter 13).

Lives: at rest.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

After a change, rerun only the steps that depend on what changed, and reuse everything else.

## What the name hides

That every dependency is declared.
A step that reads a file or a setting it did not declare is not rerun when that changes, and its old output is kept as current.

## In maths

```text
stale = the changed nodes and every node a path leads to from one of them, each edge (u, v) a step v that reads u's output; grown one edge at a time until nothing more is reached
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depends_on` | ({edge}, end) | `1` |
| input | `changed` | ({node}) | `1` |
| output | `stale` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `downstream_of_a_change` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives downstream_of_a_change).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives downstream_of_a_change).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives downstream_of_a_change).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives downstream_of_a_change).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives downstream_of_a_change).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: incremental, stale, invalidate.
The repository uses DVC for this, outside the stack.

## Other notations

```tex
\rOut{s_v} = \rIn{c_v} \vee [\text{a path in } \rIn{E} \text{ leads to } v \text{ from a node } u \text{ with } \rIn{c_u}]
```

```networkx
stale = nx.descendants(graph, changed) | {changed}
```

```dvc
dvc repro
```

```jax
def incremental_recompute(depends_on: Int[Array, "edge end"], changed: Bool[Array, "node"]) -> Bool[Array, "node"]:
    def spread(state):
        stale, _ = state
        # a node is stale when a node it reads is
        reached = jnp.zeros_like(stale).at[depends_on[:, 1]].max(stale[depends_on[:, 0]])
        grown = stale | reached
        return grown, jnp.any(grown != stale)

    # grown one edge at a time until nothing more is reached
    stale, _ = jax.lax.while_loop(lambda state: state[1], spread, (changed, jnp.array(True)))
    return stale
```

```rust
fn incremental_recompute(depends_on: ArrayView2<usize>, changed: ArrayView1<bool>) -> Array1<bool> {
    let mut out: Vec<Vec<usize>> = vec![Vec::new(); changed.len()];
    for edge in depends_on.rows() {
        out[edge[0]].push(edge[1]);
    }
    // the changed nodes, then every node a path leads to from one of them
    let mut stale = changed.to_owned();
    let mut queue: VecDeque<usize> = (0..changed.len()).filter(|&v| changed[v]).collect();
    while let Some(u) = queue.pop_front() {
        for &v in &out[u] {
            if !stale[v] {
                stale[v] = true;
                queue.push_back(v);
            }
        }
    }
    stale
}
```

## Sources

- Feldman (1979), Make: a program for maintaining computer programs, Software: Practice and Experience 9, 255–265, [doi:10.1002/spe.4380090402](https://doi.org/10.1002/spe.4380090402)
- Mokhov, Mitchell and Peyton Jones (2018), Build systems à la carte, Proceedings of the ACM on Programming Languages 2, 1–29, [doi:10.1145/3236774](https://doi.org/10.1145/3236774)
