# ice_sheet_profile

Also called: Nye's parabolic profile, perfectly plastic ice sheet.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: domain.

How thick an ice sheet is at each distance in from its edge, taking ice as something that gives way at one stress: its surface is a parabola, steep at the edge and almost flat in the middle.

## What the name hides

That ice gives way at one stress, about 100 kPa, where it creeps at any: the shape is good to about a fifth and says nothing about how the sheet moves.
That the bed is flat and level and holds the ice, where ice over wet mud slides and lies far thinner.
That no snow falls and nothing melts, and so that the thickness does not depend on the climate.
That the bed does not sink: a sheet three kilometres thick presses it down by almost one, which adds to the thickness and not to the height.

## In maths

```text
h(d) = √(2 τ₀ d / (ρ g)), d = L − x being the distance in from the edge
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `distance_from_edge` | ({point}) | `m` |
| output | `ice_thickness` | ({point}) | `m` |

Settings: `yield_stress` = `100000.0`, `ice_density` = `917.0`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `thickness_of_ice_from_its_edge` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one root for each distance |
| memory | `n` | derived: one thickness for each distance |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "ice sheet", "perfectly plastic", "glacier": no function computes this.

## Other notations

```tex
\rOut{h_i} = \sqrt{\frac{2 \rPar{\tau_0} \rIn{d_i}}{\rPar{\rho} \rCon{g}}}
```

```numpy
# h = √(2 τ₀ d / (ρ g))
ice_thickness = np.sqrt(2.0 * yield_stress * distance_from_edge / (ice_density * gravity))
```

```jax
def ice_sheet_profile(
    distance_from_edge: Float[Array, "point"],
    *,
    yield_stress: float = 100000.0,
    ice_density: float = 917.0,
    gravity: float = 9.80665,
) -> Float[Array, "point"]:
    # h = √(2 τ₀ d / (ρ g))
    ice_thickness = jnp.sqrt(2.0 * yield_stress * distance_from_edge / (ice_density * gravity))
    return ice_thickness
```

```rust
fn ice_sheet_profile(
    distance_from_edge: ArrayView1<f64>,
    yield_stress: f64,
    ice_density: f64,
    gravity: f64,
) -> Array1<f64> {
    // h = √(2 τ₀ d / (ρ g))
    distance_from_edge.mapv(|d| (2.0 * yield_stress * d / (ice_density * gravity)).sqrt())
}
```

## Principles it rests on

- `hot_rock_flows_when_given_time`: Hot rock under a steady load creeps like a very thick liquid, so the same rock that breaks in an earthquake flows over thousands of years.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Nye (1952), A method of calculating the thicknesses of the ice-sheets, Nature 169, 529-530, [doi:10.1038/169529a0](https://doi.org/10.1038/169529a0)

Last looked up on 2026-12-30.
