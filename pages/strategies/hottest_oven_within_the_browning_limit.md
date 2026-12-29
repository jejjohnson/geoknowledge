# hottest_oven_within_the_browning_limit

Also called: oven setting that just avoids a burnt crust.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: algorithm.
Layer: domain.

The hottest oven setting whose crust is still inside the browning limit by the time the centre reaches the safe temperature, found by halving the range of settings: hotter is always sooner, and always browner, so the answer is where the limit is met.

## What the name hides

That browning is counted at the oven's own temperature, because the surface is pinned there from the first second, so the gentler browning of the first minutes is missed and a hot setting is judged too harshly.
That the browning's prefactor and activation energy stand for one recipe at one humidity and are fitted, not derived, so the limit is a number in those same fitted units and means nothing on its own.
And that halving assumes browning rises with the setting all the way, which it does while the limit is met at the done time and not if the cook turns the oven down part way through.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`conduction_to_the_centre`](conduction_to_the_centre.md) | `forecast` | The temperature at the centre of a round piece of food at each time after it went in: the distance from the oven's temperature falls as a sum of fading modes, the slowest of which takes the square of the size over how fast heat spreads through it. |
| 2 | [`first_crossing_of_a_level`](first_crossing_of_a_level.md) | `detect` | The first place a series reaches a level, as the position between the last sample below it and the first sample at or above it, found by a straight line between the two. |
| 3 | [`arrhenius_rate`](arrhenius_rate.md) | `combine` | The rate constant of a reaction at a temperature, from the height of its energy barrier: a prefactor times the fraction of collisions energetic enough to cross it. |

## In maths

```text
the largest T_oven with B(T_oven) ≤ B_max, where B = k(T_oven) · t_done(T_oven), t_done is the first crossing of the safe centre temperature, and the range is halved I times
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `food` | (param) | `{parameter}` |
| input | `safe` | scalar | `K` |
| input | `limit` | scalar | `1` |
| output | `setting` | scalar | `K` |
| output | `browning` | scalar | `1` |

Settings: `coolest` = `373.15`, `hottest` = `523.15`, `halvings` = `30`, `minutes` = `480`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `most_within_a_limit` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*(4*M*N + M)` | derived: each halving runs the centre over the whole cook, finds the first crossing of the safe temperature in it, and multiplies one rate constant by the time it found |
| memory | `M + 8` | derived: the centre at each minute, the food, the two ends of the range and the browning |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `which_oven_setting_avoids_a_burnt_crust`, clause `choose_the_oven_setting`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The same libraries, by grep for bisect, bisection, halving, oven and browning.
Nothing matches oven or browning.
The halvings are an adaptive integral in integrix (tanh-sinh, Romberg) and its pairwise sum, a wavelet transform in geonnax, and a cost check in geobench.
The bisections sit in filterax's tempering step, plumax's wind routine, pyrox-xtreme's private `_bisect_monotone_decreasing` for a non-stationary threshold, integrix's adaptive integral again, and gauss_flows_maps' `bisection_inverse` (packages/gauss-flows-maps/src/gauss_flows_maps/_src/utils.py, line 9, at b8adab203da6a3d801409558bc086a8d66f8e3cc), the nearest in shape and the only one read here.
It halves a bracket to invert a monotone function and then takes one Newton step from the detached root so that the gradient is right.
It answers the root of f(x) = y, which may sit either side of a limit, where this entry answers the lower end so the limit is never exceeded, and it expands its bracket rather than treating a whole range already inside the limit as the answer.
Nothing in the stack searches over a setting, which is the same gap the exercise search recorded this morning for a fatigue limit.

## Other notations

```tex
B(T) = k(T) \cdot t_\text{done}(T), \text{ with } t_\text{done}(T) = \min \{ t : T_c(t; T, \rIn{\gvect{\phi}}) \geq \rIn{T_s} \} \text{ read from the centre at } \rPar{M} \text{ minutes}
\rOut{T_\star} = \max \left\{ T \in [\rPar{T_\text{lo}}, \rPar{T_\text{hi}}] : B(T) \leq \rIn{B_\text{max}} \right\}
\rOut{B_\star} = B(\rOut{T_\star})
\text{at each halving, } T_\text{mid} = \tfrac{1}{2}(T_\text{lo} + T_\text{hi}), \text{ and } T_\text{lo} \leftarrow T_\text{mid} \text{ if } B(T_\text{mid}) \le \rIn{B_\text{max}}, \text{ else } T_\text{hi} \leftarrow T_\text{mid}, \text{ repeated } \rPar{I} \text{ times}
```

```numpy
low, high = coolest, hottest
times = np.arange(minutes + 1) * 60.0
for _ in range(halvings):
    middle = 0.5 * (low + high)
    radius, spread, start, _ = food
    centre = conduction_to_the_centre((radius, spread, start, middle), times)
    done = first_crossing_of_a_level(times, centre, safe)
    # no setting that never cooks the centre can be the answer
    browned = np.inf if done is None else arrhenius_rate(middle) * done
    if browned <= limit:
        low = middle
    else:
        high = middle
setting = low
```

```jax
def hottest_oven_within_the_browning_limit(
    food: Float[Array, "param"],
    safe: Float[Array, ""],
    limit: Float[Array, ""],
    *,
    coolest: float = 373.15,
    hottest: float = 523.15,
    halvings: int = 30,
    minutes: int = 480,
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    times = jnp.arange(minutes + 1) * 60.0
    radius, spread, start, _ = food

    def browning_at(oven):
        centre = conduction_to_the_centre(jnp.stack([radius, spread, start, oven]), times)
        done = first_crossing_of_a_level(times, centre, safe)
        rate = arrhenius_rate(oven[None])[0]
        # a setting whose centre never reaches the safe temperature is out of range
        return jnp.where(jnp.isnan(done), jnp.inf, rate * done)

    def halve(ends, _):
        low, high = ends
        middle = 0.5 * (low + high)
        inside = browning_at(middle) <= limit
        # the answer stays the hottest setting known to meet the limit
        return (jnp.where(inside, middle, low), jnp.where(inside, high, middle)), None

    (setting, _), _ = jax.lax.scan(halve, (coolest, hottest), None, length=halvings)
    return setting, browning_at(setting)
```

```rust
fn hottest_oven_within_the_browning_limit(
    food: [f64; 4], safe: f64, limit: f64,
    coolest: f64, hottest: f64, halvings: usize, minutes: usize,
) -> (f64, f64) {
    let times: Vec<f64> = (0..=minutes).map(|m| m as f64 * 60.0).collect();
    let [radius, spread, start, _] = food;
    let browning_at = |oven: f64| -> f64 {
        let centre = conduction_to_the_centre([radius, spread, start, oven], ArrayView1::from(&times), 5);
        match first_crossing_of_a_level(ArrayView1::from(&times), centre.view(), safe) {
            // a setting whose centre never reaches the safe temperature is out of range
            None => f64::INFINITY,
            Some(done) => arrhenius_rate(ArrayView1::from(&[oven]), 1.0, 50000.0)[0] * done,
        }
    };
    let (mut low, mut high) = (coolest, hottest);
    for _ in 0..halvings {
        let middle = 0.5 * (low + high);
        // browning rises with the setting, so one crossing, and the lower end keeps it
        if browning_at(middle) <= limit { low = middle } else { high = middle }
    }
    (low, browning_at(low))
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a set of cooks in one oven in which the setting this picks burns the crust, or in which a setting ten kelvin hotter does not.

## Sources

- Purlis and Salvadori (2007), Bread browning kinetics during baking, Journal of Food Engineering 80(4), 1107–1115, [doi:10.1016/j.jfoodeng.2006.09.007](https://doi.org/10.1016/j.jfoodeng.2006.09.007) (the browning of a crust followed over a bake, and fitted as a rate)
- Purlis and Salvadori (2009), Modelling the browning of bread during baking, Food Research International 42(7), 865–870, [doi:10.1016/j.foodres.2009.03.007](https://doi.org/10.1016/j.foodres.2009.03.007) (browning as a reaction whose rate follows the surface temperature)
- Zanoni, Peri and Bruno (1995), Modelling of browning kinetics of bread crust during baking, LWT - Food Science and Technology 28(6), 604–609, [doi:10.1016/0023-6438(95)90008-x](https://doi.org/10.1016/0023-6438%2895%2990008-x) (the crust's colour as a reaction with an activation energy)

Last looked up on 2026-12-29.
