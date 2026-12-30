# heat_behind_a_plume

Also called: eruption column height, thermal flux from plume height, volcanic plume.

Taught in: maths (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

How much heat an eruption pours out each second, from how high its plume stands: the height goes as the fourth root of the heat, so a plume twice as tall takes sixteen times the heat.

## What the name hides

That the fourth power turns a height known to a tenth into a heat known to a half.
That the air is still and grows steadily lighter for its warmth with height: moving air bends a weak plume over, as it did Eyjafjallajökull's, and a plume through the tropopause meets air that holds it down harder.
That the eruption is steady and lasts longer than the plume takes to rise.
The number in front was fitted to watched eruptions; a ratio of two plumes does not need it.

## In maths

```text
H = k Q^(1/4), so Q = (H / k)⁴
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `plume_height` | scalar | `m` |
| output | `heat_flux` | scalar | `W` |

Settings: `height_factor` = `8.2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `heat_that_lifts_a_column` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "eruption", "volcan", "plume height": no function computes this. plumax has `BriggsPlumeRise`, which goes from the heat of a chimney to the height of a plume bent by the wind; nothing goes from a height to the heat.

## Other notations

```tex
\rIn{H} = \rPar{k} \rOut{Q}^{1/4}, \text{ so } \rOut{Q} = (\rIn{H} / \rPar{k})^4
```

```numpy
# Q = (H / k)⁴
heat_flux = (plume_height / height_factor) ** 4
```

```jax
def heat_behind_a_plume(
    plume_height: Float[Array, ""],
    *,
    height_factor: float = 8.2,
) -> Float[Array, ""]:
    # Q = (H / k)⁴
    heat_flux = (plume_height / height_factor) ** 4
    return heat_flux
```

```rust
fn heat_behind_a_plume(plume_height: f64, height_factor: f64) -> f64 {
    // Q = (H / k)⁴
    (plume_height / height_factor).powi(4)
}
```

## Principles it rests on

- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Morton, Taylor and Turner (1956), Turbulent gravitational convection from maintained and instantaneous sources, Proceedings of the Royal Society of London A 234, 1-23, [doi:10.1098/rspa.1956.0011](https://doi.org/10.1098/rspa.1956.0011) (the fourth root)
- Wilson, Sparks, Huang and Watkins (1978), The control of volcanic column heights by eruption energetics and dynamics, Journal of Geophysical Research 83, 1829-1836, [doi:10.1029/JB083iB04p01829](https://doi.org/10.1029/JB083iB04p01829) (the factor)

Last looked up on 2026-12-30.
