# density_clustering

Also called: DBSCAN.

Taught in: algorithms (chapter 9).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Group the points that lie in crowded regions, and leave the points in sparse regions without a label.

## What the name hides

Two numbers, the radius and how many neighbours make a crowd, which together define what a cluster is.
One radius for the whole set, so groups of different density cannot both be found.
A point on a border goes to whichever group reaches it first.

## In maths

```text
x_i is a core point when |{ j : ‖x_i − x_j‖ ≤ ε }| ≥ m (itself counted); a cluster is a set of core points joined through neighbours, with every point within ε of one; clusters numbered by their first core point, noise −1, and a border point near two clusters joins the earlier
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({element}, coord) | `{length}` |
| output | `label` | ({element}) | `1` |

Settings: `radius` = `500.0`, `min_neighbours` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `density_connected` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `4*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `same_leak_from_position_v1` | real truth | density_clustering | skill 0.66 (baseline), 0.66 (crowded_places), 0.74 (sparse_places), -2.54 (radius_of_a_satellite), -1.01 (five_plumes_make_a_source), 0.72 (later_flights) | `evidence/geobench/same_leak_from_position_v1.json` |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: wrong answer (asked for nearest_centre; it gives density_connected).
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: admitted. It is in the plan selection chose.
- `group_facilities_into_networks`, clause `group_by_pipelines`: wrong answer (asked for same_group; it gives density_connected).
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: wrong answer (asked for same_group; it gives density_connected).
- `which_plumes_are_the_same_leak`, clause `cluster_airborne_plumes`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dbscan, density based.
Geoproducts reads Carbon Mapper sources that were clustered this way, and does not cluster.

## Other notations

```tex
\rEst{K} = \{ i : \vert \{ j : \Vert \rIn{\vect{x}_i} - \rIn{\vect{x}_j} \Vert \leq \rPar{\varepsilon} \} \vert \geq \rPar{m} \}
\rOut{z_i} = \text{the cluster of the core points joined to } i \text{ through neighbours within } \rPar{\varepsilon}, \text{ numbered by their first point; } -1 \text{ for a point near none of } \rEst{K}
```

```sklearn
label = DBSCAN(eps=radius, min_samples=min_neighbours).fit_predict(points)
```

```jax
def density_clustering(
    points: Float[Array, "element coord"], *, radius: float, min_neighbours: int
) -> Int[Array, "element"]:
    n = points.shape[0]
    # j is a neighbour of i when ‖x_i − x_j‖ ≤ ε, i itself included
    squared = einx.sum("a b [coord]", (points[:, None] - points[None]) ** 2)
    near = squared <= radius**2
    # K, the core points
    core = einx.sum("a [b]", near) >= min_neighbours
    linked = near & core[:, None] & core[None, :]
    # each core point takes the smallest number among the core points joined to it
    root = jnp.where(core, jnp.arange(n), n)

    def spread(state):
        root, _ = state
        joined = einx.min("a [b]", jnp.where(linked, root[None, :], n))
        smaller = jnp.minimum(root, joined)
        return smaller, jnp.any(smaller != root)

    root, _ = jax.lax.while_loop(lambda state: state[1], spread, (root, True))
    # a border point joins the earliest cluster among its core neighbours
    border = einx.min("a [b]", jnp.where(near & core[None, :], root[None, :], n))
    root = jnp.where(core, root, border)
    # clusters numbered by their first core point; −1 for noise
    first = core & (root == jnp.arange(n))
    number = jnp.cumsum(first) - 1
    label = jnp.where(root < n, number[jnp.minimum(root, n - 1)], -1)
    return label
```

```rust
fn density_clustering(
    points: ArrayView2<f64>,
    radius: f64,
    min_neighbours: usize,
) -> Array1<isize> {
    let n = points.nrows();
    // j is a neighbour of i when ‖x_i − x_j‖ ≤ ε, i itself included
    let neighbours: Vec<Vec<usize>> = (0..n)
        .map(|i| {
            (0..n)
                .filter(|&j| {
                    (&points.row(i) - &points.row(j)).mapv(|d| d * d).sum() <= radius * radius
                })
                .collect()
        })
        .collect();
    // K, the core points
    let core: Vec<bool> = neighbours
        .iter()
        .map(|list| list.len() >= min_neighbours)
        .collect();
    let mut label = Array1::from_elem(n, -1isize);
    let mut cluster = 0;
    // clusters numbered by their first core point; each grown through its core points
    for start in 0..n {
        if !core[start] || label[start] >= 0 {
            continue;
        }
        label[start] = cluster;
        let mut queue = VecDeque::from([start]);
        while let Some(i) = queue.pop_front() {
            for &j in &neighbours[i] {
                // a border point keeps the earliest cluster that reached it
                if label[j] < 0 {
                    label[j] = cluster;
                    if core[j] {
                        queue.push_back(j);
                    }
                }
            }
        }
        cluster += 1;
    }
    label
}
```

## Sources

- Ester et al. (1996), Proc. KDD-96, 226–231
