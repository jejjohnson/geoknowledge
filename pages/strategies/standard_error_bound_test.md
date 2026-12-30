# standard_error_bound_test

Taught in: engineering (chapter 7).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Test code that draws random numbers by checking that a statistic of its output lies within a few standard errors of the value it should have.

## What the name hides

The number of standard errors, which sets how often a correct code fails the test; three means once in a few hundred runs.
A tolerance tuned on one seed tests that seed.
And a test this loose misses small biases unless the sample is large.

## In maths

```text
pass when |m̂ − m| ≤ z · s / √n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| output | `passed` | scalar | `1` |

Settings: `z` = `4.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `within_sampling_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives within_sampling_error).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives within_sampling_error).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives within_sampling_error).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives within_sampling_error).
- `test_the_red_noise_generator`, clause `check_generator_variance`: admitted. It is in the plan selection chose.
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives within_sampling_error).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: standard error.
Integrix returns a standard error with each expectation, and no test helper uses one.

## Other notations

```tex
\rEst{\hat{m}} = \frac{1}{n} \sum_i \rIn{x_i}, \ \rEst{s}^2 = \frac{1}{n - 1} \sum_i (\rIn{x_i} - \rEst{\hat{m}})^2
\rOut{p} = [\vert \rEst{\hat{m}} - \rPar{m} \vert \leq \rPar{z} \rEst{s} / \sqrt{n}]
```

```numpy
passed = abs(draws.mean() - expected) <= 4.0 * draws.std(ddof=1) / np.sqrt(draws.size)
```

```jax
def standard_error_bound_test(draws: Float[Array, "draw"], *, expected: float, z: float = 4.0) -> Bool[Array, ""]:
    # m̂ and s, with n − 1
    mean = jnp.mean(draws)
    spread = jnp.std(draws, ddof=1)
    # pass when |m̂ − m| ≤ z s / √n
    passed = jnp.abs(mean - expected) <= z * spread / jnp.sqrt(draws.size)
    return passed
```

```rust
fn standard_error_bound_test(draws: ArrayView1<f64>, expected: f64, z: f64) -> bool {
    // m̂ and s, with n − 1
    let mean = draws.mean().unwrap();
    let spread = draws.std(1.0);
    // pass when |m̂ − m| ≤ z s / √n
    (mean - expected).abs() <= z * spread / (draws.len() as f64).sqrt()
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Geweke (2004), Getting it right: joint distribution tests of posterior simulators, Journal of the American Statistical Association 99, 799–804, [doi:10.1198/016214504000001132](https://doi.org/10.1198/016214504000001132) (tests that compare simulated means within their standard errors)
