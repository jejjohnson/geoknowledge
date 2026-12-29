# nowcast_from_a_local_level

Also called: local level nowcast, structural time series nowcast.

Lives: in memory.

Verb: `assimilate`, a kind of `inversion`.
Rung: model.
Layer: domain.

Where the rate stands this month, from the readings that were out: the rate is taken to wander, a level that moves by a small shock each month and a reading that misses it by some noise, and the filter carries that level to this month, whether or not a figure for it has been published.

## What the name hides

That the two noises are set, not fitted here, and their ratio is what decides how much a late figure moves the answer.
That a revision is treated as another noisy reading of the same level, when it is a correction, so the answer leans on figures whose errors are not independent of each other.
And that the model holds no account of what anybody earns or owes: the sums the card calls a balance are outside it altogether.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`kalman_update`](kalman_update.md) | `assimilate` | Correct a forecast with a new observation, weighting each by how uncertain it is. |

## In maths

```text
ℓ_t = ℓ_{t-1} + w_t with w_t ~ N(0, q), y_t = ℓ_t + v_t with v_t ~ N(0, r), and the answer is ℓ at this month given every y that was out
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `figures` | (obs) | `%` |
| output | `value` | scalar | `%` |
| output | `spread` | scalar | `%2` |

Settings: `level_variance` = `0.01`, `reading_variance` = `0.04`.

## What it assumes as a model

It answers `card.prices_and_jobs`.

| Slot | Says |
| --- | --- |
| people kept: as | budget |
| people kept: held | left out |
| space | one box |
| time | at steps |
| edge | no edge |
| differences | ignored |
| sharing | one for all |
| leaves out | lending, price setting, spending |
| hiring: process | exchange |
| hiring: reads | the past |
| hiring: form | constant |
| hiring: enters | on the noise |
| hiring: grade | C |
| doubt in the step | one width |
| doubt in the observation | one width |
| data: sample | a series |
| data: family | bell shaped |
| data: hidden | a noisy truth |
| data: grouped by | ungrouped |
| data: given | moment |
| data: joined | the average follows |
| data: memory | the whole past |

Read by the script from what is said above: each step: with an error.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `minimum_variance_linear_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | derived: the level and its spread at each month the filter passes |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `where_does_unemployment_stand_now`, clause `fold_the_late_figures_in`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`kalman_filter`](https://github.com/jejjohnson/gaussx/blob/1b6f27e9d4afd4119b4046569e8b3050d4492e00/packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py#L261) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py`
- [`infinite_horizon_filter`](https://github.com/jejjohnson/gaussx/blob/1b6f27e9d4afd4119b4046569e8b3050d4492e00/packages/gaussx-infer/src/gaussx_infer/_ssm/_infinite_horizon_kalman.py#L81) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_infinite_horizon_kalman.py`

How the code differs from this entry:
Both are general in the transition, the observation operator and the two covariances, and hold none of this model's choice of them: here they are all scalar, the transition is one, and the wander and the reading noise are the two settings.
The steady gain this entry settles into is the fixed point of the filtering Riccati equation that infinite_horizon_filter solves once and then holds, which is the same number arrived at from the other side.
Neither knows anything of a vintage: they take the readings handed to them in order, so the picking of what was out on the day stays the two clauses before.

## Other notations

```tex
\rEst{\ell_t} = \rEst{\ell_{t-1}} + w_t, \text{ with } w_t \sim \mathcal{N}(0, \rPar{q})
\rIn{y_t} = \rEst{\ell_t} + v_t, \text{ with } v_t \sim \mathcal{N}(0, \rPar{r})
\rOut{\hat{\ell}}, \rOut{\hat{p}} = \text{the level and its variance at the last month, given every } \rIn{\vect{y}} \text{ that was out}
```

```numpy
level, spread = figures[0], reading_variance
for reading in figures[1:]:
    # the level wanders, then the reading pulls it back
    spread = spread + level_variance
    gain = spread / (spread + reading_variance)
    level = level + gain * (reading - level)
    spread = (1.0 - gain) * spread
```

```jax
def nowcast_from_a_local_level(
    figures: Float[Array, "obs"], *, level_variance: float = 0.01, reading_variance: float = 0.04
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    def month(carry, reading):
        level, spread = carry
        # the level wanders by q, then the reading of variance r pulls it back
        spread = spread + level_variance
        gain = spread / (spread + reading_variance)
        level = level + gain * (reading - level)
        return (level, (1.0 - gain) * spread), None

    start = (figures[0], jnp.asarray(reading_variance, figures.dtype))
    (level, spread), _ = jax.lax.scan(month, start, figures[1:])
    return level, spread
```

```rust
fn nowcast_from_a_local_level(
    figures: ArrayView1<f64>, level_variance: f64, reading_variance: f64,
) -> (f64, f64) {
    let (mut level, mut spread) = (figures[0], reading_variance);
    for reading in figures.iter().skip(1) {
        // the level wanders, then the reading pulls it back
        spread += level_variance;
        let gain = spread / (spread + reading_variance);
        level += gain * (reading - level);
        spread *= 1.0 - gain;
    }
    (level, spread)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `a_statistic_is_published_late_and_revised`: A figure about a month is published weeks after the month ends, on a date announced in advance, and is revised for years afterwards, so what was known about a month depends on the day you ask and only the last reading is the one histories are written from. Made by each country's statistical agency (in the United States the Bureau of Labor Statistics and the Bureau of Economic Analysis, whose release calendars are published a year ahead), in force from 1999-01-01.

## What would retire it

A record of the revisions themselves shows that the gap between the first reading and the final one runs the same way month after month, which a noise of one width cannot hold: the model then needs the revision as a term of its own rather than as more noise.

## Sources

- Harvey (1989), Forecasting, Structural Time Series Models and the Kalman Filter, Cambridge University Press, chapter 2 (the local level model, its two variances and what their ratio does)
- Durbin and Koopman (2012), Time Series Analysis by State Space Methods, 2nd ed., Oxford University Press, chapter 2 (the filter for the local level, written out)
- Giannone, Reichlin and Small (2008), Nowcasting: The real-time informational content of macroeconomic data, Journal of Monetary Economics 55(4), 665–676, [doi:10.1016/j.jmoneco.2008.05.010](https://doi.org/10.1016/j.jmoneco.2008.05.010) (reading the state of the economy from the figures published so far)

Last looked up on 2026-12-29.
