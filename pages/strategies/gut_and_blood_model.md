# gut_and_blood_model

Also called: one-compartment model with first-order absorption, oral one-compartment model.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The level of a drug in the blood at any hour after one dose by mouth: the dose leaves the gut at a fixed share an hour, and the blood is cleared at a fixed share an hour.

## What the name hides

That the body is one well-mixed volume, so a drug that spreads slowly into fat or muscle is not followed and the first hour after the dose is the worst fitted.
That both shares are fixed, which holds while no enzyme saturates: at high levels theophylline is cleared more slowly than this says.
That the whole dose is taken to reach the blood, so nothing is lost in the gut or to the liver on the way through.
And that the volume is not a volume anyone could measure: it is what turns the amount into the level that was seen.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`two_step_decay_chain`](two_step_decay_chain.md) | `forecast` | How much is in the second of two stores at any time, when all of it starts in the first and each store empties at a fixed share of itself per unit of time. |

## In maths

```text
c(t) = a(t) / V, with a(t) the two-step chain from the dose D through the gut at k_a to the blood, cleared at k_e
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `rates` | (param) | `{parameter}` |
| input | `dose` | scalar | `{amount}` |
| output | `level` | (query) | `{value}` |

## What it assumes as a model

It answers `card.drug`.

| Slot | Says |
| --- | --- |
| mass kept: as | budget |
| mass kept: held | by construction |
| space | one box |
| time | at steps |
| edge | closed |
| differences | ignored |
| sharing | one each |
| absorption: process | exchange |
| absorption: law | first order rate |
| absorption: reads | own element |
| absorption: form | constant |
| absorption: enters | added term |
| absorption: grade | B |
| clearance: process | decay |
| clearance: law | first order rate |
| clearance: reads | own element |
| clearance: form | constant |
| clearance: enters | added term |
| clearance: grade | B |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | moment |
| data: joined | the average follows |
| data: memory | no past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `7*M` | derived: the two-step chain at each of the M hours, and a division by the volume |
| memory | `2*M + 3` | derived: the hours and the level at each of them, and the three rates |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The same search as for the chain.
The stack's models are of the Earth, and none holds a dose, a gut or a level in blood.

## Other notations

```tex
(\rEst{k_a}, \rEst{k_e}, \rEst{V}) = \rIn{\gvect{\theta}}
\rOut{c_m} = \frac{\rIn{D}}{\rEst{V}} \frac{\rEst{k_a}}{\rEst{k_a} - \rEst{k_e}} \left( e^{-\rEst{k_e} \rPar{\vect{t}}_m} - e^{-\rEst{k_a} \rPar{\vect{t}}_m} \right)
```

```numpy
level = two_step_decay_chain(hours, rate_in=rates[0], rate_out=rates[1], start=dose) / rates[2]
```

```jax
def gut_and_blood_model(
    rates: Float[Array, "param"], dose: Float[Array, ""], *, hours: Float[Array, "query"]
) -> Float[Array, "query"]:
    absorption, clearance, volume = rates
    # the amount in the blood: the dose through the gut and out again
    amount = two_step_decay_chain(hours, rate_in=absorption, rate_out=clearance, start=dose)
    # c = a / V, the level a blood sample would show
    level = amount / volume
    return level
```

```rust
fn gut_and_blood_model(rates: ArrayView1<f64>, dose: f64, hours: ArrayView1<f64>) -> Array1<f64> {
    // the amount in the blood: the dose through the gut and out again
    let amount = two_step_decay_chain(hours, rates[0], rates[1], dose);
    // c = a / V, the level a blood sample would show
    amount / rates[2]
}
```

## Principles it rests on

- `first_order_rate`: A substance leaving a well-mixed store by one route leaves at a rate proportional to how much is there, so the same share of it goes in every unit of time and the amount falls by a constant factor, until something along the route saturates and the rate stops rising with the amount.
- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a bench run in which a model with a second, slower store has a lower error on the samples after the first hours, or a record whose fitted clearance falls as the level rises.

## Sources

- Gibaldi and Perrier (1982), Pharmacokinetics, 2nd ed., Marcel Dekker, chapter 1 (the one-compartment model with first-order absorption)
- Boeckmann, Sheiner and Beal (1994), NONMEM Users Guide, Part V, University of California, San Francisco (the theophylline study of R. A. Upton, fitted with this model)
