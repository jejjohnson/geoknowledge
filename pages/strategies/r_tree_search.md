# r_tree_search

Taught in: databases (chapter 12).

Lives: in memory, at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes.

## What the name hides

That it returns candidates by box, and the exact test on the shapes comes after; a long diagonal shape has a box that matches nearly everything.
Boxes in longitude and latitude break at the antimeridian and at the poles.

## In maths

```text
{ i : box_i ∩ box_q ≠ ∅ }: the boxes packed into an R-tree (sort-tile-recursive: sorted by x into strips, each strip by y, M boxes a node, and so on up), and a node entered only when its bounding box meets the query; the answer as a flag per stored box
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `boxes` | ({stored}, bound) | `{length}` |
| input | `query` | (bound) | `{length}` |
| output | `candidates` | ({stored}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `overlaps_the_query` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives overlaps_the_query).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: unbound (no binding from the clause's nouns to its contract).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: admitted. It is in the plan selection chose.
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives overlaps_the_query).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives overlaps_the_query).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: r-tree, strtree, sindex, spatial index.
An STRtree is built inline in geocatalog's matchup.

## Other notations

```tex
\rOut{f_i} = [\rIn{\vect{b}_i} \cap \rIn{\vect{q}} \neq \emptyset], \text{ boxes meeting when each one's least bound is at most the other's greatest, on both axes}
\text{node } \nu \text{ is entered only when } \rEst{\vect{e}_\nu} \cap \rIn{\vect{q}} \neq \emptyset, \text{ each holding at most } \rPar{M} \text{ entries}
```

```shapely
candidates = shapely.STRtree(geometries).query(box)
```

```sql
SELECT id FROM shapes WHERE geom && ST_MakeEnvelope(:xmin, :ymin, :xmax, :ymax, 4326)
```

```rust
fn r_tree_search(boxes: ArrayView2<f64>, query: ArrayView1<f64>, capacity: usize) -> Array1<bool> {
    assert!(capacity >= 2, "a node must hold at least two entries");
    // no boxes, no tree: nothing meets the query
    if boxes.nrows() == 0 {
        return Array1::from_elem(0, false);
    }
    // boxes meet when each one's least bound is at most the other's greatest, on both axes
    let meets =
        |b: [f64; 4]| b[0] <= query[2] && query[0] <= b[2] && b[1] <= query[3] && query[1] <= b[3];
    let bound = |members: &[[f64; 4]]| {
        members.iter().fold(
            [
                f64::INFINITY,
                f64::INFINITY,
                f64::NEG_INFINITY,
                f64::NEG_INFINITY,
            ],
            |e, b| {
                [
                    e[0].min(b[0]),
                    e[1].min(b[1]),
                    e[2].max(b[2]),
                    e[3].max(b[3]),
                ]
            },
        )
    };
    // one level packed sort-tile-recursive: by x into strips, each strip by y, M a node
    let pack = |entries: Vec<([f64; 4], usize)>| -> Vec<Vec<([f64; 4], usize)>> {
        let nodes = entries.len().div_ceil(capacity);
        let strips = (nodes as f64).sqrt().ceil() as usize;
        let mut entries = entries;
        let centre = |b: &[f64; 4], axis: usize| b[axis] + b[axis + 2];
        entries.sort_by(|a, b| centre(&a.0, 0).partial_cmp(&centre(&b.0, 0)).unwrap());
        entries
            .chunks(strips * capacity)
            .flat_map(|strip| {
                let mut strip = strip.to_vec();
                strip.sort_by(|a, b| centre(&a.0, 1).partial_cmp(&centre(&b.0, 1)).unwrap());
                strip
                    .chunks(capacity)
                    .map(|node| node.to_vec())
                    .collect::<Vec<_>>()
            })
            .collect()
    };
    // the levels, leaves first; an entry is a box with a box index (leaves) or a node index
    let mut levels: Vec<Vec<Vec<([f64; 4], usize)>>> = Vec::new();
    let mut entries: Vec<([f64; 4], usize)> = (0..boxes.nrows())
        .map(|i| {
            (
                [boxes[[i, 0]], boxes[[i, 1]], boxes[[i, 2]], boxes[[i, 3]]],
                i,
            )
        })
        .collect();
    loop {
        let nodes = pack(entries);
        entries = nodes
            .iter()
            .enumerate()
            .map(|(k, node)| (bound(&node.iter().map(|e| e.0).collect::<Vec<_>>()), k))
            .collect();
        let done = nodes.len() <= 1;
        levels.push(nodes);
        if done {
            break;
        }
    }
    // down from the root, entering only the nodes whose bounding box meets the query
    let mut candidates = Array1::from_elem(boxes.nrows(), false);
    let mut stack: Vec<(usize, usize)> = (0..levels.last().unwrap().len())
        .map(|k| (levels.len() - 1, k))
        .collect();
    while let Some((level, k)) = stack.pop() {
        for &(b, child) in &levels[level][k] {
            if meets(b) {
                if level == 0 {
                    candidates[child] = true
                } else {
                    stack.push((level - 1, child))
                }
            }
        }
    }
    candidates
}
```

## Sources

- Guttman (1984), R-trees: a dynamic index structure for spatial searching, Proc. ACM SIGMOD, 47–57, [doi:10.1145/602259.602266](https://doi.org/10.1145/602259.602266)
- Leutenegger, Lopez and Edgington (1997), STR: a simple and efficient algorithm for R-tree packing, Proc. 13th International Conference on Data Engineering, 497–506, [doi:10.1109/ICDE.1997.582015](https://doi.org/10.1109/ICDE.1997.582015)
