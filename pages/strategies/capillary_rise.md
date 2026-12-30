# capillary_rise

Also called: Jurin's law, capillary fringe height.

Taught in: maths (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

How high a liquid stands in a narrow gap above its free surface: the height at which the weight of the column equals what the surface tension round the gap can hold.

## What the name hides

That it is where the liquid stops, not how fast it gets there: the finer the gap the higher the rise and the slower the climb, so clay lifts water tens of metres in a formula and too slowly to feed a root.
That the gap is one round tube, where soil is a tangle of wide and narrow ones and the widest on the way decides.
That the liquid wets the wall, which a soil baked dry or coated in wax does not: an angle of contact past a right angle answers with a height below zero.

## In maths

```text
h = 2 γ cos θ / (ρ g r)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `radius` | scalar | `m` |
| output | `rise` | scalar | `m` |

Settings: `surface_tension` = `0.073`, `contact_angle` = `0.0`, `density` = `1000.0`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `height_a_liquid_is_drawn_up` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "capillar", "surface tension": no function computes this.

## Other notations

```tex
\rOut{h} = \frac{2 \rPar{\gamma} \cos \rPar{\theta}}{\rPar{\rho} \rCon{g} \rIn{r}}
```

```numpy
# h = 2 γ cos θ / (ρ g r)
rise = 2.0 * surface_tension * np.cos(contact_angle) / (density * gravity * radius)
```

```jax
def capillary_rise(
    radius: Float[Array, ""],
    *,
    surface_tension: float = 0.073,
    contact_angle: float = 0.0,
    density: float = 1000.0,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # h = 2 γ cos θ / (ρ g r)
    rise = 2.0 * surface_tension * jnp.cos(contact_angle) / (density * gravity * radius)
    return rise
```

```rust
fn capillary_rise(
    radius: f64,
    surface_tension: f64,
    contact_angle: f64,
    density: f64,
    gravity: f64,
) -> f64 {
    // h = 2 γ cos θ / (ρ g r)
    2.0 * surface_tension * contact_angle.cos() / (density * gravity * radius)
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Washburn (1921), The dynamics of capillary flow, Physical Review 17, 273-283, [doi:10.1103/PhysRev.17.273](https://doi.org/10.1103/PhysRev.17.273)

Last looked up on 2026-12-30.
