# flow_to_the_steepest_neighbour

Also called: D8 flow direction, flow accumulation, drainage network from a DEM.

Taught in: maths (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: algorithm.
Layer: domain.

Send the rain on each cell of an elevation map to whichever of its eight neighbours lies most steeply below it, and count, from the highest cell down, how many cells drain through each: followed downhill, the first says which valley a drop ends up in, and the high counts draw the rivers.

## What the name hides

That water leaves a cell one way only, in one of eight directions, so a smooth hillside comes out in straight stripes and never spreads.
That a cell with no lower neighbour keeps its water: real maps are full of false pits and flats, which have to be filled or cut through first, or the rivers stop at them.
That every cell gets the same rain and none soaks in.
The count takes in the cell itself, cells are numbered along the rows from nought, and a pit names itself as the next.
Of two neighbours equally steep, the first in reading order wins.

## In maths

```text
r_i = argmax_j (z_i − z_j) / d_ij over the eight neighbours that lie lower, or i itself in a pit, and A_i = 1 + Σ_{j ≠ i: r_j = i} A_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `elevation` | ({row}, {column}) | `{length}` |
| output | `next_cell` | ({row}, {column}) | `1` |
| output | `drained_cells` | ({row}, {column}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `cells_that_drain_through_each_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*I*J + I*J*log2(I*J)` | derived: eight slopes for each cell and one sort of the heights |
| memory | `2*I*J` | derived: a receiver and a count for each cell |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "flow.accumulation|\bd8\b|steepest.(descent|neighbour)|drainage": no function computes this. kernellib has a kernel on a rooted tree that names river networks as a use; it is given the tree.

## Other notations

```tex
\rOut{r_i} = \arg\max_{j \sim i} \frac{\rIn{z_i} - \rIn{z_j}}{d_{ij}} \text{ among the neighbours with } \rIn{z_j} < \rIn{z_i}, \text{ or } i \text{ in a pit}
\rOut{A_i} = 1 + \sum_{j \neq i : \rOut{r_j} = i} \rOut{A_j}, \text{ from the highest cell down}
```

```numpy
rows, columns = elevation.shape
wide = np.pad(elevation, 1, constant_values=np.inf)
moves = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
# (z_i − z_j) / d_ij to each of the eight neighbours
slopes = np.stack([
    (elevation - wide[1 + i : 1 + i + rows, 1 + j : 1 + j + columns]) / np.hypot(i, j)
    for i, j in moves
])
steepest = slopes.argmax(axis=0)
# a pit names itself as the next
next_cell = np.arange(rows * columns).reshape(rows, columns)
drained_cells = np.ones((rows, columns))
# from the highest cell down, each hands its count to the cell it drains to
for cell in np.argsort(-elevation, axis=None, kind="stable"):
    row, column = divmod(int(cell), columns)
    way = steepest[row, column]
    if slopes[way, row, column] > 0.0:
        i, j = moves[way]
        next_cell[row, column] = next_cell[row + i, column + j]
        drained_cells[row + i, column + j] += drained_cells[row, column]
```

```jax
def flow_to_the_steepest_neighbour(
    elevation: Float[Array, "row column"],
) -> tuple[Int[Array, "row column"], Float[Array, "row column"]]:
    rows, columns = elevation.shape
    wide = jnp.pad(elevation, 1, constant_values=jnp.inf)
    moves = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
    # (z_i − z_j) / d_ij to each of the eight neighbours
    slopes = jnp.stack([
        (elevation - wide[1 + i : 1 + i + rows, 1 + j : 1 + j + columns]) / (i * i + j * j) ** 0.5
        for i, j in moves
    ])
    steps = jnp.array([i * columns + j for i, j in moves])
    cells = jnp.arange(rows * columns)
    # where each cell drains to; a pit names itself
    below = slopes.max(axis=0).ravel() > 0.0
    receiver = jnp.where(below, cells + steps[slopes.argmax(axis=0)].ravel(), cells)

    def hand_down(counts, cell):
        return counts.at[receiver[cell]].add(jnp.where(below[cell], counts[cell], 0.0)), None

    # from the highest cell down, each hands its count to the cell it drains to
    order = jnp.argsort(-elevation.ravel(), stable=True)
    counts, _ = jax.lax.scan(hand_down, jnp.ones(cells.size), order)
    next_cell = einx.rearrange("(row column) -> row column", receiver, row=rows)
    drained_cells = einx.rearrange("(row column) -> row column", counts, row=rows)
    return next_cell, drained_cells
```

```rust
fn flow_to_the_steepest_neighbour(elevation: ArrayView2<f64>) -> (Array2<i64>, Array2<f64>) {
    let (rows, columns) = elevation.dim();
    // a pit names itself as the next
    let mut next_cell = Array2::from_shape_fn((rows, columns), |(i, j)| (i * columns + j) as i64);
    let mut drained_cells = Array2::ones((rows, columns));
    let mut order: Vec<(usize, usize)> = ndarray::indices((rows, columns)).into_iter().collect();
    order.sort_by(|&a, &b| elevation[b].total_cmp(&elevation[a]));
    // from the highest cell down, each hands its count to the cell it drains to
    for (i, j) in order {
        let (mut steepest, mut receiver) = (0.0, None);
        for k in i.saturating_sub(1)..(i + 2).min(rows) {
            for l in j.saturating_sub(1)..(j + 2).min(columns) {
                // (z_i − z_j) / d_ij, √2 across a corner; the cell itself has no slope
                let apart: f64 = if k != i && l != j { 2.0_f64.sqrt() } else { 1.0 };
                let slope = (elevation[[i, j]] - elevation[[k, l]]) / apart;
                if slope > steepest {
                    (steepest, receiver) = (slope, Some([k, l]));
                }
            }
        }
        if let Some(cell) = receiver {
            let count = drained_cells[[i, j]];
            drained_cells[cell] += count;
            next_cell[[i, j]] = (cell[0] * columns + cell[1]) as i64;
        }
    }
    (next_cell, drained_cells)
}
```

## Sources

- O'Callaghan and Mark (1984), The extraction of drainage networks from digital elevation data, Computer Vision, Graphics, and Image Processing 28, 323-344, [doi:10.1016/S0734-189X(84)80011-0](https://doi.org/10.1016/S0734-189X%2884%2980011-0)
- Tarboton (1997), A new method for the determination of flow directions and upslope areas in grid digital elevation models, Water Resources Research 33, 309-319, [doi:10.1029/96WR03137](https://doi.org/10.1029/96WR03137) (what one direction in eight gets wrong)

Last looked up on 2026-12-30.
