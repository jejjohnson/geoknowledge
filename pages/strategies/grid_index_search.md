# grid_index_search

Taught in: algorithms (chapter 5).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points near each query by looking only in the query's grid cell and the cells around it.

## What the name hides

The cell size: too small and most cells are empty, too large and each cell is a full scan.
Points crowded into a few cells bring the full scan back there.

## In maths

```text
cell(x) = ⌊x / r⌋; the points sorted by cell, and for a query the points of the 3 × 3 cells round cell(q) found by binary search, kept when ‖x_i − q‖ ≤ r. Each answer row lists its points in order of index, −1 after them
```

## Contract

The contract `neighbours_of_query_points`, shared with [`ball_tree_radius_query`](ball_tree_radius_query.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `neighbours` | ({query}, {candidate}) | `1` |

Settings: `cell_size` = `1000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `within_radius` | `evenly_spread` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `57.9*(m*log2(n))` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at m from 30000 to 300000, n from 4000 to 400000 |
| memory | `8.22*n + 88.1*m` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at m from 30000 to 300000, n from 4000 to 400000 |
| accuracy | `0.0` | derived: the grid only narrows the candidates; every candidate's distance is computed in full, so the answer is the one an exhaustive search gives |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives within_radius).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: admitted. It is in the plan selection chose.
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (needs evenly_spread = True; declared False).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives within_radius).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives within_radius).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives within_radius).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: grid index, cell list, bucket, spatial hash.

## Other notations

```tex
\rEst{\op{cell}}(\vect{x}) = \lfloor \vect{x} / \rPar{r} \rfloor, \text{ the points sorted by it}
\rOut{N(\vect{q})} = \{ i : \rEst{\op{cell}}(\rIn{\vect{x}_i}) - \rEst{\op{cell}}(\rIn{\vect{q}}) \in \{-1, 0, 1\}^2, \ \Vert \rIn{\vect{x}_i} - \rIn{\vect{q}} \Vert \leq \rPar{r} \}, \text{ at most } \rPar{C} \text{ of them}
```

```numpy
cell = np.floor(points / radius).astype(np.int64)
order = np.argsort(key(cell))
candidates = the points of the 3 by 3 cells around each query, by np.searchsorted on the sorted keys
found = candidates within radius
```

```jax
def grid_index_search(
    points: Float[Array, "stored coord"],
    queries: Float[Array, "query coord"],
    *,
    radius: float,
    capacity: int,
    candidates: int,
) -> Int[Array, "query candidate"]:
    # the 3 × 3 cells are a plane's: two coordinates only
    if points.shape[1] != 2:
        raise ValueError("grid_index_search works on two coordinates")
    # cell(x) = ⌊x / r⌋, shifted so the cells round every point are numbered too
    cell = jnp.floor(points / radius).astype(int)
    lowest = einx.min("[stored] coord", cell) - 1
    width = einx.max("[stored] coord", cell) - lowest + 2
    key = (cell[:, 0] - lowest[0]) * width[1] + (cell[:, 1] - lowest[1])
    # the points sorted by cell
    order = jnp.argsort(key)
    sorted_keys = key[order]
    shifts = jnp.array([(dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)])

    def search(query):
        # the 3 × 3 cells round cell(q); one outside the grid holds no point
        home = jnp.floor(query / radius).astype(int) - lowest + shifts
        inside = jnp.all((home >= 0) & (home < width), axis=-1)
        keys = jnp.where(inside, home[:, 0] * width[1] + home[:, 1], -1)
        # each cell's run of points, by binary search on the sorted keys
        first = jnp.searchsorted(sorted_keys, keys, side="left")
        counts = jnp.searchsorted(sorted_keys, keys, side="right") - first
        ends = jnp.cumsum(counts)
        # slot s reads the cell whose run covers it, room for a fixed number of candidates
        slot = jnp.arange(candidates)
        which = jnp.minimum(jnp.searchsorted(ends, slot, side="right"), 8)
        position = first[which] + slot - (ends[which] - counts[which])
        index = order[jnp.clip(position, 0, order.size - 1)]
        # kept when ‖x_i − q‖ ≤ r
        gap = jnp.linalg.norm(points[index] - query, axis=-1)
        near = (slot < ends[-1]) & (gap <= radius)
        return jnp.where(near, index, -1), ends[-1]

    found, totals = jax.vmap(search)(queries)
    found = eqx.error_if(
        found, jnp.any(totals > candidates), "more candidates than the room for them"
    )
    found = eqx.error_if(
        found,
        jnp.any(jnp.sum(found >= 0, axis=-1) > capacity),
        "more neighbours than the room for them",
    )
    # each row's points in order of index, −1 after them, cut to C
    stored = points.shape[0]
    found = jnp.sort(jnp.where(found < 0, stored, found), axis=-1)
    # C columns, padded when there are fewer candidate slots than that
    found = jnp.pad(
        found, ((0, 0), (0, max(0, capacity - candidates))), constant_values=stored
    )
    found = found[:, :capacity]
    neighbours = jnp.where(found == stored, -1, found)
    return neighbours
```

```rust
fn grid_index_search(
    points: ArrayView2<f64>,
    queries: ArrayView2<f64>,
    radius: f64,
    capacity: usize,
) -> Array2<isize> {
    // the 3 × 3 cells are a plane's: two coordinates only
    assert!(
        points.ncols() == 2,
        "grid_index_search works on two coordinates"
    );
    // cell(x) = ⌊x / r⌋, and the points of each cell
    let cell = |x: f64, y: f64| ((x / radius).floor() as i64, (y / radius).floor() as i64);
    let mut cells: HashMap<(i64, i64), Vec<usize>> = HashMap::new();
    for (i, point) in points.rows().into_iter().enumerate() {
        cells.entry(cell(point[0], point[1])).or_default().push(i);
    }
    let mut neighbours = Array2::from_elem((queries.nrows(), capacity), -1);
    for (row, query) in queries.rows().into_iter().enumerate() {
        let (cx, cy) = cell(query[0], query[1]);
        // the points of the 3 × 3 cells round cell(q), kept when ‖x_i − q‖ ≤ r
        let mut found: Vec<usize> = (-1..=1)
            .flat_map(|dx| (-1..=1).map(move |dy| (cx + dx, cy + dy)))
            .filter_map(|key| cells.get(&key))
            .flatten()
            .copied()
            .filter(|&i| {
                ((points[[i, 0]] - query[0]).powi(2) + (points[[i, 1]] - query[1]).powi(2)).sqrt()
                    <= radius
            })
            .collect();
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
```

## Sources

- Bentley, Stanat and Williams (1977), The complexity of finding fixed-radius near neighbors, Information Processing Letters 6, 209–212, [doi:10.1016/0020-0190(77)90070-9](https://doi.org/10.1016/0020-0190%2877%2990070-9)
