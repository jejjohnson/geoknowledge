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
And that contacts change once a day here, so each day's share is the one that ends the day with the beds just full at most, a little less contact than the best that changes all day long.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`susceptible_infected_recovered_model`](susceptible_infected_recovered_model.md) | `forecast` | Three boxes of people, those who can still catch it, those who have it and those who had it, and how fast people move from each box to the next. |
| 2 | [`runge_kutta_step`](runge_kutta_step.md) | `forecast` | Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step. |

## In maths

```text
with ds/dt = −β q s i, di/dt = β q s i − γ i:  q_t = 1 while i < L;  q_t = γ / (β s_t) once i = L, until s = γ/β;  q_t = 1 after. Held for a day of length h: q_t = min(1, (γ + ln(L/i_t)/h) / (β s_t)), since s only falls. It minimises ∫ β (1 − q_t) dt subject to i ≤ L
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
| time | `773*T` | derived: for each of T days, 24 steps of four stages, 8 operations each with the combination, and 5 for the share of contacts |
| memory | `T` | derived: the share of contacts kept on each day |
| accuracy | `0.0` | cited: Miclo, Spiro and Weibull (2020), arXiv:2005.01327, Theorem 1: no policy that keeps the number ill under the limit costs less, in continuous time; the daily plan costs more, 0.05 % more at β = 0.3 and γ = 0.1 a day with beds for 5 % |

## Where it is used

- `stay_home_so_the_beds_suffice`, clause `plan_the_days_at_home`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: argminax, vardax and sesmax at the commits geostack pins, for: epidemi, optimal control, suppression.
None plans a control over time.

## Other notations

```tex
\rOut{q_t} = \min\left(1, \frac{\rPar{\gamma} + \ln(\rPar{L} / \rEst{i_t})}{\rPar{\beta} \rEst{s_t}}\right), \text{ which is } \frac{\rPar{\gamma}}{\rPar{\beta} \rEst{s_t}} \text{ once } \rEst{i_t} = \rPar{L}, \text{ from } (\rEst{s_0}, \rEst{i_0}) = \rIn{\vect{x}_0}
```

```numpy
kept = np.clip((gamma + np.log(limit / i)) / (beta * s), 0, 1)
```

```jax
def suppression_at_the_limit(
    start: Float[Array, "state"], *, beta: float, gamma: float, limit: float, days: int, steps_a_day: int = 24
) -> Float[Array, "time"]:
    def advance(state, _):
        susceptible, infected = state
        # s only falls, so i grows in a day by exp(β q s − γ) at most: the q that takes it to L
        # is (γ + ln(L/i)) / (β s), which is γ / (β s) once i = L
        kept = jnp.clip((gamma + jnp.log(limit / infected)) / (beta * susceptible), 0, 1)
        # that share, held all day
        tendency = partial(susceptible_infected_recovered_model, beta=kept * beta, gamma=gamma)
        for _ in range(steps_a_day):
            state = runge_kutta_step(state, tendency=tendency, step=1 / steps_a_day)
        return state, kept

    _, contacts_kept = jax.lax.scan(advance, start, None, length=days)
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
    for day in 0..days {
        // s only falls, so i grows in a day by exp(β q s − γ) at most: the q that takes it to L
        // is (γ + ln(L/i)) / (β s), which is γ / (β s) once i = L
        let kept = ((gamma + (limit / state[1]).ln()) / (beta * state[0])).clamp(0.0, 1.0);
        contacts_kept[day] = kept;
        // that share, held all day
        let tendency = |x: ArrayView1<f64>| susceptible_infected_recovered_model(x, kept * beta, gamma);
        for _ in 0..steps_a_day {
            state = runge_kutta_step(state.view(), tendency, 1.0 / steps_a_day as f64);
        }
    }
    contacts_kept
}
```

## Principles it rests on

- `contagion_needs_both`: What spreads by contact spreads at a rate set by those who have it and those who can still catch it together, so it slows by itself once either is scarce.
- `people_react_to_what_they_see`: People change what they do when they learn of a danger or are told a forecast, so a rate fitted before they knew does not hold after.

## Sources

- Miclo, Spiro and Weibull (2020), Optimal epidemic suppression under an ICU constraint, [arXiv:2005.01327](https://arxiv.org/abs/2005.01327)
