# drainage_time_of_a_clay

Also called: Terzaghi consolidation time, pore pressure diffusion time.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: primitive.
Layer: general.

How long the extra pressure in a squeezed layer takes to fall to about a third: the longest way the water has to go squared, over how readily it goes, since pressure spreads through the gaps as heat does through rock.

## What the name hides

That it is the time of the slowest pattern of pressure, which all that is left follows after the first while; the early sinking is faster.
That the longest way out is half the layer when water can leave both above and below, and the whole of it when one side is rock: the choice changes the time fourfold.
That the soil keeps its stiffness and leakiness as it is squeezed, and that when the water has gone the clay stops sinking, where soft clay goes on creeping.

## In maths

```text
t = 4 d² / (π² c_v)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `drainage_path` | scalar | `m` |
| input | `consolidation_coefficient` | scalar | `m2 s-1` |
| output | `drainage_time` | scalar | `s` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `time_for_squeezed_water_to_leave` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "consolidation", "terzaghi": no function computes this.

## Other notations

```tex
\rOut{t} = \frac{4 \rIn{d}^2}{\pi^2 \rIn{c_v}}
```

```numpy
# t = 4 d² / (π² c_v), the slowest pattern's time to fall to 1/e
drainage_time = 4.0 * drainage_path**2 / (np.pi**2 * consolidation_coefficient)
```

```jax
def drainage_time_of_a_clay(
    drainage_path: Float[Array, ""],
    consolidation_coefficient: Float[Array, ""],
) -> Float[Array, ""]:
    # t = 4 d² / (π² c_v), the slowest pattern's time to fall to 1/e
    drainage_time = 4.0 * drainage_path**2 / (jnp.pi**2 * consolidation_coefficient)
    return drainage_time
```

```rust
fn drainage_time_of_a_clay(drainage_path: f64, consolidation_coefficient: f64) -> f64 {
    // t = 4 d² / (π² c_v), the slowest pattern's time to fall to 1/e
    4.0 * drainage_path.powi(2) / (std::f64::consts::PI.powi(2) * consolidation_coefficient)
}
```

## Principles it rests on

- `water_in_the_gaps_carries_part_of_the_load`: The grains of wet soil or rock carry only the load that the water in the gaps does not, so raising the water's pressure weakens the ground and draining it lets the ground settle.
- `water_seeps_down_a_gradient_of_head`: Water seeps through the gaps in soil and rock in proportion to how steeply its head, its height plus its pressure as a height of water, falls along the way, so deep water under high pressure stands still where the head is level.

## Sources

- Terzaghi (1943), Theoretical Soil Mechanics, Wiley, [doi:10.1002/9780470172766](https://doi.org/10.1002/9780470172766) (the theory of consolidation)

Last looked up on 2026-12-30.
