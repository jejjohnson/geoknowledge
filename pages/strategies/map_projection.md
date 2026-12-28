# map_projection

Taught in: geospatial (chapter 5).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Turn longitude and latitude on the ellipsoid into flat coordinates in metres.

## What the name hides

What it keeps: angles or areas, never both, and distances only along chosen lines.
That each projection is good in a zone and wrong outside it, with no error raised.
And the axis order of the input, longitude first or latitude first, which libraries and standards disagree on.

## In maths

```text
(x, y) = P(λ, φ), here UTM: the transverse Mercator on WGS84 by Krüger's series in the third flattening n to n⁶ (Karney 2011), central meridian 6z − 183°, scale k₀ = 0.9996 on it, false easting 500 km and false northing 10 000 km in the south; for a conformal P the scale factor k(λ, φ) is the same in every direction
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| output | `xy` | ({element}, coord) | `m` |

Settings: `crs` = `EPSG:32630`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `planar_coordinates` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives planar_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives planar_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives planar_coordinates).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives planar_coordinates).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives planar_coordinates).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives planar_coordinates).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`lonlat_to_xy`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/geom/_src/crs.py#L135) in `packages/xrtoolz-ops/src/xrops/geom/_src/crs.py`
- [`xy_to_lonlat`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/geom/_src/crs.py#L146) in `packages/xrtoolz-ops/src/xrops/geom/_src/crs.py`

## Other notations

```tex
(\rEst{(\xi^{\prime}, \eta^{\prime})}) = \left( \mathrm{atan2}(\tau^{\prime}, \cos \lambda^{\prime}), \ \mathrm{atanh}(\sin \lambda^{\prime} / \sqrt{1 + \tau^{\prime 2}}) \right), \ \tau^{\prime} \text{ the conformal latitude's tangent at } \phi_i, \ \lambda^{\prime} = \lambda_i - (6 \rPar{z} - 183)^\circ, \text{ with } \rIn{(\lambda_i, \phi_i)}
\rOut{(x_i, y_i)} = \rCon{k_0} \rEst{A} \left( \eta^{\prime} + \sum_{j=1}^{6} \rEst{\alpha_j} \cos 2j \xi^{\prime} \sinh 2j \eta^{\prime}, \ \xi^{\prime} + \sum_{j=1}^{6} \rEst{\alpha_j} \sin 2j \xi^{\prime} \cosh 2j \eta^{\prime} \right) + \text{the false easting and northing}, \text{ with } \rEst{n} \text{ from } \rCon{a}, \rCon{f}
```

```pyproj
x, y = Transformer.from_crs('EPSG:4326', 'EPSG:32630', always_xy=True).transform(lon, lat)
```

```jax
def map_projection(
    lonlat: Float[Array, "element coord"], *, zone: int = 30, north: bool = True, semi_major: float = 6378137.0, flattening: float = 1 / 298.257223563
) -> Float[Array, "element coord"]:
    # n, A, and Krüger's α_j to n⁶ (Karney 2011, eq. 35)
    n = flattening / (2 - flattening)
    rectifying = semi_major / (1 + n) * (1 + n**2 / 4 + n**4 / 64 + n**6 / 256)
    alpha = jnp.array([
        n / 2 - 2 * n**2 / 3 + 5 * n**3 / 16 + 41 * n**4 / 180 - 127 * n**5 / 288 + 7891 * n**6 / 37800,
        13 * n**2 / 48 - 3 * n**3 / 5 + 557 * n**4 / 1440 + 281 * n**5 / 630 - 1983433 * n**6 / 1935360,
        61 * n**3 / 240 - 103 * n**4 / 140 + 15061 * n**5 / 26880 + 167603 * n**6 / 181440,
        49561 * n**4 / 161280 - 179 * n**5 / 168 + 6601661 * n**6 / 7257600,
        34729 * n**5 / 80640 - 3418889 * n**6 / 1995840,
        212378941 * n**6 / 319334400,
    ])
    eccentricity = 2 * jnp.sqrt(n) / (1 + n)
    lon = jnp.deg2rad(lonlat[:, 0] - (6 * zone - 183))
    lat = jnp.deg2rad(lonlat[:, 1])
    # τ′, the tangent of the conformal latitude
    conformal = jnp.sinh(jnp.arctanh(jnp.sin(lat)) - eccentricity * jnp.arctanh(eccentricity * jnp.sin(lat)))
    # ξ′, η′ on the sphere
    xi = jnp.arctan2(conformal, jnp.cos(lon))
    eta = jnp.arctanh(jnp.sin(lon) / jnp.sqrt(1 + conformal**2))
    # ξ = ξ′ + Σ α_j sin 2jξ′ cosh 2jη′, η = η′ + Σ α_j cos 2jξ′ sinh 2jη′
    j2 = 2 * jnp.arange(1, 7)
    north_part = xi + einx.dot("j, element j -> element", alpha, jnp.sin(j2 * xi[:, None]) * jnp.cosh(j2 * eta[:, None]))
    east_part = eta + einx.dot("j, element j -> element", alpha, jnp.cos(j2 * xi[:, None]) * jnp.sinh(j2 * eta[:, None]))
    # x = 500 km + k₀ A η, y = k₀ A ξ (+ 10 000 km in the south)
    x = 500000.0 + 0.9996 * rectifying * east_part
    y = (0.0 if north else 10000000.0) + 0.9996 * rectifying * north_part
    xy = jnp.stack([x, y], axis=1)
    return xy
```

```rust
fn map_projection(lonlat: ArrayView2<f64>, zone: u32, north: bool, semi_major: f64, flattening: f64) -> Array2<f64> {
    // n, A, and Krüger's α_j to n⁶ (Karney 2011, eq. 35)
    let n = flattening / (2.0 - flattening);
    let rectifying = semi_major / (1.0 + n) * (1.0 + n.powi(2) / 4.0 + n.powi(4) / 64.0 + n.powi(6) / 256.0);
    let alpha = [
        n / 2.0 - 2.0 * n.powi(2) / 3.0 + 5.0 * n.powi(3) / 16.0 + 41.0 * n.powi(4) / 180.0 - 127.0 * n.powi(5) / 288.0 + 7891.0 * n.powi(6) / 37800.0,
        13.0 * n.powi(2) / 48.0 - 3.0 * n.powi(3) / 5.0 + 557.0 * n.powi(4) / 1440.0 + 281.0 * n.powi(5) / 630.0 - 1983433.0 * n.powi(6) / 1935360.0,
        61.0 * n.powi(3) / 240.0 - 103.0 * n.powi(4) / 140.0 + 15061.0 * n.powi(5) / 26880.0 + 167603.0 * n.powi(6) / 181440.0,
        49561.0 * n.powi(4) / 161280.0 - 179.0 * n.powi(5) / 168.0 + 6601661.0 * n.powi(6) / 7257600.0,
        34729.0 * n.powi(5) / 80640.0 - 3418889.0 * n.powi(6) / 1995840.0,
        212378941.0 * n.powi(6) / 319334400.0,
    ];
    let eccentricity = 2.0 * n.sqrt() / (1.0 + n);
    let central = (6 * zone) as f64 - 183.0;
    let mut xy = Array2::zeros((lonlat.nrows(), 2));
    for i in 0..lonlat.nrows() {
        let lon = (lonlat[[i, 0]] - central).to_radians();
        let lat = lonlat[[i, 1]].to_radians();
        // τ′, the tangent of the conformal latitude
        let conformal = (lat.sin().atanh() - eccentricity * (eccentricity * lat.sin()).atanh()).sinh();
        // ξ′, η′ on the sphere
        let xi = conformal.atan2(lon.cos());
        let eta = (lon.sin() / (1.0 + conformal * conformal).sqrt()).atanh();
        // ξ = ξ′ + Σ α_j sin 2jξ′ cosh 2jη′, η = η′ + Σ α_j cos 2jξ′ sinh 2jη′
        let (mut north_part, mut east_part) = (xi, eta);
        for (j, a) in alpha.iter().enumerate() {
            let k = 2.0 * (j + 1) as f64;
            north_part += a * (k * xi).sin() * (k * eta).cosh();
            east_part += a * (k * xi).cos() * (k * eta).sinh();
        }
        // x = 500 km + k₀ A η, y = k₀ A ξ (+ 10 000 km in the south)
        xy[[i, 0]] = 500000.0 + 0.9996 * rectifying * east_part;
        xy[[i, 1]] = if north { 0.0 } else { 10000000.0 } + 0.9996 * rectifying * north_part;
    }
    xy
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Karney (2011), Transverse Mercator with an accuracy of a few nanometers, Journal of Geodesy 85, 475–485, [doi:10.1007/s00190-011-0445-3](https://doi.org/10.1007/s00190-011-0445-3)
