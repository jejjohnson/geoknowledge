# k_means

Taught in: algorithms (chapter 9).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Split points into k groups by moving k centres until each point belongs to its nearest centre.

## What the name hides

The number k, which is given and not found.
The start, which changes the answer.
And the shape it assumes: round groups of similar size in the units of the coordinates, so a variable left unscaled decides the result.

## In maths

```text
min over labels z and centres μ of Σ_i ‖x_i − μ_{z_i}‖²: centres started by k-means++ (each next one a point drawn with chance ∝ its squared distance to the nearest chosen), then Lloyd's steps (each point to its nearest centre, each centre to the mean of its points) until no label changes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({element}, feature) | `{value}` |
| output | `label` | ({element}) | `1` |

Settings: `k` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_centre` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n*k` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: admitted. It is in the plan selection chose.
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: wrong answer (asked for density_connected; it gives nearest_centre).
- `group_facilities_into_networks`, clause `group_by_pipelines`: wrong answer (asked for same_group; it gives nearest_centre).
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: wrong answer (asked for same_group; it gives nearest_centre).
- `which_plumes_are_the_same_leak`, clause `cluster_airborne_plumes`: wrong answer (asked for density_connected; it gives nearest_centre).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`PixelwiseKMeans`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/learn/_src/operators.py#L366) in `packages/geotoolz-ops/src/geoops/learn/_src/operators.py`

How the code differs from this entry:
A wrapper that runs scikit-learn's k-means on the pixels of a GeoArray, each pixel a point in band space.

## Other notations

```tex
\min_{\rOut{\vect{z}}, \rEst{\gvect{\mu}_c}} \sum_i \Vert \rIn{\vect{x}_i} - \rEst{\gvect{\mu}_{z_i}} \Vert^2, \text{ over } \rPar{k} \text{ clusters}
\rOut{z_i} = \mathrm{argmin}_c \Vert \rIn{\vect{x}_i} - \rEst{\gvect{\mu}_c} \Vert, \text{ then } \rEst{\gvect{\mu}_c} = \text{the mean of the } \rIn{\vect{x}_i} \text{ with } \rOut{z_i} = c, \text{ until no } \rOut{z_i} \text{ changes}
```

```scipy
centres, label = cluster.vq.kmeans2(points, k, minit='++', seed=0)
```

```jax
def k_means(
    points: Float[Array, "element feature"],
    *,
    k: int,
    iterations: int = 300,
    key: PRNGKeyArray,
) -> Int[Array, "element"]:
    def squared_gaps(centres):
        return einx.sum(
            "element centre [feature]", (points[:, None] - centres[None]) ** 2
        )

    # k-means++: each next centre drawn with chance ∝ its squared distance to the chosen
    keys = jax.random.split(key, k)
    first = jax.random.randint(keys[0], (), 0, points.shape[0])
    centres = (
        jnp.zeros((k, points.shape[1]), dtype=points.dtype).at[:].set(points[first])
    )

    def choose(c, centres):
        # the squared distance to the nearest of the c centres chosen so far
        chosen = jnp.where(jnp.arange(k) < c, squared_gaps(centres), jnp.inf)
        nearest = einx.min("element [centre]", chosen)
        # when every point already sits on a centre, any point will do
        total = jnp.sum(nearest)
        chance = jnp.where(
            total > 0, nearest / jnp.where(total > 0, total, 1.0), 1.0 / nearest.size
        )
        pick = jax.random.choice(keys[c], points.shape[0], p=chance)
        return centres.at[c].set(points[pick])

    centres = jax.lax.fori_loop(1, k, choose, centres)

    def unsettled(state):
        _, changed, count = state
        return changed & (count < iterations)

    def lloyd(state):
        centres, _, count = state
        # z_i, the nearest centre
        label = jnp.argmin(squared_gaps(centres), axis=-1)
        # μ_c, the mean of its points; a centre with none stays put
        totals = jnp.zeros_like(centres).at[label].add(points)
        sizes = jnp.zeros(k, dtype=points.dtype).at[label].add(1.0)
        moved = jnp.where(
            sizes[:, None] > 0, totals / jnp.maximum(sizes, 1.0)[:, None], centres
        )
        return moved, jnp.any(moved != centres), count + 1

    centres, _, _ = jax.lax.while_loop(unsettled, lloyd, (centres, True, 0))
    label = jnp.argmin(squared_gaps(centres), axis=-1)
    return label
```

```rust
fn k_means(points: ArrayView2<f64>, k: usize, iterations: usize, seed: u64) -> Array1<usize> {
    let mut rng = StdRng::seed_from_u64(seed);
    let gap = |i: usize, centre: ArrayView1<f64>| (&points.row(i) - &centre).mapv(|d| d * d).sum();
    let n = points.nrows();
    // k-means++: each next centre drawn with chance ∝ its squared distance to the chosen
    let mut centres = Array2::<f64>::zeros((k, points.ncols()));
    centres.row_mut(0).assign(&points.row(rng.gen_range(0..n)));
    for c in 1..k {
        let nearest: Vec<f64> = (0..n)
            .map(|i| {
                (0..c)
                    .map(|j| gap(i, centres.row(j)))
                    .fold(f64::INFINITY, f64::min)
            })
            .collect();
        // when every point already sits on a centre, any point will do
        let total: f64 = nearest.iter().sum();
        let pick = if total > 0.0 {
            let mut draw = rng.gen_range(0.0..total);
            nearest
                .iter()
                .position(|&w| {
                    draw -= w;
                    draw < 0.0
                })
                .unwrap_or(n - 1)
        } else {
            rng.gen_range(0..n)
        };
        centres.row_mut(c).assign(&points.row(pick));
    }
    let nearest_centre = |centres: &Array2<f64>, i: usize| {
        (0..k)
            .min_by(|&a, &b| {
                gap(i, centres.row(a))
                    .partial_cmp(&gap(i, centres.row(b)))
                    .unwrap()
            })
            .unwrap()
    };
    for _ in 0..iterations {
        // z_i, the nearest centre
        let label: Vec<usize> = (0..n).map(|i| nearest_centre(&centres, i)).collect();
        // μ_c, the mean of its points; a centre with none stays put
        let mut moved = centres.clone();
        for c in 0..k {
            let members: Vec<usize> = (0..n).filter(|&i| label[i] == c).collect();
            if !members.is_empty() {
                moved.row_mut(c).assign(
                    &(members
                        .iter()
                        .fold(Array1::zeros(points.ncols()), |s, &i| s + &points.row(i))
                        / members.len() as f64),
                );
            }
        }
        let settled = moved == centres;
        centres = moved;
        if settled {
            break;
        }
    }
    (0..n).map(|i| nearest_centre(&centres, i)).collect()
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Lloyd (1982), Least squares quantization in PCM, IEEE Transactions on Information Theory 28, 129–137, [doi:10.1109/TIT.1982.1056489](https://doi.org/10.1109/TIT.1982.1056489)
