# residual_block_bootstrap

Also called: moving block bootstrap.

Taught in: maths (chapter 8).

Lives: in memory.

Sits at: evaluation solve (evaluation stack, execute tier), step mean with interval.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop around a fit: take the misfits of the fit, draw them again in runs of neighbours, add them back to the fitted values, and fit again; the spread of the fits is the error of the weights.

## What the name hides

The length of a run, which has to be longer than the misfits remember and much shorter than the record: too short and the interval is too narrow, too long and there are too few runs to draw from.
That the form of the model is taken as right, so a curve fitted as a line gets a tight interval around the wrong slope.
And that the samples must be evenly spaced, or a run of neighbours means nothing.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`ordinary_least_squares`](ordinary_least_squares.md) | `regress` | Fit the weights of a linear model by making the sum of squared misfits as small as it can be. |
| 2 | [`resample_with_replacement`](resample_with_replacement.md) | `simulation` | A new sample of the same size, drawn from the members of the sample with repeats allowed. |

## In maths

```text
β̂ = fit(X, y) by least squares; r = y − X β̂; y*_b = X β̂ + r*_b, with r*_b made of ⌈n/L⌉ runs of L neighbouring residuals starting at uniform places 0 … n − L, laid end to end and cut to n; β_b = fit(X, y*_b), b = 1 … B
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | ({sample}, feature) | `{value}` |
| input | `targets` | ({sample}) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |
| output | `draws` | (draw, feature) | `{signal}` |

Settings: `block_length` = `24`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*2*n*p**2` | illustrative |
| memory | `B*p + n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives calibrated_interval).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives calibrated_interval).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: admitted. It is in the plan selection chose.
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: unbound (no binding from the clause's nouns to its contract).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: unbound (no binding from the clause's nouns to its contract).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for "bootstrap", "block" with "resample", and "moving_block".
The only hit is the start-up of a multistep integrator in integrix, which is another use of the word.

## Other notations

```tex
\rOut{\hat{\gvect{\beta}}} = \mathrm{argmin}_{\gvect{\beta}} \Vert \rIn{\vect{y}} - \rIn{\mat{X}} \gvect{\beta} \Vert^2, \text{ and } \rEst{\vect{r}} = \rIn{\vect{y}} - \rIn{\mat{X}} \rOut{\hat{\gvect{\beta}}}
\rOut{\gvect{\beta}_b} = \mathrm{argmin}_{\gvect{\beta}} \Vert \rIn{\mat{X}} \rOut{\hat{\gvect{\beta}}} + \rEst{\vect{r}^*_b} - \rIn{\mat{X}} \gvect{\beta} \Vert^2, \text{ the runs of length } \rPar{L}
```

```numpy
starts = rng.integers(0, n - L + 1, size=n // L + 1)
resampled = np.concatenate([residual[s:s + L] for s in starts])[:n]
draw = np.linalg.lstsq(features, fitted + resampled, rcond=None)[0]
```

```jax
def residual_block_bootstrap(
    features: Float[Array, "sample feature"], targets: Float[Array, "sample"], *, block_length: int = 24, resamples: int = 1000, key: PRNGKeyArray
) -> tuple[Float[Array, "feature"], Float[Array, "draw feature"]]:
    size = targets.size
    # β̂ by least squares, and r = y − X β̂
    weights = jnp.linalg.lstsq(features, targets)[0]
    fitted = einx.dot("sample feature, feature -> sample", features, weights)
    residuals = targets - fitted
    runs = -(-size // block_length)

    def draw(subkey):
        # r*_b: ⌈n/L⌉ runs of L neighbours from uniform starts, end to end, cut to n
        starts = jax.random.randint(subkey, (runs,), 0, size - block_length + 1)
        chosen = einx.add("run, step -> (run step)", starts, jnp.arange(block_length))[:size]
        # β_b = fit(X, X β̂ + r*_b)
        return jnp.linalg.lstsq(features, fitted + residuals[chosen])[0]

    draws = jax.vmap(draw)(jax.random.split(key, resamples))
    return weights, draws
```

```rust
fn residual_block_bootstrap(
    features: ArrayView2<f64>,
    targets: ArrayView1<f64>,
    block_length: usize,
    resamples: usize,
    rng: &mut impl Rng,
) -> (Array1<f64>, Array2<f64>) {
    let size = targets.len();
    // least squares by the normal equations
    let gram = features.t().dot(&features);
    let fit = |y: &Array1<f64>| gram.solve(&features.t().dot(y)).unwrap();
    // β̂, and r = y − X β̂
    let weights = fit(&targets.to_owned());
    let fitted = features.dot(&weights);
    let residuals = &targets - &fitted;
    let mut draws = Array2::zeros((resamples, features.ncols()));
    for b in 0..resamples {
        // r*_b: runs of L neighbours from uniform starts, end to end, cut to n
        let mut resampled: Vec<f64> = Vec::with_capacity(size + block_length);
        while resampled.len() < size {
            let start = rng.gen_range(0..=size - block_length);
            resampled.extend(residuals.slice(s![start..start + block_length]).iter());
        }
        resampled.truncate(size);
        // β_b = fit(X, X β̂ + r*_b)
        draws.row_mut(b).assign(&fit(&(&fitted + &Array1::from(resampled))));
    }
    (weights, draws)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Künsch (1989), Ann. Statist. 17, 1217–1241, [doi:10.1214/aos/1176347265](https://doi.org/10.1214/aos/1176347265)
