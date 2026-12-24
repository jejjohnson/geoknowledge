# nondimensionalise

Also called: Buckingham pi, scaling analysis.

Taught in: modelling (chapter 2).

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Rewrite a problem in ratios that carry no units, so that fewer numbers describe it and their sizes say which terms matter.

## What the name hides

The scales chosen for length, time and so on: a poor choice gives ratios that say nothing.
That the ratios count how many numbers matter, not how they combine; that still needs physics or data.

## In maths

```text
n quantities in k independent units give n − k dimensionless groups: with D the exponents of each quantity in each unit and k repeating quantities whose block D_r is square and invertible, each other quantity j gives Π_j = q_j ∏_r q_r^{a_jr}, D_r a_j = −D_j; the quantities as positive magnitudes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `quantities` | ({element}) | `{value}` |
| output | `groups` | ({group}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `dimensionless_groups` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**3` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: wrong answer (asked for same_instant_on_a_uniform_scale; it gives dimensionless_groups).
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: admitted. It is in the plan selection chose.
- `estimate_methane_flux`, clause `convert_column_units`: wrong answer (asked for physical_units; it gives dimensionless_groups).
- `heights_above_the_geoid`, clause `subtract_geoid`: wrong answer (asked for height_above_the_geoid; it gives dimensionless_groups).
- `rank_facilities_by_unreported_methane`, clause `convert_rate_to_annual`: wrong answer (asked for physical_units; it gives dimensionless_groups).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: nondimensional, dimensionless, buckingham, pi_theorem.

## Other notations

```tex
\rPar{\mat{D}_r} \rEst{\vect{a}_j} = -\rPar{\mat{D}}_{:, j}, \text{ for each quantity } j \text{ not repeating}
\rOut{\Pi_j} = \rIn{q_j} \exp(\rEst{\vect{a}_j}^\top \ln \rIn{\vect{q}}_r), \text{ with } \rIn{\vect{q}}_r \text{ the repeating quantities}
```

```pint
groups = pint.pi_theorem({'U': '[length]/[time]', 'L': '[length]', 'K': '[length]**2/[time]'})
```

```jax
def nondimensionalise(
    quantities: Float[Array, "element"], *, dimensions: Float[Array, "unit element"], repeating: tuple[int, ...]
) -> Float[Array, "group"]:
    others = tuple(j for j in range(quantities.size) if j not in repeating)
    # D_r a_j = −D_j, for every quantity j that does not repeat
    powers = jnp.linalg.solve(dimensions[:, repeating], -dimensions[:, others])
    # ln Π_j = ln q_j + a_jᵀ ln q_r
    logs = jnp.log(quantities)
    log_groups = logs[others,] + einx.dot("rep group, rep -> group", powers, logs[repeating,])
    groups = jnp.exp(log_groups)
    return groups
```

```rust
fn nondimensionalise(quantities: ArrayView1<f64>, dimensions: ArrayView2<f64>, repeating: &[usize]) -> Array1<f64> {
    let units = dimensions.nrows();
    let block = Array2::from_shape_fn((units, repeating.len()), |(u, r)| dimensions[[u, repeating[r]]]);
    let others: Vec<usize> = (0..quantities.len()).filter(|j| !repeating.contains(j)).collect();
    Array1::from_shape_fn(others.len(), |g| {
        let j = others[g];
        // D_r a_j = −D_j
        let powers = block.solve(&dimensions.column(j).mapv(|d| -d)).unwrap();
        // ln Π_j = ln q_j + a_jᵀ ln q_r
        let log_group = quantities[j].ln() + repeating.iter().zip(&powers).map(|(&r, &a)| a * quantities[r].ln()).sum::<f64>();
        log_group.exp()
    })
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Buckingham (1914), On Physically Similar Systems; Illustrations of the Use of Dimensional Equations, Physical Review 4, 345–376, [doi:10.1103/PhysRev.4.345](https://doi.org/10.1103/PhysRev.4.345)
