# bloom_filter_membership

Taught in: data structures (chapter 12).

Lives: in memory.

Verb: `filtering`.
Rung: algorithm.
Layer: general.

Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly.

## What the name hides

The rate of wrong yeses, fixed by the bits per value and worse once the set grows past the size it was planned for.
That nothing can be removed.
And that it answers membership only: the value is not stored.

## In maths

```text
m = b n bits; each stored key sets bits h_i(x) = (h₁(x) + i h₂(x)) mod m, i < k; a query is maybe present when all k of its bits are set. Never a false no; false yes with chance ≈ (1 − e^(−k n / m))^k
```

## Contract

The contract `membership_of_queries`, shared with [`exact_membership`](exact_membership.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `queries` | ({query}) | `1` |
| output | `maybe_present` | ({query}) | `1` |

Settings: `bits_per_value` = `10`, `hashes` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `no_false_negatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `567*m` | measured, `python` notation, in `geobench/costs/second_batch.json`, timed at m from 10000 to 1e+06 |
| memory | `10*n/64` | derived: ten bits per stored key, 10 n bits, counted in 8-byte numbers |
| accuracy | `0.0082` | cited: Bloom (1970), Space/time trade-offs in hash coding with allowable errors, CACM 13(7), 422–426, and Broder and Mitzenmacher (2004), Network applications of Bloom filters: a survey, Internet Mathematics 1(4), 485–509: with ten bits per key and the best number of hashes, k = 7, the false-positive rate is (1 − e^(−k/10))^k = 0.0082 |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives no_false_negatives).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives no_false_negatives).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives no_false_negatives).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives no_false_negatives).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: admitted. It is in the plan selection chose.
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives no_false_negatives).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives no_false_negatives).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives no_false_negatives).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives no_false_negatives).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives no_false_negatives).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: bloom.

## Other notations

```tex
\text{bit } \rCon{h_i}(x) \text{ is set for every } x \in \rPar{K} \text{ and } i < \rPar{k}, \text{ in } \rPar{m} \text{ bits}
\rOut{p_j} = \bigwedge_{i < \rPar{k}} \text{bit } \rCon{h_i}(\rIn{q_j}), \text{ wrong only as a false yes, with chance} \approx (1 - e^{-\rPar{k} n / \rPar{m}})^{\rPar{k}}
```

```python
maybe_present = all(bits[h(value) % size] for h in hashes)
```

```jax
def bloom_filter_membership(
    queries: Int[Array, "query"],
    *,
    keys: Int[Array, "element"],
    bits_per_value: int = 10,
    hashes: int = 7,
) -> Bool[Array, "query"]:
    # the hash needs 64-bit words; without x64, JAX would quietly make them 32
    if not jax.config.read("jax_enable_x64"):
        raise ValueError("bloom_filter_membership needs jax_enable_x64")
    # no keys stored: nothing is present
    if keys.size == 0:
        return jnp.zeros(queries.shape, dtype=bool)
    # m = b n bits
    size = bits_per_value * keys.size

    def positions(values):
        # h_i(x) = (h₁(x) + i h₂(x)) mod m, from the two halves of one 64-bit hash
        hashed = finalise(values)
        first = hashed & jnp.uint64(0xFFFFFFFF)
        second = (hashed >> 32) | jnp.uint64(1)
        step = jnp.arange(hashes, dtype=jnp.uint64)
        offsets = einx.multiply("v, i -> v i", second, step)
        return (einx.add("v, v i -> v i", first, offsets) % size).astype(int)

    # every stored key sets its k bits
    bits = jnp.zeros(size, dtype=bool).at[positions(keys).ravel()].set(True)
    # p_j: all k bits of q_j set
    maybe_present = einx.all("query [i]", bits[positions(queries)])
    return maybe_present


def finalise(values):
    # h(x): MurmurHash3's 64-bit finaliser
    hashed = values.astype(jnp.uint64)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xFF51AFD7ED558CCD)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xC4CEB9FE1A85EC53)
    return hashed ^ (hashed >> 33)
```

```rust
fn bloom_filter_membership(
    queries: ArrayView1<i64>,
    keys: ArrayView1<i64>,
    bits_per_value: usize,
    hashes: u64,
) -> Array1<bool> {
    // no keys stored: nothing is present
    if keys.is_empty() {
        return Array1::from_elem(queries.len(), false);
    }
    // m = b n bits
    let size = (bits_per_value * keys.len()) as u64;
    // h_i(x) = (h₁(x) + i h₂(x)) mod m, from the two halves of one 64-bit hash
    let positions = move |value: i64| {
        let hashed = fmix64(value);
        let (first, second) = (hashed & 0xFFFF_FFFF, (hashed >> 32) | 1);
        (0..hashes).map(move |i| (first.wrapping_add(i.wrapping_mul(second)) % size) as usize)
    };
    // every stored key sets its k bits
    let mut bits = vec![false; size as usize];
    for &key in keys {
        positions(key).for_each(|p| bits[p] = true);
    }
    // p_j: all k bits of q_j set
    queries.mapv(|query| positions(query).all(|p| bits[p]))
}

fn fmix64(value: i64) -> u64 {
    // h(x): MurmurHash3's 64-bit finaliser
    let mut hashed = value as u64;
    hashed = (hashed ^ (hashed >> 33)).wrapping_mul(0xFF51_AFD7_ED55_8CCD);
    hashed = (hashed ^ (hashed >> 33)).wrapping_mul(0xC4CE_B9FE_1A85_EC53);
    hashed ^ (hashed >> 33)
}
```

## Sources

- Bloom (1970), Commun. ACM 13, 422–426, [doi:10.1145/362686.362692](https://doi.org/10.1145/362686.362692)
