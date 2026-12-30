# learned_scene_classifier

Taught in: scientific ml (chapter 4).

Verb: `detect`, a kind of `classification`.
Rung: model.
Layer: general.

A fitted network that says whether a field holds a signal.

## What the name hides

That its false alarm rate was set on the fields it was tested on and changes with the surface, the season and the instrument, and that its training labels were themselves a judgement.

## In maths

```text
d = [g_θ(a) > τ],  τ set on fields without a signal
```

## Contract

The contract `decision_on_a_field`, shared with [`connected_excess_test`](connected_excess_test.md), [`peak_exceedance_test`](peak_exceedance_test.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `decision` | scalar | `1` |

Settings: `false_alarm_rate` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `false_alarm_rate_at_most` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2000*P` | illustrative |
| memory | `50*P` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives false_alarm_rate_at_most).
- `detect_methane_plume`, clause `detect_plume`: undetermined (needs trained_model_available, which the sentence does not declare).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives false_alarm_rate_at_most).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives false_alarm_rate_at_most).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).

## In GeoStack

Searched for and not found.
Searched: plumax, radtrax and geotoolz at the commits above, for classes and functions named "detect" or "classif".
There is no fitted scene-level plume detector.

## Other notations

```tex
\rOut{d} = [g_{\rPar{\gvect{\theta}}}(\rIn{\vect{a}}) > \rPar{\tau}]
```

```python
decision = model(field) > threshold
```

```jax
def learned_scene_classifier(
    field: GeoArray["y x"], *, network: Callable, threshold: float
) -> Bool[Array, ""]:
    values = jnp.asarray(field.data)
    # g_θ(a), one score for the field
    score = network(values)
    # d = [g_θ(a) > τ]
    decision = score > threshold
    return decision
```

## Principles it rests on

- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.

## Sources

- Schuit et al. (2023), Automated detection and monitoring of methane super-emitters using satellite data, Atmospheric Chemistry and Physics 23, 9071–9098, [doi:10.5194/acp-23-9071-2023](https://doi.org/10.5194/acp-23-9071-2023)
