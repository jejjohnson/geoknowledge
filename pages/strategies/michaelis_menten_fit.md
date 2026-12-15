# michaelis_menten_fit

Also called: Monod fit, saturating uptake.

Taught in: chemistry biology (chapter 17).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the maximum rate and the half-saturation concentration of an uptake that rises with the substrate and saturates, by nonlinear least squares on the rates measured at several concentrations.

## What the name hides

That the form comes from a quasi-steady state of one enzyme and one substrate: a community of microbes, or a second limiting substrate, can look saturating for other reasons.
That the two parameters trade off when no concentration reaches saturation.
That linearised fits (Lineweaver–Burk) weight the smallest rates most.

## In maths

```text
v(S) = V_max S / (K_m + S), fitted by least squares: started from the Hanes–Woolf line S/v = K_m/V_max + S/V_max, then 20 Gauss–Newton steps on (V_max, K_m), each a 2 × 2 normal system solved by Cramer's rule
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `concentration` | (sample) | `{concentration}` |
| input | `rate` | (sample) | `{rate}` |
| output | `maximum_rate` | scalar | `{rate}` |
| output | `half_saturation` | scalar | `{concentration}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `saturating_rate_parameters` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "michaelis", "monod" and "half_saturation".
No library fits saturating uptake.

## Other notations

```tex
(\rOut{V_\text{max}}, \rOut{K_m}) = \mathrm{argmin} \sum_i \left( \rIn{v_i} - \frac{\rOut{V_\text{max}} \rIn{S_i}}{\rOut{K_m} + \rIn{S_i}} \right)^2
```

```numpy
(maximum_rate, half_saturation), _ = scipy.optimize.curve_fit(lambda s, v, k: v * s / (k + s), concentration, rate)
```

```jax
def michaelis_menten_fit(
    concentration: Float[Array, "sample"], rate: Float[Array, "sample"], *, iterations: int = 20
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    # --- start: the Hanes–Woolf line S/v = K_m/V_max + S/V_max ---
    ratio = concentration / rate
    centred_concentration = concentration - jnp.mean(concentration)
    centred_ratio = ratio - jnp.mean(ratio)
    slope = jnp.sum(centred_concentration * centred_ratio) / jnp.sum(centred_concentration**2)
    intercept = jnp.mean(ratio) - slope * jnp.mean(concentration)
    start = jnp.stack([1.0 / slope, intercept / slope])

    # --- Gauss–Newton on (V_max, K_m) ---
    def step(_, params):
        maximum, half = params[0], params[1]
        # S / (K_m + S)
        saturation = concentration / (half + concentration)
        # r = v − V_max S / (K_m + S)
        residual = rate - maximum * saturation
        # ∂v/∂V_max = S/(K_m+S), ∂v/∂K_m = −V_max S/(K_m+S)²
        d_maximum = saturation
        d_half = -maximum * saturation / (half + concentration)
        # JᵀJ = [[a, b], [b, c]] and Jᵀr = (g_V, g_K)
        a = jnp.sum(d_maximum**2)
        b = jnp.sum(d_maximum * d_half)
        c = jnp.sum(d_half**2)
        g_maximum = jnp.sum(d_maximum * residual)
        g_half = jnp.sum(d_half * residual)
        # Δ = (JᵀJ)⁻¹ Jᵀr by Cramer's rule
        determinant = a * c - b * b
        delta_maximum = (c * g_maximum - b * g_half) / determinant
        delta_half = (a * g_half - b * g_maximum) / determinant
        return jnp.stack([maximum + delta_maximum, half + delta_half])

    fitted = jax.lax.fori_loop(0, iterations, step, start)
    return fitted[0], fitted[1]
```

```rust
fn michaelis_menten_fit(concentration: ArrayView1<f64>, rate: ArrayView1<f64>, iterations: usize) -> (f64, f64) {
    // --- start: the Hanes–Woolf line S/v = K_m/V_max + S/V_max ---
    let ratio = &concentration / &rate;
    let (mean_s, mean_ratio) = (concentration.mean().unwrap(), ratio.mean().unwrap());
    let covariance: f64 = concentration.iter().zip(&ratio).map(|(&s, &q)| (s - mean_s) * (q - mean_ratio)).sum();
    let variance: f64 = concentration.iter().map(|&s| (s - mean_s).powi(2)).sum();
    let slope = covariance / variance;
    let intercept = mean_ratio - slope * mean_s;
    let (mut maximum, mut half) = (1.0 / slope, intercept / slope);
    // --- Gauss–Newton on (V_max, K_m) ---
    for _ in 0..iterations {
        let (mut a, mut b, mut c, mut g_maximum, mut g_half) = (0.0, 0.0, 0.0, 0.0, 0.0);
        for (&s, &v) in concentration.iter().zip(rate.iter()) {
            // ∂v/∂V_max = S/(K_m+S), ∂v/∂K_m = −V_max S/(K_m+S)², r = v − V_max S/(K_m+S)
            let saturation = s / (half + s);
            let d_half = -maximum * saturation / (half + s);
            let residual = v - maximum * saturation;
            // JᵀJ = [[a, b], [b, c]] and Jᵀr = (g_V, g_K)
            a += saturation * saturation;
            b += saturation * d_half;
            c += d_half * d_half;
            g_maximum += saturation * residual;
            g_half += d_half * residual;
        }
        // Δ = (JᵀJ)⁻¹ Jᵀr by Cramer's rule
        let determinant = a * c - b * b;
        maximum += (c * g_maximum - b * g_half) / determinant;
        half += (a * g_half - b * g_maximum) / determinant;
    }
    (maximum, half)
}
```

## Sources

- Michaelis and Menten (1913), Biochem. Z. 49, 333–369
