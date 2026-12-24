# quickselect

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Find the k-th smallest value of a collection without sorting the rest.

## What the name hides

That the pivot is drawn at random, so the linear time is an average and an unlucky run is quadratic.
And that it leaves the values on either side of the answer in no order.

## In maths

```text
x_(k) = the value with k − 1 values below it: pick a pivot at random among the values still in play, count the values below it and at it, and keep the side that holds rank k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `kth` | scalar | `{value}` |

Settings: `k` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `order_statistic` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives order_statistic).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives order_statistic).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives order_statistic).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives order_statistic).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives order_statistic).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives order_statistic).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives order_statistic).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: quickselect, partition, kth, order statistic.

## Other notations

```tex
\rEst{\ell} = \vert \{ i : \rIn{x_i} < \rEst{\rho} \} \vert, \text{ and } \rEst{e} = \vert \{ i : \rIn{x_i} \leq \rEst{\rho} \} \vert
\rOut{x_{(k)}} = \rEst{\rho} \text{ when } \rEst{\ell} < \rPar{k} \leq \rEst{e}; \text{ otherwise keep the values below } \rEst{\rho} \text{ (if } \rPar{k} \leq \rEst{\ell} \text{) or above it, and draw again}
```

```numpy
np.partition(values, k - 1)[k - 1]
```

```jax
def quickselect(
    values: Float[Array, "element"], *, k: int, key: PRNGKeyArray
) -> Float[Array, ""]:
    # the values still in play lie in (low, high); the answer is one of them.
    # Arrays keep their size under jit, so each round masks all n values rather
    # than shrinking them: O(n log n) expected work here, where the Rust form,
    # which partitions, is linear on average
    start = (-jnp.inf, jnp.inf, jnp.nan, key)

    def unresolved(state):
        return jnp.isnan(state[2])

    def narrow(state):
        low, high, _, key = state
        key, pick = jax.random.split(key)
        # ρ: a pivot drawn at random from the values in play
        in_play = (values > low) & (values < high)
        pivot = jax.random.choice(pick, values, p=in_play / jnp.sum(in_play))
        # ℓ = |{x_i < ρ}| and e = |{x_i ≤ ρ}|
        below = jnp.sum(values < pivot)
        at_or_below = jnp.sum(values <= pivot)
        # rank k is below ρ, at it, or above it
        found = jnp.where((below < k) & (k <= at_or_below), pivot, jnp.nan)
        low = jnp.where(k > at_or_below, pivot, low)
        high = jnp.where(k <= below, pivot, high)
        return low, high, found, key

    _, _, kth, _ = jax.lax.while_loop(unresolved, narrow, start)
    return kth
```

```rust
fn quickselect(values: ArrayView1<f64>, k: usize, seed: u64) -> f64 {
    let mut rng = StdRng::seed_from_u64(seed);
    let mut in_play = values.to_vec();
    // the rank wanted among the values still in play
    let mut rank = k;
    loop {
        // ρ: a pivot drawn at random from the values in play
        let pivot = in_play[rng.gen_range(0..in_play.len())];
        // ℓ = |{x_i < ρ}| and e = |{x_i ≤ ρ}|
        let below: Vec<f64> = in_play.iter().copied().filter(|&v| v < pivot).collect();
        let at_or_below = in_play.iter().filter(|&&v| v <= pivot).count();
        if rank <= below.len() {
            in_play = below;
        } else if rank <= at_or_below {
            return pivot;
        } else {
            in_play.retain(|&v| v > pivot);
            rank -= at_or_below;
        }
    }
}
```

## Sources

- Hoare (1961), Algorithm 65: find, Communications of the ACM 4, 321–322, [doi:10.1145/366622.366647](https://doi.org/10.1145/366622.366647)
