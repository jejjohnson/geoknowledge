# epidemic_ensemble_forecast

Also called: SIR ensemble filter, model–filter forecast of an epidemic.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

Run many copies of the epidemic model, each with its own rates, pull them towards every new reading, and let them run on from the last one.

## What the name hides

That the copies start from guesses about the rates, which decide the forecast until the record has turned upwards.
That the rates are taken to stay as they are after the last reading, so a holiday, a new strain or people keeping apart is not forecast.
That the model's one well-mixed population is the city.
And that it returns the mean of the copies here; their spread is the error bar, and it is too narrow if it is not widened.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`susceptible_infected_recovered_model`](susceptible_infected_recovered_model.md) | `forecast` | Three boxes of people, those who can still catch it, those who have it and those who had it, and how fast people move from each box to the next. |
| 2 | [`runge_kutta_step`](runge_kutta_step.md) | `forecast` | Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step. |
| 3 | [`ensemble_adjustment_update`](ensemble_adjustment_update.md) | `assimilate` | Correct an ensemble of model runs with one new reading: move and squeeze their predictions of it, then move everything else that varies with those predictions. |

## In maths

```text
member e: zₑ = (sₑ, iₑ, βₑ, γₑ); between readings (sₑ, iₑ) steps by di/dt = βₑ sₑ iₑ − γₑ iₑ and ds/dt = −βₑ sₑ iₑ; at a reading y_t, the anomalies widened by λ, z ← the ensemble adjustment update with hₑ = iₑ, cut back to z ≥ 0 and sₑ + iₑ ≤ 1; after the last, τ steps more, and x̂ = (1/M) Σₑ iₑ
```

## Contract

The contract `forecast_from_history`, shared with [`linear_inverse_model`](linear_inverse_model.md), [`persistence_forecast`](persistence_forecast.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `history` | (time, cell) | `{value}` |
| output | `forecast` | (cell) | `{value}` |

Settings: `members` = `200`, `inflation` = `1.02`.

## What it assumes as a model

It answers `card.epidemic`.

| Slot | Says |
| --- | --- |
| people kept: as | budget |
| people kept: held | by construction |
| space | one box |
| time | at steps |
| edge | closed |
| differences | ignored |
| sharing | one for all |
| infection: process | meeting |
| infection: law | contagion needs both |
| infection: reads | own element |
| infection: form | constant |
| infection: enters | added term |
| infection: grade | C |
| recovery: process | decay |
| recovery: reads | own element |
| recovery: form | constant |
| recovery: enters | added term |
| recovery: grade | C |
| doubt in the observation | one width |
| doubt in the start | one width |
| doubt in the parameters | one width |
| data: sample | a series |
| data: family | bell shaped |
| data: hidden | a noisy truth |
| data: grouped by | ungrouped |
| data: given | nothing given |
| data: memory | one step |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*(32*(T + H) + 24*T)` | derived: each of M members takes T + H steps of four stages, 8 operations each with the combination, and T corrections of its 4 numbers at 6 operations |
| memory | `4*M` | derived: the two shares and two rates of each member; a reading is dropped once used |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The same search as for the model. filterax has the correction and integrix the step; nothing joins them for an epidemic.

## Other notations

```tex
\rEst{\mat{Z}} \leftarrow \op{update}(\op{widen}(\rEst{f}(\rEst{\mat{Z}}), \rPar{\lambda}), \rIn{\vect{x}_t}), \text{ for each } t \le T
\rOut{\hat{\vect{x}}_{T+\tau}} = \frac{1}{M} \sum_{e=1}^{M} i_e, \text{ with } i_e \text{ from } \rEst{f}^{\rPar{\tau}}(\rEst{\mat{Z}})
```

```numpy
for reading in history[:, 0]: members = update(inflate(step(members)), reading)
```

```jax
def epidemic_ensemble_forecast(
    history: Float[Array, "time cell"],
    *,
    members: Float[Array, "member state"],
    lead: int,
    noise_variance: float,
    inflation: float = 1.02,
) -> Float[Array, "cell"]:
    def advance(member: Float[Array, "state"]) -> Float[Array, "state"]:
        # one step of (s, i) with this member's own β and γ
        rates = member[2:]
        tendency = partial(susceptible_infected_recovered_model, beta=rates[0], gamma=rates[1])
        return jnp.concatenate([runge_kutta_step(member[:2], tendency=tendency, step=1.0), rates])

    def assimilate(ensemble, reading):
        ensemble = jax.vmap(advance)(ensemble)
        # the variance widened by λ about the mean, so the anomalies by √λ
        mean = einx.mean("[member] state", ensemble)
        anomaly = einx.subtract("member state, state -> member state", ensemble, mean)
        ensemble = einx.add("state, member state -> member state", mean, jnp.sqrt(inflation) * anomaly)
        ensemble = ensemble_adjustment_update(ensemble, ensemble[:, 1], reading, noise_variance=noise_variance)
        # shares and rates are never negative, and s + i is never more than everybody
        ensemble = jnp.maximum(ensemble, 0.0)
        infected = jnp.minimum(ensemble[:, 1], 1.0)
        susceptible = jnp.minimum(ensemble[:, 0], 1.0 - infected)
        return ensemble.at[:, :2].set(jnp.stack([susceptible, infected], axis=1)), None

    ensemble, _ = jax.lax.scan(assimilate, members, history[:, 0])
    for _ in range(lead):
        ensemble = jax.vmap(advance)(ensemble)
    # x̂ = (1/M) Σₑ iₑ
    forecast = einx.mean("[member] cell", ensemble[:, 1:2])
    return forecast
```

```rust
fn epidemic_ensemble_forecast(
    history: ArrayView2<f64>,
    mut members: Array2<f64>,
    lead: usize,
    noise_variance: f64,
    inflation: f64,
) -> Array1<f64> {
    // one step of (s, i) of every member, with its own β and γ
    let advance = |ensemble: &mut Array2<f64>| {
        for mut member in ensemble.rows_mut() {
            let (beta, gamma) = (member[2], member[3]);
            let tendency = |x: ArrayView1<f64>| susceptible_infected_recovered_model(x, beta, gamma);
            let next = runge_kutta_step(member.slice(s![..2]), tendency, 1.0);
            member.slice_mut(s![..2]).assign(&next);
        }
    };
    for reading in history.column(0) {
        advance(&mut members);
        // the variance widened by λ about the mean, so the anomalies by √λ
        let mean = members.mean_axis(Axis(0)).unwrap();
        members = &mean + &((&members - &mean) * inflation.sqrt());
        let updated = ensemble_adjustment_update(members.view(), members.column(1), *reading, noise_variance);
        // shares and rates are never negative, and s + i is never more than everybody
        members = updated.mapv(|z| z.max(0.0));
        for mut member in members.rows_mut() {
            member[1] = member[1].min(1.0);
            member[0] = member[0].min(1.0 - member[1]);
        }
    }
    for _ in 0..lead {
        advance(&mut members);
    }
    // x̂ = (1/M) Σₑ iₑ
    array![members.column(1).mean().unwrap()]
}
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.
- `under_dispersion`: An ensemble that leaves out sources of error spreads less than its error, so intervals read from it are too narrow.
- `people_react_to_what_they_see`: People change what they do when they learn of a danger or are told a forecast, so a rate fitted before they knew does not hold after.

## What would retire it

On real weekly records it has not seen, it forecasts the coming weeks no better than saying they will be like this week.

## Sources

- Shaman and Karspeck (2012), Forecasting seasonal outbreaks of influenza, PNAS 109, 20425–20430, [doi:10.1073/pnas.1208772109](https://doi.org/10.1073/pnas.1208772109) (with people becoming susceptible again and humidity changing the rate, both left out here)
