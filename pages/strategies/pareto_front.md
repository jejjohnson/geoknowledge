# pareto_front

Also called: non-dominated set, Pareto frontier.

Taught in: physical engineering (chapter 24).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Keep the designs no other design beats on every objective at once: the ones where improving one objective costs another.

## What the name hides

That it does not choose: every design on the front is defensible, and picking one needs weights or a requirement the front does not give.
That with many objectives almost every design is on it.

## In maths

```text
F = {x : ∄ y with f_k(y) ≤ f_k(x) for all k and < for one}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `objectives` | (design, objective) | `1` |
| output | `on_front` | (design) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `designs_no_other_beats` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**2*k` | derived: each of the n designs compared with every other on k objectives |
| memory | `n*k` | derived: the objectives of every design |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "pareto" and "dominated".
The matches are the generalised Pareto distribution of extremes (integrix's Pareto-smoothed importance weights, plumax's marks), not a front of designs.

## Other notations

```tex
F = \{ x : \nexists y, f_k(y) \leq f_k(x) \forall k, f_k(y) < f_k(x) \exists k \}
```

```numpy
on_front = ~((objectives[:, None] <= objectives[None]).all(-1) & (objectives[:, None] < objectives[None]).any(-1)).any(0)
```

## Sources

- Kung, Luccio and Preparata (1975), J. ACM 22, 469–476
