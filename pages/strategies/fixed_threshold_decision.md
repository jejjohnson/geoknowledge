# fixed_threshold_decision

Also called: act above one half, probability threshold.

Taught in: scientific ml (chapter 20).

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

Act wherever the probability of the event is above one half.

## What the name hides

That one half is the expected-loss threshold only when a false alarm and a miss cost the same: with a miss ten times as costly the threshold is one in eleven.
And that there are two actions and two states; a third level of warning has no single threshold.

## In maths

```text
a = 1 if p(event | y) > 1/2, else 0, the event the second of the two states
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `probability` | ({element}, {state}) | `1` |
| output | `action` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_expected_loss` | `losses_symmetric` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `decide_heat_warnings`, clause `choose_heat_warnings`: wrong answer (needs losses_symmetric = True; declared False).
- `decide_which_detections_to_notify`, clause `choose_notifications`: wrong answer (needs losses_symmetric = True; declared False).
- `how_much_training_this_week`, clause `choose_the_week_load`: wrong answer (asked for most_within_a_limit; it gives least_expected_loss).
- `stay_home_so_the_beds_suffice`, clause `plan_the_days_at_home`: wrong answer (asked for least_total_cost; it gives least_expected_loss).
- `whether_to_empty_the_town`, clause `decide_whether_the_town_stays_empty`: wrong answer (needs losses_symmetric = True; declared False).
- `which_dose_stays_in_the_safe_range`, clause `choose_the_dose`: wrong answer (asked for least_total_cost; it gives least_expected_loss).
- `which_oven_setting_avoids_a_burnt_crust`, clause `choose_the_oven_setting`: wrong answer (asked for most_within_a_limit; it gives least_expected_loss).

## In GeoStack

Searched for and not found.
Searched: The same search as the threshold mask (exceeds_reference): the capability indexes for "exceed", "above" and "threshold"; nothing compares a probability with a level and returns an action, and gaussx's cost_expectation gives the expected cost of one prediction, not a threshold.

## Other notations

```tex
\rOut{a_i} = [\rIn{p_i(s)}|_{s = \text{event}} > 1/2]
```

```numpy
action = probability[:, 1] > 0.5
```

```jax
def fixed_threshold_decision(probability: Float[Array, "element state"]) -> Bool[Array, "element"]:
    # a_i = [p_i(event) > ½], the event the second state
    action = probability[:, 1] > 0.5
    return action
```

```rust
fn fixed_threshold_decision(probability: ArrayView2<f64>) -> Array1<bool> {
    // a_i = [p_i(event) > ½], the event the second state
    probability.column(1).mapv(|p| p > 0.5)
}
```

## Sources

- Murphy (1977), The Value of Climatological, Categorical and Probabilistic Forecasts in the Cost-Loss Ratio Situation, Monthly Weather Review 105, 803–816, [doi:10.1175/1520-0493(1977)105<0803:TVOCCA>2.0.CO;2](https://doi.org/10.1175/1520-0493%281977%29105%3C0803%3ATVOCCA%3E2.0.CO%3B2) (the threshold follows from the ratio of cost to loss)
