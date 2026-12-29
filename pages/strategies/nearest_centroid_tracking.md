# nearest_centroid_tracking

Also called: centroid linking.

Verb: `track`, a kind of `matching`.
Rung: algorithm.
Layer: general.

Give a feature on one frame the label of the nearest feature on the frame before, within a search radius, and a new label otherwise.

## What the name hides

The search radius, which must be larger than how far a feature moves between frames and smaller than the distance between neighbours; between the two there may be no room.
Features of different size and sign are matched only if a rule says they cannot be.

## In maths

```text
label_t(k) = label_{t−1}(argmin_j ‖c_t(k) − c_{t−1}(j)‖) if that distance < ρ, else a new label; c_t(k) the centroid of region k's cells; new labels numbered in order of k, step by step
```

## Contract

The contract `tracks_from_labels`, shared with [`overlap_tracking`](overlap_tracking.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `labels` | (time, {element}) | `1` |
| output | `tracks` | (time, {element}) | `1` |

Settings: `search_radius_km` = `150.0`, `same_sign_only` = `True`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_label_for_the_same_feature` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `7.2*(T*N) + 47.3*(T*E*log2(E))` | measured, `scipy` notation, in `geobench/costs/third_batch.json`, timed at E from 300 to 3000, N from 40000 to 1e+06, T from 10 to 30 |
| memory | `1.5*(T*N)` | measured, `scipy` notation, in `geobench/costs/third_batch.json`, timed at N from 40000 to 1e+06, T from 10 to 30 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_label_for_the_same_feature).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `follow_flooded_areas`, clause `link_flooded_areas`: admitted. It is in the plan selection chose.
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_label_for_the_same_feature).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives same_label_for_the_same_feature).
- `track_ocean_eddies`, clause `link_eddies_in_time`: admitted. A feasible plan uses it, but a faster one was chosen.
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).

## In GeoStack

Searched for and not found.
Searched: The same search as for overlap tracking, plus "centroid"; nothing links features between frames.

## Other notations

```tex
\rEst{label_t(k)} = \rEst{label_{t-1}(j^{*})}, \ j^{*} = \mathrm{argmin}_j \Vert \rEst{c_t(k)} - \rEst{c_{t-1}(j)} \Vert, \text{ when that is less than } \rPar{\rho}; \text{ else a new label}
\rOut{K_{t,i}} = \rEst{label_t(k)} \text{ for every cell } i \text{ with } \rIn{L_{t,i}} = k > 0, \text{ and } 0 \text{ on the background}, \text{ for regions numbered } 1, \ldots, \rPar{k_{\max}}
```

```scipy
centroids = np.stack([np.bincount(labels, weights=positions[:, axis]) for axis in range(positions.shape[1])], axis=1) / np.bincount(labels)[:, None]
distance, nearest = cKDTree(previous_centroids).query(centroids, distance_upper_bound=radius)
```

```jax
def nearest_centroid_tracking(
    labels: Int[Array, "time element"], *, positions: Float[Array, "element coord"], radius: float, kmax: int
) -> Int[Array, "time element"]:
    regions = kmax + 1

    def centroids(current):
        # c_t(k), the mean position of each region's cells
        count = jnp.bincount(current, length=regions)
        total = jax.vmap(lambda axis: jnp.bincount(current, weights=axis, length=regions), 1, 1)(positions)
        return total / jnp.maximum(count, 1)[:, None], (count > 0) & (jnp.arange(regions) > 0)

    def step(state, current):
        previous_track, previous_centre, previous_present, next_label = state
        centre, present = centroids(current)
        # ‖c_t(k) − c_{t−1}(j)‖, absent regions out of reach
        distance = jnp.sqrt(einx.sum("k j [coord]", (centre[:, None] - previous_centre[None]) ** 2))
        distance = jnp.where(previous_present[None, :], distance, jnp.inf)
        best = jnp.argmin(distance, axis=1)
        matched = present & (jnp.min(distance, axis=1) < radius)
        # a new label for each present region with nothing near, in order of k
        fresh = present & ~matched
        new = next_label + jnp.cumsum(fresh) - 1
        track = jnp.where(matched, previous_track[best], jnp.where(fresh, new, 0))
        return (track, centre, present, next_label + jnp.sum(fresh)), track[current]

    zeros = jnp.zeros((regions, positions.shape[1]), dtype=positions.dtype)
    start = (jnp.zeros(regions, dtype=int), zeros, jnp.zeros(regions, dtype=bool), 1)
    _, tracks = jax.lax.scan(step, start, labels)
    return tracks
```

```rust
fn nearest_centroid_tracking(labels: ArrayView2<usize>, positions: ArrayView2<f64>, radius: f64, kmax: usize) -> Array2<usize> {
    let regions = kmax + 1;
    let (mut previous_track, mut previous_centre, mut next_label) = (vec![0usize; regions], vec![None; regions], 1usize);
    let mut tracks = Array2::zeros(labels.dim());
    for t in 0..labels.nrows() {
        // c_t(k), the mean position of each region's cells
        let mut sums = vec![(0.0, 0.0, 0usize); regions];
        for i in 0..labels.ncols() {
            let s = &mut sums[labels[[t, i]]];
            *s = (s.0 + positions[[i, 0]], s.1 + positions[[i, 1]], s.2 + 1);
        }
        let centre: Vec<Option<(f64, f64)>> =
            sums.iter().enumerate().map(|(k, s)| (k > 0 && s.2 > 0).then(|| (s.0 / s.2 as f64, s.1 / s.2 as f64))).collect();
        let mut track = vec![0usize; regions];
        for k in 1..regions {
            let Some((x, y)) = centre[k] else { continue };
            // the nearest centroid of the step before, the lower j on a tie
            let nearest = (1..regions)
                .filter_map(|j| previous_centre[j].map(|(px, py): (f64, f64)| (((x - px).powi(2) + (y - py).powi(2)).sqrt(), j)))
                .fold(None, |best: Option<(f64, usize)>, (d, j)| match best { Some((bd, _)) if bd <= d => best, _ => Some((d, j)) });
            track[k] = match nearest {
                Some((d, j)) if d < radius => previous_track[j],
                _ => { next_label += 1; next_label - 1 }
            };
        }
        for i in 0..labels.ncols() {
            tracks[[t, i]] = track[labels[[t, i]]];
        }
        previous_track = track;
        previous_centre = centre;
    }
    tracks
}
```

## Principles it rests on

- `identity_through_time`: A feature seen at two times is the same feature only if it moved less than the distance to its neighbours, so the time between frames sets what can be tracked.

## Sources

- Crocker and Grier (1996), Methods of Digital Video Microscopy for Colloidal Studies, Journal of Colloid and Interface Science 179, 298–310, [doi:10.1006/jcis.1996.0217](https://doi.org/10.1006/jcis.1996.0217)
