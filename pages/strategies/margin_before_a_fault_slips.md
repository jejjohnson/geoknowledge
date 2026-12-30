# margin_before_a_fault_slips

Also called: Coulomb failure criterion, Coulomb stress, effective stress on a fault.

Taught in: maths (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

How much more shear stress a fault can take before it slips: its cohesion plus its friction times the clamping stress, less what the water in it holds up, minus the shear already on it.
Below zero it slips.

## What the name hides

That the friction, 0.6 for most rock, and the cohesion, none for a fault that has already moved, are taken as known.
That the stresses are the ones on this fault's own plane, which have to be worked out from the stresses in the crust and the way the fault faces.
That pressure injected at a well is not the pressure on the fault: it spreads there over months to years.
And that a margin below zero says it slips, not whether it creeps or breaks in an earthquake, nor how large.

## In maths

```text
m = C + μ (σ − p) − τ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `shear_stress` | scalar | `Pa` |
| input | `normal_stress` | scalar | `Pa` |
| input | `pore_pressure` | scalar | `Pa` |
| output | `margin` | scalar | `Pa` |

Settings: `friction` = `0.6`, `cohesion` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `strength_left_before_slip` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "mohr", "coulomb", "pore pressure": no function computes this.

## Other notations

```tex
\rOut{m} = \rPar{C} + \rPar{\mu} (\rIn{\sigma} - \rIn{p}) - \rIn{\tau}
```

```numpy
# m = C + μ (σ − p) − τ, the water taking p off the clamping stress
margin = cohesion + friction * (normal_stress - pore_pressure) - shear_stress
```

```jax
def margin_before_a_fault_slips(
    shear_stress: Float[Array, ""],
    normal_stress: Float[Array, ""],
    pore_pressure: Float[Array, ""],
    *,
    friction: float = 0.6,
    cohesion: float = 0.0,
) -> Float[Array, ""]:
    # m = C + μ (σ − p) − τ, the water taking p off the clamping stress
    margin = cohesion + friction * (normal_stress - pore_pressure) - shear_stress
    return margin
```

```rust
fn margin_before_a_fault_slips(
    shear_stress: f64,
    normal_stress: f64,
    pore_pressure: f64,
    friction: f64,
    cohesion: f64,
) -> f64 {
    // m = C + μ (σ − p) − τ, the water taking p off the clamping stress
    cohesion + friction * (normal_stress - pore_pressure) - shear_stress
}
```

## Principles it rests on

- `rock_slips_when_shear_beats_friction`: Two faces of rock stay locked until the push along them passes their friction, which grows with the load pressing them together.
- `water_in_the_gaps_carries_part_of_the_load`: The grains of wet soil or rock carry only the load that the water in the gaps does not, so raising the water's pressure weakens the ground and draining it lets the ground settle.

## Sources

- King Hubbert and Rubey (1959), Role of fluid pressure in mechanics of overthrust faulting, Geological Society of America Bulletin 70, 115-166, [doi:10.1130/0016-7606(1959)70[115:ROFPIM]2.0.CO;2](https://doi.org/10.1130/0016-7606%281959%2970%5B115%3AROFPIM%5D2.0.CO%3B2)
- Ellsworth (2013), Injection-induced earthquakes, Science 341, 1225942, [doi:10.1126/science.1225942](https://doi.org/10.1126/science.1225942)

Last looked up on 2026-12-30.
