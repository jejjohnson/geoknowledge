# gain_beyond_spread

Also called: margin test, margin for a win, win beyond luck.

Lives: in memory.

Sits at: evaluation solve (evaluation stack, execute tier), step paired contrast.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Call a win real only when it is larger than it wobbles.
Score both methods on a few held-out parts, such as four separate years, take the gain in each, and ask that the average gain exceeds the spread between the parts.

## What the name hides

That a win can still be luck: with four separate years a copy of the rival passes about one time in fourteen.
That a fail means not shown, and not that the methods are equal: with few parts a small but real gain fails.
That the parts have to be separate tests: neighbouring squares of a map, or years that share one El Niño, wobble less than they should.
That it inherits what the score behind the gain can't see: with squared error, a blurred front still beats a sharp one in the wrong place, every time in the scoring pilot's made-up cases (docs/method_loop/scoring_pilot.md).
And that a gain as a share of the rival's error explodes where the rival is almost exactly right, so it does not suit many small parts.

## In maths

```text
b = [ḡ > k s], ḡ the mean of the gains over m held-out parts and s their standard deviation with m − 1; for independent normal parts this is Student's t = √m ḡ / s > k √m, so with m = 4 and k = 1 two equal methods pass with probability P(t₃ > 2) = 0.07
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `gains` | ({part}) | `1` |
| output | `decision` | scalar | `1` |

Settings: `spreads` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `gain_beyond_its_spread` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*m` | derived: one pass over the gains for the mean and one for the spread |
| memory | `m` | derived: the gains themselves |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `deciding_rules_v1` | referee | gain_beyond_spread | passes a copy of the rival 7% of the time (51% without), a better one 100% | `evidence/geobench/diagnostics/deciding_rules_v1.json` |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives gain_beyond_its_spread).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives gain_beyond_its_spread).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives gain_beyond_its_spread).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: admitted. It is in the plan selection chose.
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives gain_beyond_its_spread).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives gain_beyond_its_spread).

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack 15a49f3, for "beyond_spread", "margin" and "gain".
The nearest is diagnostix's diebold_mariano, which tests the errors of two forecasts case by case and needs a long run of cases, not a gain for each held-out part.
The rule is in geobench (src/geobench/scores/rules.py, beyond_spread), which is not a library.

## Other notations

```tex
\rEst{\bar{g}} = \frac{1}{m} \sum_i \rIn{g_i}, \ \rEst{s}^2 = \frac{1}{m - 1} \sum_i (\rIn{g_i} - \rEst{\bar{g}})^2
\rOut{b} = [\rEst{\bar{g}} > \rPar{k} \rEst{s}]
```

```numpy
decision = gains.mean() > spreads * gains.std(ddof=1)
```

```jax
def gain_beyond_spread(gains: Float[Array, "part"], *, spreads: float = 1.0) -> Bool[Array, ""]:
    # b = [ḡ > k s], s with m − 1
    decision = jnp.mean(gains) > spreads * jnp.std(gains, ddof=1)
    return decision
```

```rust
fn gain_beyond_spread(gains: ArrayView1<f64>, spreads: f64) -> bool {
    // b = [ḡ > k s], s with m − 1
    gains.mean().unwrap() > spreads * gains.std(1.0)
}
```

## Principles it rests on

- `paired_comparison`: Two methods scored on the same samples differ only where they disagree, so a test that treats the scores as independent wastes most of the evidence or overstates it.
- `one_copy_is_always_ahead`: Of two equally good methods scored on the same cases, one is always slightly ahead, so being ahead is evidence only when the gain is larger than it varies from one held-out part to the next.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Student (1908), The probable error of a mean, Biometrika 6, 1–25, [doi:10.1093/biomet/6.1.1](https://doi.org/10.1093/biomet/6.1.1) (the t test)
- Hamill (1999), Hypothesis Tests for Evaluating Numerical Precipitation Forecasts, Weather and Forecasting 14, 155–167, [doi:10.1175/1520-0434(1999)014<0155:HTFENP>2.0.CO;2](https://doi.org/10.1175/1520-0434%281999%29014%3C0155%3AHTFENP%3E2.0.CO%3B2) (paired tests of two forecasts, one value per independent case)
- Nadeau and Bengio (2003), Inference for the Generalization Error, Machine Learning 52, 239–281, [doi:10.1023/A:1024068626366](https://doi.org/10.1023/A%3A1024068626366) (why the spread between overlapping training sets is too small)
