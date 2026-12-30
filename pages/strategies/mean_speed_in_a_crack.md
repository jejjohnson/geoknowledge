# mean_speed_in_a_crack

Also called: Poiseuille flow in a slot, dyke ascent speed, flow between parallel plates.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

The mean speed of a fluid rising through a crack because it is lighter than the walls: the drag of the two walls against its lift, averaged across the width, which makes the speed go as the width squared.

## What the name hides

That the flow is smooth, which is for the Reynolds number to say: runny basalt in a crack a few metres wide is turbulent, and far slower than this.
That the crack is open, straight and as wide at the top as at the bottom, and that the magma keeps its warmth and so its viscosity, where a narrow dyke freezes at its walls before it gets there.
The middle of the crack moves half as fast again as the mean.

## In maths

```text
u(x) = Δρ g x (w − x) / (2 μ), whose mean across the width is ū = Δρ g w² / (12 μ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `density_deficit` | scalar | `kg m-3` |
| input | `width` | scalar | `m` |
| input | `viscosity` | scalar | `Pa s` |
| output | `mean_speed` | scalar | `m s-1` |

Settings: `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_speed_between_two_walls` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "poiseuille", "magma", "cubic law": no function computes this.

## Other notations

```tex
\rOut{\bar{u}} = \frac{1}{\rIn{w}} \int_0^{\rIn{w}} \frac{\rIn{\Delta\rho} \rCon{g}}{2 \rIn{\mu}} x (\rIn{w} - x) \mathrm{d}x = \frac{\rIn{\Delta\rho} \rCon{g} \rIn{w}^2}{12 \rIn{\mu}}
```

```numpy
# ū = Δρ g w² / (12 μ)
mean_speed = density_deficit * gravity * width**2 / (12.0 * viscosity)
```

```jax
def mean_speed_in_a_crack(
    density_deficit: Float[Array, ""],
    width: Float[Array, ""],
    viscosity: Float[Array, ""],
    *,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # ū = Δρ g w² / (12 μ)
    mean_speed = density_deficit * gravity * width**2 / (12.0 * viscosity)
    return mean_speed
```

```rust
fn mean_speed_in_a_crack(density_deficit: f64, width: f64, viscosity: f64, gravity: f64) -> f64 {
    // ū = Δρ g w² / (12 μ)
    density_deficit * gravity * width.powi(2) / (12.0 * viscosity)
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.

## Sources

- Rubin (1995), Propagation of magma-filled cracks, Annual Review of Earth and Planetary Sciences 23, 287-336, [doi:10.1146/annurev.ea.23.050195.001443](https://doi.org/10.1146/annurev.ea.23.050195.001443)
- Wilson and Head (1981), Ascent and eruption of basaltic magma on the Earth and Moon, Journal of Geophysical Research 86, 2971-3001, [doi:10.1029/JB086iB04p02971](https://doi.org/10.1029/JB086iB04p02971)

Last looked up on 2026-12-30.
