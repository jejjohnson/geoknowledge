# position_from_distances

Also called: trilateration, location from ranges, multilateration.

Taught in: maths (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Find a point from its distances to known places: taking one circle from each of the others leaves straight lines, and the point is where the lines meet, or come nearest to meeting when the distances are not exact.

## What the name hides

That the lines treat all errors alike once squared, so a far station's error counts for more than a near one's: a fit of the distances themselves is better when they are noisy, and this is where it starts.
That the first station is in every line, so its error is too.
That the stations are not in a row, where the point could be on either side of it, and that there are at least one more of them than there are coordinates.
On a flat map, an earthquake's depth hides in the distances: the circles overshoot and never meet in a point.

## In maths

```text
2 (x_i − x_0) · p = |x_i|² − |x_0|² − d_i² + d_0² for i > 0, solved by least squares
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `station` | ({station}, coord) | `{length}` |
| input | `distance` | ({station}) | `{length}` |
| output | `position` | (coord) | `{length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `point_at_given_distances` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n*D_s**2` | derived: a least-squares fit of the coordinates to one line for each other station |
| memory | `n*D_s` | derived: the lines |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: "trilater", "multilater", "triangulate a": no function computes this.

## Other notations

```tex
\rEst{b_i} = \| \rIn{\vect{x}_i} \|^2 - \| \rIn{\vect{x}_0} \|^2 - \rIn{d_i}^2 + \rIn{d_0}^2, \text{ } i > 0
\rOut{\vect{p}} = \arg\min_{\vect{p}} \sum_{i > 0} \left( 2 (\rIn{\vect{x}_i} - \rIn{\vect{x}_0}) \cdot \vect{p} - \rEst{b_i} \right)^2
```

```numpy
# 2 (x_i − x_0) · p = |x_i|² − |x_0|² − d_i² + d_0², one line for each other station
lines = 2.0 * (station[1:] - station[0])
squares = (station**2).sum(axis=1) - distance**2
position = np.linalg.lstsq(lines, squares[1:] - squares[0])[0]
```

```jax
def position_from_distances(
    station: Float[Array, "station coord"],
    distance: Float[Array, "station"],
) -> Float[Array, "coord"]:
    # 2 (x_i − x_0) · p = |x_i|² − |x_0|² − d_i² + d_0², one line for each other station
    lines = 2.0 * (station[1:] - station[0])
    squares = einx.sum("station [coord]", station**2) - distance**2
    position = jnp.linalg.lstsq(lines, squares[1:] - squares[0])[0]
    return position
```

```rust
fn position_from_distances(station: ArrayView2<f64>, distance: ArrayView1<f64>) -> Array1<f64> {
    // 2 (x_i − x_0) · p = |x_i|² − |x_0|² − d_i² + d_0², one line for each other station
    let first = station.row(0);
    let lines = 2.0 * (&station.slice(s![1.., ..]) - &first);
    let squares = station.mapv(|x| x * x).sum_axis(Axis(1)) - distance.mapv(|d| d * d);
    let sides = squares.slice(s![1..]).mapv(|b| b - squares[0]);
    lines.least_squares(&sides).unwrap().solution
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Caffery (2000), A new approach to the geometry of TOA location, IEEE Vehicular Technology Conference, 1943-1949, [doi:10.1109/VETECF.2000.886153](https://doi.org/10.1109/VETECF.2000.886153) (straight lines from the differences of circles)

Last looked up on 2026-12-30.
