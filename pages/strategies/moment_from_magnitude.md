# moment_from_magnitude

Also called: seismic moment, moment magnitude scale, earthquake energy ratio.

Taught in: maths (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The seismic moment behind a moment magnitude, the area that slipped times how far times the rock's stiffness: each step in magnitude is about 32 times more of it, and two steps a thousand times.

## What the name hides

That the moment is not the energy that shook the ground, which is some tens of thousands of times smaller: the two keep the same ratio from quake to quake only roughly, so it is good for how many small ones make a large one and not for joules.
That the magnitude is a moment magnitude, where the older scales stop growing at about seven or eight.
A magnitude is given to a tenth, and a tenth is a factor of 1.4 in the moment.

## In maths

```text
M₀ = 10^((3/2) M_w + 9.1)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `moment_magnitude` | scalar | `1` |
| output | `moment` | scalar | `N m` |

Settings: `offset` = `9.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `size_of_a_rupture` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "moment magnitude", "earthquake", "seismic moment": no function computes this.

## Other notations

```tex
\rIn{M_w} = \tfrac{2}{3} (\log_{10} \rOut{M_0} - \rCon{c}), \text{ so } \rOut{M_0} = 10^{\tfrac{3}{2} \rIn{M_w} + \rCon{c}}
```

```numpy
# M₀ = 10^((3/2) M_w + 9.1)
moment = 10.0 ** (1.5 * moment_magnitude + offset)
```

```jax
def moment_from_magnitude(
    moment_magnitude: Float[Array, ""],
    *,
    offset: float = 9.1,
) -> Float[Array, ""]:
    # M₀ = 10^((3/2) M_w + 9.1)
    moment = 10.0 ** (1.5 * moment_magnitude + offset)
    return moment
```

```rust
fn moment_from_magnitude(moment_magnitude: f64, offset: f64) -> f64 {
    // M₀ = 10^((3/2) M_w + 9.1)
    10.0_f64.powf(1.5 * moment_magnitude + offset)
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Hanks and Kanamori (1979), A moment magnitude scale, Journal of Geophysical Research 84, 2348-2350, [doi:10.1029/JB084iB05p02348](https://doi.org/10.1029/JB084iB05p02348)
- Kanamori (1977), The energy release in great earthquakes, Journal of Geophysical Research 82, 2981-2987, [doi:10.1029/JB082i020p02981](https://doi.org/10.1029/JB082i020p02981)

Last looked up on 2026-12-30.
