# gaussian_mutual_information

Also called: linear mutual information, canonical-correlation information.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

How much two blocks of variables tell each other if together they are Gaussian: half the logarithm of the product of the blocks' covariance determinants over that of the whole.

## What the name hides

That every dependence is taken as linear, so a dependence that bends or saturates, as soil moisture's on temperature in a drought does, counts for less than it is.

## In maths

```text
I(X; Y) = ½ ln(|Σ_x| |Σ_y| / |Σ_xy,joint|), the covariances the samples' (with n − 1, which cancels), the log-determinants from Cholesky factors
```

## Contract

The contract `mutual_information_of_two_sets`, shared with [`rbig_mutual_information`](rbig_mutual_information.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({sample}, {first_feature}) | `1` |
| input | `second` | ({sample}, {second_feature}) | `1` |
| output | `information` | scalar | `nat` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `information_between_blocks` | `jointly_gaussian` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*D**2 + D**3` | derived: the D × D sample covariance of N samples and three determinants |
| memory | `N*D + D**2` | derived: the samples and their covariance |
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
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (needs jointly_gaussian = True; declared False).

## In GeoStack

**jejjohnson/gauss_flows** (GeoML), read.
- [`gaussian_mutual_information`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py#L376) in `packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py`

How the code differs from this entry:
Takes the joint covariance and the size of the first block, not the samples.

## Other notations

```tex
\rEst{\gmat{\Sigma}_x}, \rEst{\gmat{\Sigma}_y}, \rEst{\gmat{\Sigma}_{xy}} \text{ the sample covariances of } \rIn{\mat{X}}, \rIn{\mat{Y}} \text{ and } [\rIn{\mat{X}}, \rIn{\mat{Y}}]
\rOut{I(X; Y)} = \frac{1}{2} \left( \ln \vert \rEst{\gmat{\Sigma}_x} \vert + \ln \vert \rEst{\gmat{\Sigma}_y} \vert - \ln \vert \rEst{\gmat{\Sigma}_{xy}} \vert \right)
```

```numpy
information = 0.5 * (np.linalg.slogdet(np.cov(first.T))[1] + np.linalg.slogdet(np.cov(second.T))[1] - np.linalg.slogdet(np.cov(np.hstack([first, second]).T))[1])
```

```jax
def gaussian_mutual_information(first: Float[Array, "sample first_feature"], second: Float[Array, "sample second_feature"]) -> Float[Array, ""]:
    def log_determinant(block):
        # ln |Σ| = 2 Σ ln diag(L), from the Cholesky factor of the sample covariance
        anomalies = einx.subtract("n d, d -> n d", block, einx.mean("[n] d", block))
        covariance = einx.dot("n i, n j -> i j", anomalies, anomalies) / (block.shape[0] - 1)
        return 2 * jnp.sum(jnp.log(jnp.diag(jnp.linalg.cholesky(covariance))))

    joint = jnp.concatenate([first, second], axis=1)
    # I = ½ (ln |Σ_x| + ln |Σ_y| − ln |Σ_xy|)
    information = 0.5 * (log_determinant(first) + log_determinant(second) - log_determinant(joint))
    return information
```

```rust
fn gaussian_mutual_information(first: ArrayView2<f64>, second: ArrayView2<f64>) -> f64 {
    let log_determinant = |block: ArrayView2<f64>| {
        // ln |Σ| = 2 Σ ln diag(L), from the Cholesky factor of the sample covariance
        let anomalies = &block - &block.mean_axis(Axis(0)).unwrap();
        let covariance = anomalies.t().dot(&anomalies) / (block.nrows() as f64 - 1.0);
        2.0 * covariance.cholesky(UPLO::Lower).unwrap().diag().mapv(f64::ln).sum()
    };
    let joint = ndarray::concatenate![Axis(1), first, second];
    // I = ½ (ln |Σ_x| + ln |Σ_y| − ln |Σ_xy|)
    0.5 * (log_determinant(first) + log_determinant(second) - log_determinant(joint.view()))
}
```

## Principles it rests on

- `information_invariant_under_invertible_maps`: Mutual information and total correlation do not change when each variable is transformed by an invertible map of its own, so a method may Gaussianize the variables first and measure the information in the Gaussian space.

## Sources

- Cover and Thomas (2006), Elements of Information Theory, 2nd ed., Wiley
