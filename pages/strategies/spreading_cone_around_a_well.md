# spreading_cone_around_a_well

Also called: Theis solution, Theis equation, well function, transient drawdown.

Taught in: maths (chapter 7).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

How far the water table has fallen at a distance from a pumped well, at each time since the pump was switched on: the funnel spreads outwards as the ground gives up its water, so a well twice as far away feels the pump four times as late.

## What the name hides

That the ground is one even layer that goes on for ever, so the funnel never stops spreading: a river, a clay bank or a wet winter stops a real one.
That the ground is as thick as it was before the pump started, which holds while the fall is small beside the thickness, a tenth of it or so, and makes the fall near the well too small.
That every pore lets its water go the moment the table passes it, when in fact some of it drips for days, so the first day is wrong.
And that the storage is one number: in ground under an open table it is a fifth or so, under a sealing layer it is a thousandth or less, and the funnel then spreads hundreds of times faster.

## In maths

```text
s(r, t) = Q / (4 pi K h) E1(u) with u = r^2 S / (4 K h t), where E1 is the exponential integral, the integral of exp(-x) / x from u to infinity
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pumped` | scalar | `m3 s-1` |
| input | `conductivity` | scalar | `m s-1` |
| input | `thickness` | scalar | `m` |
| input | `storage` | scalar | `1` |
| input | `radii` | ({place}) | `m` |
| input | `times` | ({moment}) | `s` |
| output | `drawdowns` | ({place}, {moment}) | `m` |

## What it assumes as a model

It answers `card.groundwater`.

| Slot | Says |
| --- | --- |
| mass kept: as | budget |
| mass kept: held | by construction |
| space | field 2d |
| time | at steps |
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
| data: given | moment, place |
| data: joined | the average follows |
| data: memory | no past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `fall_of_the_table_as_the_funnel_spreads` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*t` | derived: one exponential integral per place and time |
| memory | `n*t` | derived: one fall per place and time |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives fall_of_the_table_as_the_funnel_spreads).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: grep -rilEw "theis|exp1|expint|exponential_integral|drawdown" over the same sources returns nothing.
The integral itself is in SciPy and in JAX, which the array forms call.

## Other notations

```tex
\rEst{u_{pm}} = \frac{\rIn{r_p}^2 \rIn{S}}{4 \rIn{K} \rIn{h} \rIn{t_m}}
\rOut{D_{pm}} = \frac{\rIn{Q}}{4 \pi \rIn{K} \rIn{h}} \rEst{E_1}(\rEst{u_{pm}}), \text{ } \rEst{E_1}(u) = \int_u^{\infty} \frac{e^{-x}}{x} dx
```

```scipy
from scipy.special import exp1

transmissivity = conductivity * thickness
# u well above one: the funnel has not arrived
early = radii[:, None] ** 2 * storage / (4.0 * transmissivity * times[None, :])
drawdowns = pumped / (4.0 * np.pi * transmissivity) * exp1(early)
```

```jax
def spreading_cone_around_a_well(
    pumped: Float[Array, ""],
    conductivity: Float[Array, ""],
    thickness: Float[Array, ""],
    storage: Float[Array, ""],
    radii: Float[Array, "place"],
    times: Float[Array, "moment"],
) -> Float[Array, "place moment"]:
    transmissivity = conductivity * thickness
    # u well above one: the funnel has not arrived
    early = radii[:, None] ** 2 * storage / (4.0 * transmissivity * times[None, :])
    return pumped / (4.0 * jnp.pi * transmissivity) * jax.scipy.special.exp1(early)
```

```rust
fn spreading_cone_around_a_well(pumped: f64, conductivity: f64, thickness: f64, storage: f64, radii: ArrayView1<f64>, times: ArrayView1<f64>) -> Array2<f64> {
    // the exponential integral: its series up to one, its continued fraction beyond
    let exp1 = |u: f64| {
        if u <= 1.0 {
            let (mut term, mut sum) = (1.0, -0.5772156649015329 - u.ln());
            for k in 1..=20 {
                term *= -u / k as f64;
                sum -= term / k as f64;
            }
            sum
        } else {
            let tail = (1..=60).rev().fold(u, |below, k| {
                let k = k as f64;
                u + k / (1.0 + k / below)
            });
            (-u).exp() / tail
        }
    };
    let transmissivity = conductivity * thickness;
    Array2::from_shape_fn((radii.len(), times.len()), |(p, m)| {
        // u well above one: the funnel has not arrived
        let early = radii[p].powi(2) * storage / (4.0 * transmissivity * times[m]);
        pumped / (4.0 * std::f64::consts::PI * transmissivity) * exp1(early)
    })
}
```

## What would retire it

a pumping test in an unconfined aquifer whose measured drawdown, in a borehole further out than the ground is thick, lies more than a fifth from this curve at any time after the first day, with the conductivity and the storage read from the same test's other boreholes

## Sources

- Theis (1935), The relation between the lowering of the piezometric surface and the rate and duration of discharge of a well using ground-water storage, Eos, Transactions American Geophysical Union 16, 519-524, [doi:10.1029/TR016i002p00519](https://doi.org/10.1029/TR016i002p00519) (the solution, from the conduction of heat)
- Cooper and Jacob (1946), A generalized graphical method for evaluating formation constants and summarizing well-field history, Eos, Transactions American Geophysical Union 27, 526-534, [doi:10.1029/TR027i004p00526](https://doi.org/10.1029/TR027i004p00526) (the straight line it becomes when the time is long, and when that is)
- Kruseman and de Ridder (1990), Analysis and Evaluation of Pumping Test Data, 2nd ed., ILRI publication 47, Wageningen (when a formula for sealed ground may be used under an open table)

Last looked up on 2026-12-30.
