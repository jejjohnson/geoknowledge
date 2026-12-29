# overlap_tracking

Also called: label overlap linking.

Verb: `track`, a kind of `matching`.
Rung: algorithm.
Layer: general.

Give a feature on one frame the label of the feature it overlaps most on the frame before, and a new label when it overlaps none.

## What the name hides

That a feature moves less than its own size between two frames, so it overlaps itself.
What happens when two features merge or one splits: the larger keeps the label and the other ends or starts.
A feature missed on one frame is cut into two tracks.

## In maths

```text
label_t(k) = label_{t−1}(argmax_j |R_t(k) ∩ R_{t−1}(j)|), the lower j on a tie, or a new label when every overlap is empty; new labels numbered in order of k, step by step
```

## Contract

The contract `tracks_from_labels`, shared with [`nearest_centroid_tracking`](nearest_centroid_tracking.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `labels` | (time, {element}) | `1` |
| output | `tracks` | (time, {element}) | `1` |

Settings: `max_gap_steps` = `0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_label_for_the_same_feature` | `well_sampled` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T*N` | illustrative |
| memory | `1.2*(T*N) + 1.99*(E**2)` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at E from 300 to 3000, N from 40000 to 400000, T from 10 to 30 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_label_for_the_same_feature).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (needs well_sampled = True; declared False).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_label_for_the_same_feature).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives same_label_for_the_same_feature).
- `track_ocean_eddies`, clause `link_eddies_in_time`: admitted. It is in the plan selection chose.
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "track", "eddy", "link" and "overlap". xrops has eddy kinetic energy and geoops a feature-detection operator; nothing links features from one frame to the next.

## Other notations

```tex
\rEst{label_t(k)} = \rEst{label_{t-1}(j^{*})}, \ j^{*} = \mathrm{argmax}_j \vert \rEst{R_t(k)} \cap \rEst{R_{t-1}(j)} \vert, \text{ or a new label when every overlap is empty}
\rOut{K_{t,i}} = \rEst{label_t(k)} \text{ for every cell } i \text{ with } \rIn{L_{t,i}} = k > 0, \text{ and } 0 \text{ on the background}, \text{ for regions numbered } 1, \ldots, \rPar{k_{\max}}
```

```numpy
overlap = np.bincount(previous.ravel() * kmax + current.ravel(), minlength=kmax * kmax).reshape(kmax, kmax)
```

```jax
def overlap_tracking(labels: Int[Array, "time element"], *, kmax: int) -> Int[Array, "time element"]:
    regions = kmax + 1

    def step(state, pair):
        previous_track, next_label = state
        previous, current = pair
        # |R_t(k) ∩ R_{t−1}(j)|, every pair at once; the background left out
        overlap = jnp.bincount(current * regions + previous, length=regions * regions).reshape(regions, regions)
        overlap = overlap.at[0].set(0).at[:, 0].set(0)
        best = jnp.argmax(overlap, axis=1)
        matched = jnp.max(overlap, axis=1) > 0
        present = jnp.bincount(current, length=regions) > 0
        # a new label for each present region with no overlap, in order of k
        fresh = present & ~matched & (jnp.arange(regions) > 0)
        new = next_label + jnp.cumsum(fresh) - 1
        track = jnp.where(matched, previous_track[best], jnp.where(fresh, new, 0))
        return (track, next_label + jnp.sum(fresh)), track[current]

    start = (jnp.zeros(regions, dtype=int), 1)
    previous = jnp.concatenate([jnp.zeros_like(labels[:1]), labels[:-1]])
    _, tracks = jax.lax.scan(step, start, (previous, labels))
    return tracks
```

```rust
fn overlap_tracking(labels: ArrayView2<usize>, kmax: usize) -> Array2<usize> {
    let regions = kmax + 1;
    let (mut previous_track, mut next_label) = (vec![0usize; regions], 1usize);
    let mut tracks = Array2::zeros(labels.dim());
    for t in 0..labels.nrows() {
        // |R_t(k) ∩ R_{t−1}(j)|, every pair at once; the background left out
        let mut overlap = vec![vec![0usize; regions]; regions];
        let mut present = vec![false; regions];
        for i in 0..labels.ncols() {
            let k = labels[[t, i]];
            present[k] = true;
            if t > 0 && k > 0 && labels[[t - 1, i]] > 0 {
                overlap[k][labels[[t - 1, i]]] += 1;
            }
        }
        // the best overlap, the lower j on a tie, or a new label in order of k
        let mut track = vec![0usize; regions];
        for k in 1..regions {
            let best = (1..regions).fold(0, |b, j| if overlap[k][j] > overlap[k][b] { j } else { b });
            if overlap[k][best] > 0 {
                track[k] = previous_track[best];
            } else if present[k] {
                track[k] = next_label;
                next_label += 1;
            }
        }
        for i in 0..labels.ncols() {
            tracks[[t, i]] = track[labels[[t, i]]];
        }
        previous_track = track;
    }
    tracks
}
```

## Principles it rests on

- `identity_through_time`: A feature seen at two times is the same feature only if it moved less than the distance to its neighbours, so the time between frames sets what can be tracked.

## Sources

- Chelton, Schlax and Samelson (2011), Prog. Oceanogr. 91, 167–216, [doi:10.1016/j.pocean.2011.01.002](https://doi.org/10.1016/j.pocean.2011.01.002)
