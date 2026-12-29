# suppression_at_the_limit

Also called: filling the box, hold the ward full.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: algorithm.
Layer: domain.

Do nothing until the beds are full, then keep just enough people home to hold them full, and a few less each day until so many have had it that it dies out alone.

## What the name hides

Everything the cost leaves out: only the total time of kept-apart contacts is counted, so illness that needs no bed is free, and so is illness that could have been put off until a vaccine.
That it sits exactly on the limit, with nothing to spare: the number ill and the rates have to be known to the day, and contacts have to change overnight, or the beds overflow.
A limit set below the real number of beds buys that margin.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`susceptible_infected_recovered_model`](susceptible_infected_recovered_model.md) | `forecast` | Three boxes of people, those who can still catch it, those who have it and those who had it, and how fast people move from each box to the next. |

## In maths

```text
with ds/dt = −β q s i, di/dt = β q s i − γ i:  q_t = 1 while i < L;  q_t = γ / (β s_t) once i = L, until s = γ/β;  q_t = 1 after. It minimises ∫ β (1 − q_t) dt subject to i ≤ L
```

## Contract

The contract `contacts_kept_over_an_epidemic`, shared with [`constant_suppression`](constant_suppression.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | (state) | `1` |
| output | `contacts_kept` | (time) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_total_cost` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*T` | derived: the room left, the share of contacts and one step of the model for each of T steps |
| memory | `T` | derived: the share of contacts kept at each step |
| accuracy | `0.0` | cited: Miclo, Spiro and Weibull (2020), arXiv:2005.01327, Theorem 1: no policy that keeps the number ill under the limit costs less, in continuous time |

## Where it is used

- `stay_home_so_the_beds_suffice`, clause `plan_the_days_at_home`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: argminax, vardax and sesmax at the commits geostack pins, for: epidemi, optimal control, suppression.
None plans a control over time.

## Other notations

```tex
\rOut{q_t} = \frac{\rPar{\gamma}}{\rPar{\beta} \rEst{s_t}} \text{ while } \rEst{i_t} \ge \rPar{L} \text{ and } \rEst{s_t} > \rPar{\gamma} / \rPar{\beta}, \text{ and } \rOut{q_t} = 1 \text{ otherwise, from } (\rEst{s_0}, \rEst{i_0}) = \rIn{\vect{x}_0}
```

```numpy
kept = np.clip((gamma + (limit / i - 1) / step) / (beta * s), 0, 1)
```

```jax
def suppression_at_the_limit(
    start: Float[Array, "state"], *, beta: float, gamma: float, limit: float, days: int, steps_a_day: int = 100
) -> Float[Array, "time"]:
    def advance(state, _):
        susceptible, infected = state
        # the most contact, up to all of it, whose step of h days ends with i ≤ L:
        # q = (γ + (L/i − 1)/h) / (β s), which is γ / (β s) once i = L
        room = (limit / infected - 1) * steps_a_day
        kept = jnp.clip((gamma + room) / (beta * susceptible), 0, 1)
        tendency = susceptible_infected_recovered_model(state, beta=kept * beta, gamma=gamma)
        return state + tendency / steps_a_day, kept

    _, kept = jax.lax.scan(advance, start, None, length=days * steps_a_day)
    # the first value of each day
    contacts_kept = kept[::steps_a_day]
    return contacts_kept
```

```rust
fn suppression_at_the_limit(
    start: ArrayView1<f64>,
    beta: f64,
    gamma: f64,
    limit: f64,
    days: usize,
    steps_a_day: usize,
) -> Array1<f64> {
    let mut state = start.to_owned();
    let mut contacts_kept = Array1::ones(days);
    for step in 0..days * steps_a_day {
        // the most contact, up to all of it, whose step of h days ends with i ≤ L:
        // q = (γ + (L/i − 1)/h) / (β s), which is γ / (β s) once i = L
        let room = (limit / state[1] - 1.0) * steps_a_day as f64;
        let kept = ((gamma + room) / (beta * state[0])).clamp(0.0, 1.0);
        // the first value of each day
        if step % steps_a_day == 0 {
            contacts_kept[step / steps_a_day] = kept;
        }
        let tendency = susceptible_infected_recovered_model(state.view(), kept * beta, gamma);
        state = state + tendency / steps_a_day as f64;
    }
    contacts_kept
}
```

## Principles it rests on

- `contagion_needs_both`: What spreads by contact spreads at a rate set by those who have it and those who can still catch it together, so it slows by itself once either is scarce.
- `people_react_to_what_they_see`: People change what they do when they learn of a danger or are told a forecast, so a rate fitted before they knew does not hold after.

## Sources

- Miclo, Spiro and Weibull (2020), Optimal epidemic suppression under an ICU constraint, [arXiv:2005.01327](https://arxiv.org/abs/2005.01327)
