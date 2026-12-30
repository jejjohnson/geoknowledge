# mcnemar_test

Also called: McNemar's test, paired test of proportions.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Decide whether two classifiers scored on the same samples differ, from the samples where one is right and the other wrong.

## What the name hides

That the samples where both are right, or both wrong, carry no information about which is better, so a large test set with few disagreements gives a weak test.
That it compares how often each is right, not which errors they make.
And that with fewer than about 25 disagreements the chi-square form is poor and the exact binomial form is needed.

## In maths

```text
n₁₀ = #{first right, second wrong},  n₀₁ = #{first wrong, second right};  χ² = (|n₁₀ − n₀₁| − 1)² / (n₁₀ + n₀₁);  d = [χ² > χ²₁(1 − α)]
```

## Contract

The contract `test_on_paired_outcomes`, shared with [`two_proportion_z_test`](two_proportion_z_test.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first_correct` | ({sample}) | `1` |
| input | `second_correct` | ({sample}) | `1` |
| output | `decision` | scalar | `1` |

Settings: `significance` = `0.05`, `continuity_correction` = `True`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `difference_at_significance` | none |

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
| `paired_detector_comparison_v1` | referee | mcnemar_test | power 97.5%, false rejections 1.5%, over 200 studies | `evidence/geobench/paired_detector_comparison_v1.json` |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: admitted. It is in the plan selection chose.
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
Searched: The source of the libraries under references/, for "mcnemar", "paired" and "contingency"; nothing compares two classifiers.

## Other notations

```tex
\rEst{n_{10}} = \sum_{n=1}^{N} \rIn{c^{(1)}_n} (1 - \rIn{c^{(2)}_n})
\rEst{n_{01}} = \sum_{n=1}^{N} (1 - \rIn{c^{(1)}_n}) \rIn{c^{(2)}_n}
\rEst{\chi^2} = \frac{(\vert \rEst{n_{10}} - \rEst{n_{01}} \vert - 1)^2}{\rEst{n_{10}} + \rEst{n_{01}}}
\rOut{d} = [\rEst{\chi^2} > \chi^2_1(1 - \rPar{\alpha})]
```

```statsmodels
result = mcnemar(np.array([[both_right, b], [c, both_wrong]]), exact=False, correction=True)
```

```jax
def mcnemar_test(
    first_correct: Bool[Array, "sample"],
    second_correct: Bool[Array, "sample"],
    *,
    significance: float = 0.05,
) -> Bool[Array, ""]:
    # n₁₀ = ∑ₙ c⁽¹⁾ₙ (1 − c⁽²⁾ₙ), and n₀₁ the other way round
    first_only = jnp.sum(first_correct & ~second_correct)
    second_only = jnp.sum(~first_correct & second_correct)
    disagreements = first_only + second_only
    # χ² = (|n₁₀ − n₀₁| − 1)² / (n₁₀ + n₀₁); no disagreement is no evidence
    corrected = (jnp.abs(first_only - second_only) - 1.0) ** 2
    statistic = corrected / jnp.maximum(disagreements, 1)
    # χ²₁(1 − α) = Φ⁻¹(1 − α/2)², one degree of freedom
    critical = jax.scipy.special.ndtri(1 - significance / 2) ** 2
    # d = [χ² > χ²₁(1 − α)]
    decision = (disagreements > 0) & (statistic > critical)
    return decision
```

```rust
fn mcnemar_test(
    first_correct: ArrayView1<bool>,
    second_correct: ArrayView1<bool>,
    significance: f64,
) -> bool {
    // n₁₀ = ∑ₙ c⁽¹⁾ₙ (1 − c⁽²⁾ₙ), and n₀₁ the other way round
    let pairs = first_correct.iter().zip(second_correct.iter());
    let (mut first_only, mut second_only) = (0.0_f64, 0.0_f64);
    for (&first, &second) in pairs {
        if first && !second {
            first_only += 1.0;
        }
        if !first && second {
            second_only += 1.0;
        }
    }
    // no disagreement is no evidence
    if first_only + second_only == 0.0 {
        return false;
    }
    // χ² = (|n₁₀ − n₀₁| − 1)² / (n₁₀ + n₀₁)
    let statistic = ((first_only - second_only).abs() - 1.0).powi(2) / (first_only + second_only);
    // d = [χ² > χ²₁(1 − α)]
    statistic
        > ChiSquared::new(1.0)
            .unwrap()
            .inverse_cdf(1.0 - significance)
}
```

## Principles it rests on

- `paired_comparison`: Two methods scored on the same samples differ only where they disagree, so a test that treats the scores as independent wastes most of the evidence or overstates it.
- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Dietterich (1998), Neural Comput. 10(7), 1895–1923, [doi:10.1162/089976698300017197](https://doi.org/10.1162/089976698300017197)
