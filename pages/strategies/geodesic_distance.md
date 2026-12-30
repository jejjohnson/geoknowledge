# geodesic_distance

Taught in: geospatial (chapter 6).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: algorithm.
Layer: domain.

The length of the shortest path between two points on the ellipsoid, and the direction it leaves in.

## What the name hides

That the sphere formula is wrong by up to half a percent, and the flat formula by far more away from its origin.
That the direction changes along the path, so the bearing there is not the bearing back turned around.

## In maths

```text
s₁₂, α₁ = the inverse geodesic problem on the ellipsoid (a, f) for (λ₁, φ₁) and (λ₂, φ₂), solved by Vincenty's (1975) iteration on the auxiliary sphere until λ changes by less than 10⁻¹² rad, then his series for s; α₁ in degrees clockwise from north; it fails to converge within about a degree of the antipodal point, where the result is NaN (Karney's method, which pyproj's Geod uses, covers that too)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({element}, coord) | `degree` |
| input | `second` | ({element}, coord) | `degree` |
| output | `distance` | ({element}) | `m` |
| output | `azimuth` | ({element}) | `degree` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `shortest_path_on_the_ellipsoid` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives shortest_path_on_the_ellipsoid).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: admitted. It is in the plan selection chose.
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives shortest_path_on_the_ellipsoid).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives shortest_path_on_the_ellipsoid).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives shortest_path_on_the_ellipsoid).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives shortest_path_on_the_ellipsoid).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives shortest_path_on_the_ellipsoid).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives shortest_path_on_the_ellipsoid).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives shortest_path_on_the_ellipsoid).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives shortest_path_on_the_ellipsoid).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives shortest_path_on_the_ellipsoid).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives shortest_path_on_the_ellipsoid).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives shortest_path_on_the_ellipsoid).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives shortest_path_on_the_ellipsoid).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives shortest_path_on_the_ellipsoid).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives shortest_path_on_the_ellipsoid).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives shortest_path_on_the_ellipsoid).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives shortest_path_on_the_ellipsoid).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives shortest_path_on_the_ellipsoid).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives shortest_path_on_the_ellipsoid).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives shortest_path_on_the_ellipsoid).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives shortest_path_on_the_ellipsoid).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives shortest_path_on_the_ellipsoid).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives shortest_path_on_the_ellipsoid).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`geodesic_distance`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_sphere.py#L245) in `src/functax/_src/geometry/_sphere.py`

How the code differs from this entry:
A great-circle distance on a sphere, which the entry says is wrong by up to half a percent; the problem on the ellipsoid is not solved.

**jejjohnson/geophysix** (GeoNumerics), read.
- [`great_circle_distance`](https://github.com/jejjohnson/geophysix/blob/fd978d0b1c163fe0af0cac6cad4f3ae6cb8cbeda/src/geophysix/_src/earth/distance.py#L20) in `src/geophysix/_src/earth/distance.py`

How the code differs from this entry:
A great-circle distance on a sphere, which the entry says is wrong by up to half a percent; the problem on the ellipsoid is not solved.

## Other notations

```tex
\rEst{U_k} = \arctan((1 - \rCon{f}) \tan \phi_k), \ \phi_k \text{ from } \rIn{(\lambda_{1}, \phi_{1})}, \rIn{(\lambda_{2}, \phi_{2})}, \text{ and } \rEst{\lambda} \leftarrow L + (1 - C) \rCon{f} \sin \alpha (\rEst{\sigma} + C \sin \rEst{\sigma} (\ldots)) \text{ until it settles}
\rOut{s_{12}} = b A (\rEst{\sigma} - \Delta \sigma), \ b = \rCon{a} (1 - \rCon{f}), \text{ and } \rOut{\alpha_1} = \mathrm{atan2}(\cos \rEst{U_2} \sin \rEst{\lambda}, \cos \rEst{U_1} \sin \rEst{U_2} - \sin \rEst{U_1} \cos \rEst{U_2} \cos \rEst{\lambda})
```

```pyproj
azimuth, back_azimuth, distance = Geod(ellps='WGS84').inv(lon1, lat1, lon2, lat2)
```

```jax
def geodesic_distance(
    first: Float[Array, "element coord"],
    second: Float[Array, "element coord"],
    *,
    semi_major: float = 6378137.0,
    flattening: float = 1 / 298.257223563,
    max_iterations: int = 200,
) -> tuple[Float[Array, "element"], Float[Array, "element"]]:
    minor = semi_major * (1 - flattening)
    # U_k = atan((1 − f) tan φ_k), and L = λ₂ − λ₁
    u1 = jnp.arctan((1 - flattening) * jnp.tan(jnp.deg2rad(first[:, 1])))
    u2 = jnp.arctan((1 - flattening) * jnp.tan(jnp.deg2rad(second[:, 1])))
    difference = jnp.deg2rad(second[:, 0] - first[:, 0])

    def sphere(lam):
        # σ, α and cos 2σ_m on the auxiliary sphere for the current λ
        sin_sigma = jnp.hypot(jnp.cos(u2) * jnp.sin(lam), jnp.cos(u1) * jnp.sin(u2) - jnp.sin(u1) * jnp.cos(u2) * jnp.cos(lam))
        cos_sigma = jnp.sin(u1) * jnp.sin(u2) + jnp.cos(u1) * jnp.cos(u2) * jnp.cos(lam)
        sigma = jnp.arctan2(sin_sigma, cos_sigma)
        sin_alpha = jnp.cos(u1) * jnp.cos(u2) * jnp.sin(lam) / jnp.where(sin_sigma == 0, 1.0, sin_sigma)
        cos2_alpha = 1 - sin_alpha**2
        safe = jnp.where(cos2_alpha == 0, 1.0, cos2_alpha)
        cos_2m = jnp.where(cos2_alpha == 0, 0.0, cos_sigma - 2 * jnp.sin(u1) * jnp.sin(u2) / safe)
        return sin_sigma, cos_sigma, sigma, sin_alpha, cos2_alpha, cos_2m

    def step(carry):
        lam, _, taken = carry
        _, _, sigma, sin_alpha, cos2_alpha, cos_2m = sphere(lam)
        sin_sigma, cos_sigma = jnp.sin(sigma), jnp.cos(sigma)
        c = flattening / 16 * cos2_alpha * (4 + flattening * (4 - 3 * cos2_alpha))
        # λ ← L + (1 − C) f sin α (σ + C sin σ (cos 2σ_m + C cos σ (−1 + 2 cos² 2σ_m)))
        new = difference + (1 - c) * flattening * sin_alpha * (sigma + c * sin_sigma * (cos_2m + c * cos_sigma * (-1 + 2 * cos_2m**2)))
        return new, jnp.max(jnp.abs(new - lam)), taken + 1

    lam, change, _ = jax.lax.while_loop(lambda c: (c[1] > 1e-12) & (c[2] < max_iterations), step, (difference, jnp.inf, 0))
    sin_sigma, cos_sigma, sigma, _, cos2_alpha, cos_2m = sphere(lam)
    # s = b A (σ − Δσ), Vincenty's series in u² = cos²α (a² − b²)/b²
    u_sq = cos2_alpha * (semi_major**2 - minor**2) / minor**2
    big_a = 1 + u_sq / 16384 * (4096 + u_sq * (-768 + u_sq * (320 - 175 * u_sq)))
    big_b = u_sq / 1024 * (256 + u_sq * (-128 + u_sq * (74 - 47 * u_sq)))
    delta = big_b * sin_sigma * (cos_2m + big_b / 4 * (cos_sigma * (-1 + 2 * cos_2m**2) - big_b / 6 * cos_2m * (-3 + 4 * sin_sigma**2) * (-3 + 4 * cos_2m**2)))
    distance = minor * big_a * (sigma - delta)
    # α₁, clockwise from north
    azimuth = jnp.rad2deg(jnp.arctan2(jnp.cos(u2) * jnp.sin(lam), jnp.cos(u1) * jnp.sin(u2) - jnp.sin(u1) * jnp.cos(u2) * jnp.cos(lam)))
    # an iteration that did not settle (near the antipode) gives NaN
    unsettled = change > 1e-12
    return jnp.where(unsettled, jnp.nan, distance), jnp.where(unsettled, jnp.nan, azimuth)
```

```rust
fn geodesic_distance(first: ArrayView2<f64>, second: ArrayView2<f64>, semi_major: f64, flattening: f64, max_iterations: usize) -> (Array1<f64>, Array1<f64>) {
    let minor = semi_major * (1.0 - flattening);
    let count = first.nrows();
    let (mut distance, mut azimuth) = (Array1::from_elem(count, f64::NAN), Array1::from_elem(count, f64::NAN));
    for i in 0..count {
        // U_k = atan((1 − f) tan φ_k), and L = λ₂ − λ₁
        let u1 = ((1.0 - flattening) * first[[i, 1]].to_radians().tan()).atan();
        let u2 = ((1.0 - flattening) * second[[i, 1]].to_radians().tan()).atan();
        let difference = (second[[i, 0]] - first[[i, 0]]).to_radians();
        // σ, α and cos 2σ_m on the auxiliary sphere for the current λ
        let sphere = |lam: f64| {
            let sin_sigma = (u2.cos() * lam.sin()).hypot(u1.cos() * u2.sin() - u1.sin() * u2.cos() * lam.cos());
            let cos_sigma = u1.sin() * u2.sin() + u1.cos() * u2.cos() * lam.cos();
            let sigma = sin_sigma.atan2(cos_sigma);
            let sin_alpha = if sin_sigma == 0.0 { 0.0 } else { u1.cos() * u2.cos() * lam.sin() / sin_sigma };
            let cos2_alpha = 1.0 - sin_alpha * sin_alpha;
            let cos_2m = if cos2_alpha == 0.0 { 0.0 } else { cos_sigma - 2.0 * u1.sin() * u2.sin() / cos2_alpha };
            (sin_sigma, cos_sigma, sigma, sin_alpha, cos2_alpha, cos_2m)
        };
        let mut lam = difference;
        let mut settled = false;
        for _ in 0..max_iterations {
            let (sin_sigma, cos_sigma, sigma, sin_alpha, cos2_alpha, cos_2m) = sphere(lam);
            let c = flattening / 16.0 * cos2_alpha * (4.0 + flattening * (4.0 - 3.0 * cos2_alpha));
            // λ ← L + (1 − C) f sin α (σ + C sin σ (cos 2σ_m + C cos σ (−1 + 2 cos² 2σ_m)))
            let new = difference + (1.0 - c) * flattening * sin_alpha * (sigma + c * sin_sigma * (cos_2m + c * cos_sigma * (-1.0 + 2.0 * cos_2m * cos_2m)));
            let change = (new - lam).abs();
            lam = new;
            if change <= 1e-12 {
                settled = true;
                break;
            }
        }
        // an iteration that did not settle (near the antipode) gives NaN
        if !settled {
            continue;
        }
        let (sin_sigma, cos_sigma, sigma, _, cos2_alpha, cos_2m) = sphere(lam);
        // s = b A (σ − Δσ), Vincenty's series in u² = cos²α (a² − b²)/b²
        let u_sq = cos2_alpha * (semi_major * semi_major - minor * minor) / (minor * minor);
        let big_a = 1.0 + u_sq / 16384.0 * (4096.0 + u_sq * (-768.0 + u_sq * (320.0 - 175.0 * u_sq)));
        let big_b = u_sq / 1024.0 * (256.0 + u_sq * (-128.0 + u_sq * (74.0 - 47.0 * u_sq)));
        let delta = big_b * sin_sigma * (cos_2m + big_b / 4.0 * (cos_sigma * (-1.0 + 2.0 * cos_2m * cos_2m) - big_b / 6.0 * cos_2m * (-3.0 + 4.0 * sin_sigma * sin_sigma) * (-3.0 + 4.0 * cos_2m * cos_2m)));
        distance[i] = minor * big_a * (sigma - delta);
        // α₁, clockwise from north
        azimuth[i] = (u2.cos() * lam.sin()).atan2(u1.cos() * u2.sin() - u1.sin() * u2.cos() * lam.cos()).to_degrees();
    }
    (distance, azimuth)
}
```

## Sources

- Karney (2013), J. Geod. 87, 43–55, [doi:10.1007/s00190-012-0578-z](https://doi.org/10.1007/s00190-012-0578-z)
