# finite_time_lyapunov_exponent

Also called: FTLE, Lagrangian coherent structures.

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

How fast two parcels released side by side at each point separate over a fixed time: the logarithm of the largest stretching of the flow map, over the time.

## What the name hides

The duration, which sets which structures show; forward in time the ridges repel and backward they attract.
That it differentiates the flow map, so the noise of a learned velocity field and the jumps of a linear read between cells show in the ridges.

## In maths

```text
Λ(x₀) = (1 / |T|) ln √λ_max(∇Φᵀ ∇Φ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (particle, coord) | `m` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `exponent` | (particle) | `s-1` |

Settings: `duration_days` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `stretching_per_location` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T*N` | illustrative |
| memory | `N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives stretching_per_location).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives stretching_per_location).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification_per_depth; it gives stretching_per_location).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: admitted. It is in the plan selection chose.
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives stretching_per_location).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives stretching_per_location).

## In GeoStack

**jejjohnson/tracerax** (GeoNumerics), read.
- [`ftle`](https://github.com/jejjohnson/tracerax/blob/102c6ded6f72d2dcd3cab9b6313ace710c1743dd/src/tracerax/_src/analysis/ftle.py#L61) in `src/tracerax/_src/analysis/ftle.py`

How the code differs from this entry:
Pushes tangents through the run by forward mode instead of differencing neighbouring seeds, and splits a long duration into windows so that the product does not overflow.

## Other notations

```tex
\Lambda(\vect{x}_0) = \frac{1}{\vert T \vert} \ln \sqrt{\lambda_\text{max}(\nabla \Phi^\top \nabla \Phi)}
```

```numpy
exponent = np.log(np.sqrt(np.linalg.eigvalsh(np.einsum('nji,njk->nik', jacobian, jacobian))[:, -1])) / abs(duration)
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- Haller (2015), Annu. Rev. Fluid Mech. 47, 137–162
- Alvera-Azcárate et al. (2026), EGUsphere, doi:10.5194/egusphere-2026-7469
