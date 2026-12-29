# sort_merge_join

Taught in: databases (chapter 11).

Lives: at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair the rows of two tables that share a key, by sorting both on the key and walking down them together.

## What the name hides

That it pays when the inputs are already sorted or the result must be; otherwise the two sorts are the cost.
Unlike a hash join it also serves ranges, which is how as-of and interval joins are built.

## In maths

```text
A ⋈ B = { (a, b) : a.k = b.k }, read off two sorted lists in one pass; partner_i is the first right row (in sorted order, equal keys in their order) with the left row's key, or −1
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left_key` | ({left}) | `1` |
| input | `right_key` | ({right}) | `1` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `exact_key_match` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*nl + 20*nr` | illustrative |
| memory | `nl + nr` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives exact_key_match).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives exact_key_match).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives exact_key_match).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives exact_key_match).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives exact_key_match).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives exact_key_match).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives exact_key_match).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives exact_key_match).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives exact_key_match).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: merge join, merge_ordered.

## Other notations

```tex
\rOut{j(i)} = \text{the first } j \text{ in sorted order with } \rIn{b_j} = \rIn{a_i}, \text{ or } -1, \text{ both lists walked once, the lower key stepping on}
```

```pandas
pd.merge_ordered(a, b, on='key', how='inner')
```

```sql
SELECT * FROM a JOIN b ON a.key = b.key ORDER BY a.key
```

```jax
def sort_merge_join(
    left_key: Int[Array, "left"], right_key: Int[Array, "right"]
) -> Int[Array, "left"]:
    # no rows on either side: nothing has a partner
    if left_key.size == 0 or right_key.size == 0:
        return jnp.full(left_key.shape, -1)
    # both sorted; equal keys keep their order
    left_order = jnp.argsort(left_key, stable=True)
    right_order = jnp.argsort(right_key, stable=True)
    a, b = left_key[left_order], right_key[right_order]

    def unfinished(state):
        i, j, _ = state
        return i < a.size

    def step(state):
        i, j, partner = state
        right_left = j < b.size
        here = b[jnp.minimum(j, b.size - 1)]
        # the lower key steps on; a match pairs the left row and moves only the left list
        match = right_left & (here == a[i])
        partner = partner.at[left_order[i]].set(
            jnp.where(match, right_order[jnp.minimum(j, b.size - 1)], -1)
        )
        right_behind = right_left & (here < a[i])
        return (
            jnp.where(right_behind, i, i + 1),
            jnp.where(right_behind, j + 1, j),
            partner,
        )

    _, _, partner = jax.lax.while_loop(
        unfinished, step, (0, 0, jnp.full(left_key.shape, -1))
    )
    return partner
```

```rust
fn sort_merge_join(left_key: ArrayView1<i64>, right_key: ArrayView1<i64>) -> Array1<isize> {
    // both sorted; equal keys keep their order
    let mut left_order: Vec<usize> = (0..left_key.len()).collect();
    left_order.sort_by_key(|&i| left_key[i]);
    let mut right_order: Vec<usize> = (0..right_key.len()).collect();
    right_order.sort_by_key(|&j| right_key[j]);
    let mut partner = Array1::from_elem(left_key.len(), -1isize);
    // both walked once: the lower key steps on, a match pairs the left row
    let mut j = 0;
    for &i in &left_order {
        while j < right_order.len() && right_key[right_order[j]] < left_key[i] {
            j += 1;
        }
        if j < right_order.len() && right_key[right_order[j]] == left_key[i] {
            partner[i] = right_order[j] as isize;
        }
    }
    partner
}
```

## Sources

- Blasgen and Eswaran (1977), Storage and access in relational data bases, IBM Systems Journal 16, 363–377, [doi:10.1147/sj.164.0363](https://doi.org/10.1147/sj.164.0363)
