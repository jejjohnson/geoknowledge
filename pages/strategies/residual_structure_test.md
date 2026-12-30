# residual_structure_test

Taught in: modelling (chapter 7).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Decide whether the misfit of a model looks like noise or has a pattern left in it, by testing the residuals for correlation with their neighbours and with the inputs.

## What the name hides

That passing means no pattern of the kinds that were tested for.
That noise can be correlated by nature, so the test needs the noise model the fit assumed.
With many residuals a tiny, harmless pattern is found significant.

## In maths

```text
ρ(k) = Σ_t r_t r_{t+k} / Σ_t r_t², for lags k = 1 … K (K capped at n − 1); under independence ρ(k) ≈ N(0, 1/n), so the residuals have structure when some |ρ(k)| > z_{1 − α/(2K)} / √n, the level split over the K lags (Bonferroni)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `residuals` | ({element}) | `{value}` |
| output | `structured` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `residuals_are_not_noise` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives residuals_are_not_noise).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives residuals_are_not_noise).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: admitted. It is in the plan selection chose.
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives residuals_are_not_noise).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives residuals_are_not_noise).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: autocorrelation, ljung, durbin, whiteness.
Xrops has a private lag-one autocorrelation for wavelet significance.

## Other notations

```tex
\rEst{\rho(k)} = \frac{\sum_t \rIn{r_t} \rIn{r_{t+k}}}{\sum_t \rIn{r_t}^2}, \ k = 1, \ldots, \rPar{K}
\rOut{s} = \left[ \max_k \vert \rEst{\rho(k)} \vert > z_{1 - \rPar{\alpha} / (2 \rPar{K})} / \sqrt{n} \right]
```

```numpy
rho = np.correlate(r, r, mode='full')[r.size - 1 :] / (r @ r)
```

```jax
def residual_structure_test(residuals: Float[Array, "element"], *, lags: int = 10, level: float = 0.05) -> Bool[Array, ""]:
    size = residuals.size
    # K capped at n − 1, the longest lag a record holds
    lags = min(lags, size - 1)
    # ρ(k) = Σ_t r_t r_{t+k} / Σ_t r_t², k = 1 … K
    energy = jnp.sum(residuals**2)
    rho = jnp.stack([jnp.sum(residuals[:-lag] * residuals[lag:]) for lag in range(1, lags + 1)]) / energy
    # the bound z_{1 − α/(2K)} / √n, the level split over the lags
    bound = jax.scipy.special.ndtri(1 - level / (2 * lags)) / jnp.sqrt(size)
    structured = jnp.any(jnp.abs(rho) > bound)
    return structured
```

```rust
fn residual_structure_test(residuals: ArrayView1<f64>, lags: usize, level: f64) -> bool {
    let size = residuals.len();
    // K capped at n − 1, the longest lag a record holds
    let lags = lags.min(size - 1);
    // the bound z_{1 − α/(2K)} / √n, the level split over the lags
    let bound = Normal::new(0.0, 1.0).unwrap().inverse_cdf(1.0 - level / (2.0 * lags as f64)) / (size as f64).sqrt();
    let energy = residuals.dot(&residuals);
    // ρ(k) = Σ_t r_t r_{t+k} / Σ_t r_t², k = 1 … K
    (1..=lags).any(|lag| {
        let rho = residuals.slice(s![..size - lag]).dot(&residuals.slice(s![lag..])) / energy;
        rho.abs() > bound
    })
}
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Box and Pierce (1970), Distribution of Residual Autocorrelations in Autoregressive-Integrated Moving Average Time Series Models, Journal of the American Statistical Association 65, 1509–1526, [doi:10.1080/01621459.1970.10481180](https://doi.org/10.1080/01621459.1970.10481180)
- Bartlett (1946), On the Theoretical Specification and Sampling Properties of Autocorrelated Time-Series, Journal of the Royal Statistical Society B 8, 27–41, [doi:10.2307/2983611](https://doi.org/10.2307/2983611) (tests on the autocorrelation of what is left)
