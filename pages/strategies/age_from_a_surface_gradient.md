# age_from_a_surface_gradient

Also called: Kelvin's age of the Earth, conductive cooling age.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

How long a body has been cooling through its surface, from how steeply it warms with depth there: the gradient of a cooling half-space falls as one over the root of time, solved for the time.

## What the name hides

That heat only ever leaves by conduction from a still body.
In a planet whose inside turns over, hot rock is brought up to the surface as fast as it cools, the gradient stays steep, and the age comes out far too young: that is why Kelvin's answer was about 100 million years for an Earth of 4.5 billion.
That the start was one temperature all through.
The gradient enters squared, so a reading wrong by a tenth moves the age by a fifth.

## In maths

```text
G = T₀ / √(π κ t), so t = T₀² / (π κ G²)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `gradient` | scalar | `K m-1` |
| input | `starting_excess` | scalar | `K` |
| output | `cooling_time` | scalar | `s` |

Settings: `diffusivity` = `1.18e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `time_a_body_has_been_cooling` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "geotherm", "half space", "kelvin s age": no function computes this.

## Other notations

```tex
\rIn{G} = \frac{\rIn{T_0}}{\sqrt{\pi \rPar{\kappa} \rOut{t}}}, \text{ so } \rOut{t} = \frac{\rIn{T_0}^2}{\pi \rPar{\kappa} \rIn{G}^2}
```

```numpy
# t = T₀² / (π κ G²)
cooling_time = starting_excess**2 / (np.pi * diffusivity * gradient**2)
```

```jax
def age_from_a_surface_gradient(
    gradient: Float[Array, ""],
    starting_excess: Float[Array, ""],
    *,
    diffusivity: float = 1.18e-06,
) -> Float[Array, ""]:
    # t = T₀² / (π κ G²)
    cooling_time = starting_excess**2 / (jnp.pi * diffusivity * gradient**2)
    return cooling_time
```

```rust
fn age_from_a_surface_gradient(gradient: f64, starting_excess: f64, diffusivity: f64) -> f64 {
    // t = T₀² / (π κ G²)
    starting_excess.powi(2) / (std::f64::consts::PI * diffusivity * gradient.powi(2))
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Thomson (1862), On the secular cooling of the Earth, Transactions of the Royal Society of Edinburgh 23, 157-169, [doi:10.1017/S0080456800018512](https://doi.org/10.1017/S0080456800018512)
- England, Molnar and Richter (2007), John Perry's neglected critique of Kelvin's age for the Earth, GSA Today 17(1), 4-9, [doi:10.1130/GSAT01701A.1](https://doi.org/10.1130/GSAT01701A.1) (which assumption was wrong)

Last looked up on 2026-12-30.
