# hardest_week_within_the_fatigue_limit

Also called: hardest allowed week, week load from the fatigue limit.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: algorithm.
Layer: domain.

The hardest week this person may train and still be under their fatigue limit on race day: halve the range of weeks, from nothing to their hardest, keeping the lower end under the limit and the upper end over it, and answer with the lower end.

## What the name hides

That the fatigue on race day rises with the week's load and never falls, which is what lets halving find the one crossing.
That the answer is the lower end after the halvings, so it is at or inside the limit and never beyond it.
That it plans the week as one number and says nothing about which days are hard, though the model would answer that too.
And that the limit is a fatigue this person has raced well with before, not a threshold anyone has measured: it is as good as the fit that produced it.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`fitness_fatigue_model`](fitness_fatigue_model.md) | `forecast` | The power this person can hold on a chosen day: every session so far leaves a gain that fades over weeks and a tiredness that fades over days, and the power is their baseline plus the one less the other. |

## In maths

```text
find s* = max {s ∈ [0, 1] : H(s) ≤ H_limit} with H(s) the fatigue on race day after a week scaled by s, which rises with s; bisect, keeping the lower end within the limit and the upper end over it, and answer with the lower end after I halvings, so the limit is never exceeded
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `done` | (time) | `{load}` |
| input | `limit` | scalar | `{value}` |
| output | `share` | scalar | `{load}` |

Settings: `week_days` = `7`, `days_to_race` = `11`, `halvings` = `30`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `most_within_a_limit` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*(T + 18)*I` | derived: each of the I halvings runs the model over the season done, the seven days planned and the eleven to race day |
| memory | `T + 25` | derived: the season's loads with the planned week and the taper after it, and the two ends of the range |
| accuracy | `1.0 / 2**I` | derived: each halving halves the share of their hardest week that the answer is still known only to lie in |

## Where it is used

- `how_much_training_this_week`, clause `choose_the_week_load`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: Every stack library cloned here, by grep over their `src` and `packages` folders, tests left out, for: bisect, taper, impulse, fatigue, training_load, fitness_fatigue, banister and exponential_smoothing.
Nothing matches fatigue or training_load at all.
Of the bisections, filterax bisects for the tempering step that holds an effective sample size, integrix the worst subinterval of an integral, plumax a zero crossing of the wind, and geobench calls the standard library's `bisect` in a cost check.
The nearest in shape is gauss_flows_maps' `monotone_inverse` (packages/gauss-flows-maps/src/gauss_flows_maps/_src/monotone/inverse.py, line 21, at b8adab203da6a3d801409558bc086a8d66f8e3cc), a bracketed solve of f(x) = tau for an increasing f by Chandrupatla's method, with gradients through the root.
It is a better solver than halving, but it answers with the root to a tolerance, which may sit either side of the limit, where this entry answers with the lower end so the limit is never exceeded, and it raises unless the bracket straddles the target, where this entry answers the hardest week when the whole range is already within the limit.
The taper hits are of two kinds, neither of them this: windows that taper a signal's ends before a transform (diagnostix, geopatcher, xrops) and the localization tapers of ensemble filters (filterax, gaussx, kernellib), with the envelopes of wave packets in functax and sesmax.
Nothing in the stack searches for the largest load a limit on the fatigue allows.

## Other notations

```tex
\rExt{H}(s) = \text{the fatigue on race day after the season } \rIn{\vect{w}} \text{, a week at } s \text{ of its hardest day, and the taper, from } \rIn{\gvect{\theta}}
\rOut{s^\star} = \max \{ s \in [0, 1] : \rExt{H}(s) \le \rIn{H_\text{limit}} \}
\text{at each halving, } s_\text{mid} = \tfrac{1}{2}(s_\text{lo} + s_\text{hi}), \text{ and } s_\text{lo} \leftarrow s_\text{mid} \text{ if } \rExt{H}(s_\text{mid}) \le \rIn{H_\text{limit}}, \text{ else } s_\text{hi} \leftarrow s_\text{mid}, \text{ repeated } \rPar{I} \text{ times}
```

```numpy
low, high = 0.0, 1.0
for _ in range(halvings):
    middle = 0.5 * (low + high)
    week = np.full(week_days, middle) * done.max()
    plan = np.concatenate([done, week, np.zeros(days_to_race)])
    _, fatigue = fitness_fatigue_model(plan, parameters)
    low, high = (middle, high) if fatigue <= limit else (low, middle)
share = low
```

```jax
def hardest_week_within_the_fatigue_limit(
    parameters: Float[Array, "param"],
    done: Float[Array, "time"],
    limit: Float[Array, ""],
    *,
    week_days: int = 7,
    days_to_race: int = 11,
    halvings: int = 30,
) -> Float[Array, ""]:
    hardest = done.max()
    taper = jnp.zeros(days_to_race, dtype=done.dtype)

    def halve(ends, _):
        low, high = ends
        middle = 0.5 * (low + high)
        week = jnp.full(week_days, middle * hardest, dtype=done.dtype)
        _, fatigue = fitness_fatigue_model(jnp.concatenate([done, week, taper]), parameters)
        # the fatigue rises with the load, so one crossing, and the lower end keeps it
        within = fatigue <= limit
        return (jnp.where(within, middle, low), jnp.where(within, high, middle)), None

    start = (jnp.zeros_like(limit), jnp.ones_like(limit))
    # s* is the lower end after the halvings, so the limit is never exceeded
    (share, _), _ = jax.lax.scan(halve, start, None, length=halvings)
    return share
```

```rust
fn hardest_week_within_the_fatigue_limit(
    parameters: ArrayView1<f64>, done: ArrayView1<f64>, limit: f64,
    week_days: usize, days_to_race: usize, halvings: usize,
) -> f64 {
    let hardest = done.iter().cloned().fold(f64::MIN, f64::max);
    let (mut low, mut high) = (0.0, 1.0);
    for _ in 0..halvings {
        let middle = 0.5 * (low + high);
        let mut plan = done.to_owned().to_vec();
        plan.extend(std::iter::repeat(middle * hardest).take(week_days));
        plan.extend(std::iter::repeat(0.0).take(days_to_race));
        let (_, fatigue) = fitness_fatigue_model(ArrayView1::from(&plan), parameters);
        // the fatigue rises with the load, so one crossing, and the lower end keeps it
        if fatigue <= limit { low = middle } else { high = middle }
    }
    low
}
```

## What would retire it

a fit in which a harder week leaves less fatigue on race day than an easier one, which would mean the crossing is not the only one and halving can miss it.

## Sources

- Busso (2003), Variable dose-response relationship between exercise training and performance, Medicine and Science in Sports and Exercise 35(7), 1188-1195, [doi:10.1249/01.mss.0000074465.13621.37](https://doi.org/10.1249/01.mss.0000074465.13621.37) (the training that maximises performance, found by searching the model)
- Mujika and Padilla (2003), Scientific bases for precompetition tapering strategies, Medicine and Science in Sports and Exercise 35(7), 1182-1187, [doi:10.1249/01.mss.0000074448.73931.11](https://doi.org/10.1249/01.mss.0000074448.73931.11)

Last looked up on 2026-12-29.
