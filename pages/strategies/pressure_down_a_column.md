# pressure_down_a_column

Also called: hydrostatic pressure, weight of the water above.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `accumulation`.
Rung: algorithm.
Layer: general.

The pressure at each level of a still column of fluid whose density changes on the way down: the pressure at the top plus the weight of everything above, added up layer by layer.

## What the name hides

That the density is known at each level, where the density of sea water depends on the pressure being looked for: with a measured profile that circle is already closed, and with a formula it has to be gone round.
That the density runs in a straight line between levels, so a few levels across a sharp layer lose its curve.
That gravity is the same all the way down, where it grows by about 0.3 % to the bottom of the deepest trench.
The levels are in order, the top one first, and depth counts downwards.

## In maths

```text
p₀ = p_top, p_{k+1} = p_k + g ½ (ρ_k + ρ_{k+1}) (z_{k+1} − z_k)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depth` | (level) | `m` |
| input | `density` | (level) | `kg m-3` |
| output | `pressure` | (level) | `Pa` |

Settings: `top_pressure` = `101325.0`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `pressure_at_each_level_of_a_column` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*L` | derived: a mean, a difference, a product and a sum for each layer |
| memory | `L` | derived: one pressure for each level |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`cumulative`](https://github.com/jejjohnson/integrix/blob/55aa4bb16b9d0234eea94039b95e0bd71e70df52/src/integrix/_src/scan/_cumulative.py#L27) in `src/integrix/_src/scan/_cumulative.py`

How the code differs from this entry:
The running trapezoid sum of any samples.
The pull of gravity, the pressure at the top and the units are the caller's.

## Other notations

```tex
\rOut{p_1} = \rPar{p_a}, \text{ } \rOut{p_{k+1}} = \rOut{p_k} + \rCon{g} \frac{\rIn{\rho_k} + \rIn{\rho_{k+1}}}{2} (\rIn{z_{k+1}} - \rIn{z_k})
```

```numpy
# g ½ (ρ_k + ρ_{k+1}) (z_{k+1} − z_k), the weight of each layer over a square metre
layers = gravity * 0.5 * (density[:-1] + density[1:]) * np.diff(depth)
# p_{k+1} = p_k + the layer between them
pressure = top_pressure + np.concatenate([np.zeros(1), np.cumsum(layers)])
```

```jax
def pressure_down_a_column(
    depth: Float[Array, "level"],
    density: Float[Array, "level"],
    *,
    top_pressure: float = 101325.0,
    gravity: float = 9.80665,
) -> Float[Array, "level"]:
    # g ½ (ρ_k + ρ_{k+1}) (z_{k+1} − z_k), the weight of each layer over a square metre
    layers = gravity * 0.5 * (density[:-1] + density[1:]) * jnp.diff(depth)
    # p_{k+1} = p_k + the layer between them
    pressure = top_pressure + jnp.concatenate([jnp.zeros(1), jnp.cumsum(layers)])
    return pressure
```

```rust
fn pressure_down_a_column(
    depth: ArrayView1<f64>,
    density: ArrayView1<f64>,
    top_pressure: f64,
    gravity: f64,
) -> Array1<f64> {
    let mut pressure = Array1::from_elem(depth.len(), top_pressure);
    for k in 1..depth.len() {
        // p_{k+1} = p_k + g ½ (ρ_k + ρ_{k+1}) (z_{k+1} − z_k)
        let mean = 0.5 * (density[k - 1] + density[k]);
        pressure[k] = pressure[k - 1] + gravity * mean * (depth[k] - depth[k - 1]);
    }
    pressure
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Saunders (1981), Practical conversion of pressure to depth, Journal of Physical Oceanography 11, 573-574, [doi:10.1175/1520-0485(1981)011<0573:PCOPTD>2.0.CO;2](https://doi.org/10.1175/1520-0485%281981%29011%3C0573%3APCOPTD%3E2.0.CO%3B2)

Last looked up on 2026-12-30.
