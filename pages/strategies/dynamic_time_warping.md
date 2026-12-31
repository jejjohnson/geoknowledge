# dynamic_time_warping

Taught in: algorithms (chapter 11).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Align two series that show the same shape at different speeds, by stretching each in time until they differ least.

## What the name hides

That it aligns anything with anything: there is always a best alignment, even between unrelated series.
The window that limits the stretching is what keeps it honest.
Its distance is not a metric, so it cannot go into an index that needs one.

## In maths

```text
D(i, j) = |a_i − b_j| + min(D(i−1, j), D(i, j−1), D(i−1, j−1)), D(−1, −1) = 0 and ∞ beyond; the path back from D(n−1, m−1) steps diagonally on a tie, then up, then left, and partner_i is the first b_j the path pairs with a_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({first}) | `{value}` |
| input | `second` | ({second}) | `{value}` |
| output | `partner` | ({first}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `least_total_difference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n*m` | illustrative |
| memory | `n*m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: admitted. It is in the plan selection chose.
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives least_total_difference).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives least_total_difference).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives least_total_difference).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives least_total_difference).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives least_total_difference).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives least_total_difference).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives least_total_difference).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives least_total_difference).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives least_total_difference).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dtw, time warping.

## Other notations

```tex
\rEst{D(i,j)} = \vert \rIn{a_i} - \rIn{b_j} \vert + \min(\rEst{D(i-1,j)}, \rEst{D(i,j-1)}, \rEst{D(i-1,j-1)}), \text{ from } D(-1, -1) = 0
\rOut{p_i} = \text{the first } j \text{ the path back from } \rEst{D(n-1,m-1)} \text{ pairs with } i \text{ (diagonal first on a tie, then up, then left)}
```

```numpy
D[i, j] = abs(a[i] - b[j]) + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
```

```jax
def dynamic_time_warping(
    first: Float[Array, "first"], second: Float[Array, "second"]
) -> Int[Array, "first"]:
    # |a_i − b_j|
    cost = jnp.abs(einx.subtract("i, j -> i j", first, second))

    def row(state, costs):
        above, corner = state
        # min(D(i−1, j), D(i−1, j−1)), D(i−1, −1) being the corner
        up_or_diagonal = jnp.minimum(above, jnp.concatenate([corner[None], above[:-1]]))

        def along(left, pair):
            # D(i, j) = |a_i − b_j| + min(…, D(i, j−1))
            value = pair[0] + jnp.minimum(pair[1], left)
            return value, value

        _, current = jax.lax.scan(along, jnp.inf, (costs, up_or_diagonal))
        return (current, jnp.inf), current

    start = (jnp.full(second.shape, jnp.inf), jnp.zeros((), dtype=cost.dtype))
    _, table = jax.lax.scan(row, start, cost)

    def back(state):
        i, j, partner = state
        # partner_i, overwritten until the first j the path pairs with i
        partner = partner.at[i].set(j)
        diagonal = jnp.where((i > 0) & (j > 0), table[i - 1, j - 1], jnp.inf)
        up = jnp.where(i > 0, table[i - 1, j], jnp.inf)
        left = jnp.where(j > 0, table[i, j - 1], jnp.inf)
        # diagonal first on a tie, then up, then left
        step_i = (diagonal <= jnp.minimum(up, left)) | (up <= left)
        step_j = (diagonal <= jnp.minimum(up, left)) | (left < up)
        return i - step_i, j - step_j, partner

    partner = jnp.full(first.shape, -1)
    state = (first.size - 1, second.size - 1, partner)
    i, j, partner = jax.lax.while_loop(lambda s: (s[0] > 0) | (s[1] > 0), back, state)
    return partner.at[0].set(0)
```

```rust
fn dynamic_time_warping(first: ArrayView1<f64>, second: ArrayView1<f64>) -> Array1<usize> {
    let (n, m) = (first.len(), second.len());
    // D(i, j) = |a_i − b_j| + min(D(i−1, j), D(i, j−1), D(i−1, j−1)), D(−1, −1) = 0
    let mut table = Array2::from_elem((n, m), f64::INFINITY);
    for i in 0..n {
        for j in 0..m {
            let before = if i == 0 && j == 0 {
                0.0
            } else {
                let up = if i > 0 {
                    table[[i - 1, j]]
                } else {
                    f64::INFINITY
                };
                let left = if j > 0 {
                    table[[i, j - 1]]
                } else {
                    f64::INFINITY
                };
                let diagonal = if i > 0 && j > 0 {
                    table[[i - 1, j - 1]]
                } else {
                    f64::INFINITY
                };
                up.min(left).min(diagonal)
            };
            table[[i, j]] = (first[i] - second[j]).abs() + before;
        }
    }
    // back from D(n−1, m−1): diagonal first on a tie, then up, then left
    let mut partner = Array1::zeros(n);
    let (mut i, mut j) = (n - 1, m - 1);
    loop {
        // partner_i, overwritten until the first j the path pairs with i
        partner[i] = j;
        if i == 0 && j == 0 {
            break;
        }
        let diagonal = if i > 0 && j > 0 {
            table[[i - 1, j - 1]]
        } else {
            f64::INFINITY
        };
        let up = if i > 0 {
            table[[i - 1, j]]
        } else {
            f64::INFINITY
        };
        let left = if j > 0 {
            table[[i, j - 1]]
        } else {
            f64::INFINITY
        };
        if diagonal <= up.min(left) {
            i -= 1;
            j -= 1
        } else if up <= left {
            i -= 1
        } else {
            j -= 1
        }
    }
    partner
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Sakoe and Chiba (1978), Dynamic programming algorithm optimization for spoken word recognition, IEEE Transactions on Acoustics, Speech, and Signal Processing 26, 43–49, [doi:10.1109/TASSP.1978.1163055](https://doi.org/10.1109/TASSP.1978.1163055)
