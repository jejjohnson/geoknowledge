# pressure_from_carbon_and_acidity

Also called: pCO2 from DIC and pH, the other carbonate pair.

Taught in: chemistry biology (chapter 5).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

The pressure of carbon dioxide a solution sits in equilibrium with, from its dissolved carbon and its measured acidity: the share of the carbon still in its unreacted form, divided by the solubility.

## What the name hides

That it trusts the acidity it is given, which is the one quantity a spectrophotometer measures well and a glass electrode does not: an error of 0.01 in pH moves the pressure by about one per cent, twice the year's rise at a subtropical station.
And that the two constants are fits to measurements in sea water over a range of temperature and salinity, so outside that range the answer is an extrapolation.

## In maths

```text
pCO2 = [DIC h^2 / (h^2 + K1 h + K1 K2)] / K0
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `dissolved_carbon` | ({sample}) | `mol kg-1` |
| input | `acidity` | ({sample}) | `mol kg-1` |
| input | `solubility` | scalar | `mol kg-1 atm-1` |
| input | `first_constant` | scalar | `mol kg-1` |
| input | `second_constant` | scalar | `mol kg-1` |
| output | `partial_pressure` | ({sample}) | `atm` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `partial_pressure_in_the_water` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: a few products per sample, in closed form |
| memory | `n` | derived: one pressure per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives partial_pressure_in_the_water).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: unbound (no binding from the clause's nouns to its contract).
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: wrong answer (asked for acidity_of_the_water; it gives partial_pressure_in_the_water).
- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives partial_pressure_in_the_water).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives partial_pressure_in_the_water).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives partial_pressure_in_the_water).

## In GeoStack

Searched for and not found.
Searched: the same grep as the carbonate method above, grep -rinE "alkalinit|carbonate|dissolved_inorganic|pco2|\bdic\b" over the src/ and packages/*/src of every library cloned here: the only hits are geotoolz's SPCO2 variable contract and the CMEMS preset that reads it, which carry the pressure as a field, and pyrox-lgm's unrelated DIC.
Nothing in the stack computes a pressure from either pair, and this one is three lines of arithmetic with no solve in it, so it would sit in radiomax beside the other formulas with given coefficients rather than in a numerics library.

## Other notations

```tex
\rEst{t_n} = \rIn{h_n}^2 + \rPar{K_1} \rIn{h_n} + \rPar{K_1} \rPar{K_2}
\rOut{p_n} = \frac{\rIn{D_n} \rIn{h_n}^2}{\rEst{t_n} \rPar{k_0}}
```

```numpy
terms = acidity**2 + first_constant * acidity + first_constant * second_constant
partial_pressure = dissolved_carbon * acidity**2 / (terms * solubility)
```

```jax
def pressure_from_carbon_and_acidity(
    dissolved_carbon: Float[Array, "sample"],
    acidity: Float[Array, "sample"],
    solubility: Float[Array, ""],
    first_constant: Float[Array, ""],
    second_constant: Float[Array, ""],
) -> Float[Array, "sample"]:
    # the three carbonate forms' shares, summed: h^2 for the gas, K1 h for the
    # bicarbonate, K1 K2 for the carbonate
    terms = acidity**2 + first_constant * acidity + first_constant * second_constant
    return dissolved_carbon * acidity**2 / (terms * solubility)
```

```rust
fn pressure_from_carbon_and_acidity(
    dissolved_carbon: ArrayView1<f64>,
    acidity: ArrayView1<f64>,
    solubility: f64,
    first_constant: f64,
    second_constant: f64,
) -> Array1<f64> {
    let mut pressure = Array1::zeros(acidity.len());
    Zip::from(&mut pressure)
        .and(&dissolved_carbon)
        .and(&acidity)
        .for_each(|p, &d, &h| {
            let terms = h * h + first_constant * h + first_constant * second_constant;
            *p = d * h * h / (terms * solubility);
        });
    pressure
}
```

## Sources

- Lueker, Dickson and Keeling (2000), Ocean pCO2 calculated from dissolved inorganic carbon, alkalinity, and equations for K1 and K2, Marine Chemistry 70, 105-119, [doi:10.1016/S0304-4203(00)00022-0](https://doi.org/10.1016/S0304-4203%2800%2900022-0) (the two constants, and the comparison of the pairs that can be measured)
- Weiss (1974), Carbon dioxide in water and seawater: the solubility of a non-ideal gas, Marine Chemistry 2, 203-215, [doi:10.1016/0304-4203(74)90015-2](https://doi.org/10.1016/0304-4203%2874%2990015-2) (the solubility)
- Bates, Best, Neely, Garley, Dickson and Johnson (2012), Detecting anthropogenic carbon dioxide uptake and ocean acidification in the North Atlantic Ocean, Biogeosciences 9, 2509-2522, [doi:10.5194/bg-9-2509-2012](https://doi.org/10.5194/bg-9-2509-2012) (the record where carbon and pH are the measured pair)
