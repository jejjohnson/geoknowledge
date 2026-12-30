# richardson_lucy_deconvolution

Also called: Richardson–Lucy, iterative deconvolution, back-calculation.

Lives: in memory.

Verb: `quantify_source`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Find the daily causes behind daily counts that arrive after a random delay: guess the causes, delay them, compare with the counts, correct the guess by the ratio, repeat.

## What the name hides

When to stop.
Every round fits the counts better and in the end it fits their noise, so the number of rounds is what smooths the answer.
The delay's distribution, which has to be known: a wrong one gives a wrong answer with no warning.
And the last days of the record, where few causes have been seen yet: dividing by the share seen makes the mean right and leaves the error large.
It gives one series and no error bar.

## In maths

```text
x_j ← (x_j / q_j) Σ_i d_{i−j} y_i / μ_i,  μ_i = Σ_j d_{i−j} x_j,  q_j = Σ_i d_{i−j} over the days i of the record; from the counts moved back by the most likely delay, until (1/N) Σ_i (y_i − μ_i)² / μ_i < 1
```

## Contract

The contract `rate_behind_a_delay`, shared with [`mean_delay_shift`](mean_delay_shift.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `counts` | ({element}) | `{count}` |
| input | `delay` | ({lag}) | `1` |
| output | `rate` | ({element}) | `{count}` |

Settings: `rounds` = `100`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*K*N*D` | derived: each round delays the guess and then the ratios, a product and a sum for each of the N days and D lags, twice |
| memory | `4*N + D` | derived: the counts, the guess, its prediction and the share seen, N numbers each, and the D chances of the delay |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `how_much_magma_is_under_the_field`, clause `volume_from_the_uplift`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `how_much_of_the_river_came_from_the_volcano`, clause `what_share_each_water_supplied`: wrong answer (asked for shares_of_the_sources; it gives best_estimate).
- `invert_basin_emissions`, clause `invert_emissions_analytically`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `when_were_the_dead_of_1918_infected`, clause `date_the_infections`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: integrix, functax, gaussx, argminax, filterax, vardax, pyrox, plumax and sesmax at the commits geostack pins, for: richardson lucy, deconvol, convol. integrix has a convolution; nothing undoes one.

## Other notations

```tex
\rEst{q_j} = \sum_{i} \rIn{d_{i-j}}, \text{ and } \rEst{\mu_i} = \sum_{j} \rIn{d_{i-j}} \rOut{x_j}
\rOut{x_j} \leftarrow \frac{\rOut{x_j}}{\rEst{q_j}} \sum_{i} \rIn{d_{i-j}} \frac{\rIn{y_i}}{\rEst{\mu_i}}, \text{ at most } \rPar{K} \text{ times}
```

```numpy
ratio = counts / np.convolve(rate, delay)[:n]
rate *= np.convolve(ratio[::-1], delay)[:n][::-1] / seen
```

```jax
def richardson_lucy_deconvolution(
    counts: Float[Array, "element"], delay: Float[Array, "lag"], *, rounds: int = 100
) -> Float[Array, "element"]:
    days = jnp.arange(counts.size)

    def delayed(rate):
        # Σ_j d_{i−j} x_j, one lag at a time: no N by N matrix
        return jnp.convolve(rate, delay)[: days.size]

    def traced_back(reports):
        # Σ_i d_{i−j} r_i, the same sum with time reversed
        return delayed(reports[::-1])[::-1]

    # q_j = Σ_i d_{i−j}; a day none of whose causes is seen yet stays as guessed
    seen = traced_back(jnp.ones_like(counts))
    share = jnp.where(seen > 0, seen, 1.0)

    def correct(rate, _):
        # μ_i = Σ_j d_{i−j} x_j
        predicted = jnp.maximum(delayed(rate), 1e-12)
        # x_j ← (x_j / q_j) Σ_i d_{i−j} y_i / μ_i
        ratio = traced_back(counts / predicted)
        improved = jnp.where(seen > 0, rate * ratio / share, rate)
        # stop once the misfit is what counting noise alone would give
        misfit = jnp.mean((counts - predicted) ** 2 / predicted)
        return jnp.where(misfit < 1, rate, improved), None

    # the counts moved back by the most likely delay, the last one held; none zero
    first = counts[jnp.minimum(days + jnp.argmax(delay), counts.size - 1)]
    rate, _ = jax.lax.scan(correct, jnp.maximum(first, 1e-3), None, length=rounds)
    return rate
```

```rust
fn richardson_lucy_deconvolution(counts: ArrayView1<f64>, delay: ArrayView1<f64>, rounds: usize) -> Array1<f64> {
    let days = counts.len();
    // Σ_j d_{i−j} x_j, one lag at a time: no N by N matrix
    let delayed = |rate: &Array1<f64>| {
        Array1::from_shape_fn(days, |i| (0..delay.len().min(i + 1)).map(|k| delay[k] * rate[i - k]).sum::<f64>())
    };
    // Σ_i d_{i−j} r_i
    let traced_back = |reports: &Array1<f64>| {
        Array1::from_shape_fn(days, |j| (0..delay.len().min(days - j)).map(|k| delay[k] * reports[j + k]).sum::<f64>())
    };
    // q_j = Σ_i d_{i−j}
    let seen = traced_back(&Array1::ones(days));
    // the counts moved back by the most likely delay, the last one held; none zero
    let mode = (0..delay.len()).fold(0, |best, k| if delay[k] > delay[best] { k } else { best });
    let mut rate = Array1::from_shape_fn(days, |j| counts[(j + mode).min(days - 1)].max(1e-3));
    for _ in 0..rounds {
        // μ_i = Σ_j d_{i−j} x_j
        let predicted = delayed(&rate).mapv(|m| m.max(1e-12));
        // stop once the misfit is what counting noise alone would give
        let misfit = (&counts - &predicted).mapv(|e| e * e) / &predicted;
        if misfit.sum() / (days as f64) < 1.0 {
            break;
        }
        // x_j ← (x_j / q_j) Σ_i d_{i−j} y_i / μ_i; a day not seen yet stays as guessed
        let ratio = traced_back(&(&counts / &predicted));
        for j in 0..days {
            if seen[j] > 0.0 {
                rate[j] *= ratio[j] / seen[j];
            }
        }
    }
    rate
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Richardson (1972), Bayesian-Based Iterative Method of Image Restoration, Journal of the Optical Society of America 62, 55–59, [doi:10.1364/JOSA.62.000055](https://doi.org/10.1364/JOSA.62.000055)
- Lucy (1974), An iterative technique for the rectification of observed distributions, The Astronomical Journal 79, 745–754, [doi:10.1086/111605](https://doi.org/10.1086/111605)
- Goldstein, Dushoff, Ma, Plotkin, Earn and Lipsitch (2009), Reconstructing influenza incidence by deconvolution of daily mortality time series, PNAS 106, 21825–21829, [doi:10.1073/pnas.0902958106](https://doi.org/10.1073/pnas.0902958106) (the share seen, the first guess and the rule for stopping)
