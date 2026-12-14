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
N²(z) = −(g / ρ₀) ∂ρ/∂z,  z upward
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
| `function` | `stratification_per_depth` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `L` | illustrative |
| memory | `L` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives stratification_per_depth).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives stratification_per_depth).
- `stratification_under_a_float`, clause `stratification_of_a_column`: admitted. It is in the plan selection chose.
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching_per_location; it gives stratification_per_depth).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives stratification_per_depth).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives stratification_per_depth).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`brunt_vaisala_frequency`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py#L837) in `packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py`

How the code differs from this entry:
The derivative is exact for a quadratic at an inner level, however uneven the levels, and one-sided at the two ends.

## Other notations

```tex
N^2(z) = -\frac{g}{\rho_0} \frac{\partial \rho}{\partial z}
```

```numpy
frequency_squared = 9.81 / 1025.0 * np.gradient(density, depth)
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- Vallis (2017), Atmospheric and Oceanic Fluid Dynamics, 2nd ed., Cambridge
- Alvera-Azcárate et al. (2026), EGUsphere, doi:10.5194/egusphere-2026-7469
