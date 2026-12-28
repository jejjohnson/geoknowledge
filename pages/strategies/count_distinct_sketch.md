# count_distinct_sketch

Also called: HyperLogLog.

Taught in: algorithms (chapter 23).

Lives: in memory, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes.

## What the name hides

That the count is an estimate, good to a few percent set by the memory given.
That two sketches can be merged, which is why it is used.
And that it counts distinct values only: it cannot say which, or how often each came.

## In maths

```text
n̂ = α_m m² / Σ_j 2^(−M_j): each value hashed to 64 bits, the top b bits pick register j of m = 2^b and M_j keeps the most leading zeros, plus one, of the rest; linear counting m log(m / V) when n̂ ≤ 5m/2 and V registers are empty; rounded to a whole count
```

## Contract

The contract `distinct_count_of_values`, shared with [`exact_distinct_count`](exact_distinct_count.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `distinct` | scalar | `1` |

Settings: `registers` = `4096`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `approximate_count` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5*n` | illustrative |
| memory | `4096` | derived: the m = 4096 registers, each counted as one number; a register needs six bits, so this is an upper bound |
| accuracy | `0.0163` | cited: Flajolet, Fusy, Gandouet and Meunier (2007), HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm, AofA 2007: a standard error of 1.04 / √m, 0.0163 with the m = 4096 registers this claim assumes |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives approximate_count).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `count_sources_seen`, clause `count_distinct_sources`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives approximate_count).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives approximate_count).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives approximate_count).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives approximate_count).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives approximate_count).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives approximate_count).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives approximate_count).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives approximate_count).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives approximate_count).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ApproxCardinality`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1524) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`

How the code differs from this entry:
An aggregation over patches that returns one count for the whole field.

## Other notations

```tex
\rEst{M_j} = \max_{i : \text{the top } b \text{ bits of } \rCon{h}(\rIn{v_i}) \text{ are } j} \left( 1 + \text{the leading zeros of the other bits} \right), \text{ with } \rPar{m} = 2^b
\rOut{n_\text{distinct}} = \rCon{\alpha_m} \rPar{m}^2 / \sum_j 2^{-\rEst{M_j}}, \text{ or } \rPar{m} \log(\rPar{m} / \rEst{V}) \text{ when that is at most } 5 \rPar{m} / 2 \text{ and } \rEst{V} > 0
```

```sql
SELECT approx_count_distinct(id) FROM events
```

```jax
def count_distinct_sketch(
    values: Int[Array, "element"], *, register_bits: int = 12
) -> Int[Array, ""]:
    # the hash needs 64-bit words; without x64, JAX would quietly make them 32
    if not jax.config.read("jax_enable_x64"):
        raise ValueError("count_distinct_sketch needs jax_enable_x64")
    registers = 1 << register_bits
    # h(v): MurmurHash3's 64-bit finaliser, over every bit of the value
    hashed = values.astype(jnp.uint64)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xFF51AFD7ED558CCD)
    hashed = (hashed ^ (hashed >> 33)) * jnp.uint64(0xC4CEB9FE1A85EC53)
    hashed = hashed ^ (hashed >> 33)
    # j, the top b bits; the leading zeros of the other 64 − b, plus one
    slot = hashed >> (64 - register_bits)
    rest = hashed << register_bits
    run = jnp.minimum(jax.lax.clz(rest), 64 - register_bits) + 1
    # M_j, the longest run register j saw
    longest = jnp.zeros(registers, dtype=run.dtype).at[slot].max(run)
    # n̂ = α_m m² / Σ_j 2^(−M_j)
    alpha = 0.7213 / (1 + 1.079 / registers)
    raw = alpha * registers**2 / jnp.sum(2.0 ** (-longest.astype(float)))
    # linear counting while many registers are empty
    empty = jnp.sum(longest == 0)
    small = registers * jnp.log(registers / jnp.maximum(empty, 1))
    estimate = jnp.where((raw <= 2.5 * registers) & (empty > 0), small, raw)
    # n̂, to the nearest whole count
    distinct = jnp.round(estimate).astype(int)
    return distinct
```

```rust
fn count_distinct_sketch(values: ArrayView1<i64>, register_bits: u32) -> u64 {
    let registers = 1usize << register_bits;
    let mut longest = vec![0u32; registers];
    for &value in values {
        // h(v): MurmurHash3's 64-bit finaliser, over every bit of the value
        let mut hashed = value as u64;
        hashed = (hashed ^ (hashed >> 33)).wrapping_mul(0xFF51_AFD7_ED55_8CCD);
        hashed = (hashed ^ (hashed >> 33)).wrapping_mul(0xC4CE_B9FE_1A85_EC53);
        hashed ^= hashed >> 33;
        // j, the top b bits; the leading zeros of the other 64 − b, plus one
        let slot = (hashed >> (64 - register_bits)) as usize;
        let run = (hashed << register_bits)
            .leading_zeros()
            .min(64 - register_bits)
            + 1;
        // M_j, the longest run register j saw
        longest[slot] = longest[slot].max(run);
    }
    let m = registers as f64;
    // n̂ = α_m m² / Σ_j 2^(−M_j)
    let raw = 0.7213 / (1.0 + 1.079 / m) * m * m
        / longest
            .iter()
            .map(|&run| 2f64.powi(-(run as i32)))
            .sum::<f64>();
    // linear counting while many registers are empty
    let empty = longest.iter().filter(|&&run| run == 0).count() as f64;
    let estimate = if raw <= 2.5 * m && empty > 0.0 {
        m * (m / empty).ln()
    } else {
        raw
    };
    // n̂, to the nearest whole count
    estimate.round() as u64
}
```

## Sources

- Flajolet et al. (2007), Proc. AofA, 137–156, [doi:10.46298/dmtcs.3545](https://doi.org/10.46298/dmtcs.3545)
