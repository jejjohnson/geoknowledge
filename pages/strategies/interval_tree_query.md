# interval_tree_query

Taught in: data structures (chapter 13).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find every stored interval that overlaps a given one, without checking them all.

## What the name hides

Whether the ends are included, which decides if two intervals that only touch overlap.
And that the saving comes from the answer being small: a query that overlaps most intervals costs as much as a scan.

## In maths

```text
overlapping_{j,i} = [a_i ≤ q_j ≤ b_i]: a centred tree, each node holding the intervals across its centre (sorted by start and by end) and the rest split left and right of it; a query reads the node's intervals from the side it lies on until one misses, then goes down that side
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | ({element}) | `{time}` |
| input | `end` | ({element}) | `{time}` |
| input | `queries` | ({query}) | `{time}` |
| output | `overlapping` | ({query}, {element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `overlaps_the_query` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives overlaps_the_query).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: admitted. It is in the plan selection chose.
- `find_scenes_over_site`, clause `keep_scenes_over_site`: unbound (no binding from the clause's nouns to its contract).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives overlaps_the_query).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives overlaps_the_query).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: interval, overlaps.

## Other notations

```tex
\rOut{O_{j,i}} = [\rIn{a_i} \leq \rIn{q_j} \leq \rIn{b_i}]
\text{node } \nu \text{ holds the intervals with } \rIn{a_i} \leq \rEst{c_\nu} \leq \rIn{b_i}; \text{ for } \rIn{q_j} < \rEst{c_\nu} \text{ it reads them by start, else by end, then goes down that side}
```

```pandas
pd.IntervalIndex.from_arrays(start, end, closed='both').overlaps(pd.Interval(lo, hi, closed='both'))
```

```rust
fn interval_tree_query(
    start: ArrayView1<f64>,
    end: ArrayView1<f64>,
    queries: ArrayView1<f64>,
) -> Array2<bool> {
    struct Node {
        centre: f64,
        // the intervals across the centre, by start and by end (latest first)
        by_start: Vec<usize>,
        by_end: Vec<usize>,
        left: Option<Box<Node>>,
        right: Option<Box<Node>>,
    }
    fn build(
        members: Vec<usize>,
        start: ArrayView1<f64>,
        end: ArrayView1<f64>,
    ) -> Option<Box<Node>> {
        if members.is_empty() {
            return None;
        }
        // c, the median of the intervals' ends
        let mut ends: Vec<f64> = members.iter().flat_map(|&i| [start[i], end[i]]).collect();
        ends.sort_by(|a, b| a.partial_cmp(b).unwrap());
        let centre = ends[ends.len() / 2];
        let (mut across, mut left, mut right) = (Vec::new(), Vec::new(), Vec::new());
        for i in members {
            if end[i] < centre {
                left.push(i)
            } else if start[i] > centre {
                right.push(i)
            } else {
                across.push(i)
            }
        }
        let mut by_start = across.clone();
        by_start.sort_by(|&a, &b| start[a].partial_cmp(&start[b]).unwrap());
        let mut by_end = across;
        by_end.sort_by(|&a, &b| end[b].partial_cmp(&end[a]).unwrap());
        Some(Box::new(Node {
            centre,
            by_start,
            by_end,
            left: build(left, start, end),
            right: build(right, start, end),
        }))
    }
    let root = build((0..start.len()).collect(), start, end);
    let mut overlapping = Array2::from_elem((queries.len(), start.len()), false);
    for (j, &query) in queries.iter().enumerate() {
        let mut node = root.as_deref();
        while let Some(here) = node {
            // read the node's intervals from the query's side until one misses, then go down it
            if query < here.centre {
                here.by_start
                    .iter()
                    .take_while(|&&i| start[i] <= query)
                    .for_each(|&i| overlapping[[j, i]] = true);
                node = here.left.as_deref();
            } else {
                here.by_end
                    .iter()
                    .take_while(|&&i| end[i] >= query)
                    .for_each(|&i| overlapping[[j, i]] = true);
                node = here.right.as_deref();
            }
        }
    }
    overlapping
}
```

## Sources

- de Berg et al. (2008), Computational Geometry: Algorithms and Applications, 3rd ed., Springer, [doi:10.1007/978-3-540-77974-2](https://doi.org/10.1007/978-3-540-77974-2)
