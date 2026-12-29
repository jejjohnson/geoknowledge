# predecessor_search

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find, for each query, the last value of a sorted list at or before it, by a binary search that lands after any run of equal values and steps back one.

## What the name hides

That the list is sorted and stays sorted.
That a query before the first value has no predecessor, and gets the position −1, which indexes the last value in NumPy unless the caller masks it.

## In maths

```text
p_j = max{ i : a_i ≤ q_j }, or −1 when a₀ > q_j: the first value above q_j, less one
```

## Contract

The contract `position_in_sorted_values`, shared with [`binary_search`](binary_search.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sorted_values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{value}` |
| output | `position` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `latest_at_or_before` | `sorted_input` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5.32*(m*log2(n))` | derived: the measured cost of binary_search, whose search it is with the other side, and one subtraction a query, which the constant absorbs |
| memory | `n + m` | derived: the sorted values and the queries |
| accuracy | `0.0` | derived: it only compares keys, and returns the exact position of each query's predecessor |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives latest_at_or_before).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives latest_at_or_before).
- `attach_wind_to_detections`, clause `attach_wind_steps`: undetermined (needs sorted_input, which the sentence does not declare).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: undetermined (needs sorted_input, which the sentence does not declare).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives latest_at_or_before).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives latest_at_or_before).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives latest_at_or_before).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives latest_at_or_before).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives latest_at_or_before).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives latest_at_or_before).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives latest_at_or_before).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: undetermined (needs sorted_input, which the sentence does not declare).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: searchsorted with side='right', predecessor, at or before, as-of.
The searches are inline calls, as for binary_search.

## Other notations

```tex
\rOut{p_j} = \max \{ i : \rIn{a_i} \leq \rIn{q_j} \}, \text{ or } -1 \text{ when there is none}
```

```numpy
position = np.searchsorted(sorted_values, queries, side='right') - 1
```

```jax
def predecessor_search(
    sorted_values: Float[Array, "element"], queries: Float[Array, "query"]
) -> Int[Array, "query"]:
    size = sorted_values.size
    # nothing to search: no query has a predecessor
    if size == 0:
        return jnp.full(queries.shape, -1)
    # [lo, hi) holds the first value above q; each pass halves it
    low = jnp.zeros(queries.shape, dtype=int)
    high = jnp.full(queries.shape, size)

    def halve(_, bounds):
        low, high = bounds
        middle = (low + high) // 2
        # a_mid ≤ q: the first value above q lies above the middle
        at_or_below = sorted_values[jnp.minimum(middle, size - 1)] <= queries
        # a range already down to one place stays put
        open_range = low < high
        low = jnp.where(open_range & at_or_below, middle + 1, low)
        high = jnp.where(open_range & ~at_or_below, middle, high)
        return low, high

    passes = int(size).bit_length()
    above, _ = jax.lax.fori_loop(0, passes, halve, (low, high))
    # p_j = max{ i : a_i ≤ q_j }, the place before it
    position = above - 1
    return position
```

```rust
fn predecessor_search(sorted_values: ArrayView1<f64>, queries: ArrayView1<f64>) -> Array1<isize> {
    queries.mapv(|query| {
        // [lo, hi) holds the first value above q; each pass halves it
        let (mut low, mut high) = (0, sorted_values.len());
        while low < high {
            let middle = (low + high) / 2;
            if sorted_values[middle] <= query {
                low = middle + 1
            } else {
                high = middle
            }
        }
        // p_j = max{ i : a_i ≤ q_j }, the place before it
        low as isize - 1
    })
}
```

## Sources

- Pătraşcu and Thorup (2006), Time-space trade-offs for predecessor search, Proceedings of the thirty-eighth annual ACM symposium on Theory of Computing, 232–240, [doi:10.1145/1132516.1132551](https://doi.org/10.1145/1132516.1132551)
