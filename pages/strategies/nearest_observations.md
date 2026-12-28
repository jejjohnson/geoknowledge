# nearest_observations

Taught in: algorithms (chapter 5).

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

The few points of a set that lie closest to a given location.

## What the name hides

Which distance is used.
On longitude and latitude a distance in degrees is not a distance on the Earth, and away from the equator the nearest points in degrees are not the nearest in kilometres.

## In maths

```text
𝒦 = the N_nb indices j whose points sⱼ are nearest the target s₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| input | `target` | (coord) | `{length}` |
| output | `indices` | (neighbour) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`local_optimal_interpolation`](local_optimal_interpolation.md), [`nearest_neighbour_match`](nearest_neighbour_match.md), [`upwind_weighted_match`](upwind_weighted_match.md).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`nearest_neighbors`](https://github.com/jejjohnson/kernellib/blob/738e6f34b60c9aeff260b1b9c195c10cf1507193/src/kernellib/_graph/_neighbors.py#L62) in `src/kernellib/_graph/_neighbors.py`

How the code differs from this entry:
The code finds the neighbours of every point of a set among the same set, to build a graph.
The entry asks for the neighbours of another location, a grid cell, among the observations. geoops also builds a KDTree over pixel centres for co-registration.

## Other notations

```tex
\rOut{\mathcal{K}} = \op{argmin}_{K \subseteq \{1, \ldots, N_{\Omega_y}\}, \vert K \vert = N_\text{nb}} \sum_{j \in K} \Vert \rIn{\vect{s}_j} - \rIn{\vect{s}_0} \Vert_2
```

```scipy
KDTree(locations).query(target, k=count)[1]
```

```jax
def nearest_observations(
    locations: Float[Array, "obs coord"], target: Float[Array, "coord"], *, count: int
) -> Int[Array, "neighbour"]:
    # ‖sⱼ − s₀‖ for every point
    offset = einx.subtract("obs coord, coord -> obs coord", locations, target)
    distance = jnp.sqrt(einx.sum("obs [coord]", offset**2))
    # 𝒦: the N_nb smallest distances, nearest first
    _, indices = jax.lax.top_k(-distance, count)
    return indices
```

```rust
fn nearest_observations(
    locations: ArrayView2<f64>,
    target: ArrayView1<f64>,
    count: usize,
) -> Array1<i64> {
    // ‖sⱼ − s₀‖ for every point
    let distance: Vec<f64> = locations
        .rows()
        .into_iter()
        .map(|row| (&row - &target).mapv(|d| d * d).sum().sqrt())
        .collect();
    // 𝒦: the N_nb smallest distances, nearest first
    let mut order: Vec<usize> = (0..distance.len()).collect();
    order.sort_by(|&a, &b| distance[a].partial_cmp(&distance[b]).unwrap());
    order.into_iter().take(count).map(|j| j as i64).collect()
}
```

## Sources

- Friedman, Bentley and Finkel (1977), An Algorithm for Finding Best Matches in Logarithmic Expected Time, ACM Transactions on Mathematical Software 3, 209–226, [doi:10.1145/355744.355745](https://doi.org/10.1145/355744.355745)
