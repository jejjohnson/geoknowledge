# thaw_depth_from_the_summers_warmth

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

How far down the thaw has reached by each day, as the square root of the warmth the surface has handed down divided by the heat it takes to melt the ice in the ground.

## What the name hides

That every joule melts ice and none of it warms the ground it passes through, so the front is put deeper than it goes.
It also takes the ground above the front as one material with one conductivity, takes the water content as fixed with depth, and takes the surface temperature for the air temperature, which snow and moss make wrong by a factor of their own.

## In maths

```text
I_t = Σ_{j ≤ t} max(T_j − T_f, 0) Δt, then X_t = sqrt(2 k I_t / L), with L the heat it takes to melt a cubic metre of this ground
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperatures` | ({sample}) | `{temperature}` |
| input | `freezing` | scalar | `{temperature}` |
| input | `step` | scalar | `{time}` |
| input | `conductivity` | scalar | `{power} / ({length} {temperature})` |
| input | `melting_heat` | scalar | `{energy} / {volume}` |
| output | `depth` | ({sample}) | `{length}` |

## What it assumes as a model

It answers `card.ice`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | by construction |
| space | one box |
| time | at steps |
| edge | values given |
| differences | ignored |
| sharing | one for all |
| leaves out | cold from the surface, heat from below |
| warmth from the surface: process | input |
| warmth from the surface: reads | another field |
| warmth from the surface: form | constant |
| warmth from the surface: enters | added term |
| warmth from the surface: grade | C |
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
| `function` | `state_at_lead` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one square root for each day of the record |
| memory | `n` | derived: the depth at each day |
| accuracy | `0.5` | illustrative |

## Where it is used

- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: admitted. It is in the plan selection chose.
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: unbound (no binding from the clause's nouns to its contract).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: grep -rinE "stefan|permafrost|active.layer|latent heat|degree.day|thaw" over the src/ of diagnostix, geophysix, gridax (packages/*/src), radiomax, tracerax, integrix and functax.
Not one hit in any of them.
The nearest things are the two parts this formula is made of, each in a library of its own and neither about ice: integrix's `cumulative` (src/integrix/_src/scan/_cumulative.py, line 27, at d5ee6f908eef9f6d56cd950077f90463732831d9) is the running integral that the thawing index inside this formula is, and diagnostix's `first_crossing` (src/diagnostix/_src/columns/crossing.py, line 19, at 06ede5aa104cf12177f9607d3320343677e4d337) is the crossing the application's other two questions reach through the knowledge base. geophysix holds the constants of dry air, moist air and sea water and none for ice: a grep of its whole _src for latent heat, fusion or ice returns one line, a remark in thermo/moist.py that saturation over ice is lower than over water, at a6c585ba5624c79f80b004ef53433a045ed394e0.
So the latent heat this method divides by is a number the caller has to bring.

## Other notations

```tex
\rEst{I_t} = \sum_{j \leq t} \max(\rIn{T_j} - \rIn{T_f}, 0) \rIn{\Delta t}
\rOut{X_t} = \sqrt{\frac{2 \rIn{k} \rEst{I_t}}{\rIn{L}}}
```

```numpy
np.sqrt(2.0 * k * np.cumsum(np.maximum(temperatures - freezing, 0.0) * step) / L)
```

```jax
def thaw_depth_from_the_summers_warmth(
    temperatures: Float[Array, "sample"],
    freezing: Float[Array, ""],
    step: Float[Array, ""],
    conductivity: Float[Array, ""],
    melting_heat: Float[Array, ""],
) -> Float[Array, "sample"]:
    # I_t = Σ_{j ≤ t} max(T_j − T_f, 0) Δt, the thawing index to each day
    above = jnp.maximum(temperatures - freezing, 0.0) * step
    warmth = jax.lax.associative_scan(jnp.add, above)
    # X = sqrt(2 k I / L); the index cannot run backwards, and a day with
    # nothing in it yet is a front at the surface
    return jnp.sqrt(2.0 * conductivity * warmth / melting_heat)
```

```rust
fn thaw_depth_from_the_summers_warmth(
    temperatures: ArrayView1<f64>,
    freezing: f64,
    step: f64,
    conductivity: f64,
    melting_heat: f64,
) -> Array1<f64> {
    // I_t = Σ_{j ≤ t} max(T_j − T_f, 0) Δt, then X_t = sqrt(2 k I_t / L)
    let mut warmth = 0.0;
    temperatures
        .iter()
        .map(|temperature| {
            warmth += f64::max(temperature - freezing, 0.0) * step;
            (2.0 * conductivity * warmth / melting_heat).sqrt()
        })
        .collect()
}
```

## What would retire it

a season at a site where the surface temperature, the thawed conductivity and the water content are all measured, in which the probed thaw at the end of the summer is deeper than this formula puts the front

## Sources

- Stefan (1891), Ueber die Theorie der Eisbildung, insbesondere ueber die Eisbildung im Polarmeere, Annalen der Physik 278, 269-286, [doi:10.1002/andp.18912780206](https://doi.org/10.1002/andp.18912780206) (the moving front, for sea ice)
- Riseborough, Shiklomanov, Etzelmueller, Gruber and Marchenko (2008), Recent advances in permafrost modelling, Permafrost and Periglacial Processes 19, 137-156, [doi:10.1002/ppp.615](https://doi.org/10.1002/ppp.615) (where the Stefan family sits among the ways of getting a thaw depth, and what the surface factors do to it)

Last looked up on 2026-12-30.
