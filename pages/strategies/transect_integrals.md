# transect_integrals

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Integral of a field along each of several lines drawn across a direction.

## What the name hides

Where the lines are drawn: across the wind, whose direction has to be known, and far enough from the source for the plume to have mixed across them.

## In maths

```text
ξₙ = sₙ · ê_φ;  λ_k = (A / h) Σ aₙ over the mask's cells with −h/2 ≤ ξₙ − ζ_k < h/2
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{density}` |
| input | `mask` | ({element}) | `1` |
| input | `direction` | scalar | `degree` |
| output | `line_density` | (transect) | `{total} / {length}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`cross_sectional_flux`](cross_sectional_flux.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`cross_plume_transects`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/transects.py#L90) in `src/plumax/geo/_src/transects.py`
- [`transect_moments`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/transects.py#L224) in `src/plumax/geo/_src/transects.py`

## Other notations

```tex
\rEst{\hat{\vect{e}}_\phi} = (\sin \rExt{\phi}, \cos \rExt{\phi})
\rEst{\xi_n} = \rCon{\vect{s}_n} \cdot \rEst{\hat{\vect{e}}_\phi}
\rOut{\lambda_k} = \frac{\rCon{A}}{\rCon{h}} \sum_{n \in \rIn{\mathcal{M}} : -\rCon{h} / 2 \le \rEst{\xi_n} - \rEst{\zeta_k} < \rCon{h} / 2} \rIn{a_n}
```

```numpy
line_density = field.sum(axis=1) * cell_size
```

```jax
def transect_integrals(
    field: GeoArray["y x"],
    mask: GeoArray["y x"],
    direction: Float[Array, ""],
    *,
    transects: int = 10,
) -> Float[Array, "transect"]:
    a, b, c, d, e, f = field.transform
    # A = |a e − b d|, and h the side of a square cell
    cell_area = abs(a * e - b * d)
    cell_size = jnp.sqrt(cell_area)
    values = jnp.asarray(field.data)
    inside = jnp.asarray(mask.data)
    rows, cols = jnp.indices(values.shape)
    # sₙ, the centre of cell n on the map
    east = a * (cols + 0.5) + b * (rows + 0.5) + c
    north = d * (cols + 0.5) + e * (rows + 0.5) + f
    # ê_φ = (sin φ, cos φ), and ξₙ = sₙ · ê_φ
    heading = jnp.deg2rad(direction)
    along = east * jnp.sin(heading) + north * jnp.cos(heading)
    # ζ_k, spread evenly over the mask's extent along the direction
    first = jnp.min(jnp.where(inside, along, jnp.inf))
    last = jnp.max(jnp.where(inside, along, -jnp.inf))
    steps = (jnp.arange(transects) + 0.5) / transects
    positions = first + (last - first) * steps
    # the cells of the mask with −h/2 ≤ ξₙ − ζ_k < h/2, half open so that a line
    # between two rows takes one of them
    offset = einx.subtract("y x, transect -> transect y x", along, positions)
    in_band = jnp.logical_and(offset >= -cell_size / 2, offset < cell_size / 2)
    on_line = jnp.logical_and(in_band, inside)
    # λ_k = (A / h) ∑ aₙ over those cells
    line_total = einx.sum("transect [y x]", jnp.where(on_line, values, 0.0))
    line_density = cell_area / cell_size * line_total
    return line_density
```

```rust
fn transect_integrals(
    field: &GeoArray<f64>,
    mask: &GeoArray<bool>,
    direction: f64,
    transects: usize,
) -> Array1<f64> {
    let [a, b, c, d, e, f] = field.transform;
    // A = |a e − b d|, and h the side of a square cell
    let cell_area = (a * e - b * d).abs();
    let cell_size = cell_area.sqrt();
    // ξₙ = sₙ · ê_φ, with sₙ the centre of cell n and ê_φ = (sin φ, cos φ)
    let heading = direction.to_radians();
    let along = Array2::from_shape_fn(field.data.dim(), |(row, col)| {
        let (x, y) = (col as f64 + 0.5, row as f64 + 0.5);
        (a * x + b * y + c) * heading.sin() + (d * x + e * y + f) * heading.cos()
    });
    // ζ_k, spread evenly over the mask's extent along the direction
    let kept: Vec<f64> =
        Zip::from(&along)
            .and(&mask.data)
            .fold(Vec::new(), |mut found, &position, &on| {
                if on {
                    found.push(position);
                }
                found
            });
    let first = kept.iter().cloned().fold(f64::INFINITY, f64::min);
    let last = kept.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
    Array1::from_shape_fn(transects, |k| {
        let position = first + (last - first) * (k as f64 + 0.5) / transects as f64;
        // λ_k = (A / h) ∑ aₙ over the mask's cells with −h/2 ≤ ξₙ − ζ_k < h/2
        let total = Zip::from(&field.data).and(&mask.data).and(&along).fold(
            0.0,
            |sum, &value, &on, &place| {
                let offset = place - position;
                if on && offset >= -cell_size / 2.0 && offset < cell_size / 2.0 {
                    sum + value
                } else {
                    sum
                }
            },
        );
        cell_area / cell_size * total
    })
}
```

## Sources

- Varon et al. (2018), Quantifying methane point sources from fine-scale satellite observations of atmospheric methane plumes, Atmospheric Measurement Techniques 11, 5673–5686, [doi:10.5194/amt-11-5673-2018](https://doi.org/10.5194/amt-11-5673-2018) (the cross-sectional flux method)
- Krings et al. (2011), MAMAP – a new spectrometer system for column-averaged methane and carbon dioxide observations from aircraft, Atmospheric Measurement Techniques 4, 1735–1758, [doi:10.5194/amt-4-1735-2011](https://doi.org/10.5194/amt-4-1735-2011) (the Gaussian integral method, on two coal-fired power plants)
