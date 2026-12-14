# gillespie_simulation

Also called: stochastic simulation algorithm, SSA.

Taught in: chemistry biology (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Simulate a network of reactions one event at a time, drawing when the next reaction happens and which one it is from their propensities, for counts too small for rate equations.

## What the name hides

That it is exact for a well-mixed volume only.
That one run is one draw, so an answer is a statistic over many runs.
That every event is simulated, which is slow once the counts are large enough for the rate equations to be right.

## In maths

```text
τ ~ Exp(a₀),  P(reaction j) = a_j / a₀,  a₀ = Σ_j a_j(x)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `counts` | (species) | `1` |
| input | `stoichiometry` | (species, reaction) | `1` |
| input | `rate_constants` | (reaction) | `s-1` |
| output | `path` | (event, species) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `one_draw_of_small_counts` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*R` | illustrative |
| memory | `E*S` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "gillespie", "stochastic_simulation", "propensity" and "master_equation".
No library simulates reactions event by event.

## Other notations

```tex
\tau \sim \op{Exp}(a_0), a_0 = \sum_j a_j(\vect{x})
```

```numpy
tau = rng.exponential(1.0 / propensities.sum())
reaction = rng.choice(len(propensities), p=propensities / propensities.sum())
```

## Sources

- Gillespie (1977), J. Phys. Chem. 81, 2340–2361
