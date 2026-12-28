# kalman_smoother

Also called: Rauch–Tung–Striebel smoother, state-space Gaussian process, Markov Gaussian process.

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step closed form.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate a series at every time, gaps included, by a forward pass that corrects a forecast with each reading and a backward pass that brings in the later ones.

## What the name hides

That the series is stationary, with a covariance that decays exponentially, and that its mean, spread, time scale and noise are known; they are fitted to the readings, and the interval is only as good as the fit.
That across a gap shorter than the time scale the estimate is close to a straight line, so what it adds there is the interval.
The filter alone (the forward pass) knows only the past, so in a gap it is a forecast and not this answer.

## In maths

```text
a_k = exp(−Δ_k / τ);  m_k⁻ = a_k m_{k−1}, P_k⁻ = a_k² P_{k−1} + s² (1 − a_k²);  G_k = P_k⁻ / (P_k⁻ + σ²), m_k = m_k⁻ + G_k (y_k − μ_x − m_k⁻), P_k = G_k σ², or m_k⁻ and P_k⁻ where nothing was read;  J_k = a_{k+1} P_k / P_{k+1}⁻, μ_k = m_k + J_k (μ_{k+1} − m_{k+1}⁻), v_k = P_k + J_k² (v_{k+1} − P_{k+1}⁻); the estimate is μ_x + μ_k, μ_x the mean of the series; equal to Gaussian process regression with the kernel s² exp(−|t − t′| / τ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{coordinate}` |
| output | `mean` | ({query}) | `{value}` |
| output | `variance` | ({query}) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*(N + M)` | derived: one forward and one backward step per time, about twenty operations for a state of one number |
| memory | `6*(N + M)` | derived: the filtered, predicted and smoothed mean and variance at every time |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `florida_current_gaps_v1` | real truth | kalman_smoother | skill 0.04 (baseline), 0.00 (time_scale_ten_times_too_long); the 90% interval held 89% | `evidence/geobench/florida_current_gaps_v1.json` |
| `fast_thermistor_v1` | referee | kalman_smoother | largest gap to the exact variance 1.6e-14 (baseline), 4.5e-13 (precise_readings) | `evidence/geobench/fast_thermistor_v1.json` |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: admitted. It is in the plan selection chose.
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: unbound (no binding from the clause's nouns to its contract).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `map_methane_column`, clause `map_xch4`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `map_sla`: unbound (no binding from the clause's nouns to its contract).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives calibrated_interval).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`kalman_filter`](https://github.com/jejjohnson/gaussx/blob/d4879241d13f78cbae24fa848257c7a26a44a0d3/packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py#L261) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py`
- [`rts_smoother`](https://github.com/jejjohnson/gaussx/blob/d4879241d13f78cbae24fa848257c7a26a44a0d3/packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py#L602) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py`
- [`MaternSDE`](https://github.com/jejjohnson/gaussx/blob/d4879241d13f78cbae24fa848257c7a26a44a0d3/packages/gaussx-infer/src/gaussx_infer/_ssm/_matern.py#L19) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_matern.py`

How the code differs from this entry:
A state of any size, with the transition and noise matrices passed in; the entry's exponential kernel is MaternSDE of order 0.

## Other notations

```tex
\rEst{t_k} \in \rIn{\vect{t}} \cup \rIn{\vect{t}_*}, \text{ in order, and } \rEst{a_k} = \exp(-(\rEst{t_k} - t_{k-1}) / \rPar{\tau})
\rEst{m_k^-} = \rEst{a_k} m_{k-1}, \text{ and } \rEst{P_k^-} = \rEst{a_k}^2 P_{k-1} + \rPar{s^2} (1 - \rEst{a_k}^2)
\rEst{m_k} = \rEst{m_k^-} + \frac{\rEst{P_k^-}}{\rEst{P_k^-} + \rPar{\sigma_\varepsilon^2}} (y_k - \rPar{\mu_x} - \rEst{m_k^-}), \text{ and } \rEst{P_k} = \frac{\rEst{P_k^-} \rPar{\sigma_\varepsilon^2}}{\rEst{P_k^-} + \rPar{\sigma_\varepsilon^2}}, \text{ where } \rIn{\vect{y}} \text{ has a reading } y_k
\rEst{J_k} = a_{k+1} \rEst{P_k} / P_{k+1}^-, \text{ with } \mu_k = \rEst{m_k} + \rEst{J_k} (\mu_{k+1} - m_{k+1}^-) \text{ and } v_k = \rEst{P_k} + \rEst{J_k}^2 (v_{k+1} - P_{k+1}^-)
\rOut{\gvect{\mu}_*} = \rPar{\mu_x} + \mu_k \text{ and } \rOut{\gvect{\sigma}^2_*} = v_k \text{ at the times of } \rIn{\vect{t}_*}
```

```numpy
for k in range(times.size):
    decay = np.exp(-step[k] / time_scale)
    forecast[k], spread[k] = decay * m, decay**2 * P + variance * (1 - decay**2)
    gain = spread[k] / (spread[k] + noise) if seen[k] else 0.0
    m = filtered[k] = forecast[k] + gain * (y[k] - series_mean - forecast[k] if seen[k] else 0.0)
    P = filtered_variance[k] = gain * noise if seen[k] else spread[k]
for k in range(times.size - 2, -1, -1):
    back = np.exp(-step[k + 1] / time_scale) * filtered_variance[k] / spread[k + 1]
    mean[k] = filtered[k] + back * (mean[k + 1] - forecast[k + 1])
    var[k] = filtered_variance[k] + back**2 * (var[k + 1] - spread[k + 1])
estimate = series_mean + mean
```

```jax
def kalman_smoother(
    positions: Float[Array, "element"],
    values: Float[Array, "element"],
    queries: Float[Array, "query"],
    *,
    series_mean: float,
    variance: float,
    time_scale: float,
    noise_variance: float,
) -> tuple[Float[Array, "query"], Float[Array, "query"]]:
    # every time in order; a query is a state without a reading, after a reading there;
    # the state is the departure from the mean of the series
    times = jnp.concatenate([positions, queries])
    order = jnp.argsort(times, stable=True)
    readings = jnp.concatenate([values - series_mean, jnp.zeros_like(queries)])[order]
    seen = (order < positions.size)
    # a_k = exp(−(t_k − t_{k−1}) / τ), and 0 at the first: its prior is stationary
    steps = jnp.diff(times[order])
    decay = jnp.concatenate([jnp.zeros(1), jnp.exp(-steps / time_scale)])

    def forward(state, inputs):
        mean, spread = state
        kept, reading, read = inputs
        # m⁻ = a m, and P⁻ = a² P + s² (1 − a²)
        ahead = kept * mean
        ahead_spread = kept**2 * spread + variance * (1 - kept**2)
        # G = P⁻ / (P⁻ + σ²), and 0 where nothing was read
        gain = jnp.where(read, ahead_spread / (ahead_spread + noise_variance), 0.0)
        mean = ahead + gain * (reading - ahead)
        # P = G σ², not (1 − G) P⁻, which rounds to zero when the noise is small
        spread = jnp.where(read, gain * noise_variance, ahead_spread)
        return (mean, spread), (ahead, ahead_spread, mean, spread)

    start = (jnp.zeros(()), jnp.asarray(variance))
    last, moments = jax.lax.scan(forward, start, (decay, readings, seen))
    ahead, ahead_spread, filtered, filtered_spread = moments

    def backward(later, inputs):
        kept, next_ahead, next_spread, mean, spread = inputs
        # J_k = a_{k+1} P_k / P⁻_{k+1}
        back = kept * spread / next_spread
        mean = mean + back * (later[0] - next_ahead)
        spread = spread + back**2 * (later[1] - next_spread)
        return (mean, spread), (mean, spread)

    inputs = (decay[1:], ahead[1:], ahead_spread[1:], filtered[:-1], filtered_spread[:-1])
    _, earlier = jax.lax.scan(backward, last, inputs, reverse=True)
    smoothed = jnp.append(earlier[0], last[0])
    smoothed_spread = jnp.append(earlier[1], last[1])
    # back to the order the queries came in
    place = jnp.argsort(order)[positions.size :]
    return series_mean + smoothed[place], smoothed_spread[place]
```

```rust
fn kalman_smoother(
    positions: ArrayView1<f64>,
    values: ArrayView1<f64>,
    queries: ArrayView1<f64>,
    series_mean: f64,
    variance: f64,
    time_scale: f64,
    noise_variance: f64,
) -> (Array1<f64>, Array1<f64>) {
    // every time in order: readings first, then the queries, which read nothing
    let read = positions.len();
    let time = |i: usize| if i < read { positions[i] } else { queries[i - read] };
    let mut order: Vec<usize> = (0..read + queries.len()).collect();
    order.sort_by(|&a, &b| time(a).total_cmp(&time(b)));
    let count = order.len();
    // per time: a, m⁻, P⁻, m, P, the state a departure from the mean of the series
    let mut passed = Vec::with_capacity(count);
    let (mut mean, mut spread) = (0.0, variance);
    for k in 0..count {
        // a_k = exp(−(t_k − t_{k−1}) / τ), and 0 at the first
        let kept = if k == 0 { 0.0 } else {
            (-(time(order[k]) - time(order[k - 1])) / time_scale).exp()
        };
        let ahead = kept * mean;
        let ahead_spread = kept * kept * spread + variance * (1.0 - kept * kept);
        // G = P⁻ / (P⁻ + σ²), and 0 where nothing was read
        let (gain, reading) = if order[k] < read {
            (ahead_spread / (ahead_spread + noise_variance), values[order[k]] - series_mean)
        } else {
            (0.0, ahead)
        };
        mean = ahead + gain * (reading - ahead);
        // P = G σ², not (1 − G) P⁻, which rounds to zero when the noise is small
        spread = if order[k] < read { gain * noise_variance } else { ahead_spread };
        passed.push((kept, ahead, ahead_spread, mean, spread));
    }
    let mut estimate = Array1::zeros(queries.len());
    let mut estimate_variance = Array1::zeros(queries.len());
    for k in (0..count).rev() {
        if k + 1 < count {
            // J_k = a_{k+1} P_k / P⁻_{k+1}
            let (kept, ahead, ahead_spread, _, _) = passed[k + 1];
            let (_, _, _, filtered, filtered_spread) = passed[k];
            let back = kept * filtered_spread / ahead_spread;
            mean = filtered + back * (mean - ahead);
            spread = filtered_spread + back * back * (spread - ahead_spread);
        }
        if order[k] >= read {
            estimate[order[k] - read] = series_mean + mean;
            estimate_variance[order[k] - read] = spread;
        }
    }
    (estimate, estimate_variance)
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Rauch, Tung and Striebel (1965), AIAA J. 3, 1445–1450, [doi:10.2514/3.3166](https://doi.org/10.2514/3.3166)
- Hartikainen and Särkkä (2010), Kalman filtering and smoothing solutions to temporal Gaussian process regression models, IEEE MLSP, [doi:10.1109/MLSP.2010.5589113](https://doi.org/10.1109/MLSP.2010.5589113)
