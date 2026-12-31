# binary_search

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find where a value belongs in a sorted list by halving the range that can hold it.

## What the name hides

That the list is sorted and stays sorted: on unsorted input it returns a position and no error.
And which end of a run of equal values it lands on.

## In maths

```text
p_j = min{ i : a_i ≥ q_j }, n when every value is below q_j: halve the range [lo, hi) ⌈log₂(n + 1)⌉ times
```

## Contract

The contract `position_in_sorted_values`, shared with [`predecessor_search`](predecessor_search.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sorted_values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{value}` |
| output | `position` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `insertion_position` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5.52*(m*log2(n))` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at m from 1000 to 100000, n from 100000 to 1e+07 |
| memory | `1.01*(n + m)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at m from 1000 to 100000, n from 100000 to 1e+07 |
| accuracy | `0.0` | derived: it only compares keys, and returns the exact position of each query in the sorted keys |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives insertion_position).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives insertion_position).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives insertion_position).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives insertion_position).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives insertion_position).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives insertion_position).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives insertion_position).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives insertion_position).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives insertion_position).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives insertion_position).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives insertion_position).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives insertion_position).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives insertion_position).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: searchsorted, bisect, binary search.
Searchsorted is called inline in 33 files and is nobody's function.

## Other notations

```tex
\rOut{p_j} = \min \{ i : \rIn{a_i} \geq \rIn{q_j} \}, \text{ or } n \text{ when there is none}
```

```numpy
np.searchsorted(sorted_values, queries, side='left')
```

```jax
def binary_search(
    sorted_values: Float[Array, "element"], queries: Float[Array, "query"]
) -> Int[Array, "query"]:
    size = sorted_values.size
    # nothing to search: every query goes in at 0
    if size == 0:
        return jnp.zeros(queries.shape, dtype=int)
    # [lo, hi) holds the answer; each pass halves it
    low = jnp.zeros(queries.shape, dtype=int)
    high = jnp.full(queries.shape, size)

    def halve(_, bounds):
        low, high = bounds
        middle = (low + high) // 2
        # a_mid < q: the first value ≥ q lies above the middle
        below = sorted_values[jnp.minimum(middle, size - 1)] < queries
        # a range already down to one place stays put
        open_range = low < high
        low = jnp.where(open_range & below, middle + 1, low)
        high = jnp.where(open_range & ~below, middle, high)
        return low, high

    passes = int(size).bit_length()
    # p_j = min{ i : a_i ≥ q_j }
    position, _ = jax.lax.fori_loop(0, passes, halve, (low, high))
    return position
```

```rust
fn binary_search(sorted_values: ArrayView1<f64>, queries: ArrayView1<f64>) -> Array1<usize> {
    queries.mapv(|query| {
        // [lo, hi) holds the answer; each pass halves it
        let (mut low, mut high) = (0, sorted_values.len());
        while low < high {
            let middle = (low + high) / 2;
            // a_mid < q: the first value ≥ q lies above the middle
            if sorted_values[middle] < query {
                low = middle + 1
            } else {
                high = middle
            }
        }
        // p_j = min{ i : a_i ≥ q_j }
        low
    })
}
```

## Sources

- Khuong and Morin (2017), Array Layouts for Comparison-Based Searching, ACM Journal of Experimental Algorithmics 22, 1–39, [doi:10.1145/3053370](https://doi.org/10.1145/3053370)
