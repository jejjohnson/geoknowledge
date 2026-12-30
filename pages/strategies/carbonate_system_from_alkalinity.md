# carbonate_system_from_alkalinity

Also called: CO2SYS, carbonate speciation, pH from DIC and alkalinity.

Taught in: chemistry biology (chapter 5).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

The acidity of a carbonate solution and the pressure of carbon dioxide it holds, from the carbon dissolved in it and the alkalinity that balances it: the charge balance and the two carbonate equilibria, solved together.

## What the name hides

That alkalinity is not the carbonate's alone.
In sea water borate carries about a twentieth of it, and its share depends on the acidity being solved for, so it cannot be taken off beforehand: treat the total as the carbonate's and the answer is a pH of 8.29 and a carbon dioxide pressure of 211 microatmospheres where the water really holds 8.11 and 343.
That the sulfate, fluoride, phosphate and silicate terms of a real titration are left out, so this is the carbonate and borate system and not the whole of it.
And that the constants are fits to water of a given temperature and salinity, which carry about a hundredth of a pH unit of their own.
Where what is left to the carbonate would be more than two charges per carbon, which a carbonate system cannot hold, there is no answer rather than a wrong one: the quadratic has no positive root, and the method returns no number and says so in its precondition.

## In maths

```text
solve for h: A = C k1 h / D + 2 C k1 k2 / D + B kb / (kb + h) + kw / h - h, with D = h^2 + k1 h + k1 k2; then p = C h^2 / (D k0). Each step takes the borate and water terms at the acidity of the step before and solves the quadratic the carbonate alone leaves, which halves the error every step or so
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `dissolved_carbon` | ({sample}) | `mol kg-1` |
| input | `alkalinity` | ({sample}) | `mol kg-1` |
| input | `borate` | ({sample}) | `mol kg-1` |
| input | `solubility` | scalar | `mol kg-1 atm-1` |
| input | `first_constant` | scalar | `mol kg-1` |
| input | `second_constant` | scalar | `mol kg-1` |
| input | `borate_constant` | scalar | `mol kg-1` |
| input | `water_constant` | scalar | `mol2 kg-2` |
| output | `acidity` | ({sample}) | `mol kg-1` |
| output | `partial_pressure` | ({sample}) | `atm` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `acidity_of_the_water` | `alkalinity_within_the_carbonate_system` = True |
| `point_value` | `partial_pressure_in_the_water` | `alkalinity_within_the_carbonate_system` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | derived: twenty passes over the samples, each a handful of operations |
| memory | `n` | derived: one acidity per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `what_pressure_of_carbon_the_water_holds`: admitted. It is in the plan selection chose.
- `how_much_more_acid_has_this_water_become`, clause `how_acid_the_water_is`: admitted. It is in the plan selection chose.
- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives acidity_of_the_water, partial_pressure_in_the_water).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives acidity_of_the_water, partial_pressure_in_the_water).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives acidity_of_the_water, partial_pressure_in_the_water).

## In GeoStack

Searched for and not found.
Searched: grep -rinE "alkalinit|carbonate|dissolved_inorganic|pco2|\bdic\b" over the src/ and packages/*/src of every library cloned here returns three things, none of them this method: geotoolz's variable contract for SPCO2, the surface pressure of carbon dioxide (packages/geotoolz-contracts/src/geocontracts/_src/variable.py, line 830, at c2ca966846b84e0a30381f86acc6c410f0058d99), which names and checks the field; the CMEMS biogeochemistry preset that reads such fields from a store (packages/geotoolz-products/src/geoproducts/cmems/_src/presets/bgc.py, same commit); and pyrox-lgm's DIC, which is the deviance information criterion and has nothing to do with dissolved carbon.
Carrying the answer is not computing it: no library in the stack solves the speciation.

## Other notations

```tex
\rIn{A_n} = \frac{\rIn{C_n} \rPar{k_1} \rOut{h_n}}{\rEst{D_n}} + \frac{2 \rIn{C_n} \rPar{k_1} \rPar{k_2}}{\rEst{D_n}} + \frac{\rIn{B_n} \rPar{k_B}}{\rPar{k_B} + \rOut{h_n}} + \frac{\rPar{k_w}}{\rOut{h_n}} - \rOut{h_n}
\rEst{D_n} = \rOut{h_n}^2 + \rPar{k_1} \rOut{h_n} + \rPar{k_1} \rPar{k_2} \text{ so } \rOut{p_n} = \frac{\rIn{C_n} \rOut{h_n}^2}{\rEst{D_n} \rPar{k_0}}
```

```numpy
acidity = np.full_like(dissolved_carbon, 1.0e-8)
for _ in range(20):
    # what the carbonate is left to balance, at the acidity of the step before
    carbonate = (
        alkalinity
        - borate * borate_constant / (borate_constant + acidity)
        - water_constant / acidity
        + acidity
    )
    # a carbonate system cannot hold more than two charges per carbon: above that
    # the quadratic has no positive root at all, and the answer is no answer
    inside = carbonate < 2.0 * dissolved_carbon
    linear = first_constant * (carbonate - dissolved_carbon)
    constant = first_constant * second_constant * (carbonate - 2.0 * dissolved_carbon)
    safe = np.where(inside, linear**2 - 4.0 * carbonate * constant, 1.0)
    root = (-linear + np.sqrt(safe)) / (2.0 * carbonate)
    acidity = np.where(inside, root, np.nan)
terms = acidity**2 + first_constant * acidity + first_constant * second_constant
partial_pressure = dissolved_carbon * acidity**2 / (terms * solubility)
```

```jax
def carbonate_system_from_alkalinity(
    dissolved_carbon: Float[Array, "sample"],
    alkalinity: Float[Array, "sample"],
    borate: Float[Array, "sample"],
    solubility: Float[Array, ""],
    first_constant: Float[Array, ""],
    second_constant: Float[Array, ""],
    borate_constant: Float[Array, ""],
    water_constant: Float[Array, ""],
) -> tuple[Float[Array, "sample"], Float[Array, "sample"]]:
    def step(_, acidity):
        # the borate and water terms at the acidity of the step before
        carbonate = (
            alkalinity
            - borate * borate_constant / (borate_constant + acidity)
            - water_constant / acidity
            + acidity
        )
        # a carbonate system cannot hold more than two charges per carbon: above
        # that the quadratic has no positive root, so the answer is no answer, and
        # the discriminant is guarded twice over to keep the gradient finite
        inside = carbonate < 2.0 * dissolved_carbon
        linear = first_constant * (carbonate - dissolved_carbon)
        constant = first_constant * second_constant * (carbonate - 2.0 * dissolved_carbon)
        safe = jnp.where(inside, linear**2 - 4.0 * carbonate * constant, 1.0)
        root = (-linear + jnp.sqrt(safe)) / (2.0 * carbonate)
        return jnp.where(inside, root, jnp.nan)

    acidity = jax.lax.fori_loop(0, 20, step, jnp.full_like(dissolved_carbon, 1e-8))
    terms = acidity**2 + first_constant * acidity + first_constant * second_constant
    return acidity, dissolved_carbon * acidity**2 / (terms * solubility)
```

```rust
fn carbonate_system_from_alkalinity(
    dissolved_carbon: ArrayView1<f64>,
    alkalinity: ArrayView1<f64>,
    borate: ArrayView1<f64>,
    solubility: f64,
    first_constant: f64,
    second_constant: f64,
    borate_constant: f64,
    water_constant: f64,
) -> (Array1<f64>, Array1<f64>) {
    let mut acidity = Array1::from_elem(dissolved_carbon.len(), 1.0e-8);
    for _ in 0..20 {
        Zip::from(&mut acidity)
            .and(&dissolved_carbon)
            .and(&alkalinity)
            .and(&borate)
            .for_each(|h, &c, &a, &b| {
                // the borate and water terms at the acidity of the step before
                let carbonate = a - b * borate_constant / (borate_constant + *h)
                    - water_constant / *h
                    + *h;
                let linear = first_constant * (carbonate - c);
                let constant = first_constant * second_constant * (carbonate - 2.0 * c);
                // no positive root above two charges per carbon: no answer there
                *h = if carbonate < 2.0 * c {
                    (-linear + (linear * linear - 4.0 * carbonate * constant).sqrt())
                        / (2.0 * carbonate)
                } else {
                    f64::NAN
                };
            });
    }
    let terms = acidity.mapv(|h| {
        h * h + first_constant * h + first_constant * second_constant
    });
    let pressure = &dissolved_carbon.to_owned() * &acidity.mapv(|h| h * h) / &(&terms * solubility);
    (acidity, pressure)
}
```

## Sources

- Lueker, Dickson and Keeling (2000), Ocean pCO2 calculated from dissolved inorganic carbon, alkalinity, and equations for K1 and K2, Marine Chemistry 70, 105-119, [doi:10.1016/S0304-4203(00)00022-0](https://doi.org/10.1016/S0304-4203%2800%2900022-0) (the two carbonate constants, and that this is how a pressure is computed from the pair)
- Weiss (1974), Carbon dioxide in water and seawater: the solubility of a non-ideal gas, Marine Chemistry 2, 203-215, [doi:10.1016/0304-4203(74)90015-2](https://doi.org/10.1016/0304-4203%2874%2990015-2) (the solubility that turns a concentration into a pressure)
- Dickson (1990), Thermodynamics of the dissociation of boric acid in synthetic seawater, Deep-Sea Research A 37, 755-766, [doi:10.1016/0198-0149(90)90004-F](https://doi.org/10.1016/0198-0149%2890%2990004-F) (the borate constant, and how much of sea water's alkalinity borate carries)
