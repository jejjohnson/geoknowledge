# bayesian_fourier_features

Also called: BFF, Bayesian quadrature Fourier features.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Write a stationary covariance as a sum of cosines and sines at chosen frequencies, with weights from a Gaussian process fitted to the integrand of its Fourier integral.

## What the name hides

That at the same number of features evenly spaced frequencies and sine waves in a box are closer to the covariance: in geobench some hundreds of times closer for a smooth covariance and two to three times for a rough one, each rule at its best setting (with far too few features for the record, none of the three is of use): the weights are only as good as the frequencies, and the crowding of Chebyshev nodes at the ends of the interval wastes them.
That the variance the quadrature states is the same at every separation and does not see how fast the integrand turns, so with too few features it is far below the error.
And two more choices, the length scale of the quadrature's own kernel and its jitter, which sets a floor on the error.
It is worth another look when the frequencies cannot be placed freely (given by an instrument or an earlier fit), which the bench has not tested.

## In maths

```text
k(x, x′) ≈ Σ_m φ_m(x) φ_m(x′);  u_i = B cos(π (2i − 1) / (4M)), i = 1 … 2M, M = P/2;  b = K_Q⁻¹ z, K_Q,ij = exp(−(u_i − u_j)² / (2ℓ_Q²)) + ε 𝟙(i = j), z_i = ∫_{−B}^{B} exp(−(u − u_i)² / (2ℓ_Q²)) du;  w_m = 2 max(b_m, 0) p(u_m) for the M nodes above zero;  φ = s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ)); the variance stated is v = ∬ k_Q − zᵀ b
```

## Contract

The contract `features_of_a_covariance`, shared with [`hilbert_space_features`](hilbert_space_features.md), [`midpoint_fourier_features`](midpoint_fourier_features.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| output | `features` | ({element}, feature) | `{value}` |

Settings: `kernel` = `squared_exponential`, `jitter` = `1e-10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `covariance_as_a_product_of_features` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*N*P + P**3/3` | derived: the N by P features, and one Cholesky factor of the P by P kernel between the nodes |
| memory | `N*P + P**2` | derived: the features, and the kernel between the nodes |
| accuracy | `2*2.71828**(0 - ((r**2 + 8*P)**0.5 - r)**2/8)` | derived: relative to s², at best: P nodes crowded at the ends as a polynomial rule's are resolve the integrand up to a separation near 2P/B length scales, where even spacing reaches πP/B, so B (B + r) = 2P; the floor the jitter sets is left out, with r the length of the record over the length scale |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `track_covariance_features_v1` | referee | hilbert_space_features | largest error 0.0026 (baseline), 1.1e-07 (twice_the_features), 0.32 (four_times_the_track), 0.0077 (rough_covariance) | `evidence/geobench/track_covariance_features_v1.json` |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: admitted. No plan with it is feasible: error 0.01 over 0.001.
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives covariance_as_a_product_of_features).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives covariance_as_a_product_of_features).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives covariance_as_a_product_of_features).

## In GeoStack

Searched for and not found.
Searched: kernellib, gaussx, functax, integrix and pyrox at the commits geostack pins, for: bayesian fourier, bayesian quadrature, kernel mean. integrix's bayes_quad returns an integral and its error, not the weights the features need, and kernellib has only the kernel means.
Planned as an option in jejjohnson/kernellib#347 and #348, with the open question of when it wins in #349.

## Other notations

```tex
\rEst{u_i} = \rPar{B} \cos(\frac{\pi (2 i - 1)}{4 \rPar{M}}), \text{ and } [\rEst{\mat{K}_Q}]_{ij} = \exp(-\frac{(\rEst{u_i} - \rEst{u_j})^2}{2 \rPar{\ell_Q}^2}) + \varepsilon \mathbb{1}(i = j)
[\rEst{\vect{z}}]_i = \int_{-\rPar{B}}^{\rPar{B}} \exp(-\frac{(u - \rEst{u_i})^2}{2 \rPar{\ell_Q}^2}) \mathrm{d}u, \text{ and } \rEst{\vect{b}} = \rEst{\mat{K}_Q}^{-1} \rEst{\vect{z}}
\rEst{w_m} = 2 \max([\rEst{\vect{b}}]_m, 0) \rPar{p}(\rEst{u_m}), \text{ and } \rOut{\gmat{\Phi}}_{n, (m, M + m)} = \sqrt{\rPar{s^2} \rEst{w_m}} (\cos(\rEst{u_m} \rIn{x_n} / \rPar{\ell}), \sin(\rEst{u_m} \rIn{x_n} / \rPar{\ell}))
```

```numpy
gram = np.exp(-(np.subtract.outer(nodes, nodes) ** 2) / (2 * scale**2)) + jitter * np.eye(nodes.size)
means = scale * np.sqrt(np.pi / 2) * (erf((half_width - nodes) / (np.sqrt(2) * scale)) + erf((half_width + nodes) / (np.sqrt(2) * scale)))
weights = np.linalg.solve(gram, means)
```

```jax
def bayesian_fourier_features(
    positions: Float[Array, "element"],
    *,
    variance: float,
    length_scale: float,
    half_width: float,
    quadrature_scale: float,
    frequencies: int,
    jitter: float = 1e-10,
) -> Float[Array, "element feature"]:
    # u_i = B cos(π (2i − 1) / (4M)), the first M above zero
    angles = jnp.pi * (2 * jnp.arange(2 * frequencies) + 1) / (4 * frequencies)
    nodes = half_width * jnp.cos(angles)
    # K_Q between the nodes, and z, its integral over (−B, B)
    distance = einx.subtract("i, j -> i j", nodes, nodes)
    gram = jnp.exp(-(distance**2) / (2 * quadrature_scale**2))
    gram = gram + jitter * jnp.eye(nodes.size)
    reach = jnp.sqrt(2) * quadrature_scale
    ends = jax.scipy.special.erf((half_width - nodes) / reach)
    ends = ends + jax.scipy.special.erf((half_width + nodes) / reach)
    means = quadrature_scale * jnp.sqrt(jnp.pi / 2) * ends
    # b = K_Q⁻¹ z, and w_m = 2 max(b_m, 0) p(u_m)
    solved = jnp.linalg.solve(gram, means)[:frequencies]
    kept = nodes[:frequencies]
    weights = 2 * jnp.maximum(solved, 0.0) * jax.scipy.stats.norm.pdf(kept)
    # s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ))
    phases = einx.multiply("n, m -> n m", positions / length_scale, kept)
    waves = jnp.concatenate([jnp.cos(phases), jnp.sin(phases)], axis=1)
    return waves * jnp.sqrt(variance * jnp.tile(weights, 2))
```

```rust
fn bayesian_fourier_features(
    positions: ArrayView1<f64>,
    variance: f64,
    length_scale: f64,
    half_width: f64,
    quadrature_scale: f64,
    frequencies: usize,
    jitter: f64,
) -> Array2<f64> {
    use std::f64::consts::PI;
    let count = 2 * frequencies;
    // u_i = B cos(π (2i − 1) / (4M)), the first M above zero
    let nodes = Array1::from_shape_fn(count, |i| {
        half_width * (PI * (2 * i + 1) as f64 / (4 * frequencies) as f64).cos()
    });
    // K_Q between the nodes, and z, its integral over (−B, B)
    let gram = Array2::from_shape_fn((count, count), |(i, j)| {
        let distance = (nodes[i] - nodes[j]) / quadrature_scale;
        (-0.5 * distance * distance).exp() + if i == j { jitter } else { 0.0 }
    });
    let reach = 2.0_f64.sqrt() * quadrature_scale;
    let means = nodes.mapv(|u| {
        quadrature_scale * (PI / 2.0).sqrt()
            * (erf((half_width - u) / reach) + erf((half_width + u) / reach))
    });
    // b = K_Q⁻¹ z
    let solved = gram.solve(&means).unwrap();
    Array2::from_shape_fn((positions.len(), count), |(n, column)| {
        let m = column % frequencies;
        // w_m = 2 max(b_m, 0) p(u_m)
        let density = (-0.5 * nodes[m] * nodes[m]).exp() / (2.0 * PI).sqrt();
        let scale = (variance * 2.0 * solved[m].max(0.0) * density).sqrt();
        // s √w_m (cos(u_m x / ℓ), sin(u_m x / ℓ))
        let phase = nodes[m] * positions[n] / length_scale;
        scale * if column < frequencies { phase.cos() } else { phase.sin() }
    })
}
```

## Sources

- Galvis-Florez, Whittle, Osborne and Särkkä (2026), Bayesian Fourier Features, AISTATS, PMLR 300, https://openreview.net/forum?id=WVEVvwrUxx
