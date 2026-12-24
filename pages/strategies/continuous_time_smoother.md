# continuous_time_smoother

Also called: Kalman–Bucy smoother, continuous-time MAP estimation.

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate a series from readings so frequent that they are treated as one unbroken signal, by stepping the equations of the estimate and its error forward and then back.

## What the name hides

That the readings must come so fast, or be so noisy, that no single one moves the estimate much; otherwise the stepping goes unstable or the interval is wrong.
That for a linear model with a known covariance the ordinary Kalman smoother is exact at any spacing and costs no more, so this is not the first choice.
It is the one to consider when the model is only written as a rate of change (nonlinear, or driven by a signal), or when a long record must be cut into blocks solved side by side.

## In maths

```text
r = σ² Δ, q = 2 s² / τ;  dm/dt = −m / τ + (P / r)(y − μ_x − m), dP/dt = −2P / τ + q − P² / r, from m = 0, P = s²;  then back from the end dμ/dt = −μ / τ + (q / P)(μ − m), dv/dt = 2 (q / P − 1 / τ) v − q; each stepped from reading to reading by Heun's rule; the estimate is μ_x + μ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| output | `mean` | ({element}) | `{value}` |
| output | `variance` | ({element}) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `prior_covariance_declared` = True, `noise` = gaussian, `near_continuous_record` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `50*N` | derived: one Heun step forward and one back per reading, each two evaluations of two rates, about fifty operations |
| memory | `4*N` | derived: the forward and the smoothed mean and variance at every reading |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `fast_thermistor_v1` | referee | continuous_time_smoother | largest gap to the exact variance 0.018 (as_one_signal), 1e+03 (precise_readings_as_one_signal), 0.15 (slow_readings_as_one_signal) | `evidence/geobench/fast_thermistor_v1.json` |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: undetermined (needs near_continuous_record, which the sentence does not declare).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: undetermined (needs near_continuous_record, which the sentence does not declare).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `map_methane_column`, clause `map_xch4`: undetermined (needs near_continuous_record, which the sentence does not declare).
- `map_sea_surface_height`, clause `map_sla`: undetermined (needs near_continuous_record, which the sentence does not declare).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives calibrated_interval).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

Searched for and not found.
Searched: gaussx, pyrox, filterax and vardax at the commits geostack pins, for: bucy, continuous time, riccati.
Every filter there steps from reading to reading with the exact transition.
Planned in jejjohnson/gaussx#983 and #984, both left open until a problem needs them.

## Other notations

```tex
\rEst{r} = \rPar{\sigma_\varepsilon^2} \rEst{\Delta}, \text{ and } \rEst{q} = 2 \rPar{s^2} / \rPar{\tau}, \text{ with } \rEst{\Delta} = t_{n+1} - t_n \text{ from } \rIn{\vect{t}}
\frac{\mathrm{d} \rEst{m}}{\mathrm{d} t} = -\frac{\rEst{m}}{\rPar{\tau}} + \frac{\rEst{P}}{\rEst{r}} (y(t) - \rPar{\mu_x} - \rEst{m}), \text{ and } \frac{\mathrm{d} \rEst{P}}{\mathrm{d} t} = -\frac{2 \rEst{P}}{\rPar{\tau}} + \rEst{q} - \frac{\rEst{P}^2}{\rEst{r}}, \text{ with } y(t) \text{ the line through } \rIn{\vect{y}}
\frac{\mathrm{d} \mu}{\mathrm{d} t} = -\frac{\mu}{\rPar{\tau}} + \frac{\rEst{q}}{\rEst{P}} (\mu - \rEst{m}), \text{ and } \frac{\mathrm{d} v}{\mathrm{d} t} = 2 (\frac{\rEst{q}}{\rEst{P}} - \frac{1}{\rPar{\tau}}) v - \rEst{q}, \text{ from the end back}
\rOut{\gvect{\mu}} = \rPar{\mu_x} + \mu(t_n), \text{ and } \rOut{\vect{v}} = v(t_n)
```

```numpy
ahead = lambda m, P, y: (-m / time_scale + P / noise_density * (y - m), -2 * P / time_scale + gain - P**2 / noise_density)
back = lambda mu, v, m, P: (-mu / time_scale + gain / P * (mu - m), 2 * (gain / P - 1 / time_scale) * v - gain)
```

```jax
def continuous_time_smoother(
    positions: Float[Array, "element"],
    values: Float[Array, "element"],
    *,
    series_mean: float,
    variance: float,
    time_scale: float,
    noise_variance: float,
) -> tuple[Float[Array, "element"], Float[Array, "element"]]:
    # r = σ² Δ, and q = 2 s² / τ
    step = positions[1] - positions[0]
    noise_density = noise_variance * step
    gain = 2 * variance / time_scale
    signal = values - series_mean

    def ahead(state, reading):
        # dm/dt = −m/τ + (P/r)(y − m), and dP/dt = −2P/τ + q − P²/r
        mean, spread = state
        pull = spread / noise_density
        mean_rate = -mean / time_scale + pull * (reading - mean)
        return jnp.stack([mean_rate, -2 * spread / time_scale + gain - pull * spread])

    def back(state, filtered):
        # dμ/dt = −μ/τ + (q/P)(μ − m), and dv/dt = 2 (q/P − 1/τ) v − q
        (mean, spread), pull = state, gain / filtered[1]
        mean_rate = -mean / time_scale + pull * (mean - filtered[0])
        return jnp.stack([mean_rate, 2 * (pull - 1 / time_scale) * spread - gain])

    def heun(rate, length):
        # x + (h/2)(f(x, y₀) + f(x + h f(x, y₀), y₁))
        def advance(state, ends):
            first = rate(state, ends[0])
            second = rate(state + length * first, ends[1])
            state = state + 0.5 * length * (first + second)
            return state, state

        return advance

    start = jnp.array([0.0, variance])
    _, later = jax.lax.scan(heun(ahead, step), start, (signal[:-1], signal[1:]))
    filtered = jnp.concatenate([start[None], later])
    ends = (filtered[1:], filtered[:-1])
    _, earlier = jax.lax.scan(heun(back, -step), filtered[-1], ends, reverse=True)
    smoothed = jnp.concatenate([earlier, filtered[-1:]])
    return series_mean + smoothed[:, 0], smoothed[:, 1]
```

```rust
fn continuous_time_smoother(
    positions: ArrayView1<f64>,
    values: ArrayView1<f64>,
    series_mean: f64,
    variance: f64,
    time_scale: f64,
    noise_variance: f64,
) -> (Array1<f64>, Array1<f64>) {
    let count = values.len();
    // r = σ² Δ, and q = 2 s² / τ
    let step = positions[1] - positions[0];
    let noise_density = noise_variance * step;
    let gain = 2.0 * variance / time_scale;
    // dm/dt = −m/τ + (P/r)(y − m), and dP/dt = −2P/τ + q − P²/r
    let ahead = |m: f64, p: f64, y: f64| {
        let pull = p / noise_density;
        (-m / time_scale + pull * (y - m), -2.0 * p / time_scale + gain - pull * p)
    };
    // dμ/dt = −μ/τ + (q/P)(μ − m), and dv/dt = 2 (q/P − 1/τ) v − q
    let back = |mu: f64, v: f64, m: f64, p: f64| {
        let pull = gain / p;
        (-mu / time_scale + pull * (mu - m), 2.0 * (pull - 1.0 / time_scale) * v - gain)
    };
    let mut filtered = vec![(0.0, variance); count];
    for n in 1..count {
        let (m, p) = filtered[n - 1];
        let (dm, dp) = ahead(m, p, values[n - 1] - series_mean);
        let (em, ep) = ahead(m + step * dm, p + step * dp, values[n] - series_mean);
        filtered[n] = (m + 0.5 * step * (dm + em), p + 0.5 * step * (dp + ep));
    }
    let (mut mu, mut v) = filtered[count - 1];
    let mut mean = Array1::from_elem(count, series_mean + mu);
    let mut spread = Array1::from_elem(count, v);
    for n in (0..count - 1).rev() {
        let (dm, dv) = back(mu, v, filtered[n + 1].0, filtered[n + 1].1);
        let (em, ev) = back(mu - step * dm, v - step * dv, filtered[n].0, filtered[n].1);
        mu -= 0.5 * step * (dm + em);
        v -= 0.5 * step * (dv + ev);
        mean[n] = series_mean + mu;
        spread[n] = v;
    }
    (mean, spread)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Kalman and Bucy (1961), J. Basic Eng. 83, 95–108, [doi:10.1115/1.3658902](https://doi.org/10.1115/1.3658902)
- Razavi, García-Fernández and Särkkä (2025), Temporal parallelisation of continuous-time maximum-a-posteriori trajectory estimation, [arXiv:2512.13319](https://arxiv.org/abs/2512.13319)
