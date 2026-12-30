# travel_time_through_the_pores

Taught in: maths (chapter 7).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

How long water takes to cross a distance underground: the seepage per square metre of rock divided by the share of the rock that is gaps, which is the speed the water itself moves at, into the distance.

## What the name hides

That every parcel takes one path at one speed.
Real rock sends some water along fractures in a tenth of the time and leaves some in dead ends for ten times it, so a spring is a mixture of ages and this is the mean of it at best.
That the head falls evenly along the way, and that the gaps are all joined up: the share that is joined is smaller than the share that is pore space, which makes the water older than this says.

## In maths

```text
q = -K dh/dx (Darcy), the water's own speed v = q / n, so t = n L^2 / (K dh) for a drop dh over a distance L
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `conductivity` | scalar | `m s-1` |
| input | `porosity` | scalar | `1` |
| input | `distance` | scalar | `m` |
| input | `drop` | scalar | `m` |
| output | `age` | scalar | `s` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `time_water_takes_to_travel` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.0` | illustrative |
| memory | `1.0` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: the same search for the words of porous flow: nought hits. grep -rinE "travel.time| residence.time" finds only plumax's Lagrangian footprint (src/plumax/lagrangian/_src/ footprint.py and concentration.py, at 200a2c4b1881f42a03756bade89d298f432835d2), which sums how long simulated air parcels spend in a cell.
That is a residence time counted from a run of particles; this is a travel time in closed form, and the gaps the water moves in have no counterpart there.

## Other notations

```tex
\rEst{v} = \frac{\rIn{K} \rIn{\Delta h}}{\rIn{n} \rIn{L}}, \text{ so } \rOut{t} = \frac{\rIn{L}}{\rEst{v}} = \frac{\rIn{n} \rIn{L}^2}{\rIn{K} \rIn{\Delta h}}
```

```numpy
age = porosity * distance**2 / (conductivity * drop)
```

```jax
def travel_time_through_the_pores(
    conductivity: Float[Array, ""],
    porosity: Float[Array, ""],
    distance: Float[Array, ""],
    drop: Float[Array, ""],
) -> Float[Array, ""]:
    # v = K Δh / (n L) and t = L / v
    return porosity * distance**2 / (conductivity * drop)
```

```rust
fn travel_time_through_the_pores(conductivity: f64, porosity: f64, distance: f64, drop: f64) -> f64 {
    // v = K Δh / (n L) and t = L / v
    porosity * distance.powi(2) / (conductivity * drop)
}
```

## Sources

- Darcy (1856), Les fontaines publiques de la ville de Dijon, Victor Dalmont, Paris (the law the seepage follows)
- Freeze and Cherry (1979), Groundwater, Prentice-Hall, §2.12 and §9.1 (the water's own speed, and why the joined-up share is the one that counts)
- Yang (2008), Mathematical Modelling for Earth Sciences, Dunedin Academic Press, §15.1 and example 15.1 (the limestone spring this is read against)
