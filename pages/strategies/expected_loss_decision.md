# expected_loss_decision

Taught in: scientific ml (chapter 20).

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

Choose the action whose loss, averaged over what might be true, is smallest.

## What the name hides

The table of losses, which someone has to write down and which decides everything: with a missed event ten times as costly as a false alarm, the right threshold on a probability is one in eleven, not one half.
And that the probabilities are calibrated.

## In maths

```text
a* = argmin_a Σ_s L(a, s) p(s | y), case by case, the lower-numbered action on a tie
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `probability` | ({element}, {state}) | `1` |
| input | `loss` | ({action}, {state}) | `{cost}` |
| output | `action` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_expected_loss` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `decide_heat_warnings`, clause `choose_heat_warnings`: admitted. It is in the plan selection chose.
- `decide_which_detections_to_notify`, clause `choose_notifications`: admitted. It is in the plan selection chose.
- `how_much_training_this_week`, clause `choose_the_week_load`: wrong answer (asked for most_within_a_limit; it gives least_expected_loss).
- `stay_home_so_the_beds_suffice`, clause `plan_the_days_at_home`: wrong answer (asked for least_total_cost; it gives least_expected_loss).
- `whether_to_empty_the_town`, clause `decide_whether_the_town_stays_empty`: admitted. It is in the plan selection chose.
- `which_dose_stays_in_the_safe_range`, clause `choose_the_dose`: wrong answer (asked for least_total_cost; it gives least_expected_loss).
- `which_oven_setting_avoids_a_burnt_crust`, clause `choose_the_oven_setting`: wrong answer (asked for most_within_a_limit; it gives least_expected_loss).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`cost_expectation`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py#L366) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py`

How the code differs from this entry:
It gives the expected cost of one prediction under an uncertain state; choosing among actions is left to the caller.

## Other notations

```tex
\rEst{R_i(a)} = \sum_s \rIn{L(a, s)} \rIn{p_i(s)}, \text{ and } \rOut{a^*_i} = \mathrm{argmin}_a \rEst{R_i(a)}
```

```numpy
action = np.argmin(probability @ loss.T, axis=1)
```

```jax
def expected_loss_decision(probability: Float[Array, "element state"], loss: Float[Array, "action state"]) -> Int[Array, "element"]:
    # R_i(a) = Σ_s L(a, s) p_i(s)
    risk = einx.dot("element state, action state -> element action", probability, loss)
    # a*_i = argmin_a R_i(a), the lower-numbered action on a tie
    action = jnp.argmin(risk, axis=1)
    return action
```

```rust
fn expected_loss_decision(probability: ArrayView2<f64>, loss: ArrayView2<f64>) -> Array1<usize> {
    // R_i(a) = Σ_s L(a, s) p_i(s)
    let risk = probability.dot(&loss.t());
    // a*_i = argmin_a R_i(a), the lower-numbered action on a tie
    Array1::from_shape_fn(risk.nrows(), |i| {
        (0..risk.ncols()).fold(0, |best, a| if risk[[i, a]] < risk[[i, best]] { a } else { best })
    })
}
```

## Sources

- Berger (1985), Statistical Decision Theory and Bayesian Analysis, Springer, [doi:10.1007/978-1-4757-4286-2](https://doi.org/10.1007/978-1-4757-4286-2)
- Murphy (1977), The Value of Climatological, Categorical and Probabilistic Forecasts in the Cost-Loss Ratio Situation, Monthly Weather Review 105, 803–816, [doi:10.1175/1520-0493(1977)105<0803:TVOCCA>2.0.CO;2](https://doi.org/10.1175/1520-0493%281977%29105%3C0803%3ATVOCCA%3E2.0.CO%3B2) (the case of a cost and a loss)
