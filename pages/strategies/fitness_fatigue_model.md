# fitness_fatigue_model

Also called: Banister impulse-response model, fitness-fatigue model.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The power this person can hold on a chosen day: every session so far leaves a gain that fades over weeks and a tiredness that fades over days, and the power is their baseline plus the one less the other.

## What the name hides

That one number stands for a session, so an easy hour and a hard interval set of the same load are the same session here.
That both stores answer the same training in the same proportion every time, which is what lets the sessions be added: a body that answers less once it is already trained is not followed.
That the two fading times and the two gains are fitted to the tests, so a season with few tests can trade a large gain that fades fast against a small one that fades slowly and fit them equally well.
And that nothing in it knows about sleep, food, illness, heat or altitude, so a bad race day it did not predict is as likely to be one of those as a wrong fit.
The power is the power on the day of the last session, with that session counted unfaded in both stores, which is why a day of rest after it raises the answer.

## In maths

```text
p(n) = p_0 + F(n) - H(n) on the day of the last session, with F(n) = k_1 Σ_{i<n} w_i e^{-(n-1-i)/τ_1} and H(n) = k_2 Σ_{i<n} w_i e^{-(n-1-i)/τ_2}; stepped a day at a time as F_t = F_{t-1} e^{-1/τ_1} + k_1 w_t, which is the same sum and never holds more than one day of it
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `loads` | (time) | `{load}` |
| input | `parameters` | (param) | `{parameter}` |
| output | `performance` | scalar | `{value}` |
| output | `fatigue` | scalar | `{value}` |

## What it assumes as a model

It answers `card.exercise`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | left out |
| space | one box |
| time | at steps |
| edge | closed |
| differences | ignored |
| sharing | one each |
| training: process | input |
| training: law | trained gains fade when unused |
| training: reads | the past |
| training: form | constant |
| training: enters | added term |
| training: grade | C |
| fitness fades: process | decay |
| fitness fades: law | trained gains fade when unused |
| fitness fades: reads | own element |
| fitness fades: form | constant |
| fitness fades: enters | added term |
| fitness fades: grade | B |
| fatigue fades: process | decay |
| fatigue fades: law | trained gains fade when unused |
| fatigue fades: reads | own element |
| fatigue fades: form | constant |
| fatigue fades: enters | added term |
| fatigue fades: grade | B |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | moment |
| data: joined | the average follows |
| data: memory | the whole past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sum_of_unit_responses` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*T` | derived: each day fades both stores and adds the session to each: two products, two sums and the two fadings, then one subtraction at the end |
| memory | `T + 7` | derived: the season's loads, the five parameters and the two stores |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`hardest_week_within_the_fatigue_limit`](hardest_week_within_the_fatigue_limit.md).

- `how_they_will_do_on_race_day`, clause `power_on_race_day`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`exp_hawkes_intensity`](https://github.com/jejjohnson/pyrox/blob/f697b7b2f3b005ce5c5cee970123680c020d09fd/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hawkes.py#L282) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hawkes.py`

How the code differs from this entry:
It is the same sum, a baseline plus a gain times the past impulses each faded by the time since it, written for the conditional intensity of a self-exciting process: a baseline mu plus alpha times the sum of e^(-beta (t - t_i)) over the past events.
But every past event counts the same there, where a session carries a load that multiplies it; it has one fading kernel, where the model needs two and subtracts the faster one; and it takes the times of events and a mask, where the model takes one load a day.
Its answer is a rate per unit time, not a power.
The same weighted sum, with the weights this model needs, is written out again in the same package's `simulations/temporal.py` (line 156), where each volcanic eruption adds a pulse of its own magnitude that decays over about two years.

## Other notations

```tex
(\rEst{p_0}, \rEst{k_1}, \rEst{k_2}, \rEst{\tau_1}, \rEst{\tau_2}) = \rIn{\gvect{\theta}}
\rOut{H} = \rEst{k_2} \sum_{t < \rPar{n}} \rIn{w_t} e^{-(\rPar{n} - 1 - t) / \rEst{\tau_2}}
\rOut{p} = \rEst{p_0} + \rEst{k_1} \sum_{t < \rPar{n}} \rIn{w_t} e^{-(\rPar{n} - 1 - t) / \rEst{\tau_1}} - \rOut{H}
```

```numpy
baseline, gain, cost, slow_days, fast_days = parameters
fitness = fatigue = 0.0
for load in loads:
    # each day: what is left of yesterday, plus what yesterday's session added
    fitness = fitness * np.exp(-1.0 / slow_days) + gain * load
    fatigue = fatigue * np.exp(-1.0 / fast_days) + cost * load
performance = baseline + fitness - fatigue
```

```jax
def fitness_fatigue_model(
    loads: Float[Array, "time"], parameters: Float[Array, "param"]
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    baseline, gain, cost, slow_days, fast_days = parameters
    # the two stores fade by a fixed share a day, so one day's step is a multiply
    keep = jnp.stack([jnp.exp(-1.0 / slow_days), jnp.exp(-1.0 / fast_days)])
    add = jnp.stack([gain, cost])

    def day(stores, load):
        # what is left of yesterday's stores, plus what yesterday's session added
        return stores * keep + add * load, None

    stores, _ = jax.lax.scan(day, jnp.zeros(2, dtype=loads.dtype), loads)
    fitness, fatigue = stores
    performance = baseline + fitness - fatigue
    return performance, fatigue
```

```rust
fn fitness_fatigue_model(loads: ArrayView1<f64>, parameters: ArrayView1<f64>) -> (f64, f64) {
    let (baseline, gain, cost) = (parameters[0], parameters[1], parameters[2]);
    let (keep_slow, keep_fast) = ((-1.0 / parameters[3]).exp(), (-1.0 / parameters[4]).exp());
    let (mut fitness, mut fatigue) = (0.0, 0.0);
    for &load in loads {
        // what is left of yesterday's stores, plus what yesterday's session added
        fitness = fitness * keep_slow + gain * load;
        fatigue = fatigue * keep_fast + cost * load;
    }
    (baseline + fitness - fatigue, fatigue)
}
```

## Principles it rests on

- `trained_gains_fade_when_unused`: What a living body builds in answer to repeated effort it keeps only while the effort continues, losing it over weeks once the effort stops, while the tiredness that the same effort causes is lost over days.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a season of tests on which a model whose answer to training falls as the person gets fitter has a lower error out of sample, or a fit whose two fading times swap when a single test is left out.

## Sources

- Banister, Calvert, Savage and Bach (1975), A systems model of training for athletic performance, Australian Journal of Science and Medicine in Sport 7(3), 57-61
- Calvert, Banister, Savage and Bach (1976), A systems model of the effects of training on physical performance, IEEE Transactions on Systems, Man, and Cybernetics SMC-6(2), 94-102, [doi:10.1109/tsmc.1976.5409179](https://doi.org/10.1109/tsmc.1976.5409179)
- Busso (2003), Variable dose-response relationship between exercise training and performance, Medicine and Science in Sports and Exercise 35(7), 1188-1195, [doi:10.1249/01.mss.0000074465.13621.37](https://doi.org/10.1249/01.mss.0000074465.13621.37)

Last looked up on 2026-12-29.
