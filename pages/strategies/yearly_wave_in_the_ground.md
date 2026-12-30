# yearly_wave_in_the_ground

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

How far the warmest day of the year falls short of freezing at each depth, from the yearly swing at the surface shrinking by a factor e for every damping depth down.

## What the name hides

That the ground is one material all the way down, with no melting anywhere in it: the same heat that this wave carries past a depth is, in real ground, spent melting the ice there, so the swing dies shallower and the warm end of it is cooler than this says.
It also takes one year of one shape, so a run of warm summers arrives nowhere in it.

## In maths

```text
m(z) = T_f − (T_mean + A exp(−z / d)), with d = sqrt(2 alpha / omega) the depth the swing shrinks by a factor e over
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depths` | ({sample}) | `{length}` |
| input | `swing` | scalar | `{temperature}` |
| input | `mean` | scalar | `{temperature}` |
| input | `diffusivity` | scalar | `{length}2 / {time}` |
| input | `freezing` | scalar | `{temperature}` |
| output | `margin` | ({sample}) | `{temperature}` |

Settings: `period_seconds` = `31557600.0`.

## What it assumes as a model

It answers `card.ice`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | by construction |
| space | layers |
| time | steady |
| edge | values given |
| differences | ignored |
| sharing | one for all |
| leaves out | heat from below |
| warmth from the surface: process | diffusion |
| warmth from the surface: reads | neighbours |
| warmth from the surface: form | formula |
| warmth from the surface: enters | inside operator |
| warmth from the surface: grade | C |
| cold from the surface: process | diffusion |
| cold from the surface: reads | neighbours |
| cold from the surface: form | formula |
| cold from the surface: enters | inside operator |
| cold from the surface: grade | C |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | place |
| data: joined | the average follows |
| data: memory | no past |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one exponential for each depth asked about |
| memory | `n` | derived: the warmest temperature at each depth |
| accuracy | `2.0` | illustrative |

## Where it is used

- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: unbound (no binding from the clause's nouns to its contract).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: admitted. It is in the plan selection chose.
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

Searched for and not found.
Searched: grep -rinE "damping depth|annual wave|diurnal|skin depth|e-folding" over the src/ of diagnostix, geophysix, radiomax and functax.
Three hits, all in functax's wavelet transforms, where an e-folding distance is the reach of an edge at a scale (src/functax/_src/transform/_wavelet.py, line 105, and _wavelet_2d.py, line 301); none of them is a temperature arriving later and smaller with depth. diagnostix's columns module is the closest in subject, with the vertical derivative, the buoyancy frequency, first crossings and the mixed-layer depth, every one of them read off a profile that is given rather than predicted from what the surface has been doing.
The decay itself is one line of any array library, so what is missing is not the arithmetic but the damping depth and what it means.

## Other notations

```tex
\rEst{d} = \sqrt{\frac{2 \rIn{\alpha}}{\omega}}
\rOut{m_i} = \rIn{T_f} - \rIn{\bar{T}} - \rIn{A} \exp\left(- \frac{\rIn{z_i}}{\rEst{d}}\right)
```

```numpy
freezing - mean - swing * np.exp(-depths / np.sqrt(2.0 * diffusivity / omega))
```

```jax
def yearly_wave_in_the_ground(
    depths: Float[Array, "sample"],
    swing: Float[Array, ""],
    mean: Float[Array, ""],
    diffusivity: Float[Array, ""],
    freezing: Float[Array, ""],
    *,
    period_seconds: float = 31557600.0,
) -> Float[Array, "sample"]:
    # d = sqrt(2 alpha / omega), the depth the yearly swing shrinks by a factor e over
    omega = 2.0 * jnp.pi / period_seconds
    damping = jnp.sqrt(2.0 * diffusivity / omega)
    # the margin below freezing, so it rises with depth and crosses zero once
    return freezing - mean - swing * jnp.exp(-depths / damping)
```

```rust
fn yearly_wave_in_the_ground(
    depths: ArrayView1<f64>,
    swing: f64,
    mean: f64,
    diffusivity: f64,
    freezing: f64,
    period_seconds: f64,
) -> Array1<f64> {
    // d = sqrt(2 α / ω), then m(z) = T_f − T̄ − A exp(−z / d)
    let omega = 2.0 * std::f64::consts::PI / period_seconds;
    let damping = (2.0 * diffusivity / omega).sqrt();
    depths
        .iter()
        .map(|depth| freezing - mean - swing * (-depth / damping).exp())
        .collect()
}
```

## What would retire it

a borehole in ice-rich ground, read through a year, where the depth the yearly swing dies at is at or below the depth this puts it

## Sources

- Carslaw and Jaeger (1959), Conduction of Heat in Solids, 2nd ed., Oxford University Press, chapter 2 (the periodic surface temperature, its decay and its lag with depth)
- Romanovsky and Osterkamp (1995), Interannual variations of the thermal regime of the active layer and near-surface permafrost in northern Alaska, Permafrost and Periglacial Processes 6, 313-335, [doi:10.1002/ppp.3430060404](https://doi.org/10.1002/ppp.3430060404) (the ground surface means, swings and active layer thicknesses this is read against)

Last looked up on 2026-12-30.
