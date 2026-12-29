# persistence_forecast

Also called: persistence.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Forecast that the field at the lead is the field today.

## What the name hides

Nothing, which is its use: it costs nothing and is hard to beat at short leads for a field that changes slowly, so any forecast is judged against it.

## In maths

```text
x̂_{t+τ} = x_t
```

## Contract

The contract `forecast_from_history`, shared with [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md), [`linear_inverse_model`](linear_inverse_model.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `history` | (time, cell) | `{value}` |
| output | `forecast` | (cell) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N` | illustrative |
| memory | `N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`mse_skill_score`](mse_skill_score.md).

## In GeoStack

Searched for and not found.
Searched: The same search as for the linear inverse model, plus "persistence"; geotoolz's hits are about Carbon Mapper's source persistence, not a forecast.

## Other notations

```tex
\rOut{\hat{\vect{x}}_{T+\tau}} = \rIn{\vect{x}_T}, \text{ the last row of } \rIn{\mat{X}}
```

```numpy
forecast = history[-1]
```

```jax
def persistence_forecast(history: Float[Array, "time cell"]) -> Float[Array, "cell"]:
    # x̂_{T+τ} = x_T
    forecast = history[-1]
    return forecast
```

```rust
fn persistence_forecast(history: ArrayView2<f64>) -> Array1<f64> {
    // x̂_{T+τ} = x_T
    history.row(history.nrows() - 1).to_owned()
}
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.

## Sources

- Murphy (1992), Climatology, Persistence, and Their Linear Combination as Standards of Reference in Skill Scores, Weather and Forecasting 7, 692–698, [doi:10.1175/1520-0434(1992)007<0692:CPATLC>2.0.CO;2](https://doi.org/10.1175/1520-0434%281992%29007%3C0692%3ACPATLC%3E2.0.CO%3B2)
