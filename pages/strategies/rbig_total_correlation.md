# rbig_total_correlation

Also called: RBIG, rotation-based iterative Gaussianization, multi-information by Gaussianization.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure how much a set of variables share (their total correlation) by turning them into independent Gaussian ones in many small steps, each a Gaussianization of every variable alone followed by a rotation, and adding up what each step removed.

## What the name hides

The number of steps and how each variable is Gaussianized (a histogram, a mixture), which set the bias.
That the shared information is read as a sum of one-dimensional quantities, so it needs enough samples for each variable alone but not for the joint space.
And a stopping rule, since a step that removes nothing measurable still costs.

## In maths

```text
TC(x) = Σ_d H(x_d) − H(x);  x⁽ᵏ⁺¹⁾ = R⁽ᵏ⁾ Ψ⁽ᵏ⁾(x⁽ᵏ⁾);  TC(x) = Σ_{k≥1} Σ_d J(x_d⁽ᵏ⁾), J the negentropy of one variable after each rotation (Gaussianizing the marginals leaves TC unchanged)
```

## Contract

The contract `total_correlation_of_features`, shared with [`gaussian_total_correlation`](gaussian_total_correlation.md), [`histogram_total_correlation`](histogram_total_correlation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `1` |
| output | `information` | scalar | `nat` |

Settings: `steps` = `100`, `marginal` = `histogram`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `information_shared_by_features` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*(20*N*D + N*D**2 + D**3)` | derived: K steps; each Gaussianizes D variables by sorting N values (N log N, the logarithm folded into 20) and rotates the N samples by a D by D matrix found by an eigen-decomposition (D³) |
| memory | `N*D + D**2` | derived: the N samples of D variables and one D by D rotation |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives information_shared_by_features).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives information_shared_by_features).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives information_shared_by_features).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives information_shared_by_features).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_shared_by_features).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives information_shared_by_features).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives information_shared_by_features).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives information_shared_by_features).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives information_shared_by_features).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives information_shared_by_features).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives information_shared_by_features).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives information_shared_by_features).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives information_shared_by_features).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: admitted. It is in the plan selection chose.
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives information_shared_by_features).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives information_shared_by_features).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives information_shared_by_features).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives information_shared_by_features).

## In GeoStack

**jejjohnson/gauss_flows** (GeoML), read.
- [`fit_rbig`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/init/rbig.py#L197) in `packages/gauss-flows-models/src/gauss_flows_models/_src/init/rbig.py`
- [`total_correlation_reduction`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py#L581) in `packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py`
- [`information_reduction`](https://github.com/jejjohnson/gauss_flows/blob/56736ea3874d6cf5027bf948d08458b684ae331a/packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py#L544) in `packages/gauss-flows-models/src/gauss_flows_models/_src/info_theory.py`

How the code differs from this entry:
fit_rbig fits each step's marginals with a Gaussian mixture by EM rather than a histogram, and the total correlation is read as TC(x) − TC(z) between the data and the fitted flow's latent, each TC with histogram marginals and a Gaussian joint entropy, not as the sum of each step's negentropies; its docstring says the two estimators are inconsistent for strongly non-Gaussian marginals.
The flow Monte-Carlo total_correlation (line 71) fits a Gaussian to every marginal, which overstates the marginal entropies of non-Gaussian variables (jejjohnson/gauss_flows#283).

## Other notations

```tex
T(\vect{x}) = \sum_{d} H(x_{d}) - H(\vect{x})
\vect{x}^{(k+1)} = \mat{R}^{(k)} \Psi^{(k)}(\vect{x}^{(k)})
T(\vect{x}) = \sum_{k \geq 1} \sum_{d} J(x_{d}^{(k)})
```

```numpy
tc = 0.0
z = norm.ppf(rankdata(x, axis=0) / (len(x) + 1))
for _ in range(K): z = z @ np.linalg.eigh(np.cov(z, rowvar=False))[1]
tc += marginal_negentropy(z).sum()
z = norm.ppf(rankdata(z, axis=0) / (len(z) + 1))
```

## Principles it rests on

- `curse_of_dimensionality`: The samples needed to fill a space grow exponentially with its dimension, so a method that bins or counts in the joint space starves long before one that works on one dimension at a time.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Laparra, Camps-Valls and Malo (2011), Iterative Gaussianization: from ICA to random rotations, IEEE Transactions on Neural Networks
- Laparra et al. (2020), Information theory measures via multidimensional Gaussianization, arXiv:2010.03807
