# susceptible_infected_recovered_model

Also called: SIR model, compartmental model, Kermack–McKendrick model.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

Three boxes of people, those who can still catch it, those who have it and those who had it, and how fast people move from each box to the next.

## What the name hides

That everyone meets everyone at the same rate, as water in a well-mixed box: no households, schools or ages.
That people pass it on from the moment they catch it, until they recover at a constant rate.
That nobody is born, moves in or becomes susceptible again.
And that the number ill is a level and the number who fall ill in a day is a flow; a record of one is easily read as the other.

## In maths

```text
ds/dt = −β s i;  di/dt = β s i − γ i;  s and i the shares of people who can catch it and who have it, r = 1 − s − i those who had it
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (state) | `1` |
| output | `tendency` | (state) | `s-1` |

## What it assumes as a model

It answers `card.epidemic`.

| Slot | Says |
| --- | --- |
| people kept: as | budget |
| people kept: held | by construction |
| space | one box |
| time | undecided |
| edge | closed |
| differences | ignored |
| sharing | one for all |
| infection: process | meeting |
| infection: law | contagion needs both |
| infection: reads | own element |
| infection: form | constant |
| infection: enters | added term |
| infection: grade | C |
| recovery: process | decay |
| recovery: reads | own element |
| recovery: form | constant |
| recovery: enters | added term |
| recovery: grade | C |
| doubt in nowhere | yes |
| data: sample | undecided |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | nothing given |
| data: memory | one step |

Read by the script from what is said above: each step: exact.

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5` | derived: three products and two differences |
| memory | `4` | derived: two shares and their two rates of change |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md), [`suppression_at_the_limit`](suppression_at_the_limit.md).

## In GeoStack

Searched for and not found.
Searched: sesmax, plumax, integrix, filterax and pyrox at the commits geostack pins, for: epidemi, compartment model, susceptible.
The toy models are sesmax-testing's and all physical.

## Other notations

```tex
(\rEst{s}, \rEst{i}) = \rIn{\vect{x}}
\rOut{\dot{\vect{x}}} = (-\rPar{\beta} \rEst{s} \rEst{i}, \rPar{\beta} \rEst{s} \rEst{i} - \rPar{\gamma} \rEst{i})
```

```numpy
tendency = np.array([-beta * s * i, beta * s * i - gamma * i])
```

```jax
def susceptible_infected_recovered_model(
    state: Float[Array, "state"], *, beta: float, gamma: float
) -> Float[Array, "state"]:
    susceptible, infected = state
    # β s i, the share of people who catch it in a unit of time
    caught = beta * susceptible * infected
    # ds/dt = −β s i, and di/dt = β s i − γ i
    tendency = jnp.array([-caught, caught - gamma * infected])
    return tendency
```

```rust
fn susceptible_infected_recovered_model(state: ArrayView1<f64>, beta: f64, gamma: f64) -> Array1<f64> {
    // β s i, the share of people who catch it in a unit of time
    let caught = beta * state[0] * state[1];
    // ds/dt = −β s i, and di/dt = β s i − γ i
    array![-caught, caught - gamma * state[1]]
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.
- `contagion_needs_both`: What spreads by contact spreads at a rate set by those who have it and those who can still catch it together, so it slows by itself once either is scarce.

## Sources

- Kermack and McKendrick (1927), A contribution to the mathematical theory of epidemics, Proceedings of the Royal Society of London A 115, 700–721, [doi:10.1098/rspa.1927.0118](https://doi.org/10.1098/rspa.1927.0118)
