# conductivity_from_a_pumping_test

Taught in: maths (chapter 7).

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

How easily the ground passes water, from the funnel a steady pumped well leaves in it: the same flow crosses every ring around the well, so the conductivity follows from the water standing at two distances.

## What the name hides

That the pumping has gone on long enough for the funnel to stop deepening, which is days in sand and may be never in clay.
That the aquifer is one layer of even rock on a flat base, with no leakage from above or below and no recharge inside the funnel.
That the well is a line and the flow horizontal, which fails within a thickness of the well itself.
The answer is the conductivity averaged over everything between the two boreholes, so one fracture carries it.

## In maths

```text
Q = 2 pi r h K dh/dr, separated and integrated between two boreholes, so K = Q ln(r_2 / r_1) / (pi (h_2^2 - h_1^2))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pumped` | scalar | `m3 s-1` |
| input | `radii` | ({borehole}) | `m` |
| input | `thicknesses` | ({borehole}) | `m` |
| output | `conductivity` | scalar | `m s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `conductivity_of_the_ground` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.0` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `how_easily_the_ground_passes_water_here`: admitted. It is in the plan selection chose.
- `how_old_is_the_water_from_this_spring`, clause `how_easily_the_ground_passes_water_here`: admitted. It is in the plan selection chose.
- `when_will_the_village_wells_feel_the_pump`, clause `how_easily_the_ground_passes_water_here`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: grep -rinE "darcy|hydraulic|conductivit|porosit|permeab|aquifer" over the src/ of every library cloned here (gridax, geophysix, diagnostix, tracerax, sesmax, plumax, functax, integrix and the rest): nought hits. grep -rinE "drawdown|\bwell_|seepage" returns only lineax's `well_posed` flag in argminax and plumax.
No library of the stack fits a property of the ground from a test of any kind.

## Other notations

```tex
\rOut{K} = \frac{\rIn{Q} \ln(\rIn{r_j} / r_1)}{\pi (\rIn{h_j}^2 - h_1^2)}, \text{ the borehole } j \text{ being the outer one}
```

```numpy
conductivity = (
    pumped
    * np.log(radii[-1] / radii[0])
    / (np.pi * (thicknesses[-1] ** 2 - thicknesses[0] ** 2))
)
```

```jax
def conductivity_from_a_pumping_test(
    pumped: Float[Array, ""],
    radii: Float[Array, "borehole"],
    thicknesses: Float[Array, "borehole"],
) -> Float[Array, ""]:
    # K = Q ln(r₂/r₁) / (π (h₂² − h₁²)), the two boreholes being the first and the last
    return (
        pumped
        * jnp.log(radii[-1] / radii[0])
        / (jnp.pi * (thicknesses[-1] ** 2 - thicknesses[0] ** 2))
    )
```

```rust
fn conductivity_from_a_pumping_test(pumped: f64, radii: ArrayView1<f64>, thicknesses: ArrayView1<f64>) -> f64 {
    // K = Q ln(r₂/r₁) / (π (h₂² − h₁²))
    let last = radii.len() - 1;
    pumped * (radii[last] / radii[0]).ln()
        / (std::f64::consts::PI * (thicknesses[last].powi(2) - thicknesses[0].powi(2)))
}
```

## Sources

- Thiem (1906), Hydrologische Methoden, Gebhardt, Leipzig (the steady two-well formula this inverts)
- Cooper and Jacob (1946), A generalized graphical method for evaluating formation constants and summarizing well-field history, Eos, Transactions American Geophysical Union 27, 526-534, [doi:10.1029/TR027i004p00526](https://doi.org/10.1029/TR027i004p00526) (the drawdown test as it is read in practice, and what long enough means)
- Yang (2008), Mathematical Modelling for Earth Sciences, Dunedin Academic Press, example 15.2 (the pumping test this is read against)
