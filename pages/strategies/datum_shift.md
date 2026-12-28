# datum_shift

Also called: Helmert transformation, seven-parameter shift.

Taught in: geospatial (chapter 3).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Move coordinates from one geodetic datum to another with three shifts, three small rotations and a scale.

## What the name hides

That the seven numbers are a fit over a region, good to metres, and grids of corrections do better.
That plates move, so a datum fixed to a plate and a global one drift apart by centimetres a year, and the date of the coordinates matters.
And the sign convention of the rotations, of which two are in use.

## In maths

```text
x′ = t + (1 + s) R x, R = I + [ω]× the rotation by the three small angles (rx, ry, rz) in the position-vector convention (EPSG method 1033; the coordinate-frame convention, 1032, flips the angles' signs), s in parts per million and the angles in arcseconds
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, axis) | `m` |
| output | `shifted` | ({element}, axis) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_point_in_the_other_datum` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: admitted. It is in the plan selection chose.
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives same_point_in_the_other_datum).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives same_point_in_the_other_datum).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives same_point_in_the_other_datum).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives same_point_in_the_other_datum).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives same_point_in_the_other_datum).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives same_point_in_the_other_datum).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: helmert, datum.
Geoops' datum module is the vertical datum only.

## Other notations

```tex
\rOut{\vect{x}^{\prime}_i} = \rPar{\vect{t}} + (1 + 10^{-6} \rPar{s}) \rPar{\mat{R}} \rIn{\vect{x}_i}, \ \rPar{\mat{R}} = \begin{pmatrix} 1 & -r_z & r_y \\ r_z & 1 & -r_x \\ -r_y & r_x & 1 \end{pmatrix}
```

```pyproj
Transformer.from_crs('EPSG:4258', 'EPSG:4326', always_xy=True).transform(lon, lat)
```

```jax
def datum_shift(
    position: Float[Array, "element axis"],
    *,
    translation: tuple[float, float, float],
    scale_ppm: float,
    rotation_arcsec: tuple[float, float, float],
) -> Float[Array, "element axis"]:
    # R = I + [ω]×, the angles from arcseconds to radians, position-vector convention
    rx, ry, rz = (jnp.deg2rad(angle / 3600.0) for angle in rotation_arcsec)
    rotation = jnp.array([[1.0, -rz, ry], [rz, 1.0, -rx], [-ry, rx, 1.0]])
    # x′ = t + (1 + s) R x
    rotated = einx.dot("element a, b a -> element b", position, rotation)
    shifted = jnp.asarray(translation) + (1 + scale_ppm * 1e-6) * rotated
    return shifted
```

```rust
fn datum_shift(position: ArrayView2<f64>, translation: [f64; 3], scale_ppm: f64, rotation_arcsec: [f64; 3]) -> Array2<f64> {
    // R = I + [ω]×, the angles from arcseconds to radians, position-vector convention
    let [rx, ry, rz] = rotation_arcsec.map(|angle| (angle / 3600.0).to_radians());
    let rotation = array![[1.0, -rz, ry], [rz, 1.0, -rx], [-ry, rx, 1.0]];
    // x′ = t + (1 + s) R x
    let rotated = position.dot(&rotation.t()) * (1.0 + scale_ppm * 1e-6);
    rotated + &Array1::from(translation.to_vec())
}
```

## Sources

- Altamimi et al. (2016), ITRF2014: A new release of the International Terrestrial Reference Frame modeling nonlinear station motions, Journal of Geophysical Research: Solid Earth 121, 6109–6131, [doi:10.1002/2016JB013098](https://doi.org/10.1002/2016JB013098) (the shifts, rotations and scale between reference frames)
