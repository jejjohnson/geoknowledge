# seafloor_depth_from_age

Also called: ocean floor subsidence, root-age depth law, thermal subsidence.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: domain.

How deep the ocean floor lies from its age: as the plate cools it shrinks and grows heavier, the water above presses it further down, and the floor sinks below the ridge as the root of the time since it formed.

## What the name hides

That the plate cools for ever, where floor older than about 80 million years stops sinking: at 100 million years this answers about six kilometres and the sea floor lies nearer five and a half.
That there is no sediment on it, which on old floor is hundreds of metres to kilometres and has to be taken off a map first.
That no plume or thick crust holds it up, as under Hawaii or Iceland.
The ridge's depth is a mean, and real ridges stand from above the sea to four kilometres down.

## In maths

```text
d(t) = d_r + 2 ρ_m α ΔT / (ρ_m − ρ_w) √(κ t / π)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `age` | ({point}) | `s` |
| output | `floor_depth` | ({point}) | `m` |

Settings: `ridge_depth` = `2500.0`, `mantle_density` = `3300.0`, `water_density` = `1030.0`, `expansivity` = `3e-05`, `contrast` = `1300.0`, `diffusivity` = `1e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `depth_of_a_floor_that_cools` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one root for each place |
| memory | `n` | derived: one depth for each place |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "seafloor", "sea floor", "subsidence": no function computes this.

## Other notations

```tex
\rOut{d_i} = \rPar{d_r} + \frac{2 \rPar{\rho_m} \rPar{\alpha} \rPar{\Delta T}}{\rPar{\rho_m} - \rPar{\rho_w}} \sqrt{\frac{\rPar{\kappa} \rIn{t_i}}{\pi}}
```

```numpy
# 2 ρ_m α ΔT / (ρ_m − ρ_w), the shrinking and the water's push on top of it
sinking = 2.0 * mantle_density * expansivity * contrast / (mantle_density - water_density)
# d = d_r + … √(κ t / π)
floor_depth = ridge_depth + sinking * np.sqrt(diffusivity * age / np.pi)
```

```jax
def seafloor_depth_from_age(
    age: Float[Array, "point"],
    *,
    ridge_depth: float = 2500.0,
    mantle_density: float = 3300.0,
    water_density: float = 1030.0,
    expansivity: float = 3.0e-05,
    contrast: float = 1300.0,
    diffusivity: float = 1.0e-06,
) -> Float[Array, "point"]:
    # 2 ρ_m α ΔT / (ρ_m − ρ_w), the shrinking and the water's push on top of it
    sinking = 2.0 * mantle_density * expansivity * contrast / (mantle_density - water_density)
    # d = d_r + … √(κ t / π)
    floor_depth = ridge_depth + sinking * jnp.sqrt(diffusivity * age / jnp.pi)
    return floor_depth
```

```rust
fn seafloor_depth_from_age(
    age: ArrayView1<f64>,
    ridge_depth: f64,
    mantle_density: f64,
    water_density: f64,
    expansivity: f64,
    contrast: f64,
    diffusivity: f64,
) -> Array1<f64> {
    // 2 ρ_m α ΔT / (ρ_m − ρ_w), the shrinking and the water's push on top of it
    let sinking = 2.0 * mantle_density * expansivity * contrast / (mantle_density - water_density);
    // d = d_r + … √(κ t / π)
    age.mapv(|t| ridge_depth + sinking * (diffusivity * t / std::f64::consts::PI).sqrt())
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `a_floating_load_sinks_until_it_is_balanced`: A load floating on something denser sinks until it has pushed aside its own weight, so a high mountain needs a deep root, unless the plate under it is stiff enough to carry it.

## Sources

- Parsons and Sclater (1977), An analysis of the variation of ocean floor bathymetry and heat flow with age, Journal of Geophysical Research 82, 803-827, [doi:10.1029/JB082i005p00803](https://doi.org/10.1029/JB082i005p00803)
- Turcotte and Schubert (2002), Geodynamics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9780511807442](https://doi.org/10.1017/CBO9780511807442)

Last looked up on 2026-12-30.
