# stokes_settling_speed

Also called: Stokes' law, terminal velocity of a small sphere, bubble rise speed.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

The steady speed of a small sphere sinking, or a bubble rising, through a thick fluid: the speed at which the drag of slow flow round it equals its weight less the weight of the fluid it pushes aside.

## What the name hides

That the flow round the sphere is slow: the Reynolds number, the fluid's density times the speed times the diameter over the viscosity, has to stay well below one, and nothing here checks it.
A bubble of a millimetre in champagne gives a speed a few times too high and a raindrop gives nonsense.
That the sphere is alone, hard and already at its final speed, where a clean bubble slips and rises up to half as fast again and a crowd of grains sinks more slowly.
A difference in density below zero answers with a speed below zero, which is a bubble going up.

## In maths

```text
v = Δρ g d² / (18 μ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `density_difference` | scalar | `kg m-3` |
| input | `diameter` | scalar | `m` |
| input | `viscosity` | scalar | `Pa s` |
| output | `speed` | scalar | `m s-1` |

Settings: `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_where_a_slow_drag_balances_the_weight` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "settling", "terminal velocity", "stokes law": no function computes this.

## Other notations

```tex
\rOut{v} = \frac{\rIn{\Delta\rho} \rCon{g} \rIn{d}^2}{18 \rIn{\mu}}
```

```numpy
# v = Δρ g d² / (18 μ)
speed = density_difference * gravity * diameter**2 / (18.0 * viscosity)
```

```jax
def stokes_settling_speed(
    density_difference: Float[Array, ""],
    diameter: Float[Array, ""],
    viscosity: Float[Array, ""],
    *,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # v = Δρ g d² / (18 μ)
    speed = density_difference * gravity * diameter**2 / (18.0 * viscosity)
    return speed
```

```rust
fn stokes_settling_speed(
    density_difference: f64,
    diameter: f64,
    viscosity: f64,
    gravity: f64,
) -> f64 {
    // v = Δρ g d² / (18 μ)
    density_difference * gravity * diameter.powi(2) / (18.0 * viscosity)
}
```

## Principles it rests on

- `slow_sinking_balances_weight_and_drag`: A small thing sinking or rising slowly through a fluid settles at the speed where the fluid's drag equals its weight less its lift, a speed that grows as the square of its size; a large or fast one leaves this law because its wake takes over.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Ferguson and Church (2004), A simple universal equation for grain settling velocity, Journal of Sedimentary Research 74, 933-937, [doi:10.1306/051204740933](https://doi.org/10.1306/051204740933) (Stokes' law as the limit of small grains, and where it stops holding)

Last looked up on 2026-12-30.
