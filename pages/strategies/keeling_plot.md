# keeling_plot

Also called: two-end-member mixing line.

Taught in: chemistry biology (chapter 25).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

The isotopic signature of the source that adds to a background: the intercept of the measured δ against the reciprocal of the concentration.

## What the name hides

That there is one source and one steady background: two sources mixing give the signature of their blend, and a background that drifts over the samples bends the line.
That the intercept is an extrapolation, uncertain when the concentrations span little, and that ordinary least squares biases it when the concentration has errors.

## In maths

```text
δ = δ_s + C_b (δ_b − δ_s) / C, so δ is a line in 1/C whose intercept is the source signature δ_s, fitted by ordinary least squares
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `concentration` | (sample) | `{concentration}` |
| input | `delta` | (sample) | `permil` |
| output | `source_signature` | scalar | `permil` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `isotopic_signature_of_a_source` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "keeling", "isotope", "delta13" and "mixing_line".
No library handles isotopic ratios.

## Other notations

```tex
\rIn{\delta_i} = \rOut{\delta_s} + \frac{\rEst{C_b} (\rEst{\delta_b} - \rOut{\delta_s})}{\rIn{C_i}}
```

```numpy
source_signature = np.polyfit(1.0 / concentration, delta, 1)[1]
```

```jax
def keeling_plot(concentration: Float[Array, "sample"], delta: Float[Array, "sample"]) -> Float[Array, ""]:
    # x = 1/C
    inverse = 1.0 / concentration
    centred_inverse = inverse - jnp.mean(inverse)
    centred_delta = delta - jnp.mean(delta)
    # slope = Σ (x − x̄)(δ − δ̄) / Σ (x − x̄)²
    slope = jnp.sum(centred_inverse * centred_delta) / jnp.sum(centred_inverse**2)
    # δ_s = δ̄ − slope x̄, the line at 1/C = 0
    source_signature = jnp.mean(delta) - slope * jnp.mean(inverse)
    return source_signature
```

```rust
fn keeling_plot(concentration: ArrayView1<f64>, delta: ArrayView1<f64>) -> f64 {
    // x = 1/C
    let inverse = concentration.mapv(|c| 1.0 / c);
    let (mean_inverse, mean_delta) = (inverse.mean().unwrap(), delta.mean().unwrap());
    // slope = Σ (x − x̄)(δ − δ̄) / Σ (x − x̄)²
    let covariance: f64 = inverse.iter().zip(delta.iter()).map(|(&x, &d)| (x - mean_inverse) * (d - mean_delta)).sum();
    let variance: f64 = inverse.iter().map(|&x| (x - mean_inverse).powi(2)).sum();
    // δ_s = δ̄ − slope x̄, the line at 1/C = 0
    mean_delta - covariance / variance * mean_inverse
}
```

## Sources

- Keeling (1958), Geochim. Cosmochim. Acta 13, 322–334, [doi:10.1016/0016-7037(58)90033-4](https://doi.org/10.1016/0016-7037%2858%2990033-4)
- Pataki et al. (2003), Global Biogeochem. Cycles 17, 1022, [doi:10.1029/2001GB001850](https://doi.org/10.1029/2001GB001850)
