# velocity_that_closes_a_circuit

Also called: triple junction closure, plate circuit, velocity triangle.

Taught in: maths (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The motion of one plate against its neighbour from the others round the point where they meet: going once round comes back to the start, so the motions add to nothing and the missing one is less the sum of the rest.

## What the name hides

That each motion is of the next plate against the one before it, all taken the same way round: one written the other way changes the answer and not the arithmetic.
That the plates are stiff at the junction, where Afar's are being pulled apart over hundreds of kilometres.
That it is at one point: on a globe plates turn about poles, and the motions a thousand kilometres off are different.
It gives the missing motion, and whether the junction can last also needs the directions of the three boundaries.
All the errors of the others pile up in the one left over.

## In maths

```text
Σ_i v_i = 0, so v = −Σ_{i known} v_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `known_velocity` | ({boundary}, axis) | `{length}/{time}` |
| output | `missing_velocity` | (axis) | `{length}/{time}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `motion_that_closes_the_loop` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | derived: one sum for each component |
| memory | `2` | derived: the missing motion |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "triple junction", "plate motion", "tectonic": no function computes this.

## Other notations

```tex
\rOut{\vect{v}} + \sum_i \rIn{\vect{v}_i} = \vect{0}, \text{ so } \rOut{\vect{v}} = -\sum_i \rIn{\vect{v}_i}
```

```numpy
# v = −Σ v_i, what brings the round trip back to its start
missing_velocity = -known_velocity.sum(axis=0)
```

```jax
def velocity_that_closes_a_circuit(
    known_velocity: Float[Array, "boundary axis"],
) -> Float[Array, "axis"]:
    # v = −Σ v_i, what brings the round trip back to its start
    missing_velocity = -einx.sum("[boundary] axis", known_velocity)
    return missing_velocity
```

```rust
fn velocity_that_closes_a_circuit(known_velocity: ArrayView2<f64>) -> Array1<f64> {
    // v = −Σ v_i, what brings the round trip back to its start
    -known_velocity.sum_axis(Axis(0))
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- McKenzie and Morgan (1969), Evolution of triple junctions, Nature 224, 125-133, [doi:10.1038/224125a0](https://doi.org/10.1038/224125a0)

Last looked up on 2026-12-30.
