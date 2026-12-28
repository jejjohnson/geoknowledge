# hilbert_space_features

Also called: HSGP, Hilbert-space Gaussian process, reduced-rank Gaussian process.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Write a stationary covariance as a sum of sine waves that vanish at the ends of a box drawn wider than the data, each weighted by the covariance's spectral density.

## What the name hides

The box: it must be wider than the data by several length scales, or the function is pulled to zero at its ends, and a wider box needs more waves for the same detail.
Both choices move when the length scale is being fitted.
And that a Matérn covariance needs many more waves than a smooth one.

## In maths

```text
k(x, x′) ≈ Σ_j φ_j(x) φ_j(x′);  ω_j = πj / (2L), φ_j(x) = √S(ω_j) sin(ω_j (x − x̄ + L)) / √L, j = 1 … P;  S(ω) = s² √(2π) ℓ exp(−ℓ²ω²/2) for the squared-exponential kernel, x̄ the middle of the data, L the half-width of the box
```

## Contract

The contract `features_of_a_covariance`, shared with [`bayesian_fourier_features`](bayesian_fourier_features.md), [`midpoint_fourier_features`](midpoint_fourier_features.md).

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
| time | `2*N*P` | derived: one phase and one sine for each of the N points and P features |
| memory | `N*P` | derived: the N by P features |
| accuracy | `2*2.71828**(0 - ((r**2 + 12.566*P)**0.5 - r)**2/8)` | derived: relative to s²: with a box c times the record, the waves stop at the frequency b = πP/(c r) over 1/ℓ, and the nearest mirror image is (c − 1) r length scales away; both errors are near exp(−b²/2) when (c − 1) r = b, that is b (b + r) = πP, with r the length of the record over the length scale |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `track_covariance_features_v1` | referee | hilbert_space_features | largest error 3e-06 (baseline), 3.4e-15 (twice_the_features), 0.17 (four_times_the_track), 0.0031 (rough_covariance) | `evidence/geobench/track_covariance_features_v1.json` |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: admitted. It is in the plan selection chose.
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`LaplaceEigenfunctionFeatures`](https://github.com/jejjohnson/kernellib/blob/80e032af51e2f39528a3355318d2f0f09ccf84b3/src/kernellib/_spectral/_laplace.py#L37) in `src/kernellib/_spectral/_laplace.py`

How the code differs from this entry:
Any number of dimensions, and any kernel with a spectral density.
The box is a factor times the largest distance from zero, so the inputs must be centred first; the entry centres them itself.

## Other notations

```tex
\rEst{\omega_j} = \frac{\pi j}{2 \rPar{L}}, \text{ and } \rEst{\bar{x}} = \frac{1}{2} (\min_n \rIn{x_n} + \max_n \rIn{x_n})
\rOut{\Phi_{nj}} = \sqrt{\rPar{S}(\rEst{\omega_j})} \sin(\rEst{\omega_j} (\rIn{x_n} - \rEst{\bar{x}} + \rPar{L})) / \sqrt{\rPar{L}}, \text{ with } \rPar{S}(\omega) = \rPar{s^2} \sqrt{2 \pi} \rPar{\ell} \exp(-\rPar{\ell}^2 \omega^2 / 2)
```

```numpy
frequencies = np.pi * np.arange(1, count + 1) / (2 * box)
density = variance * np.sqrt(2 * np.pi) * length_scale * np.exp(-((length_scale * frequencies) ** 2) / 2)
centred = positions - (positions.min() + positions.max()) / 2
features = np.sin(np.outer(centred + box, frequencies)) * np.sqrt(density / box)
```

```jax
def hilbert_space_features(
    positions: Float[Array, "element"],
    *,
    variance: float,
    length_scale: float,
    box: float,
    count: int,
) -> Float[Array, "element feature"]:
    # ω_j = πj / (2L), and S(ω) = s² √(2π) ℓ exp(−ℓ²ω²/2)
    frequencies = jnp.pi * jnp.arange(1, count + 1) / (2 * box)
    density = variance * jnp.sqrt(2 * jnp.pi) * length_scale
    density = density * jnp.exp(-((length_scale * frequencies) ** 2) / 2)
    # √S(ω_j) sin(ω_j (x − x̄ + L)) / √L
    middle = (jnp.min(positions) + jnp.max(positions)) / 2
    phases = einx.multiply("n, j -> n j", positions - middle + box, frequencies)
    return jnp.sin(phases) * jnp.sqrt(density / box)
```

```rust
fn hilbert_space_features(
    positions: ArrayView1<f64>,
    variance: f64,
    length_scale: f64,
    box_half_width: f64,
    count: usize,
) -> Array2<f64> {
    use std::f64::consts::PI;
    let low = positions.iter().cloned().fold(f64::INFINITY, f64::min);
    let high = positions.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
    let middle = 0.5 * (low + high);
    Array2::from_shape_fn((positions.len(), count), |(n, j)| {
        // ω_j = πj / (2L), and S(ω) = s² √(2π) ℓ exp(−ℓ²ω²/2)
        let frequency = PI * (j + 1) as f64 / (2.0 * box_half_width);
        let density = variance * (2.0 * PI).sqrt() * length_scale
            * (-0.5 * (length_scale * frequency).powi(2)).exp();
        // √S(ω_j) sin(ω_j (x − x̄ + L)) / √L
        let phase = frequency * (positions[n] - middle + box_half_width);
        phase.sin() * (density / box_half_width).sqrt()
    })
}
```

## Sources

- Solin and Särkkä (2020), Hilbert space methods for reduced-rank Gaussian process regression, Stat. Comput. 30, 419–446, [doi:10.1007/s11222-019-09886-w](https://doi.org/10.1007/s11222-019-09886-w)
- Riutort-Mayol et al. (2023), Practical Hilbert space approximate Bayesian Gaussian processes for probabilistic programming, Stat. Comput. 33, 17, [doi:10.1007/s11222-022-10167-2](https://doi.org/10.1007/s11222-022-10167-2)
