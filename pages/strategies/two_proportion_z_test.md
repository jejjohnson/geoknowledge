# two_proportion_z_test

Also called: difference of proportions test.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Decide whether two groups succeed at different rates, from the share of successes in each.

## What the name hides

That the two groups are independent samples.
Scored on the same samples, the two shares are correlated, and the test's variance is wrong: it treats agreement between the two as if it were evidence about each.

## In maths

```text
p̂ᵢ = (1/N) Σₙ c⁽ⁱ⁾ₙ;  p̂ = (p̂₁ + p̂₂)/2;  z = (p̂₁ − p̂₂) / √(p̂ (1 − p̂) 2/N);  d = [|z| > Φ⁻¹(1 − α/2)]
```

## Contract

The contract `test_on_paired_outcomes`, shared with [`mcnemar_test`](mcnemar_test.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first_correct` | ({sample}) | `1` |
| input | `second_correct` | ({sample}) | `1` |
| output | `decision` | scalar | `1` |

Settings: `significance` = `0.05`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `difference_at_significance` | `paired_samples` = False |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `paired_detector_comparison_v1` | referee | two_proportion_z_test | power 69.0%, false rejections 0.0%, over 200 studies | `evidence/geobench/paired_detector_comparison_v1.json` |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (needs paired_samples = False; declared True).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives difference_at_significance).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives difference_at_significance).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives difference_at_significance).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives difference_at_significance).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives difference_at_significance).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "proportion" and "ztest"; nothing.

## Other notations

```tex
\rEst{\hat{p}_1} = \frac{1}{N} \sum_{n=1}^{N} \rIn{c^{(1)}_n}
\rEst{\hat{p}_2} = \frac{1}{N} \sum_{n=1}^{N} \rIn{c^{(2)}_n}
\rEst{\hat{p}} = \frac{\rEst{\hat{p}_1} + \rEst{\hat{p}_2}}{2}
\rEst{z} = \frac{\rEst{\hat{p}_1} - \rEst{\hat{p}_2}}{\sqrt{\rEst{\hat{p}} (1 - \rEst{\hat{p}}) (2 / N)}}
\rOut{d} = [\vert \rEst{z} \vert > \Phi^{-1}(1 - \rPar{\alpha} / 2)]
```

```statsmodels
z, p_value = proportions_ztest([first_correct.sum(), second_correct.sum()], [n, n])
```

```jax
def two_proportion_z_test(
    first_correct: Bool[Array, "sample"],
    second_correct: Bool[Array, "sample"],
    *,
    significance: float = 0.05,
) -> Bool[Array, ""]:
    num_samples = first_correct.size
    # p̂ᵢ = (1/N) ∑ₙ c⁽ⁱ⁾ₙ
    first_share = jnp.mean(first_correct)
    second_share = jnp.mean(second_correct)
    # p̂ = (p̂₁ + p̂₂) / 2, the two groups being the same size
    pooled = (first_share + second_share) / 2
    # √(p̂ (1 − p̂) 2/N); zero when both are always right or always wrong
    standard_error = jnp.sqrt(pooled * (1 - pooled) * 2 / num_samples)
    safe_error = jnp.where(standard_error > 0, standard_error, 1.0)
    # z = (p̂₁ − p̂₂) / √(p̂ (1 − p̂) 2/N)
    statistic = (first_share - second_share) / safe_error
    # d = [|z| > Φ⁻¹(1 − α/2)]
    critical = jax.scipy.special.ndtri(1 - significance / 2)
    decision = (standard_error > 0) & (jnp.abs(statistic) > critical)
    return decision
```

```rust
fn two_proportion_z_test(
    first_correct: ArrayView1<bool>,
    second_correct: ArrayView1<bool>,
    significance: f64,
) -> bool {
    let num_samples = first_correct.len() as f64;
    // p̂ᵢ = (1/N) ∑ₙ c⁽ⁱ⁾ₙ
    let first_share = first_correct.iter().filter(|&&right| right).count() as f64 / num_samples;
    let second_share = second_correct.iter().filter(|&&right| right).count() as f64 / num_samples;
    // p̂ = (p̂₁ + p̂₂) / 2, the two groups being the same size
    let pooled = (first_share + second_share) / 2.0;
    // √(p̂ (1 − p̂) 2/N); zero when both are always right or always wrong
    let standard_error = (pooled * (1.0 - pooled) * 2.0 / num_samples).sqrt();
    if standard_error == 0.0 {
        return false;
    }
    // d = [|z| > Φ⁻¹(1 − α/2)]
    let statistic = (first_share - second_share) / standard_error;
    statistic.abs()
        > Normal::new(0.0, 1.0)
            .unwrap()
            .inverse_cdf(1.0 - significance / 2.0)
}
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Dietterich (1998), Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms, Neural Computation 10, 1895–1923, [doi:10.1162/089976698300017197](https://doi.org/10.1162/089976698300017197) (the test, and why it should not be used on the same samples)
