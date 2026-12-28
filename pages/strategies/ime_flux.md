# ime_flux

Also called: integrated mass enhancement, IME.

Taught in: operators (chapter 0), modelling (chapter 19).

Verb: `quantify_source`, a kind of `inversion`.
Rung: algorithm.
Layer: domain.

A name for three steps: add up the plume's mass, measure the plume's length, and turn mass per length into a source rate with the wind speed.

## What the name hides

That the last step is an inversion, not an integral: it assumes the plume is steady, so the mass in the mask is what the source emitted in the time the wind takes to cross it.
That the wind in the formula should be an effective speed for the whole plume; the original method calibrates it against simulations, which also absorbs the mass the mask misses.
And how the plume length is defined: the square root of the mask's area here, as in the original; other codes take the largest distance between plume pixels.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`masked_sum`](masked_sum.md) | `integrate` | Total of a field over the cells of a mask, times the cell area. |
| 2 | [`steady_mass_balance`](steady_mass_balance.md) | `quantify_source` | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |

## In maths

```text
IME = A Σ_{n ∈ ℳ} ΔΩₙ;  L = √(N_ℳ A);  Q = U_eff IME / L
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `column_mass` | (obs) | `kg m-2` |
| input | `mask` | (obs) | `1` |
| input | `wind_speed` | scalar | `m s-1` |
| output | `flux` | scalar | `kg s-1` |

Settings: `length` = `sqrt_mask_area`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `wind_uncertainty_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*P` | illustrative |
| memory | `1.17*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 6.4e+06 |
| accuracy | `0.5` | code default |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `permian_point_source_v1` | referee | matched_filter → scale_by_constant → threshold_mask → ime_flux | relative error -0.21 to -0.13 over 8 seeds | `evidence/geobench/permian_point_source_v1.json` |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: admitted. No plan with it is feasible: error 0.52 over 0.25.
- `invert_basin_emissions`, clause `invert_emissions_analytically`: undetermined (needs wind_uncertainty_declared, which the sentence does not declare).

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`IMEEstimate`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L802) in `src/plumax/geo/_src/plume.py`
- [`plume_length`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume_array.py#L371) in `src/plumax/geo/_src/plume_array.py`
- [`pixel_area`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume_array.py#L115) in `src/plumax/geo/_src/plume_array.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling IMEEstimate; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The plume length is the largest distance between plume pixels, or the length of the plume's skeleton, not the square root of the mask's area.
The wind speed is expected to be the calibrated effective speed.
The default uncertainty is 50 % of the flux, from Varon et al. (2018), which the entry now declares too.
The mass sum and the mass balance are inside one operator; only the length is a function of its own.

## Other notations

```tex
\rEst{\mathrm{IME}} = \rCon{A} \sum_{n \in \rIn{\mathcal{M}}} \rIn{\Delta\Omega_n}
\rEst{L} = \sqrt{N_\mathcal{M} \rCon{A}}
\rOut{Q} = \frac{\rExt{U_\text{eff}} \rEst{\mathrm{IME}}}{\rEst{L}}
```

```jax
def ime_flux(
    column_mass: GeoArray["y x"],
    mask: GeoArray["y x"],
    wind_speed: Float[Array, ""],
) -> Float[Array, ""]:
    transform = geoops.carrier.affine_of(column_mass)
    # A = |a e − b d|
    cell_area = abs(transform.determinant)
    in_plume = jnp.asarray(mask.data)
    mass = jnp.asarray(column_mass.data)
    plume_mass = jnp.where(in_plume, mass, 0.0)
    # ∑_{n ∈ ℳ} ΔΩₙ
    summed_mass = einx.sum("[y x]", plume_mass)
    # IME = A ∑_{n ∈ ℳ} ΔΩₙ
    integrated_mass = cell_area * summed_mass
    # N_ℳ = |ℳ|
    plume_cells = einx.sum("[y x]", in_plume)
    # L = √(N_ℳ A)
    plume_length = jnp.sqrt(plume_cells * cell_area)
    # Q = U_eff IME / L
    flux = wind_speed * integrated_mass / plume_length
    return flux
```

```rust
fn ime_flux(column_mass: &GeoArray<f64>, mask: &GeoArray<bool>, wind_speed: f64) -> f64 {
    let [a, b, _, d, e, _] = column_mass.transform;
    // A = |a e − b d|
    let cell_area = (a * e - b * d).abs();
    // ∑_{n ∈ ℳ} ΔΩₙ
    let summed_mass: f64 =
        Zip::from(&column_mass.data)
            .and(&mask.data)
            .fold(
                0.0,
                |total, &mass, &inside| if inside { total + mass } else { total },
            );
    // IME = A ∑_{n ∈ ℳ} ΔΩₙ
    let integrated_mass = cell_area * summed_mass;
    // N_ℳ = |ℳ|
    let plume_cells = mask.data.iter().filter(|&&inside| inside).count() as f64;
    // L = √(N_ℳ A)
    let plume_length = (plume_cells * cell_area).sqrt();
    // Q = U_eff IME / L
    wind_speed * integrated_mass / plume_length
}
```

```numpy
wind_speed * (column_mass[mask].sum() * cell_area) / plume_length
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Varon et al. (2018), Atmos. Meas. Tech. 11, 5673–5686, [doi:10.5194/amt-11-5673-2018](https://doi.org/10.5194/amt-11-5673-2018)
