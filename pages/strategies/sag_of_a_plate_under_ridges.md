# sag_of_a_plate_under_ridges

Also called: flexure under a periodic load, lithospheric flexure, flexural compensation.

Taught in: maths (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: primitive.
Layer: general.

How far a stiff plate afloat on a fluid sinks under a load of evenly spaced ridges and valleys, as a share of how far the same load would sink with no plate: near one for wide loads, which float, and near zero for narrow ones, which the plate carries.

## What the name hides

That the load is one endless row of ridges of one width, where a single seamount holds many widths at once and is the sum of their answers.
That the plate is thin beside the width of the load, bends elastically and has one stiffness everywhere, with no break and no push from the side.
That the wait has been long enough for the fluid below to finish moving.
The stiffness goes as the cube of the plate's elastic thickness, so a thickness wrong by a tenth is a stiffness wrong by a third.

## In maths

```text
D w'''' + Δρ g w = q₀ cos(k x) with k = 2π/λ gives w / w_free = 1 / (1 + D k⁴ / (Δρ g))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `wavelength` | scalar | `m` |
| input | `rigidity` | scalar | `N m` |
| input | `density_contrast` | scalar | `kg m-3` |
| output | `share_of_free_sag` | scalar | `1` |

Settings: `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_the_free_sag` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "flexur", "isosta", "lithospher": no function computes this. spectraldiffx solves for a field whose Laplacian is given; the plate's fourth derivative would be two such solves and is not there.

## Other notations

```tex
\rEst{k} = 2 \pi / \rIn{\lambda}
\rOut{C} = \left( 1 + \frac{\rIn{D} \rEst{k}^4}{\rIn{\Delta\rho} \rCon{g}} \right)^{-1}
```

```numpy
# k = 2π/λ, the wavenumber of the load
wavenumber = 2.0 * np.pi / wavelength
# C = 1 / (1 + D k⁴ / (Δρ g)), the plate's stiffness against the fluid's push
stiffness = rigidity * wavenumber**4 / (density_contrast * gravity)
share_of_free_sag = 1.0 / (1.0 + stiffness)
```

```jax
def sag_of_a_plate_under_ridges(
    wavelength: Float[Array, ""],
    rigidity: Float[Array, ""],
    density_contrast: Float[Array, ""],
    *,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # k = 2π/λ, the wavenumber of the load
    wavenumber = 2.0 * jnp.pi / wavelength
    # C = 1 / (1 + D k⁴ / (Δρ g)), the plate's stiffness against the fluid's push
    stiffness = rigidity * wavenumber**4 / (density_contrast * gravity)
    share_of_free_sag = 1.0 / (1.0 + stiffness)
    return share_of_free_sag
```

```rust
fn sag_of_a_plate_under_ridges(
    wavelength: f64,
    rigidity: f64,
    density_contrast: f64,
    gravity: f64,
) -> f64 {
    // k = 2π/λ, the wavenumber of the load
    let wavenumber = 2.0 * std::f64::consts::PI / wavelength;
    // C = 1 / (1 + D k⁴ / (Δρ g)), the plate's stiffness against the fluid's push
    1.0 / (1.0 + rigidity * wavenumber.powi(4) / (density_contrast * gravity))
}
```

## Principles it rests on

- `a_floating_load_sinks_until_it_is_balanced`: A load floating on something denser sinks until it has pushed aside its own weight, so a high mountain needs a deep root, unless the plate under it is stiff enough to carry it.
- `cold_rock_springs_back_when_the_push_stops`: Cold rock moves in proportion to the push on it and springs back to its shape when the push stops, so a volume forced in at depth lifts the ground above it by an amount in proportion to that volume.

## Sources

- Turcotte and Schubert (2002), Geodynamics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9780511807442](https://doi.org/10.1017/CBO9780511807442) (the bending of the lithosphere under a periodic load)
- Walcott (1970), Flexural rigidity, thickness, and viscosity of the lithosphere, Journal of Geophysical Research 75, 3941-3954, [doi:10.1029/JB075i020p03941](https://doi.org/10.1029/JB075i020p03941)

Last looked up on 2026-12-30.
