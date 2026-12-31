# longest_sheet_that_can_be_pushed

Also called: overthrust paradox, thrust sheet length, Hubbert-Rubey fluid pressure.

Taught in: maths (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: domain.

How long a slab of rock can be and still slide when it is pushed from behind: past that, the push that would beat the friction under it crushes the rock first, and water that carries most of the weight makes the sheet ten times longer.

## What the name hides

That the slab lies on a level base and is pushed, where most slide a little downhill and are pulled by their own weight as well.
That it moves all at once, where a real sheet slips one patch at a time, as a carpet is moved by a ruck, and needs far less.
That its strength is one number, though rock under more load is stronger.
The slab's own thickness drops out, since the push and the weight both grow with it.
A share of one would float it, and the length has no limit.

## In maths

```text
σ_c h = μ (1 − λ) ρ g h L, so L = σ_c / (μ (1 − λ) ρ g)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `strength` | scalar | `Pa` |
| input | `rock_density` | scalar | `kg m-3` |
| input | `pressure_ratio` | scalar | `1` |
| output | `longest_length` | scalar | `m` |

Settings: `friction` = `0.6`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `length_past_which_rock_crushes` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "overthrust", "pore pressure", "thrust": no function computes this.

## Other notations

```tex
\rOut{L} = \frac{\rIn{\sigma_c}}{\rPar{\mu} (1 - \rIn{\lambda}) \rIn{\rho} \rCon{g}}
```

```numpy
# μ (1 − λ) ρ g, the drag for each metre of length and of thickness
drag = friction * (1.0 - pressure_ratio) * rock_density * gravity
# L = σ_c / (…), where the push reaches the strength of the rock
longest_length = strength / drag
```

```jax
def longest_sheet_that_can_be_pushed(
    strength: Float[Array, ""],
    rock_density: Float[Array, ""],
    pressure_ratio: Float[Array, ""],
    *,
    friction: float = 0.6,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # μ (1 − λ) ρ g, the drag for each metre of length and of thickness
    drag = friction * (1.0 - pressure_ratio) * rock_density * gravity
    # L = σ_c / (…), where the push reaches the strength of the rock
    longest_length = strength / drag
    return longest_length
```

```rust
fn longest_sheet_that_can_be_pushed(
    strength: f64,
    rock_density: f64,
    pressure_ratio: f64,
    friction: f64,
    gravity: f64,
) -> f64 {
    // L = σ_c / (μ (1 − λ) ρ g), where the push reaches the strength of the rock
    strength / (friction * (1.0 - pressure_ratio) * rock_density * gravity)
}
```

## Principles it rests on

- `rock_slips_when_shear_beats_friction`: Two faces of rock stay locked until the push along them passes their friction, which grows with the load pressing them together.
- `water_in_the_gaps_carries_part_of_the_load`: The grains of wet soil or rock carry only the load that the water in the gaps does not, so raising the water's pressure weakens the ground and draining it lets the ground settle.

## Sources

- King Hubbert and Rubey (1959), Role of fluid pressure in mechanics of overthrust faulting, Geological Society of America Bulletin 70, 115-166, [doi:10.1130/0016-7606(1959)70[115:ROFPIM]2.0.CO;2](https://doi.org/10.1130/0016-7606%281959%2970%5B115%3AROFPIM%5D2.0.CO%3B2)

Last looked up on 2026-12-30.
