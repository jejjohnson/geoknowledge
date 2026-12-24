# rbig_mutual_information

Also called: RBIG mutual information.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

How much two blocks of variables tell each other, as the total correlation of all of them less that of each block, each measured by Gaussianizing in many small rotations and marginal steps.

## What the name hides

The number of steps and the marginal estimator, which set the bias for a short record.
That the samples are taken as independent: days of one summer are not, so the record is shorter than it looks.
That three Gaussianizations are fitted, one for the whole and one for each block.

## In maths

```text
I(X; Y) = T(X, Y) − T(X) − T(Y), each total correlation by rbig_total_correlation: steps of marginal Gaussianization by ranks and a rotation onto the principal axes, T = Σ_k (ΔI_k − ΔI₀)₊ with ΔI₀ the reduction one step finds in Gaussian noise of the same size, stopping once P steps in a row add nothing, a constant feature left out; the three estimates draw their own keys
```

## Contract

The contract `mutual_information_of_two_sets`, shared with [`gaussian_mutual_information`](gaussian_mutual_information.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({sample}, {first_feature}) | `1` |
| input | `second` | ({sample}, {second_feature}) | `1` |
| output | `information` | scalar | `nat` |

Settings: `steps` = `100`, `marginal` = `histogram`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `information_between_blocks` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*K*(20*N*D + N*D**2 + D**3)` | derived: three Gaussianizations of K steps, each step a marginal Gaussianization of every one of D variables over N samples and a rotation |
| memory | `N*D + D**2` | derived: the samples and one rotation at a time |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives information_between_blocks).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_between_blocks).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives information_between_blocks).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives information_between_blocks).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives information_between_blocks).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives information_between_blocks).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_between_blocks).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives information_between_blocks).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives information_between_blocks).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives information_between_blocks).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_between_blocks).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives information_between_blocks).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives information_between_blocks).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives information_between_blocks).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives information_between_blocks).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives information_between_blocks).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives information_between_blocks).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives information_between_blocks).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives information_between_blocks).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives information_between_blocks).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives information_between_blocks).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gauss_flows** (GeoML), read.
- [`fit_rbig`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/init/rbig.py#L197) in `packages/gauss-flows-models/src/gauss_flows_models/_src/init/rbig.py`
- [`mutual_information`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py#L126) in `packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py`

How the code differs from this entry:
mutual_information takes three trained flows and estimates H(X) + H(Y) − H(X, Y) by Monte Carlo, not by the total correlations the RBIG steps remove; fit_rbig fits each flow in closed form.

## Other notations

```tex
\rEst{T(\cdot)} \text{ by rbig\_total\_correlation, at most } \rPar{K} \text{ steps, stopping after } \rPar{P} \text{ that add nothing}
\rOut{I(X; Y)} = \rEst{T(\cdot)}|_{[\rIn{\mat{X}}, \rIn{\mat{Y}}]} - \rEst{T(\cdot)}|_{\rIn{\mat{X}}} - \rEst{T(\cdot)}|_{\rIn{\mat{Y}}}
```

```numpy
information = total_correlation(np.hstack([first, second])) - total_correlation(first) - total_correlation(second)
```

```jax
def rbig_mutual_information(
    first: Float[Array, "sample first_feature"],
    second: Float[Array, "sample second_feature"],
    *,
    steps: int = 100,
    patience: int = 10,
    key: PRNGKeyArray,
) -> Float[Array, ""]:
    joint_key, first_key, second_key = jax.random.split(key, 3)
    # I(X; Y) = T(X, Y) − T(X) − T(Y), each by rbig_total_correlation below
    joint = jnp.concatenate([first, second], axis=1)
    together = rbig_total_correlation(joint, steps=steps, patience=patience, key=joint_key)
    apart = rbig_total_correlation(first, steps=steps, patience=patience, key=first_key) + rbig_total_correlation(
        second, steps=steps, patience=patience, key=second_key
    )
    information = together - apart
    return information


def rbig_total_correlation(
    samples: Float[Array, "sample feature"],
    *,
    steps: int = 100,
    patience: int = 10,
    floor_draws: int = 10,
    key: PRNGKeyArray,
) -> Float[Array, ""]:
    # a constant feature shares nothing and has no marginal to compare, so it is left
    # out; which features vary depends on the data, so this runs outside jit
    varying = einx.std("[sample] feature", samples) > 0
    samples = samples[:, varying]
    count = samples.shape[0]
    bins = round(count**0.5)

    tie_key, noise_key = jax.random.split(key)
    # ties broken at random, one draw per sample and feature, so they make no
    # dependence between features
    tie_breaks = jax.random.uniform(tie_key, samples.shape)

    def rank(column, breaks):
        order = jnp.lexsort((breaks, column))
        return jnp.argsort(order) + 1

    def gaussianize(values):
        # Ψ: the standard normal quantile of each feature's rank
        ranks = jax.vmap(rank, (1, 1), 1)(values, tie_breaks)
        return jax.scipy.stats.norm.ppf(ranks / (count + 1))

    def divergence(column):
        # D_KL(p̂ ‖ 𝒩(0, 1)) = ½ log 2π + ½ 𝔼[y²] − Ĥ, Ĥ from a histogram with its width
        counts, edges = jnp.histogram(column, bins)
        share = counts / count
        safe = jnp.where(share > 0, share, 1.0)
        entropy = -jnp.sum(share * jnp.log(safe)) + jnp.log(edges[1] - edges[0])
        return 0.5 * jnp.log(2 * jnp.pi) + 0.5 * jnp.mean(column**2) - entropy

    def step(latent):
        # y⁽ᵏ⁾ = R⁽ᵏ⁾ᵀ z⁽ᵏ⁻¹⁾, R⁽ᵏ⁾ the eigenvectors of the covariance
        covariance = einx.dot("sample a, sample b -> a b", latent, latent) / (count - 1)
        _, rotation = jnp.linalg.eigh(covariance)
        rotated = einx.dot("sample a, a b -> sample b", latent, rotation)
        # ΔI_k = Σ_d D_KL(p̂(y_d⁽ᵏ⁾) ‖ 𝒩(0, 1)) − Σ_d D_KL(p̂(z_d⁽ᵏ⁻¹⁾) ‖ 𝒩(0, 1)): what
        # the marginals keep of their own (ties, say) is not removed by the rotation
        after = jnp.sum(jax.vmap(divergence, 1)(rotated))
        before = jnp.sum(jax.vmap(divergence, 1)(latent))
        removed = after - before
        # and z⁽ᵏ⁾ = Ψ(y⁽ᵏ⁾)
        return removed, gaussianize(rotated)

    # ΔI₀: one step on Gaussian noise of the same size, the estimate's noise floor,
    # averaged over a few draws since one draw's floor moves the sum
    def noise_step(subkey):
        removed, _ = step(gaussianize(jax.random.normal(subkey, samples.shape)))
        return removed

    floor = jnp.mean(jax.lax.map(noise_step, jax.random.split(noise_key, floor_draws)))

    def keep_going(state):
        _, _, quiet, taken = state
        return jnp.logical_and(quiet < patience, taken < steps)

    def advance(state):
        latent, total, quiet, taken = state
        removed, latent = step(latent)
        # T = Σ_k (ΔI_k − ΔI₀)₊, counting the steps in a row that add nothing
        excess = removed - floor
        quiet = jnp.where(excess > 0, 0, quiet + 1)
        return latent, total + jnp.maximum(excess, 0.0), quiet, taken + 1

    start = (gaussianize(samples), jnp.zeros((), samples.dtype), 0, 0)
    _, information, _, _ = jax.lax.while_loop(keep_going, advance, start)
    return information
```

```rust
fn rbig_mutual_information(first: ArrayView2<f64>, second: ArrayView2<f64>, steps: usize, patience: usize, seed: u64) -> f64 {
    // I(X; Y) = T(X, Y) − T(X) − T(Y), each by rbig_total_correlation below
    let joint = ndarray::concatenate![Axis(1), first, second];
    let together = rbig_total_correlation(joint.view(), steps, patience, 10, seed);
    let apart = rbig_total_correlation(first, steps, patience, 10, seed + 1) + rbig_total_correlation(second, steps, patience, 10, seed + 2);
    together - apart
}

fn rbig_total_correlation(
    samples: ArrayView2<f64>,
    steps: usize,
    patience: usize,
    floor_draws: usize,
    seed: u64,
) -> f64 {
    // a constant feature shares nothing and has no marginal to compare: leave it out
    let varying: Vec<usize> = (0..samples.ncols())
        .filter(|&d| samples.column(d).std(0.0) > 0.0)
        .collect();
    let samples = samples.select(Axis(1), &varying);
    let (count, features) = samples.dim();
    let bins = (count as f64).sqrt().round() as usize;
    let normal = Normal::new(0.0, 1.0).unwrap();
    // ties broken at random, one draw per sample and feature, so they make no
    // dependence between features
    let mut rng = StdRng::seed_from_u64(seed);
    let tie_breaks = Array2::from_shape_simple_fn((count, features), || rng.gen_range(0.0..1.0));
    // Ψ: the standard normal quantile of each feature's rank
    let gaussianize = |values: &Array2<f64>| {
        let mut out = Array2::<f64>::zeros(values.dim());
        for d in 0..features {
            let mut order: Vec<usize> = (0..count).collect();
            order.sort_by(|&a, &b| {
                (values[[a, d]], tie_breaks[[a, d]])
                    .partial_cmp(&(values[[b, d]], tie_breaks[[b, d]]))
                    .unwrap()
            });
            for (rank, &n) in order.iter().enumerate() {
                out[[n, d]] = normal.inverse_cdf((rank + 1) as f64 / (count + 1) as f64);
            }
        }
        out
    };
    // D_KL(p̂ ‖ 𝒩(0, 1)) = ½ log 2π + ½ 𝔼[y²] − Ĥ, Ĥ from a histogram with its width
    let divergence = |column: ArrayView1<f64>| {
        let lowest = column.fold(f64::INFINITY, |m, &v| m.min(v));
        let highest = column.fold(f64::NEG_INFINITY, |m, &v| m.max(v));
        let width = (highest - lowest) / bins as f64;
        let mut counts = vec![0.0; bins];
        for &value in column {
            counts[(((value - lowest) / width) as usize).min(bins - 1)] += 1.0;
        }
        let entropy: f64 = counts
            .iter()
            .filter(|&&k| k > 0.0)
            .map(|&k| {
                let p = k / count as f64;
                -p * p.ln()
            })
            .sum::<f64>()
            + width.ln();
        0.5 * (2.0 * std::f64::consts::PI).ln() + 0.5 * column.mapv(|v| v * v).mean().unwrap()
            - entropy
    };
    // y⁽ᵏ⁾ = R⁽ᵏ⁾ᵀ z⁽ᵏ⁻¹⁾, z⁽ᵏ⁾ = Ψ(y⁽ᵏ⁾), and
    // ΔI_k = Σ_d D_KL(p̂(y_d⁽ᵏ⁾) ‖ 𝒩(0, 1)) − Σ_d D_KL(p̂(z_d⁽ᵏ⁻¹⁾) ‖ 𝒩(0, 1))
    let step = |latent: &Array2<f64>| {
        let covariance = latent.t().dot(latent) / (count as f64 - 1.0);
        let (_, rotation) = covariance.eigh(UPLO::Lower).unwrap();
        let rotated = latent.dot(&rotation);
        // minus what the marginals kept of their own before the rotation (ties, say)
        let after: f64 = rotated
            .columns()
            .into_iter()
            .map(|column| divergence(column))
            .sum();
        let before: f64 = latent
            .columns()
            .into_iter()
            .map(|column| divergence(column))
            .sum();
        let removed = after - before;
        (removed, gaussianize(&rotated))
    };
    // ΔI₀: one step on Gaussian noise of the same size, the estimate's noise floor,
    // averaged over a few draws since one draw's floor moves the sum
    let floor = (0..floor_draws)
        .map(|_| {
            let noise =
                Array2::from_shape_simple_fn((count, features), || StandardNormal.sample(&mut rng));
            step(&gaussianize(&noise)).0
        })
        .sum::<f64>()
        / floor_draws as f64;
    // T = Σ_k (ΔI_k − ΔI₀)₊, until P steps in a row add nothing
    let (mut latent, mut total, mut quiet) = (gaussianize(&samples), 0.0, 0);
    for _ in 0..steps {
        let (removed, next) = step(&latent);
        latent = next;
        let excess = removed - floor;
        quiet = if excess > 0.0 { 0 } else { quiet + 1 };
        total += excess.max(0.0);
        if quiet == patience {
            break;
        }
    }
    total
}
```

## Principles it rests on

- `curse_of_dimensionality`: The samples needed to fill a space grow exponentially with its dimension, so a method that bins or counts in the joint space starves long before one that works on one dimension at a time.
- `information_invariant_under_invertible_maps`: Mutual information and total correlation do not change when each variable is transformed by an invertible map of its own, so a method may Gaussianize the variables first and measure the information in the Gaussian space.

## Sources

- Laparra et al. (2020), Information theory measures via multidimensional Gaussianization, [arXiv:2010.03807](https://arxiv.org/abs/2010.03807)
- Johnson et al. (2021), Gaussianizing the Earth: multidimensional information measures for Earth data analysis, [arXiv:2010.06476](https://arxiv.org/abs/2010.06476)
