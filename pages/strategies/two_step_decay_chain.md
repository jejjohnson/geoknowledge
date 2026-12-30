# two_step_decay_chain

Also called: Bateman function, two-compartment chain, successive first-order decay.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

How much is in the second of two stores at any time, when all of it starts in the first and each store empties at a fixed share of itself per unit of time.

## What the name hides

That both shares are taken to be fixed, so nothing along either route saturates.
That the second store's rise and fall look the same whichever of the two rates is the larger, so one record of the second store alone cannot say which is which.
And that when the two rates are close the difference of the two exponentials nearly cancels, and the closed form loses digits unless the equal-rate case is used.

## In maths

```text
a(t) = A₀ k_in (e^{−k_out t} − e^{−k_in t}) / (k_in − k_out), and a(t) = A₀ k t e^{−k t} when k_in = k_out = k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `times` | (query) | `{time}` |
| output | `amount` | (query) | `{amount}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*M` | derived: two exponentials, a difference and two products at each of the M times |
| memory | `2*M` | derived: the times asked for and the amount at each of them |
| accuracy | `0.0` | derived: a closed form, exact but for rounding; the difference of the two exponentials cancels as the two rates approach each other, and the equal-rate form is used there |

## Where it is used

A step of [`gut_and_blood_model`](gut_and_blood_model.md).

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: unbound (no binding from the clause's nouns to its contract).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: unbound (no binding from the clause's nouns to its contract).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives state_after_the_steps).

## In GeoStack

Searched for and not found.
Searched: sesmax, integrix, functax, argminax, gaussx, filterax, plumax, radtrax, vardax and pyrox, for: bateman, pharmacokin, compartment, absorption.
The hits are about radiative transfer and a retrieval test; sesmax-param has a Rayleigh relaxation, which empties one store at a fixed share per unit of time, and nothing chains two in closed form.

## Other notations

```tex
\rOut{a_m} = \rPar{A_0} \frac{\rPar{k_\text{in}}}{\rPar{k_\text{in}} - \rPar{k_\text{out}}} \left( e^{-\rPar{k_\text{out}} \rIn{t_m}} - e^{-\rPar{k_\text{in}} \rIn{t_m}} \right)
\rOut{a_m} = \rPar{A_0} \rPar{k_\text{in}} \rIn{t_m} e^{-\rPar{k_\text{in}} \rIn{t_m}}, \text{ when } \rPar{k_\text{in}} = \rPar{k_\text{out}}
```

```numpy
spread = abs(rate_in - rate_out) * times
share = np.where(spread == 0.0, 1.0, -np.expm1(-np.where(spread == 0.0, 1.0, spread)) / np.where(spread == 0.0, 1.0, spread))
amount = start * rate_in * times * np.exp(-min(rate_in, rate_out) * times) * share
```

```jax
def two_step_decay_chain(
    times: Float[Array, "query"], *, rate_in: float, rate_out: float, start: float
) -> Float[Array, "query"]:
    # the difference of two exponentials cancels when the rates are close, so the
    # slower of the two is factored out and only its difference is left in the gap:
    # a(t) = A₀ k_in t e^{−k_slow t} (1 − e^{−|g| t}) / (|g| t), for either sign of g
    slower = jnp.minimum(rate_in, rate_out)
    spread = jnp.abs(rate_in - rate_out) * times
    # (1 − e^{−x}) / x is 1 at x = 0; the guarded x keeps the gradient finite there
    safe = jnp.where(spread == 0.0, 1.0, spread)
    share = jnp.where(spread == 0.0, 1.0, -jnp.expm1(-safe) / safe)
    amount = start * rate_in * times * jnp.exp(-slower * times) * share
    return amount
```

```rust
fn two_step_decay_chain(times: ArrayView1<f64>, rate_in: f64, rate_out: f64, start: f64) -> Array1<f64> {
    let slower = rate_in.min(rate_out);
    let gap = (rate_in - rate_out).abs();
    times.mapv(|t| {
        // a(t) = A₀ k_in t e^{−k_slow t} (1 − e^{−|g| t}) / (|g| t), whose last factor
        // is 1 at |g| t = 0: the slower exponential is factored out, so nothing
        // cancels and nothing overflows, whichever rate is the larger
        let spread = gap * t;
        let share = if spread == 0.0 { 1.0 } else { -(-spread).exp_m1() / spread };
        start * rate_in * t * (-slower * t).exp() * share
    })
}
```

## Principles it rests on

- `first_order_rate`: A substance leaving a well-mixed store by one route leaves at a rate proportional to how much is there, so the same share of it goes in every unit of time and the amount falls by a constant factor, until something along the route saturates and the rate stops rising with the amount.
- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.

## Sources

- Bateman (1910), The solution of a system of differential equations occurring in the theory of radio-active transformations, Proceedings of the Cambridge Philosophical Society 15, 423–427
- Garrett (1994), The Bateman function revisited: a critical reevaluation of the quantitative expressions to characterize concentrations in the one compartment body model as a function of time with first-order invasion and first-order elimination, Journal of Pharmacokinetics and Biopharmaceutics 22, [doi:10.1007/BF02353538](https://doi.org/10.1007/BF02353538)
