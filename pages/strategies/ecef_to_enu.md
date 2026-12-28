# ecef_to_enu

Taught in: geospatial (chapter 7).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Express a position as east, north and up from a reference point, by a shift and a rotation.

## What the name hides

That the frame is flat and the Earth is not: ten kilometres from the origin, up is already eight metres off the ground.
And that east and north at the origin are not east and north elsewhere.

## In maths

```text
e = R(λ₀, φ₀) (x − x₀), R's rows east (−sin λ₀, cos λ₀, 0), north (−sin φ₀ cos λ₀, −sin φ₀ sin λ₀, cos φ₀) and up (cos φ₀ cos λ₀, cos φ₀ sin λ₀, sin φ₀), the origin's geodetic latitude φ₀ found from x₀ by Bowring's iteration on WGS84
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, axis) | `m` |
| input | `origin` | (axis) | `m` |
| output | `enu` | ({element}, axis) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `local_tangent_coordinates` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives local_tangent_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives local_tangent_coordinates). It is in the plan selection chose.
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: admitted. It is in the plan selection chose.
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives local_tangent_coordinates).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives local_tangent_coordinates).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives local_tangent_coordinates).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives local_tangent_coordinates).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`enu_basis`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_frames.py#L297) in `src/functax/_src/geometry/_frames.py`
- [`local_tangent_plane`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_frames.py#L430) in `src/functax/_src/geometry/_frames.py`

## Other notations

```tex
\rEst{\lambda_0} = \mathrm{atan2}(y_0, x_0), \ \rEst{\phi_0} \text{ from } \rIn{\vect{x}_0} \text{ on the ellipsoid } (\rCon{a}, \rCon{e^2}), \text{ and } \rEst{\mat{R}} \text{ the rows east, north, up at } (\rEst{\lambda_0}, \rEst{\phi_0})
\rOut{\vect{e}_i} = \rEst{\mat{R}} (\rIn{\vect{x}_i} - \rIn{\vect{x}_0})
```

```numpy
enu = (position - origin) @ rotation.T
```

```jax
def ecef_to_enu(
    position: Float[Array, "element axis"], origin: Float[Array, "axis"], *, semi_major: float = 6378137.0, flattening: float = 1 / 298.257223563
) -> Float[Array, "element axis"]:
    eccentricity_squared = flattening * (2 - flattening)
    x0, y0, z0 = origin
    # λ₀ = atan2(y₀, x₀); φ₀ by iteration, N from the latitude so far
    lon = jnp.arctan2(y0, x0)
    distance = jnp.hypot(x0, y0)
    lat = jnp.arctan2(z0, distance * (1 - eccentricity_squared))
    for _ in range(5):
        radius = semi_major / jnp.sqrt(1 - eccentricity_squared * jnp.sin(lat) ** 2)
        lat = jnp.arctan2(z0 + eccentricity_squared * radius * jnp.sin(lat), distance)
    # R: east, north and up at the origin
    rotation = jnp.array(
        [
            [-jnp.sin(lon), jnp.cos(lon), 0.0],
            [-jnp.sin(lat) * jnp.cos(lon), -jnp.sin(lat) * jnp.sin(lon), jnp.cos(lat)],
            [jnp.cos(lat) * jnp.cos(lon), jnp.cos(lat) * jnp.sin(lon), jnp.sin(lat)],
        ]
    )
    # e = R (x − x₀)
    enu = einx.dot("element a, b a -> element b", position - origin, rotation)
    return enu
```

```rust
fn ecef_to_enu(position: ArrayView2<f64>, origin: ArrayView1<f64>, semi_major: f64, flattening: f64) -> Array2<f64> {
    let eccentricity_squared = flattening * (2.0 - flattening);
    let (x0, y0, z0) = (origin[0], origin[1], origin[2]);
    // λ₀ = atan2(y₀, x₀); φ₀ by iteration, N from the latitude so far
    let lon = y0.atan2(x0);
    let distance = x0.hypot(y0);
    let mut lat = z0.atan2(distance * (1.0 - eccentricity_squared));
    for _ in 0..5 {
        let radius = semi_major / (1.0 - eccentricity_squared * lat.sin().powi(2)).sqrt();
        lat = (z0 + eccentricity_squared * radius * lat.sin()).atan2(distance);
    }
    // R: east, north and up at the origin
    let rotation = array![
        [-lon.sin(), lon.cos(), 0.0],
        [-lat.sin() * lon.cos(), -lat.sin() * lon.sin(), lat.cos()],
        [lat.cos() * lon.cos(), lat.cos() * lon.sin(), lat.sin()]
    ];
    // e = R (x − x₀)
    (&position - &origin).dot(&rotation.t())
}
```

## Sources

- Hofmann-Wellenhof, Lichtenegger and Wasle (2008), GNSS: Global Navigation Satellite Systems, Springer, [doi:10.1007/978-3-211-73017-1](https://doi.org/10.1007/978-3-211-73017-1)
