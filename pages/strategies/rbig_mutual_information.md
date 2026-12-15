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
I(X; Y) = T(X, Y) − T(X) − T(Y), each total correlation by K steps of rotation-based iterative Gaussianization: each column to standard normal by its ranks, Φ⁻¹((r + ½) / n), then rotated onto the principal axes; a rotation leaves the joint entropy as it was, so the total correlation it removes is the marginal entropy it takes away, Σ_d (H(g_d) − H(z_d)), g the Gaussianized columns and z the rotated ones, each H from a histogram of ⌈√n⌉ equal bins; T the sum over the steps, with no stopping rule: once the data are Gaussian a further step still removes the histograms' noise, so the estimate drifts up with K, and with the axes then near-degenerate two implementations rotate differently and agree only within that noise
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
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives information_between_blocks).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives information_between_blocks).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives information_between_blocks).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_between_blocks).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives information_between_blocks).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives information_between_blocks).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives information_between_blocks).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_between_blocks).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives information_between_blocks).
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
\rEst{\mat{G}^{(k)}} = \Phi^{-1}\left( \frac{\op{rank}(\rEst{\mat{Z}^{(k-1)}}) + 1/2}{N} \right) \text{ column by column, and } \rEst{\mat{Z}^{(k)}} = \rEst{\mat{G}^{(k)}} \mat{V}^{(k)} \text{ onto its principal axes, from } \rIn{\mat{X}}, \rIn{\mat{Y}} \text{ or both}
\rEst{T(\cdot)} = \sum_{k=1}^{\rPar{K}} \sum_d \left( \rEst{H(z)}|_{\rEst{\mat{G}^{(k)}}_{:, d}} - \rEst{H(z)}|_{\rEst{\mat{Z}^{(k)}}_{:, d}} \right), \text{ and } \rOut{I(X; Y)} = \rEst{T(\cdot)}|_{[X, Y]} - \rEst{T(\cdot)}|_{X} - \rEst{T(\cdot)}|_{Y}
```

```numpy
information = total_correlation(np.hstack([first, second])) - total_correlation(first) - total_correlation(second)
```

```jax
def rbig_mutual_information(
    first: Float[Array, "sample first_feature"], second: Float[Array, "sample second_feature"], *, steps: int = 100
) -> Float[Array, ""]:
    size = first.shape[0]
    bins = int(jnp.ceil(jnp.sqrt(size)))

    def entropy(column):
        # H(z), from a histogram of ⌈√n⌉ equal bins
        low, high = jnp.min(column), jnp.max(column)
        width = (high - low) / bins
        index = jnp.clip(jnp.floor((column - low) / width).astype(int), 0, bins - 1)
        p = jnp.bincount(index, length=bins) / size
        return -jnp.sum(jnp.where(p > 0, p * jnp.log(jnp.where(p > 0, p, 1.0) / width), 0.0))

    def total_correlation(data):
        def step(z, _):
            # each column to standard normal by its ranks, Φ⁻¹((r + ½) / n)
            ranks = jnp.argsort(jnp.argsort(z, axis=0), axis=0)
            gaussian = jax.scipy.special.ndtri((ranks + 0.5) / size)
            # onto the principal axes; the marginal entropy it takes away is the total correlation removed
            _, axes = jnp.linalg.eigh(einx.dot("n i, n j -> i j", gaussian, gaussian) / size)
            rotated = gaussian @ axes
            before = jnp.sum(jax.vmap(entropy, in_axes=1)(gaussian))
            after = jnp.sum(jax.vmap(entropy, in_axes=1)(rotated))
            return rotated, before - after

        _, removed = jax.lax.scan(step, data, None, length=steps)
        return jnp.sum(removed)

    # I(X; Y) = T(X, Y) − T(X) − T(Y)
    joint = jnp.concatenate([first, second], axis=1)
    information = total_correlation(joint) - total_correlation(first) - total_correlation(second)
    return information
```

```rust
fn rbig_mutual_information(first: ArrayView2<f64>, second: ArrayView2<f64>, steps: usize) -> f64 {
    let size = first.nrows();
    let bins = (size as f64).sqrt().ceil() as usize;
    let normal = Normal::new(0.0, 1.0).unwrap();
    // H(z), from a histogram of ⌈√n⌉ equal bins
    let entropy = |column: ArrayView1<f64>| {
        let low = column.fold(f64::INFINITY, |a, &b| a.min(b));
        let high = column.fold(f64::NEG_INFINITY, |a, &b| a.max(b));
        let width = (high - low) / bins as f64;
        let mut counts = vec![0usize; bins];
        for &v in column {
            counts[(((v - low) / width).floor().max(0.0) as usize).min(bins - 1)] += 1;
        }
        counts.iter().filter(|&&c| c > 0).map(|&c| {
            let p = c as f64 / size as f64;
            -p * (p / width).ln()
        }).sum::<f64>()
    };
    let total_correlation = |data: Array2<f64>| {
        let mut z = data;
        let mut removed = 0.0;
        for _ in 0..steps {
            // each column to standard normal by its ranks, Φ⁻¹((r + ½) / n)
            let mut gaussian = Array2::zeros(z.dim());
            for d in 0..z.ncols() {
                let mut order: Vec<usize> = (0..size).collect();
                order.sort_by(|&a, &b| z[[a, d]].partial_cmp(&z[[b, d]]).unwrap());
                for (rank, &i) in order.iter().enumerate() {
                    gaussian[[i, d]] = normal.inverse_cdf((rank as f64 + 0.5) / size as f64);
                }
            }
            // onto the principal axes; the marginal entropy it takes away is the total correlation removed
            let (_, axes) = (gaussian.t().dot(&gaussian) / size as f64).eigh(UPLO::Lower).unwrap();
            z = gaussian.dot(&axes);
            let before: f64 = gaussian.columns().into_iter().map(|c| entropy(c)).sum();
            let after: f64 = z.columns().into_iter().map(|c| entropy(c)).sum();
            removed += before - after;
        }
        removed
    };
    // I(X; Y) = T(X, Y) − T(X) − T(Y)
    let joint = ndarray::concatenate![Axis(1), first, second];
    total_correlation(joint) - total_correlation(first.to_owned()) - total_correlation(second.to_owned())
}
```

## Principles it rests on

- `curse_of_dimensionality`: The samples needed to fill a space grow exponentially with its dimension, so a method that bins or counts in the joint space starves long before one that works on one dimension at a time.
- `information_invariant_under_invertible_maps`: Mutual information and total correlation do not change when each variable is transformed by an invertible map of its own, so a method may Gaussianize the variables first and measure the information in the Gaussian space.

## Sources

- Laparra et al. (2020), Information theory measures via multidimensional Gaussianization, arXiv:2010.03807
- Johnson et al. (2021), Gaussianizing the Earth: multidimensional information measures for Earth data analysis, arXiv:2010.06476
