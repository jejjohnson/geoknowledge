# constant_suppression

Also called: flattening the curve.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: domain.

Keep the same share of people home from the first day, just enough that the peak fits the beds.

## What the name hides

That it has no end: stop while many can still catch it, and the epidemic comes back.
And that the beds are full on one day only, so it keeps people home long before and long after that day for nothing.

## In maths

```text
q_t = δ/β for every t, δ from L = s₀ + i₀ + (γ/δ) ln(γ / (δ s₀)) − γ/δ, the peak of the epidemic at rate δ; q_t = 1 if the peak at rate β fits, or if i₀ = 0
```

## Contract

The contract `contacts_kept_over_an_epidemic`, shared with [`suppression_at_the_limit`](suppression_at_the_limit.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | (state) | `1` |
| output | `contacts_kept` | (time) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `50*5 + T` | derived: 50 halvings of the interval that holds δ, and T copies |
| memory | `T` | derived: the share of contacts kept at each step |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The same search as for the policy that holds the limit.

## Other notations

```tex
\rPar{L} = \rEst{s_0} + \rEst{i_0} + \frac{\rPar{\gamma}}{\rEst{\delta}} \ln \frac{\rPar{\gamma}}{\rEst{\delta} \rEst{s_0}} - \frac{\rPar{\gamma}}{\rEst{\delta}}, \text{ with } (\rEst{s_0}, \rEst{i_0}) = \rIn{\vect{x}_0}, \text{ and } \rOut{q_t} = \rEst{\delta} / \rPar{\beta}
```

```numpy
contacts_kept = np.full(days, delta / beta)
```

```jax
def constant_suppression(
    start: Float[Array, "state"], *, beta: float, gamma: float, limit: float, days: int
) -> Float[Array, "time"]:
    def peak(rate):
        # the most ill at once: s₀ + i₀ + (γ/δ) ln(γ / (δ s₀)) − γ/δ, for δ ≥ γ/s₀
        return start[0] + start[1] + gamma / rate * jnp.log(gamma / (rate * start[0])) - gamma / rate

    # the peak grows with δ from γ/s₀, where i no longer grows, so halve the interval that holds it;
    # it closes on β, everybody's usual contact, when that peak fits already or when nobody is ill
    low, high = jnp.where(start[1] > 0, jnp.minimum(gamma / start[0], beta), beta), beta
    for _ in range(50):
        middle = (low + high) / 2
        low, high = jnp.where(peak(middle) < limit, middle, low), jnp.where(peak(middle) < limit, high, middle)
    contacts_kept = jnp.full(days, low / beta)
    return contacts_kept
```

```rust
fn constant_suppression(start: ArrayView1<f64>, beta: f64, gamma: f64, limit: f64, days: usize) -> Array1<f64> {
    // the most ill at once: s₀ + i₀ + (γ/δ) ln(γ / (δ s₀)) − γ/δ, for δ ≥ γ/s₀
    let peak = |rate: f64| start[0] + start[1] + gamma / rate * (gamma / (rate * start[0])).ln() - gamma / rate;
    // the peak grows with δ from γ/s₀, where i no longer grows, so halve the interval that holds it;
    // it closes on β, everybody's usual contact, when that peak fits already or when nobody is ill
    let (mut low, mut high) = (if start[1] > 0.0 { (gamma / start[0]).min(beta) } else { beta }, beta);
    for _ in 0..50 {
        let middle = (low + high) / 2.0;
        if peak(middle) < limit { low = middle } else { high = middle }
    }
    Array1::from_elem(days, low / beta)
}
```

## Principles it rests on

- `people_react_to_what_they_see`: People change what they do when they learn of a danger or are told a forecast, so a rate fitted before they knew does not hold after.

## Sources

- Miclo, Spiro and Weibull (2020), Optimal epidemic suppression under an ICU constraint, [arXiv:2005.01327](https://arxiv.org/abs/2005.01327) (the constant level whose peak meets the limit, and why it costs more)
