# thickness_before_burial

Also called: decompaction, backstripping of compaction, Athy's law.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: domain.

How thick a buried bed would be as solid grains with no gaps, and how thick it was as fresh mud, when the share of it that is gaps falls off with depth: the solid part is what stays, so it is added up and spread out again.

## What the name hides

That the gaps closed by squeezing alone: cement that grows in them, or grains that dissolve, changes the solid part this holds fixed.
That the bed never lay deeper than now, since what is squeezed does not swell back.
That one starting share and one depth stand for the whole bed, where sand keeps its gaps far deeper than mud does.
That the water got out: mud that could not drain is thicker than its depth says, and under pressure, which is what a driller fears.

## In maths

```text
φ(z) = φ₀ exp(−z / λ), S = ∫ (1 − φ) dz = z₂ − z₁ − φ₀ λ (exp(−z₁/λ) − exp(−z₂/λ)) and D₀ = S / (1 − φ₀)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `top_depth` | scalar | `m` |
| input | `bottom_depth` | scalar | `m` |
| output | `solid_thickness` | scalar | `m` |
| output | `fresh_thickness` | scalar | `m` |

Settings: `fresh_porosity` = `0.6`, `compaction_depth` = `2000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `thickness_a_bed_had_when_new` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "compaction", "poros", "sediment": no function computes this.

## Other notations

```tex
\rOut{S} = \int_{\rIn{z_1}}^{\rIn{z_2}} \left( 1 - \rPar{\phi_0} e^{-z / \rPar{\lambda}} \right) \mathrm{d}z = \rIn{z_2} - \rIn{z_1} - \rPar{\phi_0} \rPar{\lambda} \left( e^{-\rIn{z_1} / \rPar{\lambda}} - e^{-\rIn{z_2} / \rPar{\lambda}} \right)
\rOut{D_0} = \frac{\rOut{S}}{1 - \rPar{\phi_0}}
```

```numpy
# φ₀ λ (exp(−z₁/λ) − exp(−z₂/λ)), the gaps added up over the bed
shallow = np.exp(-top_depth / compaction_depth)
deep = np.exp(-bottom_depth / compaction_depth)
gaps = fresh_porosity * compaction_depth * (shallow - deep)
solid_thickness = bottom_depth - top_depth - gaps
# D₀ = S / (1 − φ₀), the same grains spread out as fresh mud
fresh_thickness = solid_thickness / (1.0 - fresh_porosity)
```

```jax
def thickness_before_burial(
    top_depth: Float[Array, ""],
    bottom_depth: Float[Array, ""],
    *,
    fresh_porosity: float = 0.6,
    compaction_depth: float = 2000.0,
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    # φ₀ λ (exp(−z₁/λ) − exp(−z₂/λ)), the gaps added up over the bed
    shallow = jnp.exp(-top_depth / compaction_depth)
    deep = jnp.exp(-bottom_depth / compaction_depth)
    gaps = fresh_porosity * compaction_depth * (shallow - deep)
    solid_thickness = bottom_depth - top_depth - gaps
    # D₀ = S / (1 − φ₀), the same grains spread out as fresh mud
    fresh_thickness = solid_thickness / (1.0 - fresh_porosity)
    return solid_thickness, fresh_thickness
```

```rust
fn thickness_before_burial(
    top_depth: f64,
    bottom_depth: f64,
    fresh_porosity: f64,
    compaction_depth: f64,
) -> (f64, f64) {
    // φ₀ λ (exp(−z₁/λ) − exp(−z₂/λ)), the gaps added up over the bed
    let left = |depth: f64| (-depth / compaction_depth).exp();
    let gaps = fresh_porosity * compaction_depth * (left(top_depth) - left(bottom_depth));
    let solid_thickness = bottom_depth - top_depth - gaps;
    // D₀ = S / (1 − φ₀), the same grains spread out as fresh mud
    (solid_thickness, solid_thickness / (1.0 - fresh_porosity))
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.
- `water_in_the_gaps_carries_part_of_the_load`: The grains of wet soil or rock carry only the load that the water in the gaps does not, so raising the water's pressure weakens the ground and draining it lets the ground settle.

## Sources

- Athy (1930), Density, porosity, and compaction of sedimentary rocks, AAPG Bulletin 14, 1-24, [doi:10.1306/3D93289E-16B1-11D7-8645000102C1865D](https://doi.org/10.1306/3D93289E-16B1-11D7-8645000102C1865D)
- Sclater and Christie (1980), Continental stretching: an explanation of the post-mid-Cretaceous subsidence of the central North Sea Basin, Journal of Geophysical Research 85, 3711-3739, [doi:10.1029/JB085iB07p03711](https://doi.org/10.1029/JB085iB07p03711)

Last looked up on 2026-12-30.
