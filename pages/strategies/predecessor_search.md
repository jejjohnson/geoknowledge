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
i(q) = max{ i : a_i ≤ q },  or −1 when a₀ > q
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

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: searchsorted with side='right', predecessor, at or before, as-of.
The searches are inline calls, as for binary_search.

## Other notations

```tex
i(q) = \max \{ i : a_i \le q \}
```

```numpy
position = np.searchsorted(sorted_values, queries, side='right') - 1
```
