# solar_position

Taught in: geospatial (chapter 13).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

The Sun's zenith and azimuth angles at a place and an instant.

## What the name hides

That local solar time is not clock time: it differs by the longitude within the time zone and by the equation of time, up to sixteen minutes.
Near the horizon, refraction lifts the Sun by half a degree, and whether that is included is a setting.

## In maths

```text
cos θ_s = sin φ sin δ + cos φ cos δ cos h, with δ the Sun's declination and h its hour angle, both from NOAA's solar calculator (after Meeus): the Sun's mean longitude and anomaly, its equation of centre, apparent longitude and the corrected obliquity give δ, the equation of time gives the true solar time and h; azimuth clockwise from north; no refraction, so near the horizon the Sun appears higher than this
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| input | `time` | ({element}) | `s` |
| output | `zenith` | ({element}) | `degree` |
| output | `azimuth` | ({element}) | `degree` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sun_angles` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives sun_angles).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives sun_angles).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives sun_angles).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives sun_angles).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives sun_angles).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: admitted. It is in the plan selection chose.
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives sun_angles).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`compute_sza`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/radiometry/_src/solar.py#L46) in `packages/geotoolz-ops/src/geoops/radiometry/_src/solar.py`
- [`ComputeSZA`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/radiometry/_src/operators.py#L636) in `packages/geotoolz-ops/src/geoops/radiometry/_src/operators.py`

How the code differs from this entry:
Only the zenith angle is computed, not the azimuth.

## Other notations

```tex
\rEst{\delta_i}, \rEst{E_i} \text{ from the Julian century of } \rIn{t_i} \text{ (NOAA, after Meeus)}, \text{ and } \rEst{h_i} = (\text{UTC minutes} + \rEst{E_i} + 4 \lambda_i) / 4 - 180, \text{ with } \rIn{(\lambda_i, \phi_i)}
\cos \rOut{\theta_{s,i}} = \sin \phi_i \sin \rEst{\delta_i} + \cos \phi_i \cos \rEst{\delta_i} \cos \rEst{h_i}, \text{ and } \rOut{\psi_{s,i}} \text{ from } \cos \psi = (\sin \phi_i \cos \theta_{s,i} - \sin \rEst{\delta_i}) / (\cos \phi_i \sin \theta_{s,i}), \text{ turned by the sign of } h_i
```

```numpy
cos_zenith = np.sin(lat) * np.sin(declination) + np.cos(lat) * np.cos(declination) * np.cos(hour_angle)
```

```jax
def solar_position(lonlat: Float[Array, "element coord"], time: Float[Array, "element"]) -> tuple[Float[Array, "element"], Float[Array, "element"]]:
    rad, deg = jnp.deg2rad, jnp.rad2deg
    lon, lat = lonlat[:, 0], rad(lonlat[:, 1])
    # the Julian century from POSIX seconds
    century = (time / 86400.0 + 2440587.5 - 2451545.0) / 36525.0
    # the Sun's mean longitude, mean anomaly, and the eccentricity of the Earth's orbit
    mean_long = jnp.mod(280.46646 + century * (36000.76983 + century * 0.0003032), 360.0)
    anomaly = 357.52911 + century * (35999.05029 - 0.0001537 * century)
    eccentricity = 0.016708634 - century * (0.000042037 + 0.0000001267 * century)
    # the equation of centre, the apparent longitude, and the corrected obliquity
    centre = (
        jnp.sin(rad(anomaly)) * (1.914602 - century * (0.004817 + 0.000014 * century))
        + jnp.sin(rad(2 * anomaly)) * (0.019993 - 0.000101 * century)
        + jnp.sin(rad(3 * anomaly)) * 0.000289
    )
    node = rad(125.04 - 1934.136 * century)
    apparent = mean_long + centre - 0.00569 - 0.00478 * jnp.sin(node)
    obliquity = 23 + (26 + (21.448 - century * (46.815 + century * (0.00059 - century * 0.001813))) / 60) / 60 + 0.00256 * jnp.cos(node)
    # δ, the declination
    declination = jnp.arcsin(jnp.sin(rad(obliquity)) * jnp.sin(rad(apparent)))
    # E, the equation of time in minutes
    y = jnp.tan(rad(obliquity / 2)) ** 2
    equation = 4 * deg(
        y * jnp.sin(2 * rad(mean_long))
        - 2 * eccentricity * jnp.sin(rad(anomaly))
        + 4 * eccentricity * y * jnp.sin(rad(anomaly)) * jnp.cos(2 * rad(mean_long))
        - 0.5 * y**2 * jnp.sin(4 * rad(mean_long))
        - 1.25 * eccentricity**2 * jnp.sin(2 * rad(anomaly))
    )
    # h, from the true solar time in minutes
    true_solar = jnp.mod(jnp.mod(time, 86400.0) / 60.0 + equation + 4 * lon, 1440.0)
    hour = rad(jnp.where(true_solar < 0, true_solar / 4 + 180, true_solar / 4 - 180))
    # cos θ_s = sin φ sin δ + cos φ cos δ cos h
    cos_zenith = jnp.clip(jnp.sin(lat) * jnp.sin(declination) + jnp.cos(lat) * jnp.cos(declination) * jnp.cos(hour), -1, 1)
    zenith = jnp.arccos(cos_zenith)
    # the azimuth, clockwise from north, turned by the sign of h
    cos_azimuth = jnp.clip((jnp.sin(lat) * cos_zenith - jnp.sin(declination)) / (jnp.cos(lat) * jnp.sin(zenith)), -1, 1)
    angle = deg(jnp.arccos(cos_azimuth))
    azimuth = jnp.where(hour > 0, jnp.mod(angle + 180, 360.0), jnp.mod(540 - angle, 360.0))
    return deg(zenith), azimuth
```

```rust
fn solar_position(lonlat: ArrayView2<f64>, time: ArrayView1<f64>) -> (Array1<f64>, Array1<f64>) {
    let count = time.len();
    let (mut zenith, mut azimuth) = (Array1::zeros(count), Array1::zeros(count));
    for i in 0..count {
        let (lon, lat) = (lonlat[[i, 0]], lonlat[[i, 1]].to_radians());
        // the Julian century from POSIX seconds
        let century = (time[i] / 86400.0 + 2440587.5 - 2451545.0) / 36525.0;
        // the Sun's mean longitude, mean anomaly, and the eccentricity of the Earth's orbit
        let mean_long = (280.46646 + century * (36000.76983 + century * 0.0003032)).rem_euclid(360.0);
        let anomaly = 357.52911 + century * (35999.05029 - 0.0001537 * century);
        let eccentricity = 0.016708634 - century * (0.000042037 + 0.0000001267 * century);
        // the equation of centre, the apparent longitude, and the corrected obliquity
        let centre = anomaly.to_radians().sin() * (1.914602 - century * (0.004817 + 0.000014 * century))
            + (2.0 * anomaly).to_radians().sin() * (0.019993 - 0.000101 * century)
            + (3.0 * anomaly).to_radians().sin() * 0.000289;
        let node = (125.04 - 1934.136 * century).to_radians();
        let apparent = mean_long + centre - 0.00569 - 0.00478 * node.sin();
        let obliquity = 23.0 + (26.0 + (21.448 - century * (46.815 + century * (0.00059 - century * 0.001813))) / 60.0) / 60.0 + 0.00256 * node.cos();
        // δ, the declination
        let declination = (obliquity.to_radians().sin() * apparent.to_radians().sin()).asin();
        // E, the equation of time in minutes
        let y = (obliquity / 2.0).to_radians().tan().powi(2);
        let (l2, m) = ((2.0 * mean_long).to_radians(), anomaly.to_radians());
        let equation = 4.0
            * (y * l2.sin() - 2.0 * eccentricity * m.sin() + 4.0 * eccentricity * y * m.sin() * l2.cos()
                - 0.5 * y * y * (4.0 * mean_long).to_radians().sin()
                - 1.25 * eccentricity * eccentricity * (2.0 * m).sin())
            .to_degrees();
        // h, from the true solar time in minutes
        let true_solar = (time[i].rem_euclid(86400.0) / 60.0 + equation + 4.0 * lon).rem_euclid(1440.0);
        let hour = if true_solar < 0.0 { true_solar / 4.0 + 180.0 } else { true_solar / 4.0 - 180.0 }.to_radians();
        // cos θ_s = sin φ sin δ + cos φ cos δ cos h
        let cos_zenith = (lat.sin() * declination.sin() + lat.cos() * declination.cos() * hour.cos()).clamp(-1.0, 1.0);
        let z = cos_zenith.acos();
        // the azimuth, clockwise from north, turned by the sign of h
        let angle = ((lat.sin() * cos_zenith - declination.sin()) / (lat.cos() * z.sin())).clamp(-1.0, 1.0).acos().to_degrees();
        zenith[i] = z.to_degrees();
        azimuth[i] = if hour > 0.0 { (angle + 180.0).rem_euclid(360.0) } else { (540.0 - angle).rem_euclid(360.0) };
    }
    (zenith, azimuth)
}
```

## Sources

- Reda and Andreas (2004), Solar position algorithm for solar radiation applications, Solar Energy 76, 577–589, [doi:10.1016/j.solener.2003.12.003](https://doi.org/10.1016/j.solener.2003.12.003)
