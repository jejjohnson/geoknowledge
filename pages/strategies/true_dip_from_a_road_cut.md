# true_dip_from_a_road_cut

Also called: apparent dip, true dip, dip correction.

Taught in: maths (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

How steeply rock layers really tilt, from the gentler tilt they show in a cut that crosses them at an angle: the tangent of what is seen, over the sine of the angle between the cut and the line along which the layers run level.

## What the name hides

That the angle between the cut and the level line of the layers is known, which takes a second cut or a look at the top of a bed.
That the cut is upright and the layers are flat planes, not bent.
Near a cut that runs along the layers the sine goes to nothing and a small error in the angle becomes a large one in the tilt; along them exactly, the layers look level and nothing can be said.

## In maths

```text
tan δ = tan α / sin β
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `seen_dip` | scalar | `rad` |
| input | `angle_to_strike` | scalar | `rad` |
| output | `true_dip` | scalar | `rad` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `steepest_slope_of_a_bed` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "apparent dip", "true dip", "strike": no function computes this.

## Other notations

```tex
\tan \rOut{\delta} = \frac{\tan \rIn{\alpha}}{\sin \rIn{\beta}}
```

```numpy
# tan δ = tan α / sin β
true_dip = np.arctan(np.tan(seen_dip) / np.sin(angle_to_strike))
```

```jax
def true_dip_from_a_road_cut(
    seen_dip: Float[Array, ""],
    angle_to_strike: Float[Array, ""],
) -> Float[Array, ""]:
    # tan δ = tan α / sin β
    true_dip = jnp.arctan(jnp.tan(seen_dip) / jnp.sin(angle_to_strike))
    return true_dip
```

```rust
fn true_dip_from_a_road_cut(seen_dip: f64, angle_to_strike: f64) -> f64 {
    // tan δ = tan α / sin β
    (seen_dip.tan() / angle_to_strike.sin()).atan()
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Ragan (2009), Structural Geology: An Introduction to Geometrical Techniques, 4th ed., Cambridge University Press, [doi:10.1017/CBO9780511816109](https://doi.org/10.1017/CBO9780511816109)

Last looked up on 2026-12-30.
