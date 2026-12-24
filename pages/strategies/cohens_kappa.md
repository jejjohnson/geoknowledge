# cohens_kappa

Also called: kappa, Cohen's kappa.

Sits at: evaluation metric (evaluation stack, spec tier), step skill score.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

How far two raters agree beyond what they would by chance, given how often each uses each label, with an interval from resampling the scenes.

## What the name hides

That chance agreement is set by each rater's own label shares, so when one label dominates a small disagreement gives a low kappa.
That it treats every pixel alike: two masks that differ by one pixel on every edge score as poorly as two that miss a plume.
Resampling has to be by scene, not by pixel, because pixels of one scene are not independent.

## In maths

```text
s⁽ᵇ⁾ = κ⁽ᵇ⁾ = (p_o⁽ᵇ⁾ − p_e⁽ᵇ⁾) / (1 − p_e⁽ᵇ⁾),  p_e⁽ᵇ⁾ = Σ_k p_{1k}⁽ᵇ⁾ p_{2k}⁽ᵇ⁾, over B resamples of the scenes
```

## Contract

The contract `agreement_of_two_labellings`, shared with [`percent_agreement`](percent_agreement.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({sample}) | `1` |
| input | `second` | ({sample}) | `1` |
| output | `agreement` | (draw) | `1` |

Settings: `resample_by` = `scene`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `agreement_beyond_chance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*n` | illustrative |
| memory | `n + B` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives agreement_beyond_chance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives agreement_beyond_chance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives agreement_beyond_chance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: admitted. It is in the plan selection chose.
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives agreement_beyond_chance).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives agreement_beyond_chance).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives agreement_beyond_chance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives agreement_beyond_chance).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "kappa", "cohen" and "agreement".
The only kappas are parameters of a multi-output GP kernel in pyrox.

## Other notations

```tex
\rEst{\mathcal{R}^{(b)}} \sim \text{the scenes drawn with replacement}, \text{ for } b = 1, \ldots, \rPar{B}
\rEst{p_o^{(b)}} = \frac{1}{\rEst{n}} \sum_{i \in \rEst{\mathcal{R}^{(b)}}} [\rIn{a_i^{(1)}} = \rIn{a_i^{(2)}}]
\rEst{p_{j,k}^{(b)}} = \frac{1}{\rEst{n}} \sum_{i \in \rEst{\mathcal{R}^{(b)}}} [\rIn{a_i^{(j)}} = k], \text{ for } k = 0, \ldots, \rPar{C} - 1
\rEst{p_e^{(b)}} = \sum_{k} \rEst{p_{1,k}^{(b)}} \rEst{p_{2,k}^{(b)}}
\rOut{s^{(b)}} = \frac{\rEst{p_o^{(b)}} - \rEst{p_e^{(b)}}}{1 - \rEst{p_e^{(b)}}}
```

```sklearn
agreement = cohen_kappa_score(first.ravel(), second.ravel())
```

```jax
def cohens_kappa(
    first: Int[Array, "*sample"],
    second: Int[Array, "*sample"],
    *,
    classes: int = 2,
    resamples: int = 1000,
    key: PRNGKeyArray,
) -> Float[Array, "draw"]:
    num_scenes = first.shape[0]
    # ℛ⁽ᵇ⁾: the scenes, along the first axis, drawn with replacement B times
    picks = jax.random.randint(key, (resamples, num_scenes), 0, num_scenes)
    labels = jnp.arange(classes)

    def kappa(pick):
        one = jnp.ravel(first[pick])
        two = jnp.ravel(second[pick])
        # p_o = (1/n) Σ [aᵢ⁽¹⁾ = aᵢ⁽²⁾]
        observed = jnp.mean(one == two)
        # p_{jk} = (1/n) Σ [aᵢ⁽ʲ⁾ = k]
        share_one = einx.mean(
            "[n] class", einx.equal("n, class -> n class", one, labels)
        )
        share_two = einx.mean(
            "[n] class", einx.equal("n, class -> n class", two, labels)
        )
        # p_e = Σ_k p_{1k} p_{2k}
        chance = einx.dot("class, class ->", share_one, share_two)
        # κ = (p_o − p_e) / (1 − p_e)
        return (observed - chance) / (1 - chance)

    draws = jax.vmap(kappa)(picks)
    return draws
```

```rust
fn cohens_kappa(
    first: ArrayViewD<i64>,
    second: ArrayViewD<i64>,
    classes: usize,
    resamples: usize,
    seed: u64,
) -> Array1<f64> {
    let mut rng = StdRng::seed_from_u64(seed);
    let num_scenes = first.shape()[0];
    Array1::from_shape_fn(resamples, |_| {
        let (mut same, mut total) = (0.0, 0.0);
        let (mut share_one, mut share_two) = (vec![0.0; classes], vec![0.0; classes]);
        // ℛ⁽ᵇ⁾: the scenes, along the first axis, drawn with replacement
        for _ in 0..num_scenes {
            let scene = rng.gen_range(0..num_scenes);
            let (a, b) = (
                first.index_axis(Axis(0), scene),
                second.index_axis(Axis(0), scene),
            );
            for (&x, &y) in a.iter().zip(b.iter()) {
                same += (x == y) as u8 as f64;
                share_one[x as usize] += 1.0;
                share_two[y as usize] += 1.0;
                total += 1.0;
            }
        }
        // p_o, and p_e = Σ_k p_{1k} p_{2k}
        let observed = same / total;
        let chance: f64 = share_one
            .iter()
            .zip(&share_two)
            .map(|(p, q)| p * q)
            .sum::<f64>()
            / (total * total);
        // κ = (p_o − p_e) / (1 − p_e)
        (observed - chance) / (1.0 - chance)
    })
}
```

## Principles it rests on

- `chance_agreement`: Two raters who label at random still agree often when one label is common, so agreement means something only beyond what chance gives.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cohen (1960), Educ. Psychol. Meas. 20(1), 37–46, [doi:10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104)
