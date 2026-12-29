# whiskbroom_pixel_growth

Also called: pixel growth, footprint growth across the scan, the bowtie.

Taught in: physical engineering (chapter 13).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many times wider across the track a scanning instrument's footprint is at an angle away from straight down than the footprint straight below it, on a spherical Earth.

## What the name hides

That the Earth is taken as a sphere of one radius and the ground as that sphere's surface, so terrain and the ellipsoid are not followed.
That the footprint is the instrument's field of view projected geometrically, with no blur from the optics or the detector.
And that the growth along the track is a smaller factor than this one, so a scan that is allowed across the track may still overlap along it.
And that past the limb, where the ray would miss the Earth, there is no footprint and the formula has no answer: the root it takes is of a negative number.

## In maths

```text
with k = (R + h)/R and r(θ) = √(1 − k² sin²θ), the ground footprint grows by (k + 1)/(k cos θ + r) along the ground, and the across-track footprint by that again divided by r(θ); both are 1 at θ = 0 and r(θ) → 0 at the limb, where the growth is unbounded
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `scan_angle` | ({query}) | `rad` |
| output | `growth` | ({query}) | `1` |

Settings: `earth_radius_m` = `6371008.7714`, `height_m` = `705000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smallest_resolved_scale` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*M` | illustrative |
| memory | `2*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`whiskbroom_sweep_model`](whiskbroom_sweep_model.md), [`widest_scan_within_the_pixel_limit`](widest_scan_within_the_pixel_limit.md).

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives smallest_resolved_scale).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives smallest_resolved_scale).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives smallest_resolved_scale).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: unbound (no binding from the clause's nouns to its contract).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives smallest_resolved_scale).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives smallest_resolved_scale).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives smallest_resolved_scale).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives smallest_resolved_scale).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives smallest_resolved_scale).

## In GeoStack

**jejjohnson/radiomax** (GeoNumerics), read.
- [`scan_pixel_growth`](https://github.com/jejjohnson/radiomax/blob/213db296a860c7ffb3329ecef3e22a9262190e9a/src/radiomax/_src/geometry/scan.py#L94) in `src/radiomax/_src/geometry/scan.py`

How the code differs from this entry:
It gives three growths at once, along the ground, along the orbit and across the track, where the entry gives the across-track one alone; the entry's growth is its third return.
It takes the height and the Earth's radius as arguments of the call, and its companion `scan_angles` builds the angles of a whole swath, which the entry leaves to its caller.

## Other notations

```tex
\rPar{k} = (\rPar{R} + \rPar{h}) / \rPar{R}
r(\rIn{\theta_m}) = \sqrt{1 - \rPar{k}^2 \sin^2 \rIn{\theta_m}}
\rOut{g_m} = \frac{\rPar{k} + 1}{\rPar{k} \cos \rIn{\theta_m} + r(\rIn{\theta_m})} \cdot \frac{1}{r(\rIn{\theta_m})}
```

```numpy
k = (earth_radius_m + height_m) / earth_radius_m
slant = np.sqrt(1.0 - (k * np.sin(scan_angle)) ** 2)
growth = (k + 1.0) / (k * np.cos(scan_angle) + slant) / slant
```

```jax
def whiskbroom_pixel_growth(
    scan_angle: Float[Array, "query"],
    *,
    earth_radius_m: float = 6371008.7714,
    height_m: float = 705000.0,
) -> Float[Array, "query"]:
    # k = (R + h)/R, how far the instrument is from the centre in Earth radii
    k = (earth_radius_m + height_m) / earth_radius_m
    # r(θ) = √(1 − k² sin²θ), which falls to zero at the limb
    slant = jnp.sqrt(1.0 - (k * jnp.sin(scan_angle)) ** 2)
    # the ground footprint first, then the across-track one, which divides by r again
    along = (k + 1.0) / (k * jnp.cos(scan_angle) + slant)
    growth = along / slant
    return growth
```

```rust
fn whiskbroom_pixel_growth(scan_angle: ArrayView1<f64>, earth_radius_m: f64, height_m: f64) -> Array1<f64> {
    // k = (R + h)/R, how far the instrument is from the centre in Earth radii
    let k = (earth_radius_m + height_m) / earth_radius_m;
    scan_angle.mapv(|theta| {
        // r(θ) = √(1 − k² sin²θ), which falls to zero at the limb
        let slant = (1.0 - (k * theta.sin()).powi(2)).sqrt();
        // the ground footprint first, then the across-track one
        (k + 1.0) / (k * theta.cos() + slant) / slant
    })
}
```

## Sources

- Wolfe, Roy and Vermote (1998), MODIS land data storage, gridding, and compositing methodology: Level 2 grid, IEEE Transactions on Geoscience and Remote Sensing 36, 1324–1338, [doi:10.1109/36.701082](https://doi.org/10.1109/36.701082) (the growth of a whiskbroom scanner's footprint away from nadir, and the overlap it causes)

Last looked up on 2026-12-29.
