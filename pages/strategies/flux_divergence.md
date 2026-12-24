# flux_divergence

Also called: finite-volume tendency.

Taught in: numerical methods (chapter 13), operators (chapter 2).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Change each cell by what crosses its faces, using one flux per face for the two cells that share it.

## What the name hides

That the total is kept to rounding whatever the scheme.
How the value at a face is found from the cells around it, which sets the order and whether the field stays positive: no linear rule does both beyond first order.
And the faces on the boundary.

## In maths

```text
∂cᵢ/∂t = −(1/Vᵢ) Σ_f F_f A_f; along one axis, F_{i+½} = u_{i+½}⁺ cᵢ + u_{i+½}⁻ c_{i+1} (first-order upwind, zero beyond the walls) and ∂cᵢ/∂t = −(F_{i+½} − F_{i−½}) / h; a field of more axes adds one such term per axis
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (face) | `m s-1` |
| output | `tendency` | (cell) | `{value} s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `conserves_the_total` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: admitted. It is in the plan selection chose.
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives conserves_the_total).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives conserves_the_total).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives conserves_the_total).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives conserves_the_total).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives conserves_the_total).

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`advect`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/advection/advect.py#L46) in `packages/gridax/src/gridax/_src/advection/advect.py`

How the code differs from this entry:
Run in the operators course, chapter 2, at gridax 0.3.4, an earlier revision than this one.

**jejjohnson/plumax** (GeoModels), read.
- [`advection_tendency`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/les_fvm/_src/advection.py#L55) in `src/plumax/les_fvm/_src/advection.py`

## Other notations

```tex
\rEst{F_{i+1/2}} = \max(\rExt{u_{i+1/2}}, 0) \rIn{c_i} + \min(\rExt{u_{i+1/2}}, 0) \rIn{c_{i+1}}, \text{ with } c = 0 \text{ beyond the walls}
\rOut{\dot{c}_i} = -\frac{\rEst{F_{i+1/2}} - \rEst{F_{i-1/2}}}{\rPar{h}}
```

```gridax
tendency = gridax.advect(field, u, v, grid, scheme=Upwind(1), bc=boundary)
```

```jax
def flux_divergence(
    field: Float[Array, "cell"], velocity: Float[Array, "face"], *, spacing: float
) -> Float[Array, "cell"]:
    # c beyond the two walls is zero: what flows in from outside carries nothing
    padded = jnp.pad(field, 1)
    left, right = padded[:-1], padded[1:]
    # F_{i+½} = u⁺ cᵢ + u⁻ c_{i+1}, from the cell upwind of each face
    flux = jnp.maximum(velocity, 0.0) * left + jnp.minimum(velocity, 0.0) * right
    # ∂cᵢ/∂t = −(F_{i+½} − F_{i−½}) / h
    tendency = -jnp.diff(flux) / spacing
    return tendency
```

```rust
fn flux_divergence(field: ArrayView1<f64>, velocity: ArrayView1<f64>, spacing: f64) -> Array1<f64> {
    let cells = field.len();
    // F_{i+½} = u⁺ cᵢ + u⁻ c_{i+1}, c beyond the walls zero
    let value = |i: isize| {
        if i < 0 || i >= cells as isize {
            0.0
        } else {
            field[i as usize]
        }
    };
    let flux: Vec<f64> = (0..=cells)
        .map(|f| {
            velocity[f].max(0.0) * value(f as isize - 1) + velocity[f].min(0.0) * value(f as isize)
        })
        .collect();
    // ∂cᵢ/∂t = −(F_{i+½} − F_{i−½}) / h
    Array1::from_shape_fn(cells, |i| -(flux[i + 1] - flux[i]) / spacing)
}
```

## Sources

- Courant, Isaacson and Rees (1952), On the solution of nonlinear hyperbolic differential equations by finite differences, Communications on Pure and Applied Mathematics 5, 243–255, [doi:10.1002/cpa.3160050303](https://doi.org/10.1002/cpa.3160050303)
- LeVeque (2002), Finite Volume Methods for Hyperbolic Problems, Cambridge University Press, [doi:10.1017/CBO9780511791253](https://doi.org/10.1017/CBO9780511791253)
