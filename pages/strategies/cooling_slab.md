# cooling_slab

Also called: cooling dike, intrusive sheet cooling.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: primitive.
Layer: general.

The share of a hot sheet's extra heat found at each distance from its middle after a time, inside the sheet and out in the rock beside it: two error functions, one for each wall.

## What the name hides

That the sheet arrives all at once and stands still, with the rock beside it having the same diffusivity.
That freezing gives out no heat: magma that solidifies releases as much again as a few hundred degrees of cooling, so a real dyke stays hot longer than this says.
That no water carries heat away, which in Iceland it does, and sooner.
A magma that keeps flowing through the crack keeps heating the walls.
The time has to be above zero.

## In maths

```text
f(x, t) = ½ [erf((a − x) / (2 √(κ t))) + erf((a + x) / (2 √(κ t)))]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `distance` | ({point}) | `m` |
| input | `half_width` | scalar | `m` |
| input | `time` | scalar | `s` |
| output | `heat_left` | ({point}) | `1` |

Settings: `diffusivity` = `1e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `heat_left_in_and_around_a_slab` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | derived: two error functions for each distance |
| memory | `n` | derived: one share for each distance |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`HeatGreen`](https://github.com/jejjohnson/integrix/blob/55aa4bb16b9d0234eea94039b95e0bd71e70df52/src/integrix/_src/green/_kernels.py#L331) in `src/integrix/_src/green/_kernels.py`

How the code differs from this entry:
The spread of a point of heat, whose `cell_average` over a cell as wide as the slab, times that width, is this entry's answer at the middle of it.
Away from the middle it has no closed form: the kernel would be summed over the slab with `green_operator`.

## Other notations

```tex
\rEst{s} = 2 \sqrt{\rPar{\kappa} \rIn{t}}
\rOut{f_i} = \frac{1}{2} \left[ \text{erf}\left( \frac{\rIn{a} - \rIn{x_i}}{\rEst{s}} \right) + \text{erf}\left( \frac{\rIn{a} + \rIn{x_i}}{\rEst{s}} \right) \right]
```

```scipy
# s = 2 √(κ t), twice how far heat has spread
spread = 2.0 * np.sqrt(diffusivity * time)
# f = ½ [erf((a − x) / s) + erf((a + x) / s)], one term for each wall
near = scipy.special.erf((half_width - distance) / spread)
far = scipy.special.erf((half_width + distance) / spread)
heat_left = 0.5 * (near + far)
```

```jax
def cooling_slab(
    distance: Float[Array, "point"],
    half_width: Float[Array, ""],
    time: Float[Array, ""],
    *,
    diffusivity: float = 1.0e-06,
) -> Float[Array, "point"]:
    # s = 2 √(κ t), twice how far heat has spread
    spread = 2.0 * jnp.sqrt(diffusivity * time)
    # f = ½ [erf((a − x) / s) + erf((a + x) / s)], one term for each wall
    near = jax.scipy.special.erf((half_width - distance) / spread)
    far = jax.scipy.special.erf((half_width + distance) / spread)
    heat_left = 0.5 * (near + far)
    return heat_left
```

```rust
fn cooling_slab(
    distance: ArrayView1<f64>,
    half_width: f64,
    time: f64,
    diffusivity: f64,
) -> Array1<f64> {
    use statrs::function::erf::erf;
    // s = 2 √(κ t), twice how far heat has spread
    let spread = 2.0 * (diffusivity * time).sqrt();
    // f = ½ [erf((a − x) / s) + erf((a + x) / s)], one term for each wall
    distance.mapv(|x| 0.5 * (erf((half_width - x) / spread) + erf((half_width + x) / spread)))
}
```

## Principles it rests on

- `heat_flows_down_a_temperature_gradient`: Heat crosses a surface inside a still body in proportion to how steeply the temperature falls across it, so a body left in warmer surroundings warms from the outside in, over a time that grows as the square of its size.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Jaeger (1957), The temperature in the neighborhood of a cooling intrusive sheet, American Journal of Science 255, 306-318, [doi:10.2475/ajs.255.4.306](https://doi.org/10.2475/ajs.255.4.306)

Last looked up on 2026-12-30.
