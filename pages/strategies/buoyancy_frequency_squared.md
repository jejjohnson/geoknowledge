# buoyancy_frequency_squared

Also called: N², Brunt–Väisälä frequency, static stability.

Taught in: physics (chapter 8).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How strongly a column resists being stirred vertically, at every level: gravity times how fast density grows with depth, over a reference density.

## What the name hides

That a derivative across uneven levels amplifies the noise of each level, so a profile that looks smooth can give an N² that changes sign from level to level.
That the density must be potential density, or compression with depth is read as stratification.

## In maths

```text
N²(z) = −(g / ρ₀) ∂ρ/∂z, z upward; with depth d = −z, N² = (g / ρ₀) ∂ρ/∂d, the derivative second order between uneven levels and first order at the two ends (as np.gradient)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `density` | (level) | `kg m-3` |
| input | `depth` | (level) | `m` |
| output | `frequency_squared` | (level) | `s-2` |

Settings: `reference_density` = `1025.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `stratification` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `L` | illustrative |
| memory | `L` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives stratification).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives stratification).
- `stratification_under_a_float`, clause `stratification_of_a_column`: admitted. It is in the plan selection chose.
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives stratification).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives stratification).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives stratification).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`brunt_vaisala_frequency`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py#L837) in `packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py`

How the code differs from this entry:
The derivative is exact for a quadratic at an inner level, however uneven the levels, and one-sided at the two ends.

## Other notations

```tex
\rOut{N^2_l} = \frac{\rCon{g}}{\rPar{\rho_0}} \frac{\rEst{h_{l-1}}^2 \rIn{\rho_{l+1}} - \rEst{h_l}^2 \rIn{\rho_{l-1}} + (\rEst{h_l}^2 - \rEst{h_{l-1}}^2) \rIn{\rho_l}}{\rEst{h_{l-1}} \rEst{h_l} (\rEst{h_{l-1}} + \rEst{h_l})}, \text{ with } \rEst{h_l} = \rIn{d_{l+1}} - \rIn{d_l}
\rOut{N^2_1} = \frac{\rCon{g}}{\rPar{\rho_0}} \frac{\rIn{\rho_2} - \rIn{\rho_1}}{\rEst{h_1}} \text{ and likewise at the deepest level}
```

```numpy
frequency_squared = 9.81 / 1025.0 * np.gradient(density, depth)
```

```jax
def buoyancy_frequency_squared(
    density: Float[Array, "level"], depth: Float[Array, "level"], *, reference_density: float = 1025.0, gravity: float = 9.81
) -> Float[Array, "level"]:
    # h_l = d_{l+1} − d_l, the spacings
    spacing = depth[1:] - depth[:-1]
    above, below = spacing[:-1], spacing[1:]
    # ∂ρ/∂d inside: second order between uneven levels
    inner = (above**2 * density[2:] - below**2 * density[:-2] + (below**2 - above**2) * density[1:-1]) / (
        above * below * (above + below)
    )
    # ∂ρ/∂d at the two ends: first order
    first = (density[1] - density[0]) / spacing[0]
    last = (density[-1] - density[-2]) / spacing[-1]
    gradient = jnp.concatenate([first[None], inner, last[None]])
    # N² = (g / ρ₀) ∂ρ/∂d, depth growing downward
    frequency_squared = gravity / reference_density * gradient
    return frequency_squared
```

```rust
fn buoyancy_frequency_squared(
    density: ArrayView1<f64>,
    depth: ArrayView1<f64>,
    reference_density: f64,
    gravity: f64,
) -> Array1<f64> {
    let n = density.len();
    Array1::from_shape_fn(n, |l| {
        // ∂ρ/∂d: first order at the two ends, second order between uneven levels
        let gradient = if l == 0 {
            (density[1] - density[0]) / (depth[1] - depth[0])
        } else if l == n - 1 {
            (density[n - 1] - density[n - 2]) / (depth[n - 1] - depth[n - 2])
        } else {
            let (above, below) = (depth[l] - depth[l - 1], depth[l + 1] - depth[l]);
            (above * above * density[l + 1] - below * below * density[l - 1]
                + (below * below - above * above) * density[l])
                / (above * below * (above + below))
        };
        // N² = (g / ρ₀) ∂ρ/∂d, depth growing downward
        gravity / reference_density * gradient
    })
}
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- Vallis (2017), Atmospheric and Oceanic Fluid Dynamics, 2nd ed., Cambridge, [doi:10.1017/9781107588417](https://doi.org/10.1017/9781107588417)
- Alvera-Azcárate et al. (2026), EGUsphere, [doi:10.5194/egusphere-2026-7469](https://doi.org/10.5194/egusphere-2026-7469)
