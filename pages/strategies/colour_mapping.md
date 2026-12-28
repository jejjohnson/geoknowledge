# colour_mapping

Taught in: visualisation (chapter 2).

Lives: in memory.

Verb: `visualise`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn each value of a field into a colour through a scale: limits, a normalisation, and a ramp of colours.

## What the name hides

The limits, which decide what is visible at all, and the ramp: one that is not even to the eye draws edges where the data has none.
A scale with two arms needs its centre on a value that means something.
And about one man in twelve does not tell red from green.

## In maths

```text
colour_i = ramp_k, k = ⌊K t_i⌋ clipped to 0 … K − 1, t_i = (x_i − x_min) / (x_max − x_min) (0 when the limits are equal); a NaN gets the colour (0, 0, 0, 0) (as matplotlib's ListedColormap)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `colour` | (cell, channel) | `1` |

Settings: `ramp` = `viridis`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `colour` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `4*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `colour_a_column_for_the_viewer`, clause `colour_the_column`: admitted. It is in the plan selection chose.
- `contours_of_the_gulf_stream`, clause `contour_ssh_every_10_cm`: wrong answer (asked for where_the_field_equals_the_level; it gives colour).
- `hillshade_under_the_flood_map`, clause `shade_the_basin`: wrong answer (asked for illumination; it gives colour).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ApplyColormap`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/operators.py#L517) in `packages/geotoolz-ops/src/geoops/viz/_src/operators.py`

## Other notations

```tex
\rEst{t_i} = \frac{\rIn{x_i} - \rPar{x_{\min}}}{\rPar{x_{\max}} - \rPar{x_{\min}}}, \text{ and } \rOut{\vect{c}_i} = \text{row } \min(\max(\lfloor K \rEst{t_i} \rfloor, 0), K - 1) \text{ of } \rPar{\mat{R}}
```

```matplotlib
colour = plt.get_cmap('viridis')(Normalize(vmin, vmax)(field))
```

```jax
def colour_mapping(
    field: Float[Array, "cell"], *, ramp: Float[Array, "entry channel"], vmin: float, vmax: float
) -> Float[Array, "cell channel"]:
    # t_i = (x_i − x_min) / (x_max − x_min), 0 when the limits are equal
    span = vmax - vmin
    scaled = jnp.where(span > 0, (field - vmin) / jnp.where(span > 0, span, 1.0), 0.0)
    # k = ⌊K t⌋, clipped into the ramp
    entries = ramp.shape[0]
    index = jnp.clip(jnp.floor(scaled * entries), 0, entries - 1).astype(int)
    # the ramp's colour; a NaN gets (0, 0, 0, 0)
    colour = jnp.where(jnp.isnan(field)[:, None], 0.0, ramp[index])
    return colour
```

```rust
fn colour_mapping(field: ArrayView1<f64>, ramp: ArrayView2<f64>, vmin: f64, vmax: f64) -> Array2<f64> {
    let entries = ramp.nrows();
    let mut colour = Array2::zeros((field.len(), ramp.ncols()));
    for (i, &x) in field.iter().enumerate() {
        // a NaN gets (0, 0, 0, 0)
        if x.is_nan() {
            continue;
        }
        // t_i = (x_i − x_min) / (x_max − x_min), 0 when the limits are equal
        let scaled = if vmax > vmin { (x - vmin) / (vmax - vmin) } else { 0.0 };
        // k = ⌊K t⌋, clipped into the ramp
        let index = (scaled * entries as f64).floor().clamp(0.0, (entries - 1) as f64) as usize;
        colour.row_mut(i).assign(&ramp.row(index));
    }
    colour
}
```

## Sources

- Crameri, Shephard and Heron (2020), The misuse of colour in science communication, Nature Communications 11, 5444, [doi:10.1038/s41467-020-19160-7](https://doi.org/10.1038/s41467-020-19160-7)
