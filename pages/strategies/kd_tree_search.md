# kd_tree_search

Taught in: algorithms (chapter 5).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time.

## What the name hides

That it is fast only in a few dimensions; past about ten, nearly every branch has to be opened.
That distance is straight-line in the coordinates given, so longitude and latitude need projecting first.
And the build, which is paid once and again whenever the points change.

## In maths

```text
j(q) = argmin_j ‖q − p_j‖: the points split at the median along x, then y, in turn; a query descends to its leaf, then backs up, entering the far side of a split only when the split is nearer than the best point so far
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `nearest` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_stored_point` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives nearest_stored_point).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives nearest_stored_point).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives nearest_stored_point).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives nearest_stored_point).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives nearest_stored_point).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives nearest_stored_point).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives nearest_stored_point).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives nearest_stored_point).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives nearest_stored_point).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`nearest_neighbors`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_graph/_neighbors.py#L62) in `src/kernellib/_graph/_neighbors.py`
- [`KNNGraph`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_graph/_neighbors.py#L41) in `src/kernellib/_graph/_neighbors.py`

How the code differs from this entry:
The default backend compares all pairs in blocks; the tree search is scikit-learn's, behind an option.
It finds neighbours among the stored points themselves and takes no separate queries.

## Other notations

```tex
\rOut{j(\vect{q})} = \mathrm{argmin}_j \Vert \rIn{\vect{q}} - \rIn{\vect{p}_j} \Vert
\text{the far side of a split at } s \text{ along axis } a \text{ is entered only when } \vert \rIn{\vect{q}}_a - s \vert < \rEst{\beta}
```

```scipy
distance, nearest = spatial.cKDTree(points).query(queries, k=1)
```

```rust
fn kd_tree_search(points: ArrayView2<f64>, queries: ArrayView2<f64>) -> Array1<usize> {
    // the tree in place: each slice's median along its depth's axis, its halves below it
    fn build(points: ArrayView2<f64>, members: &mut [usize], depth: usize) {
        if members.len() <= 1 {
            return;
        }
        // the split axis cycles through every coordinate
        let axis = depth % points.ncols();
        let middle = members.len() / 2;
        members.select_nth_unstable_by(middle, |&a, &b| {
            points[[a, axis]].partial_cmp(&points[[b, axis]]).unwrap()
        });
        let (lower, upper) = members.split_at_mut(middle);
        build(points, lower, depth + 1);
        build(points, &mut upper[1..], depth + 1);
    }
    fn nearest(
        points: ArrayView2<f64>,
        members: &[usize],
        depth: usize,
        query: ArrayView1<f64>,
        best: &mut (f64, usize),
    ) {
        if members.is_empty() {
            return;
        }
        let axis = depth % points.ncols();
        let middle = members.len() / 2;
        let split = members[middle];
        // ‖q − p_split‖ over every coordinate
        let gap = (&points.row(split) - &query).mapv(|d| d * d).sum().sqrt();
        if gap < best.0 || (gap == best.0 && split < best.1) {
            *best = (gap, split);
        }
        // descend to the query's side, then the far side only when the split is nearer than β
        let offset = query[axis] - points[[split, axis]];
        let (near, far) = if offset < 0.0 {
            (&members[..middle], &members[middle + 1..])
        } else {
            (&members[middle + 1..], &members[..middle])
        };
        nearest(points, near, depth + 1, query, best);
        if offset.abs() <= best.0 {
            nearest(points, far, depth + 1, query, best);
        }
    }
    let mut members: Vec<usize> = (0..points.nrows()).collect();
    build(points, &mut members, 0);
    queries
        .rows()
        .into_iter()
        .map(|query| {
            let mut best = (f64::INFINITY, usize::MAX);
            nearest(points, &members, 0, query, &mut best);
            best.1
        })
        .collect()
}
```

## Sources

- Bentley (1975), Multidimensional binary search trees used for associative searching, Communications of the ACM 18, 509–517, [doi:10.1145/361002.361007](https://doi.org/10.1145/361002.361007)
- Friedman, Bentley and Finkel (1977), An Algorithm for Finding Best Matches in Logarithmic Expected Time, ACM Transactions on Mathematical Software 3, 209–226, [doi:10.1145/355744.355745](https://doi.org/10.1145/355744.355745)
