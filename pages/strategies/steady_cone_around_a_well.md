# steady_cone_around_a_well

Taught in: maths (chapter 7).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

Where the water table stands around a well that has been pumped long enough to settle: the same flow crosses every ring, so the squared thickness falls as the logarithm of the distance inwards from the edge of the funnel.

## What the name hides

That the funnel has stopped deepening and has an edge, both of which are the modeller's choice: the radius where nothing is drawn down is read off the test, and a different radius moves every thickness.
That nothing recharges the ground inside the funnel while the pump runs, so a wet winter is outside it.
That one well pumps alone: two wells share their funnels, and the thicknesses add as squares, not as drawdowns.

## In maths

```text
h(r)^2 = h_R^2 - Q ln(R / r) / (pi K), so the well runs dry at the rate Q = pi K h_R^2 / ln(R / r_w)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pumped` | scalar | `m3 s-1` |
| input | `conductivity` | scalar | `m s-1` |
| input | `outer_radius` | scalar | `m` |
| input | `outer_thickness` | scalar | `m` |
| input | `radii` | ({place}) | `m` |
| output | `thicknesses` | ({place}) | `m` |

## What it assumes as a model

It answers `card.groundwater`.

| Slot | Says |
| --- | --- |
| mass kept: as | budget |
| mass kept: held | by construction |
| space | field 2d |
| time | steady |
| edge | values given |
| differences | ignored |
| sharing | one for all |
| leaves out | flow to the spring, rain that soaks in, water the roots take |
| water pumped out: process | transport |
| water pumped out: law | water seeps down a gradient of head |
| water pumped out: reads | neighbours |
| water pumped out: form | formula |
| water pumped out: enters | inside operator |
| water pumped out: grade | B |
| doubt in nowhere | yes |
| data: sample | a map |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | place |
| data: joined | the average follows |
| data: memory | no past |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `height_of_the_table_at_a_distance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: admitted. It is in the plan selection chose.
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives height_of_the_table_at_a_distance).

## In GeoStack

Searched for and not found.
Searched: the same search for the words of porous flow: nought hits.
The nearest written thing is an elliptic solver, spectraldiffx's `solve_poisson_2d` (src/spectraldiffx/_src/fourier/ solvers.py, line 583, at e9c9732571c2fa42241935535b1f84bfbdd78f07), which solves on a rectangle with Fourier or sine transforms.
The cone is the closed form of the same equation in radius, which no grid and no transform is needed for, and the squared thickness it solves for is not a field the solver would accept.

## Other notations

```tex
\rOut{h_p} = \sqrt{\rIn{h_R}^2 - \frac{\rIn{Q} \ln(\rIn{R} / \rIn{r_p})}{\pi \rIn{K}}}
```

```numpy
thicknesses = np.sqrt(
    outer_thickness**2 - pumped * np.log(outer_radius / radii) / (np.pi * conductivity)
)
```

```jax
def steady_cone_around_a_well(
    pumped: Float[Array, ""],
    conductivity: Float[Array, ""],
    outer_radius: Float[Array, ""],
    outer_thickness: Float[Array, ""],
    radii: Float[Array, "place"],
) -> Float[Array, "place"]:
    # h(r)² = h_R² − Q ln(R/r) / (π K); the square keeps the gradient finite at the well
    squared = outer_thickness**2 - pumped * jnp.log(outer_radius / radii) / (
        jnp.pi * conductivity
    )
    return jnp.sqrt(squared)
```

```rust
fn steady_cone_around_a_well(pumped: f64, conductivity: f64, outer_radius: f64, outer_thickness: f64, radii: ArrayView1<f64>) -> Array1<f64> {
    // h(r)² = h_R² − Q ln(R/r) / (π K)
    radii.map(|&r| {
        let squared = outer_thickness.powi(2)
            - pumped * (outer_radius / r).ln() / (std::f64::consts::PI * conductivity);
        squared.sqrt()
    })
}
```

## What would retire it

a pumping test held steady for a week on the same well field whose measured saturated thickness at any borehole lies more than a tenth of a metre from this cone, with the conductivity measured from two other boreholes of the same test

## Sources

- Thiem (1906), Hydrologische Methoden, Gebhardt, Leipzig (the steady cone)
- Dupuit (1863), Etudes theoriques et pratiques sur le mouvement des eaux dans les canaux decouverts et a travers les terrains permeables, 2nd ed., Dunod, Paris (the assumption that makes the flow horizontal)
- Kruseman and de Ridder (1990), Analysis and Evaluation of Pumping Test Data, 2nd ed., ILRI publication 47, Wageningen, §3.1 and §10.1 (the unconfined steady case, its conditions, and the radius of influence)

Last looked up on 2026-12-30.
