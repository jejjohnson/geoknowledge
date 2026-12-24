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
F = {x : ∄ y with f_k(y) ≤ f_k(x) for all k and < for one}, every objective to be made small, every pair of designs compared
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
\rEst{y \succ x} = [\forall k: \rIn{f_k(x_i)}|_{y} \leq \rIn{f_k(x_i)}|_{x}] \wedge [\exists k: \rIn{f_k(x_i)}|_{y} < \rIn{f_k(x_i)}|_{x}], \text{ and } \rOut{o_i} = \neg \exists j: \rEst{y \succ x}|_{y = j, x = i}
```

```numpy
on_front = ~((objectives[:, None] <= objectives[None]).all(-1) & (objectives[:, None] < objectives[None]).any(-1)).any(0)
```

```jax
def pareto_front(objectives: Float[Array, "design objective"]) -> Bool[Array, "design"]:
    # y ≻ x: no worse on every objective and better on one
    no_worse = einx.all("y x [objective]", einx.less_equal("y objective, x objective -> y x objective", objectives, objectives))
    better = einx.any("y x [objective]", einx.less("y objective, x objective -> y x objective", objectives, objectives))
    # on the front: nothing dominates it
    on_front = ~einx.any("[y] x", no_worse & better)
    return on_front
```

```rust
fn pareto_front(objectives: ArrayView2<f64>) -> Array1<bool> {
    // y ≻ x: no worse on every objective and better on one
    let dominates = |y: usize, x: usize| {
        let (a, b) = (objectives.row(y), objectives.row(x));
        a.iter().zip(b).all(|(p, q)| p <= q) && a.iter().zip(b).any(|(p, q)| p < q)
    };
    // on the front: nothing dominates it
    Array1::from_shape_fn(objectives.nrows(), |x| !(0..objectives.nrows()).any(|y| dominates(y, x)))
}
```

## Sources

- Kung, Luccio and Preparata (1975), J. ACM 22, 469–476, [doi:10.1145/321906.321910](https://doi.org/10.1145/321906.321910)
