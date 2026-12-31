# mannings_equation

Also called: Manning formula, Gauckler-Manning equation, open channel flow speed.

Taught in: maths (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: domain.

The mean speed of water in an open channel from its shape, its slope and how rough it is: the speed goes as the two-thirds power of the flow's area over its wetted edge, and as the root of the slope.

## What the name hides

That the roughness is a number read from a table or a photograph, 0.03 for a clean river and 0.1 for a flood plain with trees, and is the largest error by far.
That it is not a pure number: it carries seconds over the cube root of a metre, so a value goes with metres, and the Earth's gravity is folded into it.
That the flow is steady and the same along the reach, where the front of a flash flood is steeper than its bed and carries mud and logs.
It is the mean speed of the water, and the crest of a flood runs about half as fast again.

## In maths

```text
v = R^(2/3) S^(1/2) / n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `hydraulic_radius` | scalar | `m` |
| input | `slope` | scalar | `1` |
| input | `roughness` | scalar | `s m-1/3` |
| output | `flow_speed` | scalar | `m s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_of_water_in_a_channel` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "manning", "hydraulic radius", "open channel": no function computes this.

## Other notations

```tex
\rOut{v} = \frac{1}{\rIn{n}} \rIn{R}^{2/3} \rIn{S}^{1/2}
```

```numpy
# v = R^(2/3) S^(1/2) / n
flow_speed = hydraulic_radius ** (2.0 / 3.0) * np.sqrt(slope) / roughness
```

```jax
def mannings_equation(
    hydraulic_radius: Float[Array, ""],
    slope: Float[Array, ""],
    roughness: Float[Array, ""],
) -> Float[Array, ""]:
    # v = R^(2/3) S^(1/2) / n
    flow_speed = hydraulic_radius ** (2.0 / 3.0) * jnp.sqrt(slope) / roughness
    return flow_speed
```

```rust
fn mannings_equation(hydraulic_radius: f64, slope: f64, roughness: f64) -> f64 {
    // v = R^(2/3) S^(1/2) / n
    hydraulic_radius.powf(2.0 / 3.0) * slope.sqrt() / roughness
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Arcement and Schneider (1989), Guide for selecting Manning's roughness coefficients for natural channels and flood plains, U.S. Geological Survey Water-Supply Paper 2339, [doi:10.3133/wsp2339](https://doi.org/10.3133/wsp2339)

Last looked up on 2026-12-30.
