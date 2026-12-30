# ball_tree_radius_query

Also called: tree radius query, KD-tree ball query.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Build a tree that splits the stored points into nested regions, then for each query visit only the regions that reach within the radius.

## What the name hides

A tree built once for many queries: for a few queries a scan is cheaper.
The depth adapts to how the points crowd, which is why it does not care whether they are evenly spread, and a ball on a sphere needs a metric on the sphere, not on degrees.

## In maths

```text
N(q) = { i : ‖x_i − q‖ ≤ r }: the points split in two along their widest coordinate until a leaf holds at most L, each node a ball (centre c, radius R) round its points; a query enters a node only when ‖q − c‖ − R ≤ r. Each answer row lists its points in order of index, −1 after them
```

## Contract

The contract `neighbours_of_query_points`, shared with [`grid_index_search`](grid_index_search.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `neighbours` | ({query}, {candidate}) | `1` |

Settings: `radius_m` = `5000.0`, `leaf_size` = `40`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `within_radius` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `62.4*(m*log2(n))` | measured, `sklearn` notation, in `geobench/costs/fourth_batch.json`, timed at m from 30000 to 300000, n from 2000 to 200000 |
| memory | `20*m` | measured, `sklearn` notation, in `geobench/costs/fourth_batch.json`, timed at m from 30000 to 300000 |
| accuracy | `0.0` | derived: the tree skips only balls that lie wholly outside the radius; every point in a ball it opens is tested in full, so the answer is the one an exhaustive search gives |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives within_radius).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: admitted. A feasible plan uses it, but a faster one was chosen.
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: admitted. It is in the plan selection chose.
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives within_radius).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives within_radius).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives within_radius).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`_build_tree`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/interpolate/_src/spatial.py#L17) in `packages/xrtoolz-ops/src/xrops/interpolate/_src/spatial.py`

How the code differs from this entry:
A private helper that builds scikit-learn's ball tree (haversine) or KD-tree for nearest-neighbour interpolation; no radius query is offered as a function of its own.

## Other notations

```tex
\rOut{N(\vect{q})} = \{ i : \Vert \rIn{\vect{x}_i} - \rIn{\vect{q}} \Vert \leq \rPar{r} \}, \text{ at most } \rPar{C} \text{ of them}
\text{node } \nu \text{ is entered only when } \Vert \rIn{\vect{q}} - \rEst{\vect{c}_\nu} \Vert - \rEst{R_\nu} \leq \rPar{r}, \text{ its leaves holding at most } \rPar{L} \text{ points}
```

```sklearn
neighbours = BallTree(points).query_radius(queries, r=radius)
```

```rust
fn ball_tree_radius_query(
    points: ArrayView2<f64>,
    queries: ArrayView2<f64>,
    radius: f64,
    leaf_size: usize,
    capacity: usize,
) -> Array2<isize> {
    let root = build_ball(points, (0..points.nrows()).collect(), leaf_size);
    let mut neighbours = Array2::from_elem((queries.nrows(), capacity), -1);
    for (row, query) in queries.rows().into_iter().enumerate() {
        let distance = |a: ArrayView1<f64>| (&a - &query).mapv(|d| d * d).sum().sqrt();
        let mut found: Vec<usize> = Vec::new();
        let mut stack = vec![&root];
        while let Some(node) = stack.pop() {
            // enter a node only when ‖q − c‖ − R ≤ r
            if distance(node.centre.view()) - node.radius > radius {
                continue;
            }
            match &node.children {
                Some((left, right)) => stack.extend([left.as_ref(), right.as_ref()]),
                None => found.extend(
                    node.points
                        .iter()
                        .filter(|&&i| distance(points.row(i)) <= radius),
                ),
            }
        }
        // the row's points in order of index, −1 after them
        found.sort_unstable();
        assert!(
            found.len() <= capacity,
            "more neighbours than the room for them"
        );
        for (slot, &i) in found.iter().enumerate() {
            neighbours[[row, slot]] = i as isize;
        }
    }
    neighbours
}

struct Ball {
    centre: Array1<f64>,
    radius: f64,
    // the points of a leaf, or its two children
    points: Vec<usize>,
    children: Option<(Box<Ball>, Box<Ball>)>,
}

fn build_ball(points: ArrayView2<f64>, mut members: Vec<usize>, leaf_size: usize) -> Ball {
    let count = members.len() as f64;
    // c, the mean of the node's points, and R, the farthest of them from it
    let centre = members
        .iter()
        .fold(Array1::zeros(points.ncols()), |sum, &i| {
            sum + &points.row(i)
        })
        / count;
    let gap = |i: usize| (&points.row(i) - &centre).mapv(|d| d * d).sum().sqrt();
    let radius = members.iter().map(|&i| gap(i)).fold(0.0, f64::max);
    if members.len() <= leaf_size {
        return Ball {
            centre,
            radius,
            points: members,
            children: None,
        };
    }
    // split at the median of the widest coordinate
    let spread = |d: usize| {
        let values = members.iter().map(|&i| points[[i, d]]);
        values.clone().fold(f64::MIN, f64::max) - values.fold(f64::MAX, f64::min)
    };
    let axis = (0..points.ncols())
        .max_by(|&a, &b| spread(a).partial_cmp(&spread(b)).unwrap())
        .unwrap();
    members.sort_by(|&a, &b| points[[a, axis]].partial_cmp(&points[[b, axis]]).unwrap());
    let upper = members.split_off(members.len() / 2);
    let children = (
        Box::new(build_ball(points, members, leaf_size)),
        Box::new(build_ball(points, upper, leaf_size)),
    );
    Ball {
        centre,
        radius,
        points: Vec::new(),
        children: Some(children),
    }
}
```

## Sources

- Fukunaga and Narendra (1975), A Branch and Bound Algorithm for Computing k-Nearest Neighbors, IEEE Transactions on Computers C-24, 750–753, [doi:10.1109/T-C.1975.224297](https://doi.org/10.1109/T-C.1975.224297)
- Omohundro (1989), Five balltree construction algorithms, ICSI Technical Report TR-89-063, https://www1.icsi.berkeley.edu/ftp/pub/techreports/1989/tr-89-063.pdf
