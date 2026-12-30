# layer_from_echo_times

Also called: normal moveout, T squared X squared, reflection velocity analysis.

Taught in: maths (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: algorithm.
Layer: domain.

How fast sound goes through a rock and how deep its lower face lies, from when the echo arrives at microphones further and further from the source: the squares of the times against the squares of the distances fall on a line, whose slope is one over the speed squared.

## What the name hides

That the layer is flat, level and of one speed: over several layers the line bends a little and the speed is a kind of mean over them, from which each layer's own has to be worked out.
That the echoes are all from the same face.
The squares give the far microphones most of the say, and an error in the slope goes into the speed and then into the depth, so a spread of distances as wide as the layer is deep is what fixes both.
At least two distances have to differ.

## In maths

```text
t_i² = t_0² + x_i² / v², a line in x²: v = 1 / √slope and h = v t_0 / 2
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `offset` | ({station}) | `m` |
| input | `echo_time` | ({station}) | `s` |
| output | `rock_speed` | scalar | `m s-1` |
| output | `face_depth` | scalar | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_and_depth_from_echoes` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*n` | derived: two squares and the sums of a line fitted to n points |
| memory | `2*n` | derived: the squares |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: "moveout", "two way time", "reflection survey": no function computes this.

## Other notations

```tex
(\rEst{m}, \rEst{b}) = \arg\min_{m, b} \sum_i \left( \rIn{t_i}^2 - m \rIn{x_i}^2 - b \right)^2
\rOut{v} = 1 / \sqrt{\rEst{m}}, \text{ } \rOut{h} = \tfrac{1}{2} \rOut{v} \sqrt{\rEst{b}}
```

```numpy
across, down = offset**2, echo_time**2
# the least-squares line t² = m x² + b
apart = across - across.mean()
slope = (apart * down).sum() / (apart**2).sum()
start = down.mean() - slope * across.mean()
# v = 1 / √m and h = v √b / 2
rock_speed = 1.0 / np.sqrt(slope)
face_depth = 0.5 * rock_speed * np.sqrt(start)
```

```jax
def layer_from_echo_times(
    offset: Float[Array, "station"],
    echo_time: Float[Array, "station"],
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    across, down = offset**2, echo_time**2
    # the least-squares line t² = m x² + b
    apart = across - across.mean()
    slope = (apart * down).sum() / (apart**2).sum()
    start = down.mean() - slope * across.mean()
    # v = 1 / √m and h = v √b / 2
    rock_speed = 1.0 / jnp.sqrt(slope)
    face_depth = 0.5 * rock_speed * jnp.sqrt(start)
    return rock_speed, face_depth
```

```rust
fn layer_from_echo_times(offset: ArrayView1<f64>, echo_time: ArrayView1<f64>) -> (f64, f64) {
    let (across, down) = (offset.mapv(|x| x * x), echo_time.mapv(|t| t * t));
    // the least-squares line t² = m x² + b
    let middle = across.mean().unwrap();
    let apart = &across - middle;
    let slope = apart.dot(&down) / apart.dot(&apart);
    let start = down.mean().unwrap() - slope * middle;
    // v = 1 / √m and h = v √b / 2
    let rock_speed = 1.0 / slope.sqrt();
    (rock_speed, 0.5 * rock_speed * start.sqrt())
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Dix (1955), Seismic velocities from surface measurements, Geophysics 20, 68-86, [doi:10.1190/1.1438126](https://doi.org/10.1190/1.1438126)

Last looked up on 2026-12-30.
