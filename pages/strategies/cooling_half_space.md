# cooling_half_space

Also called: half-space cooling model, error function solution, thermal boundary layer.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: primitive.
Layer: general.

The temperature at each depth in a body that began hot all through and has been kept cold at its surface since: the cold spreads down as the error function of the depth over twice the root of diffusivity times time.

## What the name hides

That the body has no bottom and makes no heat of its own, so it goes on cooling for ever, where the real ocean floor stops deepening after about 80 million years because heat arrives from below.
That heat moves up and down only, by conduction, with one diffusivity at every temperature, and that hot water circulating through the young crust carries none away.
The time has to be above zero: at zero the depth is divided by nothing.
The plate's bottom is a temperature someone chooses, so its thickness depends on that choice.

## In maths

```text
T(z, t) = T_s + (T_m − T_s) erf(z / (2 √(κ t)))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depth` | ({point}) | `m` |
| input | `age` | scalar | `s` |
| output | `temperature` | ({point}) | `K` |

Settings: `surface_temperature` = `273.0`, `starting_temperature` = `1573.0`, `diffusivity` = `1e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `temperature_below_a_surface_kept_cold` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one error function for each depth |
| memory | `n` | derived: one temperature for each depth |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "half space", "cooling plate", "lithospher": no function computes this.

## Other notations

```tex
\rOut{T_i} = \rPar{T_s} + (\rPar{T_m} - \rPar{T_s}) \text{erf}\left( \frac{\rIn{z_i}}{2 \sqrt{\rPar{\kappa} \rIn{t}}} \right)
```

```scipy
# z / (2 √(κ t)), the depth measured in how far the cold has come
scaled = depth / (2.0 * np.sqrt(diffusivity * age))
# T = T_s + (T_m − T_s) erf(…)
contrast = starting_temperature - surface_temperature
temperature = surface_temperature + contrast * scipy.special.erf(scaled)
```

```jax
def cooling_half_space(
    depth: Float[Array, "point"],
    age: Float[Array, ""],
    *,
    surface_temperature: float = 273.0,
    starting_temperature: float = 1573.0,
    diffusivity: float = 1.0e-06,
) -> Float[Array, "point"]:
    # z / (2 √(κ t)), the depth measured in how far the cold has come
    scaled = depth / (2.0 * jnp.sqrt(diffusivity * age))
    # T = T_s + (T_m − T_s) erf(…)
    contrast = starting_temperature - surface_temperature
    temperature = surface_temperature + contrast * jax.scipy.special.erf(scaled)
    return temperature
```

```rust
fn cooling_half_space(
    depth: ArrayView1<f64>,
    age: f64,
    surface_temperature: f64,
    starting_temperature: f64,
    diffusivity: f64,
) -> Array1<f64> {
    // z / (2 √(κ t)), the depth measured in how far the cold has come
    let reach = 2.0 * (diffusivity * age).sqrt();
    // T = T_s + (T_m − T_s) erf(…)
    let contrast = starting_temperature - surface_temperature;
    depth.mapv(|z| surface_temperature + contrast * statrs::function::erf::erf(z / reach))
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Turcotte and Schubert (2002), Geodynamics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9780511807442](https://doi.org/10.1017/CBO9780511807442) (the cooling of the oceanic lithosphere)
- Stein and Stein (1992), A model for the global variation in oceanic depth and heat flow with lithospheric age, Nature 359, 123-129, [doi:10.1038/359123a0](https://doi.org/10.1038/359123a0) (where it stops holding)

Last looked up on 2026-12-30.
