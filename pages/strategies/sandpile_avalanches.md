# sandpile_avalanches

Also called: Bak-Tang-Wiesenfeld sandpile, abelian sandpile, self-organised criticality.

Taught in: maths (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: model.
Layer: general.

Drop grains one at a time on a grid where a cell that holds four or more sends one to each neighbour, and count how many cells topple after each: small slides are common, large ones rare, and no size is the usual one.

## What the name hides

That a grain at the edge falls off, which is the only way out and what lets the pile settle.
That the count of topplings is the same whatever order they are made in, which is special to this rule.
That the pile has to fill before its avalanches mean anything: the first few grains for each cell are thrown away.
And that a straight line of sizes on paper with both axes stretched is a likeness to earthquakes, not a proof that they work this way: real sand does not do it either.

## In maths

```text
while any h ≥ 4: n = ⌊h / 4⌋, h ← h − 4 n + Σ_neighbours n, and the avalanche's size is Σ n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | ({row}, {column}) | `1` |
| input | `drop` | (event, index) | `1` |
| output | `avalanche` | (event) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `size_of_each_avalanche` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*I*J` | derived: at least one sweep of the grid for each grain, and as many more as its avalanche lasts |
| memory | `I*J` | derived: the pile |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "sandpile|toppl|self.organi[sz]ed": no function computes this.

## Other notations

```tex
\text{for each grain } e: \text{ add one to } \rIn{h_{ij}} \text{ at } (i, j) = \rIn{\vect{d}_e}
\text{while any } h_{ij} \geq 4: \rEst{n}_{ij} = \lfloor h_{ij} / 4 \rfloor, \text{ } h_{ij} \leftarrow h_{ij} - 4 \rEst{n}_{ij} + \sum_{(k, l) \sim (i, j)} \rEst{n}_{kl}, \text{ } \rOut{s_e} \leftarrow \rOut{s_e} + \sum_{ij} \rEst{n}_{ij}
```

```numpy
pile = np.pad(height, 1)
avalanche = np.zeros(len(drop), dtype=int)
for event, (row, column) in enumerate(drop):
    pile[row + 1, column + 1] += 1
    while (toppling := pile[1:-1, 1:-1] // 4).any():
        avalanche[event] += toppling.sum()
        # h ← h − 4 n, and one grain to each neighbour for each toppling
        pile[1:-1, 1:-1] -= 4 * toppling
        pile[:-2, 1:-1] += toppling
        pile[2:, 1:-1] += toppling
        pile[1:-1, :-2] += toppling
        pile[1:-1, 2:] += toppling
        # what lands past the edge is gone
        pile[[0, -1]] = 0
        pile[:, [0, -1]] = 0
```

```jax
def sandpile_avalanches(
    height: Int[Array, "row column"],
    drop: Int[Array, "event index"],
) -> Int[Array, "event"]:
    def sweep(state):
        pile, size = state
        toppling = pile // 4
        # one grain from each neighbour that topples; what lands past the edge is gone
        wide = jnp.pad(toppling, 1)
        landing = wide[:-2, 1:-1] + wide[2:, 1:-1] + wide[1:-1, :-2] + wide[1:-1, 2:]
        return pile - 4 * toppling + landing, size + toppling.sum()

    def add_grain(pile, cell):
        pile = pile.at[cell[0], cell[1]].add(1)
        return jax.lax.while_loop(lambda state: (state[0] >= 4).any(), sweep, (pile, jnp.zeros((), pile.dtype)))

    _, avalanche = jax.lax.scan(add_grain, height, drop)
    return avalanche
```

```rust
fn sandpile_avalanches(height: ArrayView2<i64>, drop: ArrayView2<i64>) -> Array1<i64> {
    let (rows, columns) = height.dim();
    let mut pile = height.to_owned();
    drop.rows().into_iter().map(|cell| {
        let start = (cell[0] as usize, cell[1] as usize);
        pile[start] += 1;
        let mut size = 0;
        // the order does not change the count, so a list of cells to look at is enough
        let mut waiting = vec![start];
        while let Some((i, j)) = waiting.pop() {
            let toppling = pile[[i, j]] / 4;
            if toppling == 0 {
                continue;
            }
            pile[[i, j]] -= 4 * toppling;
            size += toppling;
            // one grain to each neighbour; what lands past the edge is gone
            for (k, l) in [(i.wrapping_sub(1), j), (i + 1, j), (i, j.wrapping_sub(1)), (i, j + 1)] {
                if k < rows && l < columns {
                    pile[[k, l]] += toppling;
                    waiting.push((k, l));
                }
            }
        }
        size
    }).collect()
}
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.

## Sources

- Bak, Tang and Wiesenfeld (1987), Self-organized criticality: an explanation of the 1/f noise, Physical Review Letters 59, 381-384, [doi:10.1103/PhysRevLett.59.381](https://doi.org/10.1103/PhysRevLett.59.381)

Last looked up on 2026-12-30.
