# midpoint_fourier_features

Also called: regular Fourier features, deterministic Fourier features.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Write a stationary covariance as a sum of cosines and sines at evenly spaced frequencies, each weighted by how much of the covariance's variance lies there.

## What the name hides

That a sum of evenly spaced waves repeats: past a separation of πP / B length scales the covariance comes back, so the number of features grows with the length of the record over its length scale.
That the cut-off B trades the variance beyond it against that return; the best B needs the length of the record.
And that a rough covariance (a Matérn) has variance at every frequency, so its error falls slowly whatever the rule.

## In maths

```text
k(x, x′) ≈ Σ_m φ_m(x) φ_m(x′);  u_m = (m − ½) B / M, w_m = 2 (B / M) p(u_m), m = 1 … M = P/2, p the standard normal density (the squared-exponential kernel's spectrum);  φ = s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ)); B from B (B + r) = πP, r the length of the record over ℓ, which makes the two errors equal
```

## Contract

The contract `features_of_a_covariance`, shared with [`bayesian_fourier_features`](bayesian_fourier_features.md), [`hilbert_space_features`](hilbert_space_features.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| output | `features` | ({element}, feature) | `{value}` |

Settings: `kernel` = `squared_exponential`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `covariance_as_a_product_of_features` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*N*P` | derived: one phase and one cosine or sine for each of the N points and P features |
| memory | `N*P` | derived: the N by P features |
| accuracy | `2*2.71828**(0 - ((r**2 + 12.566*P)**0.5 - r)**2/8)` | derived: relative to s²: the variance beyond the cut-off B and the copy of the covariance that returns at the separation πP/B are both near exp(−B²/2) when B (B + r) = πP, with r the length of the record over the length scale |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `track_covariance_features_v1` | referee | hilbert_space_features | largest error 4.2e-06 (baseline), 1e-15 (twice_the_features), 0.14 (four_times_the_track), 0.0024 (rough_covariance) | `evidence/geobench/track_covariance_features_v1.json` |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: admitted. A feasible plan uses it, but a faster one was chosen.
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).

## In GeoStack

Searched for and not found.
Searched: kernellib, gaussx, functax, integrix and pyrox at the commits geostack pins, for: fourier features, midpoint, trapezoid, spectral quadrature. kernellib's RandomFourierFeatures draws its frequencies at random; none takes them evenly spaced.
Planned in jejjohnson/kernellib#348.

## Other notations

```tex
\rEst{u_m} = (m - \frac{1}{2}) \rPar{B} / \rPar{M}, \text{ and } \rEst{w_m} = 2 \frac{\rPar{B}}{\rPar{M}} \rPar{p}(\rEst{u_m})
\rOut{\gmat{\Phi}}_{n, (m, M + m)} = \sqrt{\rPar{s^2} \rEst{w_m}} (\cos(\rEst{u_m} \rIn{x_n} / \rPar{\ell}), \sin(\rEst{u_m} \rIn{x_n} / \rPar{\ell}))
```

```numpy
nodes = (np.arange(count) + 0.5) * half_width / count
weights = 2 * half_width / count * np.exp(-(nodes**2) / 2) / np.sqrt(2 * np.pi)
phases = np.outer(positions / length_scale, nodes)
features = np.sqrt(variance) * np.hstack([np.cos(phases), np.sin(phases)]) * np.sqrt(np.tile(weights, 2))
```

```jax
def midpoint_fourier_features(
    positions: Float[Array, "element"],
    *,
    variance: float,
    length_scale: float,
    half_width: float,
    frequencies: int,
) -> Float[Array, "element feature"]:
    # u_m = (m − ½) B / M, and w_m = 2 (B / M) p(u_m)
    nodes = (jnp.arange(frequencies) + 0.5) * half_width / frequencies
    weights = 2 * half_width / frequencies * jax.scipy.stats.norm.pdf(nodes)
    # s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ))
    phases = einx.multiply("n, m -> n m", positions / length_scale, nodes)
    waves = jnp.concatenate([jnp.cos(phases), jnp.sin(phases)], axis=1)
    return waves * jnp.sqrt(variance * jnp.tile(weights, 2))
```

```rust
fn midpoint_fourier_features(
    positions: ArrayView1<f64>,
    variance: f64,
    length_scale: f64,
    half_width: f64,
    frequencies: usize,
) -> Array2<f64> {
    let spacing = half_width / frequencies as f64;
    Array2::from_shape_fn((positions.len(), 2 * frequencies), |(n, column)| {
        // u_m = (m − ½) B / M, and w_m = 2 (B / M) p(u_m)
        let node = ((column % frequencies) as f64 + 0.5) * spacing;
        let density = (-0.5 * node * node).exp() / (2.0 * std::f64::consts::PI).sqrt();
        let scale = (variance * 2.0 * spacing * density).sqrt();
        // s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ))
        let phase = node * positions[n] / length_scale;
        scale * if column < frequencies { phase.cos() } else { phase.sin() }
    })
}
```

## Sources

- Rahimi and Recht (2007), Random features for large-scale kernel machines, NeurIPS 20 (the same features at random frequencies)
- Trefethen and Weideman (2014), The exponentially convergent trapezoidal rule, SIAM Review 56, 385–458, [doi:10.1137/130932132](https://doi.org/10.1137/130932132)
