# magma_refill_at_a_steady_rate

Also called: steady recharge of a magma body, linear refill between eruptions.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The volume a magma body will hold at each day ahead, if magma keeps arriving from below as fast as it has been: what it holds now, plus the rate times the time.

## What the name hides

That the rate is taken to hold until the body goes, which the record of this episode says it does not: it fell from seven or nine cubic metres a second in the first months to between two and four a year later, so a forecast made in the first months and read a year later is out by a factor of two.
That nothing in it makes the body go: the level the last dikes began at is an observation about the ones before, not a strength the rock has, and the published targets themselves climbed from about seven to about twenty-two million cubic metres over a year.
And that there is no spread here: the standard error of the rate carries into the day the level is reached, which this model does not pass on.

## In maths

```text
V(t) = V_now + q (t − t_now), for a body filling at a rate q
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `collected` | scalar | `{volume}` |
| input | `rate` | scalar | `{volume} {time}-1` |
| input | `times` | (time) | `{time}` |
| output | `ahead` | (time) | `{volume}` |

## What it assumes as a model

It answers `card.solid_earth`.

| Slot | Says |
| --- | --- |
| mass kept: as | budget |
| mass kept: held | by construction |
| space | one box |
| time | at steps |
| edge | closed |
| differences | ignored |
| sharing | one for all |
| leaves out | drains into a dike |
| supply from below: process | input |
| supply from below: reads | another field |
| supply from below: form | constant |
| supply from below: enters | added term |
| supply from below: grade | C |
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
| time | `2*M` | derived: each day takes one multiply and one add |
| memory | `M` | derived: the volume at each day asked about |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The same libraries, by grep for recharge, refill, reservoir and accumulat.
The refills fill nodata pixels in geotoolz, the reservoirs are a water class in geotoolz's masks and a nod to reservoir history matching in filterax's smoother docstring, and the accumulations are filter diagnostics.
The one recharge is the near miss worth naming: plumax's `WeibullRenewalIntensity` (src/plumax/population/_src/intensity.py, line 528, at 200a2c4b1881f42a03756bade89d298f432835d2), read here.
It is a renewal process for a source that must build its pressure back up after it vents, whose hazard climbs with the time since the last event, which is the statistical twin of this body: the same cycle of filling and going, counted in waiting times rather than in cubic metres.
It is the alternative this question lists and refuses, because it says nothing about how full the body is now.
The nearest thing to the arithmetic is the running integral of a rate: integrix's `cumulative` (src/integrix/_src/scan/_cumulative.py, line 27, at d5ee6f908eef9f6d56cd950077f90463732831d9), read here.
It carries a store forward from samples of its rate, by trapezoid and an associative scan, which is this model with the rate given at every step; this entry has one fitted rate and answers the volume at each day ahead, so what it adds is the fit, not the arithmetic.

## Other notations

```tex
\rOut{V_m} = \rIn{V_0} + \rIn{q} \rIn{t_m}
```

```numpy
ahead = collected + rate * times
```

```jax
def magma_refill_at_a_steady_rate(collected: Float[Array, ""], rate: Float[Array, ""], times: Float[Array, "time"]) -> Float[Array, "time"]:
    # V(t) = V₀ + q t, the volume the body holds at each time ahead
    ahead = collected + rate * times
    return ahead
```

```rust
fn magma_refill_at_a_steady_rate(collected: f64, rate: f64, times: ArrayView1<f64>) -> Array1<f64> {
    // V(t) = V₀ + q t
    times.iter().map(|t| collected + rate * t).collect()
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a record of two fillings of one body on which a rate that fades, fitted to the first, is closer to the second than a steady rate fitted the same way.

## Sources

- Parks et al. (2025), 2023–2024 inflation-deflation cycles at Svartsengi and repeated dike injections and eruptions at the Sundhnúkur crater row, Reykjanes Peninsula, Iceland, Earth and Planetary Science Letters 658, 119324, [doi:10.1016/j.epsl.2025.119324](https://doi.org/10.1016/j.epsl.2025.119324)
- Sigmundsson et al. (2024), Fracturing and tectonic stress drive ultrarapid magma flow into dikes, Science 383, 1228–1235, [doi:10.1126/science.adn2838](https://doi.org/10.1126/science.adn2838)

Last looked up on 2026-12-30.
