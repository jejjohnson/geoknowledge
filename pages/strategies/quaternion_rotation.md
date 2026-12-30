# quaternion_rotation

Also called: rotation by a unit quaternion, attitude quaternion.

Taught in: maths (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn a vector about any axis by any angle with a quaternion, four numbers holding half the turn: it has no pair of angles that can line up and lock, as three angles in a row do.

## What the name hides

That a quaternion and its negative are the same turn, so two that look far apart may be one, and a path between them has to take the near side.
That the angle follows the right hand about the axis and turns the vector, not the axes it is written in: the other convention is the same turn with the angle's sign changed, and mixing the two points a satellite the wrong way.
The axis need not have length one, but it cannot be zero.

## In maths

```text
q = (cos ½θ, sin ½θ n) = (w, u) and v' = v + 2 w (u × v) + 2 u × (u × v)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `axis` | (axis) | `1` |
| input | `angle` | scalar | `rad` |
| input | `vector` | (axis) | `{value}` |
| output | `turned` | (axis) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `vector_turned_about_an_axis` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30` | derived: two cross products and their sums |
| memory | `3` | derived: the turned vector |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "quaternion", "rodrigues": no function computes this.

## Other notations

```tex
\rEst{w} = \cos \tfrac{1}{2} \rIn{\theta}, \text{ } \rEst{\vect{u}} = \sin \tfrac{1}{2} \rIn{\theta} \frac{\rIn{\vect{n}}}{\| \rIn{\vect{n}} \|}
\rOut{\vect{v}^{\prime}} = \rIn{\vect{v}} + 2 \rEst{w} (\rEst{\vect{u}} \times \rIn{\vect{v}}) + 2 \rEst{\vect{u}} \times (\rEst{\vect{u}} \times \rIn{\vect{v}})
```

```numpy
# w = cos ½θ and u = sin ½θ n, the four numbers of the turn
scalar = np.cos(0.5 * angle)
direction = np.sin(0.5 * angle) * axis / np.linalg.norm(axis)
# v' = v + 2 w (u × v) + 2 u × (u × v)
twice = 2.0 * np.cross(direction, vector)
turned = vector + scalar * twice + np.cross(direction, twice)
```

```jax
def quaternion_rotation(
    axis: Float[Array, "axis"],
    angle: Float[Array, ""],
    vector: Float[Array, "axis"],
) -> Float[Array, "axis"]:
    # w = cos ½θ and u = sin ½θ n, the four numbers of the turn
    scalar = jnp.cos(0.5 * angle)
    direction = jnp.sin(0.5 * angle) * axis / jnp.linalg.norm(axis)
    # v' = v + 2 w (u × v) + 2 u × (u × v)
    twice = 2.0 * jnp.cross(direction, vector)
    turned = vector + scalar * twice + jnp.cross(direction, twice)
    return turned
```

```rust
fn quaternion_rotation(axis: ArrayView1<f64>, angle: f64, vector: ArrayView1<f64>) -> Array1<f64> {
    let cross = |a: &Array1<f64>, b: &Array1<f64>| {
        ndarray::array![
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0]
        ]
    };
    // w = cos ½θ and u = sin ½θ n, the four numbers of the turn
    let scalar = (0.5 * angle).cos();
    let direction = &axis * ((0.5 * angle).sin() / axis.dot(&axis).sqrt());
    // v' = v + 2 w (u × v) + 2 u × (u × v)
    let twice = 2.0 * cross(&direction, &vector.to_owned());
    &vector + &(scalar * &twice) + cross(&direction, &twice)
}
```

## Sources

- Shoemake (1985), Animating rotation with quaternion curves, ACM SIGGRAPH Computer Graphics 19, 245-254, [doi:10.1145/325165.325242](https://doi.org/10.1145/325165.325242)

Last looked up on 2026-12-30.
