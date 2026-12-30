# layer_depth_from_a_crossover

Also called: seismic refraction, crossover distance, head wave, depth of the Moho.

Taught in: maths (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

How deep a faster layer lies, from the distance at which the wave that dived into it and ran along its top begins to arrive before the one that came straight.

## What the name hides

That the layer is flat and level: over a slope the distance is not the same shot from one end and from the other, and it takes both.
That there are two layers with one speed each and the lower one is faster, since a slower one never sends a wave back up and a thin one can hide.
That the source is at the surface: an earthquake at depth has a head start on the way down.
The two speeds come from the slopes of the arrival times either side of the crossing.

## In maths

```text
h = (x_c / 2) √((v₂ − v₁) / (v₂ + v₁))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `crossover_distance` | scalar | `m` |
| input | `upper_speed` | scalar | `m s-1` |
| input | `lower_speed` | scalar | `m s-1` |
| output | `layer_depth` | scalar | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `depth_where_a_faster_layer_begins` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "crossover distance", "head wave", "refraction survey": no function computes this.

## Other notations

```tex
\rOut{h} = \frac{\rIn{x_c}}{2} \sqrt{\frac{\rIn{v_2} - \rIn{v_1}}{\rIn{v_2} + \rIn{v_1}}}
```

```numpy
# h = (x_c / 2) √((v₂ − v₁) / (v₂ + v₁))
contrast = (lower_speed - upper_speed) / (lower_speed + upper_speed)
layer_depth = 0.5 * crossover_distance * np.sqrt(contrast)
```

```jax
def layer_depth_from_a_crossover(
    crossover_distance: Float[Array, ""],
    upper_speed: Float[Array, ""],
    lower_speed: Float[Array, ""],
) -> Float[Array, ""]:
    # h = (x_c / 2) √((v₂ − v₁) / (v₂ + v₁))
    contrast = (lower_speed - upper_speed) / (lower_speed + upper_speed)
    layer_depth = 0.5 * crossover_distance * jnp.sqrt(contrast)
    return layer_depth
```

```rust
fn layer_depth_from_a_crossover(
    crossover_distance: f64,
    upper_speed: f64,
    lower_speed: f64,
) -> f64 {
    // h = (x_c / 2) √((v₂ − v₁) / (v₂ + v₁))
    0.5 * crossover_distance * ((lower_speed - upper_speed) / (lower_speed + upper_speed)).sqrt()
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Telford, Geldart and Sheriff (1990), Applied Geophysics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9781139167932](https://doi.org/10.1017/CBO9781139167932) (seismic refraction over one layer)

Last looked up on 2026-12-30.
