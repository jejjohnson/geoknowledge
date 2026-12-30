# fall_speed_with_both_drags

Also called: settling with viscous and turbulent drag, terminal velocity of any size.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

The steady fall speed of a sphere of any size: the drag has a part that grows with the speed and a part that grows with its square, and the speed is the one positive root of the quadratic that sets their sum equal to the weight.

## What the name hides

That the two drags simply add, which is a fair fit across sizes and not a law: around a Reynolds number of ten it is wrong by tens of percent.
That one drag coefficient stands for the fast part, 0.5 for a smooth ball, where a flat shard of ash feels more.
That air thins with height, so a grain falls faster at 10 km than near the ground and one speed is not the whole descent.
With the viscosity set to zero it is the fast drag alone, and with the drag coefficient set to zero the slow one alone.
The sphere has to be denser than the fluid.

## In maths

```text
a v + b v² = W with a = 3π μ d, b = (π/8) C ρ d², W = (π/6) Δρ g d³, so v = 2 W / (a + √(a² + 4 b W))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `density_difference` | scalar | `kg m-3` |
| input | `diameter` | scalar | `m` |
| input | `viscosity` | scalar | `Pa s` |
| input | `fluid_density` | scalar | `kg m-3` |
| output | `fall_speed` | scalar | `m s-1` |

Settings: `drag_coefficient` = `0.5`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_where_slow_and_fast_drag_balance_the_weight` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "settling", "fall speed", "hailstone", "drag coefficient": no function computes this. tracerax's `Inertial` carries a floating object that lags the water, with a given response time, and has no weight pulling it down.

## Other notations

```tex
\rEst{a} = 3 \pi \rIn{\mu} \rIn{d}, \text{ } \rEst{b} = \frac{\pi}{8} \rPar{C} \rIn{\rho} \rIn{d}^2, \text{ } \rEst{W} = \frac{\pi}{6} \rIn{\Delta\rho} \rCon{g} \rIn{d}^3
\rEst{a} \rOut{v} + \rEst{b} \rOut{v}^2 = \rEst{W}, \text{ so } \rOut{v} = \frac{2 \rEst{W}}{\rEst{a} + \sqrt{\rEst{a}^2 + 4 \rEst{b} \rEst{W}}}
```

```numpy
# a = 3π μ d and b = (π/8) C ρ d², the slow and the fast drag
slow = 3.0 * np.pi * viscosity * diameter
fast = np.pi / 8.0 * drag_coefficient * fluid_density * diameter**2
# W = (π/6) Δρ g d³, the weight less the fluid pushed aside
weight = np.pi / 6.0 * density_difference * gravity * diameter**3
# v = 2 W / (a + √(a² + 4 b W)), the positive root with nothing cancelling
fall_speed = 2.0 * weight / (slow + np.sqrt(slow**2 + 4.0 * fast * weight))
```

```jax
def fall_speed_with_both_drags(
    density_difference: Float[Array, ""],
    diameter: Float[Array, ""],
    viscosity: Float[Array, ""],
    fluid_density: Float[Array, ""],
    *,
    drag_coefficient: float = 0.5,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # a = 3π μ d and b = (π/8) C ρ d², the slow and the fast drag
    slow = 3.0 * jnp.pi * viscosity * diameter
    fast = jnp.pi / 8.0 * drag_coefficient * fluid_density * diameter**2
    # W = (π/6) Δρ g d³, the weight less the fluid pushed aside
    weight = jnp.pi / 6.0 * density_difference * gravity * diameter**3
    # v = 2 W / (a + √(a² + 4 b W)), the positive root with nothing cancelling
    fall_speed = 2.0 * weight / (slow + jnp.sqrt(slow**2 + 4.0 * fast * weight))
    return fall_speed
```

```rust
fn fall_speed_with_both_drags(
    density_difference: f64,
    diameter: f64,
    viscosity: f64,
    fluid_density: f64,
    drag_coefficient: f64,
    gravity: f64,
) -> f64 {
    let pi = std::f64::consts::PI;
    // a = 3π μ d and b = (π/8) C ρ d², the slow and the fast drag
    let slow = 3.0 * pi * viscosity * diameter;
    let fast = pi / 8.0 * drag_coefficient * fluid_density * diameter.powi(2);
    // W = (π/6) Δρ g d³, the weight less the fluid pushed aside
    let weight = pi / 6.0 * density_difference * gravity * diameter.powi(3);
    // v = 2 W / (a + √(a² + 4 b W)), the positive root with nothing cancelling
    2.0 * weight / (slow + (slow * slow + 4.0 * fast * weight).sqrt())
}
```

## Principles it rests on

- `slow_sinking_balances_weight_and_drag`: A small thing sinking or rising slowly through a fluid settles at the speed where the fluid's drag equals its weight less its lift, a speed that grows as the square of its size; a large or fast one leaves this law because its wake takes over.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Rubey (1933), Settling velocity of gravel, sand, and silt particles, American Journal of Science s5-25, 325-338, [doi:10.2475/ajs.s5-25.148.325](https://doi.org/10.2475/ajs.s5-25.148.325) (the two drags added)
- Ferguson and Church (2004), A simple universal equation for grain settling velocity, Journal of Sedimentary Research 74, 933-937, [doi:10.1306/051204740933](https://doi.org/10.1306/051204740933)

Last looked up on 2026-12-30.
