# conduction_to_the_centre

Also called: series solution for a heated sphere, transient conduction to the centre.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The temperature at the centre of a round piece of food at each time after it went in: the distance from the oven's temperature falls as a sum of fading modes, the slowest of which takes the square of the size over how fast heat spreads through it.

## What the name hides

That the surface is taken to be at the oven's temperature from the first second, which no real oven does: the air has to carry the heat to the food, and for a roast that resistance is of the same order as the food's own, so this model cooks a piece about twice as fast as an oven does.
That the food is one uniform round body, so bone, fat, a cavity and a flat side are all the same here.
That nothing dries out, which is what a crust is.
And that the sum is of a chosen number of modes: early in the cook the modes left out still matter, and the truncated sum leaves the share of the way still to go outside the nought-to-one it is defined on, so the share is held inside those ends.
The centre then reads as the food's own temperature until the heat arrives, which is right to the eye but not a resolved answer, and a question about the first minutes wants more modes rather than this guard.

## In maths

```text
(T_c(t) − T_oven)/(T_0 − T_oven) = clip(2 Σ_{n=1..N} (−1)^{n+1} exp(−n² π² Fo), 0, 1), Fo = α t / L², for a sphere of radius L whose surface is held at T_oven
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `food` | (param) | `{parameter}` |
| input | `times` | (time) | `s` |
| output | `centre` | (time) | `K` |

Settings: `modes` = `5`.

## What it assumes as a model

It answers `card.cooking`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | by construction |
| space | layers |
| time | at steps |
| edge | values given |
| differences | resolved |
| sharing | one for all |
| leaves out | browning |
| heat spreads inward: process | diffusion |
| heat spreads inward: law | heat flows down a temperature gradient |
| heat spreads inward: reads | neighbours |
| heat spreads inward: form | constant |
| heat spreads inward: enters | added term |
| heat spreads inward: grade | B |
| heat enters at the surface: process | input |
| heat enters at the surface: law | heat flows down a temperature gradient |
| heat enters at the surface: reads | another field |
| heat enters at the surface: form | constant |
| heat enters at the surface: enters | at the edge |
| heat enters at the surface: grade | C |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | moment |
| data: joined | the average follows |
| data: memory | the whole past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*M*N` | derived: each time needs one exponential, one multiply and one add per mode kept, then one scaling back into kelvin |
| memory | `M + 5` | derived: the answer at each time, and the four numbers of the food with the oven's temperature |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`hottest_oven_within_the_browning_limit`](hottest_oven_within_the_browning_limit.md).

- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: admitted. It is in the plan selection chose.
- `when_will_it_be_done`, clause `centre_over_the_cook`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: Every stack library cloned here, by grep over their `src` and `packages` folders, for conduction, "Fourier number", thermal_diffusivity, heat_equation, heat_kernel, diffus, oven, browning, crust and bake.
The first four match nothing at all.
The words of cooking match only other things: the Earth's crust in geoops' indices, "baked into" in spectraldiffx's capacitance solver, and a substring of other words in plumax's catalogue.
The diffusion hits are eddy diffusivities in plumax's large-eddy model, a graph diffusion kernel in kernellib, the diffusion of an SDE in gaussx, integrix's Green kernels and its IMEX stepper, and an advection-diffusion residual in vardax.
The one hit on heat_kernel is the nearest in shape: gaussx's `matrix_function` (packages/gaussx-linalg/src/gaussx_linalg/_primitives/_matrix_function.py, line 36, at 1b6f27e9d4afd4119b4046569e8b3050d4492e00), whose own worked example is exp(-t L) of a graph Laplacian, read here.
It is the same maths, a state carried forward as modes each fading at its own rate, but matrix-free through Krylov rather than a closed sum, and with no geometry in it, so the coefficients this entry needs for a sphere whose surface is held at the oven's temperature are not there.

## Other notations

```tex
(\rEst{L}, \rEst{\alpha}, \rEst{T_0}, \rEst{T_\text{oven}}) = \rIn{\gvect{\phi}}
\rOut{T_m} = \rEst{T_\text{oven}} + \left(\rEst{T_0} - \rEst{T_\text{oven}}\right) \cdot \mathrm{clip}\left(2 \sum_{n = 1}^{\rPar{N}} (-1)^{n + 1} \exp\left(-\frac{n^2 \pi^2 \rEst{\alpha} \rIn{t_m}}{\rEst{L}^2}\right), 0, 1\right)
```

```numpy
radius, spread, start, oven = food
# Fo, the Fourier number: how far heat has spread, as a share of the size squared
fourier = spread * times / radius**2
modes = np.arange(1, number_of_modes + 1)
# θ = 2 Σ (−1)^(n+1) exp(−n² π² Fo), the share of the way from the oven still to go
signs = (-1.0) ** (modes + 1)
share = 2.0 * (signs * np.exp(-np.outer(fourier, modes**2) * np.pi**2)).sum(axis=1)
# θ is a share of the way, so it is held in [0, 1]: the truncated sum leaves it
# outside early on, and at t = 0 it would read 2 for an odd number of modes
centre = oven + (start - oven) * np.clip(share, 0.0, 1.0)
```

```jax
def conduction_to_the_centre(
    food: Float[Array, "param"], times: Float[Array, "time"], *, modes: int = 5
) -> Float[Array, "time"]:
    radius, spread, start, oven = food
    # Fo, the Fourier number: how far heat has spread, as a share of the size squared
    fourier = spread * times / radius**2
    order = jnp.arange(1, modes + 1)
    # θ = 2 Σ (−1)^(n+1) exp(−n² π² Fo), the share of the way from the oven still to go
    signs = (-1.0) ** (order + 1)
    terms = signs * jnp.exp(-jnp.pi**2 * fourier[:, None] * order**2)
    share = 2.0 * terms.sum(axis=1)
    # θ is a share of the way, so it is held in [0, 1]: the truncated sum leaves it
    # outside early on, and at t = 0 it would read 2 for an odd number of modes
    return oven + (start - oven) * jnp.clip(share, 0.0, 1.0)
```

```rust
fn conduction_to_the_centre(food: [f64; 4], times: ArrayView1<f64>, modes: usize) -> Array1<f64> {
    let [radius, spread, start, oven] = food;
    times.mapv(|t| {
        // Fo, the Fourier number: how far heat has spread, as a share of the size squared
        let fourier = spread * t / (radius * radius);
        // θ = 2 Σ (−1)^(n+1) exp(−n² π² Fo)
        let mut share = 0.0;
        for n in 1..=modes {
            let sign = if n % 2 == 1 { 1.0 } else { -1.0 };
            share += sign * (-(n * n) as f64 * std::f64::consts::PI.powi(2) * fourier).exp();
        }
        // θ is a share of the way, so it is held in [0, 1]: the truncated sum
        // leaves it outside early on, and at t = 0 it would read 2 for odd modes
        oven + (start - oven) * (2.0 * share).clamp(0.0, 1.0)
    })
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a record of probe readings through one cook on which this model, fitted its one spreading rate, is further from the centre temperature than a model that gives the surface a resistance of its own.

## Sources

- Carslaw and Jaeger (1959), Conduction of Heat in Solids, 2nd ed., Oxford University Press, chapter 9 (the sphere with its surface held at a fixed temperature, and the series for its centre)
- Incropera and DeWitt (2002), Fundamentals of Heat and Mass Transfer, 5th ed., Wiley, chapter 5 (the Fourier number, and when one mode of the series is enough)

Last looked up on 2026-12-29.
