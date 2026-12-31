# gas_transfer_with_the_wind

Also called: air-sea CO2 flux, piston velocity, bulk flux formula.

Taught in: chemistry biology (chapter 4).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The carbon dioxide crossing the sea surface, from the pressure difference across it and the wind: a transfer velocity that goes as the square of the wind speed, times the solubility, times the difference.

## What the name hides

That the coefficient in front of the square is calibrated, to the ocean's uptake of bomb radiocarbon with one particular wind product, so it belongs with winds averaged the same way: the square of an average wind is not the average of the square, and using a monthly mean wind in place of the mean of the squares understates the transfer by a fifth or more.
That bubbles, surfactants, rain and a sea state that does not follow the wind are all inside that one coefficient.
And that the Schmidt number here is carbon dioxide's in sea water, so another gas needs its own.

## In maths

```text
k = 0.251 U^2 (Sc/660)^(-1/2) in cm per hour, with Sc = 2116.8 - 136.25 T + 4.7353 T^2 - 0.092307 T^3 + 0.0007555 T^4; F = k rho k0 (p_air - p_water), positive into the sea
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `wind_speed` | ({sample}) | `m s-1` |
| input | `temperature` | ({sample}) | `degC` |
| input | `water_pressure` | ({sample}) | `atm` |
| input | `air_pressure` | ({sample}) | `atm` |
| input | `solubility` | scalar | `mol kg-1 atm-1` |
| input | `density` | scalar | `kg m-3` |
| output | `flux` | ({sample}) | `mol m-2 s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `carbon_crossing_the_surface` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a polynomial and a product per sample |
| memory | `n` | derived: one flux per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives carbon_crossing_the_surface).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives carbon_crossing_the_surface).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives carbon_crossing_the_surface).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives carbon_crossing_the_surface).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives carbon_crossing_the_surface).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: admitted. It is in the plan selection chose.
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_crossing_the_surface).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives carbon_crossing_the_surface).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives carbon_crossing_the_surface).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives carbon_crossing_the_surface).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives carbon_crossing_the_surface).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives carbon_crossing_the_surface).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives carbon_crossing_the_surface).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives carbon_crossing_the_surface).

## In GeoStack

Searched for and not found.
Searched: grep -rinE "schmidt|gas_transfer|piston_velocity|wanninkhof" over the same sources returns one hit, and it is a different Schmidt: functax's Schmidt semi-normalised Legendre functions (src/functax/_src/basis/_legendre.py, the normalisation of a basis, not the ratio of viscosity to diffusivity). radiomax owns the empirical formulas with given coefficients that are applied pixel by pixel, which is exactly this method's shape, and it has nothing for air-sea exchange: over its src/ at 213db296a860c7ffb3329ecef3e22a9262190e9a, grep -rinE "transfer_velocity|piston" and even grep -rilE "flux" return no file at all.
If this method is ever written in the stack, radiomax is where it goes.

## Other notations

```tex
\rEst{S_n} = 2116.8 - 136.25 \rIn{T_n} + 4.7353 \rIn{T_n}^2 - 0.092307 \rIn{T_n}^3 + 0.0007555 \rIn{T_n}^4
\rEst{k_n} = \frac{0.251 \rIn{U_n}^2}{3.6 \times 10^{5}} \left( \frac{\rEst{S_n}}{660} \right)^{-1/2} \text{ so } \rOut{F_n} = \rEst{k_n} \rPar{\rho} \rPar{k_0} \left( \rIn{q_n} - \rIn{p_n} \right)
```

```numpy
schmidt = (
    2116.8
    - 136.25 * temperature
    + 4.7353 * temperature**2
    - 0.092307 * temperature**3
    + 0.0007555 * temperature**4
)
# 0.251 cm/h per (m/s)^2, in metres a second
transfer = 0.251 * wind_speed**2 / 3.6e5 * (schmidt / 660.0) ** -0.5
flux = transfer * density * solubility * (air_pressure - water_pressure)
```

```jax
def gas_transfer_with_the_wind(
    wind_speed: Float[Array, "sample"],
    temperature: Float[Array, "sample"],
    water_pressure: Float[Array, "sample"],
    air_pressure: Float[Array, "sample"],
    solubility: Float[Array, ""],
    density: Float[Array, ""],
) -> Float[Array, "sample"]:
    # the Schmidt number of carbon dioxide in sea water (Wanninkhof 2014, Table 1)
    schmidt = (
        2116.8
        - 136.25 * temperature
        + 4.7353 * temperature**2
        - 0.092307 * temperature**3
        + 0.0007555 * temperature**4
    )
    # 0.251 cm/h per (m/s)^2, in metres a second
    transfer = 0.251 * wind_speed**2 / 3.6e5 * (schmidt / 660.0) ** -0.5
    return transfer * density * solubility * (air_pressure - water_pressure)
```

```rust
fn gas_transfer_with_the_wind(
    wind_speed: ArrayView1<f64>,
    temperature: ArrayView1<f64>,
    water_pressure: ArrayView1<f64>,
    air_pressure: ArrayView1<f64>,
    solubility: f64,
    density: f64,
) -> Array1<f64> {
    let schmidt = temperature.mapv(|t| {
        2116.8 - 136.25 * t + 4.7353 * t * t - 0.092307 * t.powi(3) + 0.0007555 * t.powi(4)
    });
    let mut flux = Array1::zeros(wind_speed.len());
    Zip::from(&mut flux)
        .and(&wind_speed)
        .and(&schmidt)
        .and(&water_pressure)
        .and(&air_pressure)
        .for_each(|f, &u, &sc, &p, &q| {
            // 0.251 cm/h per (m/s)^2, in metres a second
            let transfer = 0.251 * u * u / 3.6e5 * (sc / 660.0).powf(-0.5);
            *f = transfer * density * solubility * (q - p);
        });
    flux
}
```

## Sources

- Wanninkhof (2014), Relationship between wind speed and gas exchange over the ocean revisited, Limnology and Oceanography: Methods 12, 351-362, [doi:10.4319/lom.2014.12.351](https://doi.org/10.4319/lom.2014.12.351) (the coefficient 0.251, the Schmidt number polynomial, and what the coefficient was calibrated against)
- Weiss (1974), Carbon dioxide in water and seawater: the solubility of a non-ideal gas, Marine Chemistry 2, 203-215, [doi:10.1016/0304-4203(74)90015-2](https://doi.org/10.1016/0304-4203%2874%2990015-2) (the solubility the flux is scaled by)
