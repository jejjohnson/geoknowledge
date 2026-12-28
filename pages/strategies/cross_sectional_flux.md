# cross_sectional_flux

Taught in: modelling (chapter 19).

Verb: `quantify_source`, a kind of `inversion`.
Rung: algorithm.
Layer: domain.

A name for two steps: integrate the column mass along lines across the plume, then turn the mean mass per length into a source rate with the wind speed.

## What the name hides

The same steady-plume assumption as the mass-enhancement method, with which it shares its last step.
It needs no plume length, and it needs the wind direction to place the lines.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`transect_integrals`](transect_integrals.md) | `integrate` | Integral of a field along each of several lines drawn across a direction. |
| 2 | [`steady_mass_balance`](steady_mass_balance.md) | `quantify_source` | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |

## In maths

```text
ξₙ = sₙ · ê_φ;  λ_k = (A / h) Σ ΔΩₙ over the plume cells with −h/2 ≤ ξₙ − ζ_k < h/2;  Q = (U_eff / K) Σ_k λ_k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `column_mass` | (obs) | `kg m-2` |
| input | `mask` | (obs) | `1` |
| input | `wind_speed` | scalar | `m s-1` |
| input | `wind_direction` | scalar | `degree` |
| output | `flux` | scalar | `kg s-1` |

Settings: `transects` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `wind_direction_known` = True |
| `distribution` | `calibrated_interval` | `wind_direction_known` = True, `wind_uncertainty_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `2.14*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 6.4e+06 |
| accuracy | `0.20` | illustrative |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `permian_point_source_v1` | referee | matched_filter → scale_by_constant → threshold_mask → cross_sectional_flux | relative error -0.18 to -0.06 over 8 seeds | `evidence/geobench/permian_point_source_v1.json` |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `invert_emissions_analytically`: undetermined (needs wind_direction_known, which the sentence does not declare).

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`CrossSectionalFlux`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L926) in `src/plumax/geo/_src/plume.py`
- [`cross_plume_transects`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/transects.py#L90) in `src/plumax/geo/_src/transects.py`
- [`transect_moments`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/transects.py#L224) in `src/plumax/geo/_src/transects.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling CrossSectionalFlux; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The code reads the column along each line by interpolation, so the result does not depend on how the wind is oriented to the pixel grid.
It returns one flux per transect, and leaves the mean to the caller: a flat profile of flux against distance is its check that the plume is steady.

## Other notations

```tex
\rEst{\hat{\vect{e}}_\phi} = (\sin \rExt{\phi}, \cos \rExt{\phi})
\rEst{\xi_n} = \rCon{\vect{s}_n} \cdot \rEst{\hat{\vect{e}}_\phi}
\rEst{\lambda_k} = \frac{\rCon{A}}{\rCon{h}} \sum_{n \in \rIn{\mathcal{M}} : -\rCon{h} / 2 \le \rEst{\xi_n} - \rEst{\zeta_k} < \rCon{h} / 2} \rIn{\Delta\Omega_n}
\rOut{Q} = \frac{\rExt{U_\text{eff}}}{\rPar{K}} \sum_{k=1}^{\rPar{K}} \rEst{\lambda_k}
```

```numpy
line_density = (column_mass * mask).sum(axis=1) * cell_size
flux = wind_speed * line_density.mean()
```

```jax
def cross_sectional_flux(
    column_mass: GeoArray["y x"],
    mask: GeoArray["y x"],
    wind_speed: Float[Array, ""],
    wind_direction: Float[Array, ""],
    *,
    transects: int = 10,
) -> Float[Array, ""]:
    a, b, c, d, e, f = column_mass.transform
    # A = |a e − b d|, and h the side of a square cell
    cell_area = abs(a * e - b * d)
    cell_size = jnp.sqrt(cell_area)
    mass = jnp.asarray(column_mass.data)
    in_plume = jnp.asarray(mask.data)
    rows, cols = jnp.indices(mass.shape)
    # sₙ, the centre of cell n on the map
    east = a * (cols + 0.5) + b * (rows + 0.5) + c
    north = d * (cols + 0.5) + e * (rows + 0.5) + f
    # ê_φ = (sin φ, cos φ)
    heading = jnp.deg2rad(wind_direction)
    # ξₙ = sₙ · ê_φ
    along = east * jnp.sin(heading) + north * jnp.cos(heading)
    # ζ_k, spread evenly over the plume's extent along the wind
    first = jnp.min(jnp.where(in_plume, along, jnp.inf))
    last = jnp.max(jnp.where(in_plume, along, -jnp.inf))
    steps = (jnp.arange(transects) + 0.5) / transects
    positions = first + (last - first) * steps
    # the plume cells in the band −h/2 ≤ ξₙ − ζ_k < h/2, half open so that a
    # transect on the line between two rows takes one of them
    offset = einx.subtract("y x, transect -> transect y x", along, positions)
    in_band = jnp.logical_and(offset >= -cell_size / 2, offset < cell_size / 2)
    on_line = jnp.logical_and(in_band, in_plume)
    # λ_k = (A / h) ∑ ΔΩₙ over those cells
    line_mass = einx.sum("transect [y x]", jnp.where(on_line, mass, 0.0))
    line_density = cell_area / cell_size * line_mass
    # Q = (U_eff / K) ∑_k λ_k
    flux = wind_speed * jnp.mean(line_density)
    return flux
```

```rust
fn cross_sectional_flux(
    column_mass: &GeoArray<f64>,
    mask: &GeoArray<bool>,
    wind_speed: f64,
    wind_direction: f64,
    transects: usize,
) -> f64 {
    let [a, b, c, d, e, f] = column_mass.transform;
    // A = |a e − b d|, and h the side of a square cell
    let cell_area = (a * e - b * d).abs();
    let cell_size = cell_area.sqrt();
    let heading = wind_direction.to_radians();
    // ξₙ = sₙ · ê_φ, with sₙ the centre of cell n and ê_φ = (sin φ, cos φ)
    let along = Array2::from_shape_fn(column_mass.data.raw_dim(), |(row, col)| {
        let (x, y) = (col as f64 + 0.5, row as f64 + 0.5);
        (a * x + b * y + c) * heading.sin() + (d * x + e * y + f) * heading.cos()
    });
    // the plume's extent along the wind
    let (mut first, mut last) = (f64::INFINITY, f64::NEG_INFINITY);
    Zip::from(&along).and(&mask.data).for_each(|&xi, &inside| {
        if inside {
            first = first.min(xi);
            last = last.max(xi);
        }
    });
    let mut total = 0.0;
    for k in 0..transects {
        // ζ_k, spread evenly over that extent
        let position = first + (last - first) * (k as f64 + 0.5) / transects as f64;
        // λ_k = (A / h) ∑ ΔΩₙ over the plume cells with −h/2 ≤ ξₙ − ζ_k < h/2
        let mut line_mass = 0.0;
        Zip::from(&along)
            .and(&mask.data)
            .and(&column_mass.data)
            .for_each(|&xi, &inside, &mass| {
                let offset = xi - position;
                if inside && offset >= -cell_size / 2.0 && offset < cell_size / 2.0 {
                    line_mass += mass;
                }
            });
        total += cell_area / cell_size * line_mass;
    }
    // Q = (U_eff / K) ∑_k λ_k
    wind_speed * total / transects as f64
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Varon et al. (2018), Atmos. Meas. Tech. 11, 5673–5686, [doi:10.5194/amt-11-5673-2018](https://doi.org/10.5194/amt-11-5673-2018)
