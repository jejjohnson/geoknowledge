# hash_lookup

Also called: hash join, dictionary lookup.

Taught in: data structures (chapter 12), databases (chapter 11).

Lives: in memory, at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys.

## What the name hides

That equal keys must hash equally: two floats that print the same, or two strings that differ in case, are different keys.
That the order of what comes back means nothing.
And that the constant time is an average, which a poor hash destroys.
As a join it matches on equality only, a missing key matches nothing, and the table that is hashed must fit in memory.

## In maths

```text
slot(k) = h(k) mod m, m the smallest power of two at least twice the keys; each key stored at its slot or, if taken, the next free one (linear probing); a query walks from its slot until its key or an empty slot. partner_j is the row of q_j, −1 when absent, the first row for a repeated key
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `1` |
| input | `queries` | ({query}) | `1` |
| output | `partner` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `exact_key_match` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 2*m` | illustrative |
| memory | `3*n` | illustrative |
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
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: hash, join, merge.
Pipekit's Merge is a union of mappings, not a join.

## Other notations

```tex
\text{slot}(x) = \rCon{h}(x) \bmod \rEst{m}, \text{ then the next slot along until a free one (to store) or the key or a free one (to find)}
\rOut{r_j} = \text{the first } i \text{ with } \rIn{k_i} = \rIn{q_j}, \text{ or } -1
```

```python
partner = [table.get(query) for query in queries]  # table: a dict from key to row
```

```sql
SELECT * FROM a JOIN b USING (key)
```

```pandas
a.merge(b, on='key', how='inner')
```

```jax
def hash_lookup(
    keys: Int[Array, "element"], queries: Int[Array, "query"]
) -> Int[Array, "query"]:
    # the hash needs 64-bit words; without x64, JAX would quietly make them 32
    if not jax.config.read("jax_enable_x64"):
        raise ValueError("hash_lookup needs jax_enable_x64")
    # no keys stored: no query has a row
    if keys.size == 0:
        return jnp.full(queries.shape, -1)
    # m, the smallest power of two at least twice the keys
    slots = 1 << (2 * keys.size - 1).bit_length()

    def slot(value):
        # slot(x) = h(x) mod m
        return (finalise(value) & jnp.uint64(slots - 1)).astype(int)

    def walk(table, value, start):
        # step along while the slot holds another key
        def other(place):
            return (table[place] >= 0) & (keys[table[place]] != value)

        return jax.lax.while_loop(other, lambda place: (place + 1) % slots, start)

    def insert(row, table):
        place = walk(table, keys[row], slot(keys[row]))
        # a repeated key keeps its first row
        return table.at[place].set(jnp.where(table[place] >= 0, table[place], row))

    table = jax.lax.fori_loop(0, keys.size, insert, jnp.full(slots, -1))
    # r_j: the row in q_j's slot, −1 when the walk ends at a free one
    partner = jax.vmap(lambda query: table[walk(table, query, slot(query))])(queries)
    return partner


def finalise(values):
    # h(x): MurmurHash3's 64-bit finaliser
    hashed = values.astype(jnp.uint64)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xFF51AFD7ED558CCD)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xC4CEB9FE1A85EC53)
    return hashed ^ (hashed >> 33)
```

```rust
fn hash_lookup(keys: ArrayView1<i64>, queries: ArrayView1<i64>) -> Array1<isize> {
    // the keys in a hash table, a repeated key keeping its first row
    let mut table: HashMap<i64, usize> = HashMap::with_capacity(keys.len());
    for (row, &key) in keys.iter().enumerate() {
        table.entry(key).or_insert(row);
    }
    // r_j, −1 when q_j is absent
    queries.mapv(|query| table.get(&query).map_or(-1, |&row| row as isize))
}
```

## Sources

- Peterson (1957), Addressing for Random-Access Storage, IBM Journal of Research and Development 1, 130–146, [doi:10.1147/rd.12.0130](https://doi.org/10.1147/rd.12.0130) (open addressing)
