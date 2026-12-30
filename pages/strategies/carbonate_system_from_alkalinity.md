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
That the obvious shortcut, taking the borate and water terms at the acidity of the step before and solving the quadratic the carbonate alone leaves, is a fixed point that oscillates wherever hydroxide carries much of the alkalinity: in dilute water at 150 micromoles of alkalinity per 100 of carbon it swings between pH 8.88 and pH 8.04 for ever, where the balance holds at 8.60, which is why the bracket is halved instead.
And that a bracketed root has no gradient of its own: a derivative in the carbon or the alkalinity comes from the balance itself, by the implicit function theorem, which the caller writes in one line.

## In maths

```text
solve for h: A = C k1 h / D + 2 C k1 k2 / D + B kb / (kb + h) + kw / h - h, with D = h^2 + k1 h + k1 k2; then p = C h^2 / (D k0). The left side falls with h over the whole range, so the root is found by halving a bracket from pH 2 to pH 12 in the logarithm, fifty times, which leaves it to a ten-billionth of a pH unit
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
| `point_value` | `acidity_of_the_water` | none |
| `point_value` | `partial_pressure_in_the_water` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `50*n` | derived: fifty halvings over the samples, each a handful of operations |
| memory | `n` | derived: one acidity per sample |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_acid_the_water_is`: admitted. It is in the plan selection chose.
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
\rEst{r_n} = \frac{\rIn{C_n} \rPar{k_1} \rOut{h_n}}{\rEst{D_n}} + \frac{2 \rIn{C_n} \rPar{k_1} \rPar{k_2}}{\rEst{D_n}} + \frac{\rIn{B_n} \rPar{k_B}}{\rPar{k_B} + \rOut{h_n}} + \frac{\rPar{k_w}}{\rOut{h_n}} - \rOut{h_n} - \rIn{A_n} \text{ so } \rEst{r_n} = 0
\rEst{D_n} = \rOut{h_n}^2 + \rPar{k_1} \rOut{h_n} + \rPar{k_1} \rPar{k_2} \text{ so } \rOut{p_n} = \frac{\rIn{C_n} \rOut{h_n}^2}{\rEst{D_n} \rPar{k_0}}
```

```numpy
def residual(acidity):
    # what the charge balance is out by at this acidity: carbonate, borate and
    # hydroxide on one side, the acid itself and the alkalinity on the other
    terms = acidity**2 + first_constant * acidity + first_constant * second_constant
    carbonate = dissolved_carbon * first_constant * acidity / terms
    twice = 2.0 * dissolved_carbon * first_constant * second_constant / terms
    return (
        carbonate
        + twice
        + borate * borate_constant / (borate_constant + acidity)
        + water_constant / acidity
        - acidity
        - alkalinity
    )

# the balance falls with acidity over the whole range, so the root is found by
# halving a bracket from pH 2 to pH 12 in the logarithm; water the bracket does
# not hold is answered with nothing rather than with a number
low = np.full_like(dissolved_carbon, 1.0e-12)
high = np.full_like(dissolved_carbon, 1.0e-2)
bracketed = residual(low) * residual(high) < 0.0
for _ in range(50):
    middle = np.sqrt(low * high)
    above = residual(middle) > 0.0
    low = np.where(above, middle, low)
    high = np.where(above, high, middle)
acidity = np.where(bracketed, np.sqrt(low * high), np.nan)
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
    def residual(acidity):
        # what the charge balance is out by at this acidity
        terms = (
            acidity**2 + first_constant * acidity + first_constant * second_constant
        )
        carbonate = dissolved_carbon * first_constant * acidity / terms
        twice = 2.0 * dissolved_carbon * first_constant * second_constant / terms
        return (
            carbonate
            + twice
            + borate * borate_constant / (borate_constant + acidity)
            + water_constant / acidity
            - acidity
            - alkalinity
        )

    def step(_, bracket):
        low, high = bracket
        middle = jnp.sqrt(low * high)
        above = residual(middle) > 0.0
        return jnp.where(above, middle, low), jnp.where(above, high, middle)

    # the balance falls with acidity, so halving a bracket from pH 2 to pH 12 in
    # the logarithm converges for every input; water the bracket does not hold is
    # answered with nothing rather than with a number
    low = jnp.full_like(dissolved_carbon, 1.0e-12)
    high = jnp.full_like(dissolved_carbon, 1.0e-2)
    bracketed = residual(low) * residual(high) < 0.0
    low, high = jax.lax.fori_loop(0, 50, step, (low, high))
    acidity = jnp.where(bracketed, jnp.sqrt(low * high), jnp.nan)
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
    // what the charge balance is out by at this acidity
    let residual = |h: f64, c: f64, a: f64, b: f64| {
        let terms = h * h + first_constant * h + first_constant * second_constant;
        c * first_constant * h / terms
            + 2.0 * c * first_constant * second_constant / terms
            + b * borate_constant / (borate_constant + h)
            + water_constant / h
            - h
            - a
    };
    let mut acidity = Array1::zeros(dissolved_carbon.len());
    Zip::from(&mut acidity)
        .and(&dissolved_carbon)
        .and(&alkalinity)
        .and(&borate)
        .for_each(|h, &c, &a, &b| {
            // a bracket from pH 2 to pH 12, halved fifty times in the logarithm
            let (mut low, mut high) = (1.0e-12, 1.0e-2);
            if residual(low, c, a, b) * residual(high, c, a, b) >= 0.0 {
                *h = f64::NAN;
                return;
            }
            for _ in 0..50 {
                let middle = (low * high).sqrt();
                if residual(middle, c, a, b) > 0.0 {
                    low = middle;
                } else {
                    high = middle;
                }
            }
            *h = (low * high).sqrt();
        });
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
