# mean_delay_shift

Also called: shift by the mean delay.

Lives: in memory.

Verb: `quantify_source`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Move the whole series of counts back in time by the mean of the delay.

## What the name hides

That a delay spreads as well as moves.
The moved series is still blurred, so its peak is too low and too wide, a sudden stop looks gradual, and in a steady growth or decline the answer is too high.
The last days, as many as the mean delay, get no answer.

## In maths

```text
x_j = y_{j+m},  m the mean delay Σ_k k d_k to the nearest day; no value for the last m days
```

## Contract

The contract `rate_behind_a_delay`, shared with [`richardson_lucy_deconvolution`](richardson_lucy_deconvolution.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `counts` | ({element}) | `{count}` |
| input | `delay` | ({lag}) | `1` |
| output | `rate` | ({element}) | `{count}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*D + N` | derived: the mean of D lags, then N values copied |
| memory | `N` | derived: the moved series |
| accuracy | `2.71828**(r/2) * (D**2 / 2.71828**(r*s**2/D) + s**2 * 2.71828**(r*D)) / (D**2 + s**2) - 1` | derived: behind causes that grow or decline at a rate of size r a day, the count m days later is x_j times the mean of e^{r(k − k̄)} or its mirror; no delay of standard deviation s with every lag within D days of its mean k̄ has a larger one than the two-lag delay counted here (Bennett 1962), and rounding k̄ to a day adds a factor e^{r/2} at most. An upper bound, loose for a fast growth: a delay near normal gives e^{r²s²/2} in place of the fraction. The last m days are left out |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `how_much_magma_is_under_the_field`, clause `volume_from_the_uplift`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `how_much_of_the_river_came_from_the_volcano`, clause `what_share_each_water_supplied`: wrong answer (asked for shares_of_the_sources; it gives best_estimate).
- `invert_basin_emissions`, clause `invert_emissions_analytically`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `when_were_the_dead_of_1918_infected`, clause `date_the_infections`: admitted. No plan with it is feasible: error 50.64 over 0.1.

## In GeoStack

Searched for and not found.
Searched: The same search as for the deconvolution.
It is one line of indexing, which no library needs to hold.

## Other notations

```tex
\rEst{m} = \op{round}\Big( \sum_{k} k \rIn{d_k} \Big), \text{ and } \rOut{x_j} = \rIn{y_{j+m}}|_{m = \rEst{m}}
```

```numpy
rate = np.append(counts[mean:], np.full(mean, np.nan))
```

```jax
def mean_delay_shift(
    counts: Float[Array, "element"], delay: Float[Array, "lag"]
) -> Float[Array, "element"]:
    # m = Σ_k k d_k, to the nearest day
    mean = jnp.round(einx.dot("lag, lag ->", jnp.arange(delay.size), delay)).astype(int)
    # x_j = y_{j+m}, with no value for the last m days
    later = jnp.arange(counts.size) + mean
    rate = jnp.where(later < counts.size, counts[jnp.minimum(later, counts.size - 1)], jnp.nan)
    return rate
```

```rust
fn mean_delay_shift(counts: ArrayView1<f64>, delay: ArrayView1<f64>) -> Array1<f64> {
    // m = Σ_k k d_k, to the nearest day
    let mean = delay.indexed_iter().map(|(k, d)| k as f64 * d).sum::<f64>().round() as usize;
    // x_j = y_{j+m}, with no value for the last m days
    Array1::from_shape_fn(counts.len(), |j| counts.get(j + mean).copied().unwrap_or(f64::NAN))
}
```

## Sources

- Gostic et al. (2020), Practical considerations for measuring the effective reproductive number, Rt, PLOS Computational Biology 16, e1008409, [doi:10.1371/journal.pcbi.1008409](https://doi.org/10.1371/journal.pcbi.1008409) (compares the shift with a deconvolution, and says when the shift misleads)
- Bennett (1962), Probability Inequalities for the Sum of Independent Random Variables, Journal of the American Statistical Association 57, 33–45, [doi:10.1080/01621459.1962.10482149](https://doi.org/10.1080/01621459.1962.10482149) (the bound on the error)
