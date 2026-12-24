# union_find

Also called: disjoint sets.

Taught in: data structures (chapter 16).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Keep track of which elements belong together as pairs are joined one at a time, and say whether two are in the same group.

## What the name hides

That groups can only merge: there is no way to cut one.
And that the label of a group is whichever member happens to be its root, which means nothing and changes as groups merge.

## In maths

```text
find(a) = find(b) exactly when a and b have been joined: each pair joins the roots of its two ends, the larger root hung under the smaller, so a root is its group's least element; groups numbered in order of their least element
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pairs` | ({pair}, end) | `1` |
| output | `group` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_group` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5*n + 5*M` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: wrong answer (asked for nearest_centre; it gives same_group).
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: wrong answer (asked for density_connected; it gives same_group).
- `group_facilities_into_networks`, clause `group_by_pipelines`: admitted. It is in the plan selection chose.
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: admitted. It is in the plan selection chose.
- `which_plumes_are_the_same_leak`, clause `cluster_airborne_plumes`: wrong answer (asked for density_connected; it gives same_group).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: union find, disjoint set.

## Other notations

```tex
\text{for each } (a, b) \in \rIn{\mathcal{P}} \text{: hang } \max(\rEst{find(a)}, \rEst{find(b)}) \text{ under } \min(\rEst{find(a)}, \rEst{find(b)})
\rOut{g_a} = \text{the number of the group of } a, \text{ groups of the } \rPar{n} \text{ elements counted in order of } \rEst{find(a)}
```

```scipy
count, group = sparse.csgraph.connected_components(graph_of_pairs, directed=False)
```

```jax
def union_find(
    pairs: Int[Array, "pair end"], *, elements: int
) -> Int[Array, "element"]:
    def find(parent, element):
        # follow parents until an element is its own
        return jax.lax.while_loop(
            lambda node: parent[node] != node, lambda node: parent[node], element
        )

    def join(k, parent):
        first, second = find(parent, pairs[k, 0]), find(parent, pairs[k, 1])
        # the larger root hangs under the smaller, so a root is its group's least element
        return parent.at[jnp.maximum(first, second)].set(jnp.minimum(first, second))

    every = jnp.arange(elements)
    # no pairs: every element is its own group
    if pairs.shape[0] == 0:
        return every
    parent = jax.lax.fori_loop(0, pairs.shape[0], join, every)
    root = jax.vmap(lambda element: find(parent, element))(every)
    # groups numbered in order of their least element
    number = jnp.cumsum(root == every) - 1
    group = number[root]
    return group
```

```rust
fn union_find(pairs: ArrayView2<usize>, elements: usize) -> Array1<usize> {
    let mut parent: Vec<usize> = (0..elements).collect();
    fn find(parent: &mut Vec<usize>, mut node: usize) -> usize {
        // follow parents, halving the path on the way
        while parent[node] != node {
            parent[node] = parent[parent[node]];
            node = parent[node];
        }
        node
    }
    for pair in pairs.rows() {
        let (first, second) = (find(&mut parent, pair[0]), find(&mut parent, pair[1]));
        // the larger root hangs under the smaller, so a root is its group's least element
        parent[first.max(second)] = first.min(second);
    }
    // groups numbered in order of their least element
    let mut number = vec![usize::MAX; elements];
    let mut count = 0;
    Array1::from_shape_fn(elements, |element| {
        let root = find(&mut parent, element);
        if number[root] == usize::MAX {
            number[root] = count;
            count += 1;
        }
        number[root]
    })
}
```

## Sources

- Tarjan (1975), Efficiency of a Good But Not Linear Set Union Algorithm, Journal of the ACM 22, 215–225, [doi:10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
