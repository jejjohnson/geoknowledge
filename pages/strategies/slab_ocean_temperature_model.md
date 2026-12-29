# slab_ocean_temperature_model

Also called: slab ocean, stochastic climate model of sea surface temperature, Frankignoul–Hasselmann model.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The upper ocean at one place as a single well-mixed layer: the weather's heat pushes its temperature away from the season's normal, and the loss of heat to the air pulls it back.

## What the name hides

That currents and eddies do nothing, which fails in the Gulf Stream and near the equator.
That the layer keeps one depth all year, although it is deeper in winter, so an anomaly that sinks below the summer layer and returns next winter is missed.
That the loss to the air is a straight line through zero with one slope, fitted to records and not derived.
And that it follows departures from a normal year, not the temperature itself.

## In maths

```text
ρ c h dT/dt = Q − λ T;  T the departure from the season's normal, Q the weather's departure of the heat flux into the sea
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature_anomaly` | (cell) | `degC` |
| input | `heat_flux_anomaly` | (cell) | `W m-2` |
| output | `tendency` | (cell) | `degC s-1` |

## What it assumes as a model

It answers `card.ocean`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | by construction |
| space | one box |
| time | undecided |
| edge | values given |
| differences | ignored |
| sharing | one for all |
| leaves out | carried by currents, stirred by eddies, sunlight |
| exchange with the air (exchange): process | exchange |
| exchange with the air (exchange): reads | own element |
| exchange with the air (exchange): form | constant |
| exchange with the air (exchange): enters | added term |
| exchange with the air (exchange): grade | C |
| exchange with the air (input): process | input |
| exchange with the air (input): reads | another field |
| exchange with the air (input): form | constant |
| exchange with the air (input): enters | on the noise |
| exchange with the air (input): grade | C |
| doubt in the step | one width |
| data: sample | a point |
| data: family | bell shaped |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | another variable |
| data: joined | the average follows |
| data: memory | one step |

Read by the script from what is said above: each step: with an error.

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*N` | derived: a product, a difference and a division in each cell |
| memory | `3*N` | derived: the temperature, the heat flux and the rate of change of each cell |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of geostack and that of sesmax, for: slab, mixed layer, Hasselmann, surface heat, Newtonian, Rayleigh relaxation. sesmax-param has `RayleighRelaxation`, the pull back towards a normal value; nothing joins it to a heat flux and the heat a layer holds.

## Other notations

```tex
\rOut{\dot{\vect{T}}} = (\rIn{\vect{Q}} - \rPar{\lambda} \rIn{\vect{T}}) / \rPar{C}
```

```numpy
tendency = (heat_flux_anomaly - feedback * temperature_anomaly) / heat_capacity
```

```jax
def slab_ocean_temperature_model(
    temperature_anomaly: Float[Array, "cell"],
    heat_flux_anomaly: Float[Array, "cell"],
    *,
    feedback: float,
    heat_capacity: float,
) -> Float[Array, "cell"]:
    # Q − λ T, the heat that stays in the layer
    net_heat = heat_flux_anomaly - feedback * temperature_anomaly
    # divided by C = ρ c h, the heat that warms it by a degree
    tendency = net_heat / heat_capacity
    return tendency
```

```rust
fn slab_ocean_temperature_model(
    temperature_anomaly: ArrayView1<f64>,
    heat_flux_anomaly: ArrayView1<f64>,
    feedback: f64,
    heat_capacity: f64,
) -> Array1<f64> {
    // (Q − λ T) / C
    (&heat_flux_anomaly - &(&temperature_anomaly * feedback)) / heat_capacity
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.

## What would retire it

On records it has not seen, from the open ocean away from strong currents, it forecasts the departure from normal no better than saying that today's departure will last.

## Sources

- Frankignoul and Hasselmann (1977), Stochastic climate models, Part II: Application to sea-surface temperature anomalies and thermocline variability, Tellus 29(4), 289–305, [doi:10.3402/tellusa.v29i4.11362](https://doi.org/10.3402/tellusa.v29i4.11362)
- Deser, Alexander and Timlin (2003), Understanding the persistence of sea surface temperature anomalies in midlatitudes, J. Climate 16, 57–72 (from one winter to the next it takes the depth of the winter layer to match the records)

Last looked up on 2026-12-29.
