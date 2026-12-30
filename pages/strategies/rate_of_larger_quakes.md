# rate_of_larger_quakes

Also called: Gutenberg-Richter law, b-value, recurrence of large earthquakes.

Taught in: maths (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: domain.

How often earthquakes of at least some magnitude come, from how often smaller ones do: each step up in magnitude is about ten times rarer.

## What the name hides

That the line goes on as far as it is drawn: a fault can only break so much rock, so past some size the counts fall faster, and a magnitude no fault there can reach is given a rate all the same.
That the b-value is one, where 0.8 or 1.2 over three magnitudes moves the answer fourfold either way, and that it is the same everywhere in the region.
That the catalogue misses none of the small ones and its aftershocks have been taken out.
It is a mean rate and not a date.

## In maths

```text
N(≥ M) = N(≥ M₀) 10^(−b (M − M₀))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `known_rate` | scalar | `{time}-1` |
| input | `known_magnitude` | scalar | `1` |
| input | `magnitude` | scalar | `1` |
| output | `rate` | scalar | `{time}-1` |

Settings: `b_value` = `1.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `how_often_a_size_is_passed` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "gutenberg", "earthquake", "b value": no function computes this. pyrox-xtreme has the return levels of its extreme value families and nothing written for magnitudes.

## Other notations

```tex
\rOut{N} = \rIn{N_0} 10^{-\rPar{b} (\rIn{M} - \rIn{M_0})}
```

```numpy
# N = N₀ 10^(−b (M − M₀))
rate = known_rate * 10.0 ** (-b_value * (magnitude - known_magnitude))
```

```jax
def rate_of_larger_quakes(
    known_rate: Float[Array, ""],
    known_magnitude: Float[Array, ""],
    magnitude: Float[Array, ""],
    *,
    b_value: float = 1.0,
) -> Float[Array, ""]:
    # N = N₀ 10^(−b (M − M₀))
    rate = known_rate * 10.0 ** (-b_value * (magnitude - known_magnitude))
    return rate
```

```rust
fn rate_of_larger_quakes(
    known_rate: f64,
    known_magnitude: f64,
    magnitude: f64,
    b_value: f64,
) -> f64 {
    // N = N₀ 10^(−b (M − M₀))
    known_rate * 10.0_f64.powf(-b_value * (magnitude - known_magnitude))
}
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Gutenberg and Richter (1944), Frequency of earthquakes in California, Bulletin of the Seismological Society of America 34, 185-188, [doi:10.1785/BSSA0340040185](https://doi.org/10.1785/BSSA0340040185)

Last looked up on 2026-12-30.
