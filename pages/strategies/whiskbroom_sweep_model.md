# whiskbroom_sweep_model

Also called: the sweep of a whiskbroom scanner, pixel widths across one scan.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: model.
Layer: domain.

One sweep of the mirror as a model: the columns sit at angles evenly spaced either side of straight down, and each column's footprint is the one below the satellite grown by the geometry of a sphere.

## What the name hides

That the mirror turns at a steady rate and every column is sampled at the same spacing in angle, so a scan that speeds up or slows down is not followed.
That the pixel at nadir is one number, where an instrument's own pixel differs a little from band to band.
And that it gives the width across the track alone, so the along-track overlap of one scan with the next is not followed.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`whiskbroom_pixel_growth`](whiskbroom_pixel_growth.md) | `observe` | How many times wider across the track a scanning instrument's footprint is at an angle away from straight down than the footprint straight below it, on a spherical Earth. |

## In maths

```text
θ_c = θ_half (2c − C + 1)/(C − 1) for columns c = 0 … C − 1, and w_c = w_0 g(θ_c) with g the across-track growth and w_0 the footprint straight below
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `half_angle` | scalar | `rad` |
| output | `widths` | (transect) | `{length}` |

Settings: `nadir_sample_m` = `1000.0`, `columns` = `1354`.

## What it assumes as a model

It answers `card.satellite`.

| Slot | Says |
| --- | --- |
| energy kept: as | relation |
| energy kept: held | left out |
| space | field 2d |
| time | at steps |
| edge | closed |
| differences | resolved |
| sharing | one for all |
| leaves out | advance, drift |
| sweep: process | transport |
| sweep: law | light travels along rays |
| sweep: reads | own element |
| sweep: form | formula |
| sweep: enters | added term |
| sweep: grade | A |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | place |
| data: joined | the average follows |
| data: memory | no past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smallest_resolved_scale` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*C` | derived: the angle of each column, the growth there, and the width it gives |
| memory | `2*C` | derived: the angle and the width of each column |
| accuracy | `0.0` | illustrative |

## Where it is used

- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/radiomax** (GeoNumerics), read.
- [`scan_angles`](https://github.com/jejjohnson/radiomax/blob/213db296a860c7ffb3329ecef3e22a9262190e9a/src/radiomax/_src/geometry/scan.py#L24) in `src/radiomax/_src/geometry/scan.py`
- [`scan_pixel_growth`](https://github.com/jejjohnson/radiomax/blob/213db296a860c7ffb3329ecef3e22a9262190e9a/src/radiomax/_src/geometry/scan.py#L94) in `src/radiomax/_src/geometry/scan.py`

How the code differs from this entry:
The two together are the model's two steps, the angles of the columns and the growth at each, but radiomax places the outer edge of the outermost sample at the half angle and divides by the number of columns, where the entry places the outermost column's centre there and divides by one less, so the two sets of angles differ by half a column.
It also takes on-board aggregation zones, which the entry has no slot for, and neither multiplies the growth by a width at nadir, so neither returns the widths in metres the question asks for: that last product is the caller's.

## Other notations

```tex
\theta_c = \rIn{\theta_\text{half}} \frac{2c - \rPar{C} + 1}{\rPar{C} - 1} \text{ for } c = 0, \ldots, \rPar{C} - 1
\rOut{w_c} = \rPar{w_0} g(\theta_c)
```

```numpy
angles = half_angle * np.linspace(-1.0, 1.0, columns)
widths = nadir_sample_m * whiskbroom_pixel_growth(angles)
```

```jax
def whiskbroom_sweep_model(
    half_angle: Float[Array, ""],
    *,
    nadir_sample_m: float = 1000.0,
    columns: int = 1354,
) -> Float[Array, "transect"]:
    # the columns sit evenly in angle either side of straight down
    angles = half_angle * jnp.linspace(-1.0, 1.0, columns)
    # w_c = w₀ g(θ_c), the nadir footprint grown by the geometry of a sphere
    widths = nadir_sample_m * whiskbroom_pixel_growth(angles)
    return widths
```

```rust
fn whiskbroom_sweep_model(half_angle: f64, nadir_sample_m: f64, columns: usize) -> Array1<f64> {
    Array1::from_shape_fn(columns, |c| {
        // the columns sit evenly in angle either side of straight down
        let angle = half_angle * (2.0 * c as f64 - columns as f64 + 1.0) / (columns as f64 - 1.0);
        // w_c = w₀ g(θ_c)
        nadir_sample_m * whiskbroom_pixel_growth(angle)
    })
}
```

## Principles it rests on

- `light_travels_along_rays`: Where the wavelength is far shorter than everything the light passes, it travels along rays, straight wherever the refractive index is uniform, until an aperture narrow enough or a structure fine enough spreads it by diffraction.

## What would retire it

a scan whose columns are not evenly spaced in angle, or a footprint whose width away from nadir is set by the blur of the optics rather than by the geometry.

## Sources

- Wolfe, Roy and Vermote (1998), MODIS land data storage, gridding, and compositing methodology: Level 2 grid, IEEE Transactions on Geoscience and Remote Sensing 36, 1324–1338, [doi:10.1109/36.701082](https://doi.org/10.1109/36.701082) (a whiskbroom sweep of 1354 columns, and the footprint of each)

Last looked up on 2026-12-29.
