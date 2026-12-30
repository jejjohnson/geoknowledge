# chance_in_a_window

Also called: Poisson probability of occurrence, at least one event in a time.

Taught in: maths (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

The chance of at least one event in the time ahead when events come at a steady rate and without a memory: one less the chance of none.

## What the name hides

That without a memory the time since the last event does not matter: a fault that is late by this rule is no likelier to go than one that went yesterday, and overdue means nothing.
A fault that has to load up again, or an eruption that waits for its magma to refill, does have a memory, and a model of the waits between events is what holds it.
That the rate is known, where a few events in a record leave it uncertain by a factor of two.
And that the rate stays the same: a new swarm changes it, and the rule has to be fed the new one.

## In maths

```text
P = 1 − exp(−t / τ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `window` | scalar | `{time}` |
| input | `mean_interval` | scalar | `{time}` |
| output | `chance` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `chance_of_one_or_more_in_a_window` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`hpp_exceedance_log_prob`](https://github.com/jejjohnson/pyrox/blob/bb54d3a7cad9dcd7f7568541a2216bab547999ad/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py#L214) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py`

How the code differs from this entry:
The logarithm of the chance of more than k events between two times, from a rate and not a mean interval.
With k at nought its exponential is this entry's answer.

## Other notations

```tex
\rOut{P} = 1 - \exp(-\rIn{t} / \rIn{\tau})
```

```numpy
# P = 1 − exp(−t / τ), kept exact when it is small
chance = -np.expm1(-window / mean_interval)
```

```jax
def chance_in_a_window(
    window: Float[Array, ""],
    mean_interval: Float[Array, ""],
) -> Float[Array, ""]:
    # P = 1 − exp(−t / τ), kept exact when it is small
    chance = -jnp.expm1(-window / mean_interval)
    return chance
```

```rust
fn chance_in_a_window(window: f64, mean_interval: f64) -> f64 {
    // P = 1 − exp(−t / τ), kept exact when it is small
    -(-window / mean_interval).exp_m1()
}
```

## Sources

- Cornell (1968), Engineering seismic risk analysis, Bulletin of the Seismological Society of America 58, 1583-1606, [doi:10.1785/BSSA0580051583](https://doi.org/10.1785/BSSA0580051583)

Last looked up on 2026-12-30.
