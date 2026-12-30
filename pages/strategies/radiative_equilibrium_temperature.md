# radiative_equilibrium_temperature

Taught in: physics (chapter 12).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

The temperature a body settles at when all it does with the light it takes in is glow: the absorbed power per square metre of surface set equal to the Stefan-Boltzmann law, solved for temperature.

## What the name hides

That the body does nothing else with the heat.
It has nothing in the way of the heat leaving, so a planet with an atmosphere is warmer than this; it is a black body, so a grey one is warmer; it is the same temperature all over, so a body with a hot side and a cold side glows more than this for the same average and settles cooler; and it is in balance, so a body still warming up is cooler.

## In maths

```text
T = (S (1 - a) / (4 sigma))^(1/4), where S is the light arriving per square metre facing the source, a the share reflected, and the four is the ratio of a sphere's surface to the disc it shows; sigma = 5.670374419e-8 W m-2 K-4
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `irradiance` | scalar | `W m-2` |
| input | `reflected_share` | scalar | `1` |
| output | `temperature` | scalar | `K` |

Settings: `area_ratio` = `4.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `temperature_of_a_black_body` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | illustrative |
| memory | `1` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives temperature_of_a_black_body).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: wrong answer (asked for partial_pressure_in_the_water; it gives temperature_of_a_black_body).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives temperature_of_a_black_body).
- `how_warm_would_the_planet_be_without_its_air`, clause `temperature_of_a_planet_without_its_air`: admitted. It is in the plan selection chose.
- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: wrong answer (asked for residual_below_tolerance; it gives temperature_of_a_black_body).
- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives temperature_of_a_black_body).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives temperature_of_a_black_body).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives temperature_of_a_black_body).

## In GeoStack

Searched for and not found.
Searched: grep -rinE "stefan|boltzmann|equilibrium.temperature|albedo" over the src/ of radiomax, radtrax, geophysix and diagnostix: 54 hits, not one of them this.
The Boltzmann ones are k inside Planck's law (radiomax/src/radiomax/_src/thermal/planck.py, line 46, at 213db296a860c7ffb3329ecef3e22a9262190e9a) and the albedo ones are a surface's reflectance, Lambertian or Ross-Li (radtrax/src/radtrax/surface/lambertian.py, line 67, and radiomax/src/radiomax/_src/retrievals/kernels.py, line 48). "stefan" on its own returns nothing at all across radiomax, radtrax, geophysix, diagnostix, gridax and sesmax, so the Stefan-Boltzmann constant is in no library of the stack: geophysix, which owns the constants, has h, c and k and not sigma.
The nearest written thing is radiomax's `brightness_temperature` (src/radiomax/_src/thermal/brightness.py, line 23, read), which inverts Planck's law at one wavenumber; this entry inverts the integral of it over every wavenumber, with the sphere-to-disc four in front.

## Other notations

```tex
\rOut{T_e} = \left( \rIn{S} (1 - \rIn{a}) / (\rPar{g} \rCon{\sigma}) \right)^{1/4}
```

```numpy
temperature = (irradiance * (1.0 - reflected_share) / (4.0 * 5.670374419e-8)) ** 0.25
```

```jax
def radiative_equilibrium_temperature(
    irradiance: Float[Array, ""], reflected_share: Float[Array, ""], *, area_ratio: float = 4.0
) -> Float[Array, ""]:
    # T = (S (1 - a) / (g σ))^(1/4), σ the Stefan-Boltzmann constant
    absorbed = irradiance * (1.0 - reflected_share) / area_ratio
    return (absorbed / 5.670374419e-8) ** 0.25
```

```rust
fn radiative_equilibrium_temperature(irradiance: f64, reflected_share: f64, area_ratio: f64) -> f64 {
    // T = (S (1 - a) / (g σ))^(1/4), σ the Stefan-Boltzmann constant
    (irradiance * (1.0 - reflected_share) / (area_ratio * 5.670_374_419e-8)).powf(0.25)
}
```

## Sources

- Trenberth, Fasullo and Kiehl (2009), Earth's Global Energy Budget, Bulletin of the American Meteorological Society 90, 311-324, [doi:10.1175/2008BAMS2634.1](https://doi.org/10.1175/2008BAMS2634.1) (the sunlight in, the share reflected and the heat out, each measured)
- Pierrehumbert (2010), Principles of Planetary Climate, Cambridge University Press, chapter 3 (the balance, and what an atmosphere does to it)
