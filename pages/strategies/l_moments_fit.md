# l_moments_fit

Also called: method of L-moments.

Taught in: maths (chapter 15).

Verb: `fit_distribution`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Parameters chosen so that the family's first few L-moments equal those of the sample.

## What the name hides

That it has no place for a covariate: every member of the sample is treated as a draw from one distribution.

## In maths

```text
solve λ_r(θ) = l_r for r = 1 … p, l_r the unbiased sample L-moments from the ordered values (l₁ = b₀, l₂ = 2b₁ − b₀, l₃ = 6b₂ − 6b₁ + b₀, b_r the probability-weighted moments); a Gaussian has μ = l₁ and σ = l₂ √π; a GEV has Hosking's (1985) approximation k = 7.8590c + 2.9554c², c = 2/(3 + t₃) − ln 2/ln 3, t₃ = l₃/l₂, σ = l₂ k / ((1 − 2^{−k}) Γ(1 + k)), μ = l₁ − σ (1 − Γ(1 + k)) / k, and ξ = −k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| output | `mean` | (param) | `{parameter}` |

Settings: `family` = `gaussian`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `stationary` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `chance_of_a_hot_year`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `fit_hottest_day_of_the_year`, clause `fit_hottest_day_against_warming`: wrong answer (needs stationary = True; declared False).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives best_estimate).
- `how_big_are_the_large_leaks`, clause `fit_large_leaks`: undetermined (needs stationary, which the sentence does not declare).
- `how_fast_do_the_operators_we_told_stop_their_leaks`, clause `what_share_is_stopped_by_the_deadline`: wrong answer (asked for share_acted_on_by_a_deadline; it gives best_estimate).
- `learn_the_noise_of_an_ocean_section`, clause `learn_unforeseen_sea_level`: wrong answer (asked for noise_that_explains_the_misfits; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes for "l_moment", "lmoment" and "L-moment", and pyrox-xtreme at ef0ce2b, whose moment functions are the variance, skewness and kurtosis of a family, not sample L-moments.
Nothing found.

## Other notations

```tex
\rEst{b_r} = \frac{1}{n} \sum_i \rEst{x_{(i)}} \prod_{j=1}^{r} \frac{i - j}{n - j}, \text{ the } \rEst{x_{(i)}} \text{ the sorted } \rIn{x_i}; \ \rEst{l_1} = \rEst{b_0}, \ \rEst{l_2} = 2 \rEst{b_1} - \rEst{b_0}, \ \rEst{l_3} = 6 \rEst{b_2} - 6 \rEst{b_1} + \rEst{b_0}
\rOut{\hat{\gvect{\theta}}} \text{ with } \lambda_r(\rOut{\hat{\gvect{\theta}}}) = \rEst{l_r}: (\rEst{l_1}, \rEst{l_2} \sqrt{\pi}) \text{ for a Gaussian, Hosking's approximation for a GEV}
```

```numpy
l1, l2, l3 = sample_l_moments(np.sort(sample))
```

```jax
def l_moments_fit(sample: Float[Array, "sample"], *, family: str = "gaussian") -> Float[Array, "param"]:
    size = sample.size
    ordered = jnp.sort(sample)
    rank = jnp.arange(size)
    # b_r = (1/n) Σ_i x_(i) Π_{j=1}^{r} (i − j)/(n − j), with i counted from 1
    b0 = jnp.mean(ordered)
    b1 = jnp.mean(ordered * rank / (size - 1))
    b2 = jnp.mean(ordered * rank * (rank - 1) / ((size - 1) * (size - 2)))
    # l₁, l₂, l₃
    l1, l2, l3 = b0, 2 * b1 - b0, 6 * b2 - 6 * b1 + b0
    if family == "gaussian":
        # μ = l₁, σ = l₂ √π
        return jnp.stack([l1, l2 * jnp.sqrt(jnp.pi)])
    # GEV, Hosking (1985): k from t₃ = l₃ / l₂
    c = 2 / (3 + l3 / l2) - jnp.log(2) / jnp.log(3)
    k = 7.8590 * c + 2.9554 * c**2
    gamma = jnp.exp(jax.scipy.special.gammaln(1 + k))
    scale = l2 * k / ((1 - 2 ** (-k)) * gamma)
    location = l1 - scale * (1 - gamma) / k
    # ξ = −k, positive for a heavy upper tail
    return jnp.stack([location, scale, -k])
```

```rust
fn l_moments_fit(sample: ArrayView1<f64>, family: &str) -> Array1<f64> {
    let size = sample.len() as f64;
    let mut ordered = sample.to_vec();
    ordered.sort_by(|a, b| a.partial_cmp(b).unwrap());
    // b_r = (1/n) Σ_i x_(i) Π_{j=1}^{r} (i − j)/(n − j), with i counted from 1
    let (mut b0, mut b1, mut b2) = (0.0, 0.0, 0.0);
    for (i, &x) in ordered.iter().enumerate() {
        let rank = i as f64;
        b0 += x / size;
        b1 += x * rank / (size - 1.0) / size;
        b2 += x * rank * (rank - 1.0) / ((size - 1.0) * (size - 2.0)) / size;
    }
    // l₁, l₂, l₃
    let (l1, l2, l3) = (b0, 2.0 * b1 - b0, 6.0 * b2 - 6.0 * b1 + b0);
    if family == "gaussian" {
        // μ = l₁, σ = l₂ √π
        return array![l1, l2 * std::f64::consts::PI.sqrt()];
    }
    // GEV, Hosking (1985): k from t₃ = l₃ / l₂
    let c = 2.0 / (3.0 + l3 / l2) - 2f64.ln() / 3f64.ln();
    let k = 7.8590 * c + 2.9554 * c * c;
    let g = statrs::function::gamma::gamma(1.0 + k);
    let scale = l2 * k / ((1.0 - 2f64.powf(-k)) * g);
    let location = l1 - scale * (1.0 - g) / k;
    // ξ = −k, positive for a heavy upper tail
    array![location, scale, -k]
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hosking (1990), L-Moments: Analysis and Estimation of Distributions Using Linear Combinations of Order Statistics, Journal of the Royal Statistical Society B 52, 105–124, [doi:10.1111/j.2517-6161.1990.tb01775.x](https://doi.org/10.1111/j.2517-6161.1990.tb01775.x)
