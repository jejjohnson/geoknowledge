# gravity_of_a_slab

Also called: Bouguer slab, Bouguer correction.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The pull of a flat sheet of rock that reaches far past where you stand: 2πG times its density times its thickness, however high above it you are.

## What the name hides

That the sheet has no edge and a flat top, where a real mountain falls away on all sides and its valleys pull less than the slab says: that is a second correction, for the terrain.
The density is assumed, usually 2,670 kg per cubic metre, and an error in it leaves the shape of the mountain in the answer.
Subtracting the slab without the pull of the root below it is what makes gravity over high mountains come out too weak, which is the finding and not a fault of the sum.

## In maths

```text
g = 2π G ρ t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `thickness` | scalar | `m` |
| input | `density` | scalar | `kg m-3` |
| output | `pull` | scalar | `m s-2` |

Settings: `gravitational_constant` = `6.6743e-11`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `pull_of_a_wide_sheet` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "bouguer", "gravity anomal", "infinite slab": no function computes this.

## Other notations

```tex
\rOut{g} = 2 \pi \rCon{G} \rIn{\rho} \rIn{t}
```

```numpy
# g = 2π G ρ t
pull = 2.0 * np.pi * gravitational_constant * density * thickness
```

```jax
def gravity_of_a_slab(
    thickness: Float[Array, ""],
    density: Float[Array, ""],
    *,
    gravitational_constant: float = 6.6743e-11,
) -> Float[Array, ""]:
    # g = 2π G ρ t
    pull = 2.0 * jnp.pi * gravitational_constant * density * thickness
    return pull
```

```rust
fn gravity_of_a_slab(thickness: f64, density: f64, gravitational_constant: f64) -> f64 {
    // g = 2π G ρ t
    2.0 * std::f64::consts::PI * gravitational_constant * density * thickness
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Telford, Geldart and Sheriff (1990), Applied Geophysics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9781139167932](https://doi.org/10.1017/CBO9781139167932) (the Bouguer correction)

Last looked up on 2026-12-30.
