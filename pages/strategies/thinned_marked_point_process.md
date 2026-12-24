# thinned_marked_point_process

Also called: thinned marked Poisson process, detection-corrected emission model.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: model.
Layer: general.

Model the emissions as events in time, each with a rate (its mark), seen only with the probability the detection curve gives for that rate; the posterior of how often events happen and how strong they are gives the total with an interval.

## What the name hides

A family for the marks (lognormal, say) and a model of how events start and stop, which set how weak sources the instrument never sees are filled in.
That the detection curve is taken as known: its own error is not carried unless it is sampled too.

## In maths

```text
Pᵢ = σ(β₀ + β₁ log(qᵢ / Uᵢ));  a seen overpass: π LogN(qᵢ; μ_q, σ_q) Pᵢ;  an unseen one: (1 − π) + π ∫ (1 − P_d(q / Uᵢ)) LogN(q; μ_q, σ_q) dq;  Q⁽ˢ⁾ = π⁽ˢ⁾ exp(μ_q⁽ˢ⁾ + σ_q⁽ˢ⁾² / 2), (π, μ_q, σ_q)⁽ˢ⁾ drawn from the posterior by NUTS
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `detected` | ({sample}) | `1` |
| input | `rates` | ({sample}) | `{rate}` |
| input | `speeds` | ({sample}) | `{speed}` |
| input | `detection_curve` | (param) | `one per parameter` |
| output | `total` | (draw) | `{rate}` |

Settings: `mark_family` = `lognormal`, `sampler` = `nuts`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `detection_probability_known` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*L*10*n` | illustrative |
| memory | `K + n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `annual_emissions_from_overpasses_v1` | referee | thinned_marked_point_process | relative error -0.35 to 0.44 over 30 seeds; the 90% interval held 100% | `evidence/geobench/annual_emissions_from_overpasses_v1.json` |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives best_estimate, calibrated_interval).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives best_estimate, calibrated_interval).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives best_estimate, calibrated_interval).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate, calibrated_interval).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives best_estimate, calibrated_interval).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives best_estimate, calibrated_interval).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives best_estimate, calibrated_interval).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate, calibrated_interval).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: undetermined (needs detection_probability_known, which the sentence does not declare).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: undetermined (needs detection_probability_known, which the sentence does not declare).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives best_estimate, calibrated_interval).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives best_estimate, calibrated_interval).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives best_estimate, calibrated_interval).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives best_estimate, calibrated_interval).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate, calibrated_interval).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives best_estimate, calibrated_interval).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate, calibrated_interval).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`tmtpp_iw_model`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/fitting_iw.py#L157) in `src/plumax/population/_src/fitting_iw.py`
- [`total_emission`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/totals.py#L188) in `src/plumax/population/_src/totals.py`

How the code differs from this entry:
More than the entry: each event's rate enters through importance-weighted evidence from its own posterior, the intensity comes from a registry (diurnal, seasonal, renewal), and several instruments' detection probabilities combine as a union with their coverage.
The Poisson process is pyrox-xtreme's.

## Other notations

```tex
\rEst{P_i} = \sigma(\rIn{\beta_0} + \rIn{\beta_1} \log(\rIn{q_i} / \rExt{U_i}))
p(\rIn{d_i} = 1, \rIn{q_i}) = \pi \text{LogNormal}(\rIn{q_i}; \mu_q, \sigma_q) \rEst{P_i}
p(\rIn{d_i} = 0) = 1 - \pi + \pi \int (1 - P_d(q / \rExt{U_i})) \text{LogNormal}(q; \mu_q, \sigma_q) \mathrm{d}q
(\rEst{\pi^{(s)}}, \rEst{\mu_q^{(s)}}, \rEst{\sigma_q^{(s)}}) \sim p(\pi, \mu_q, \sigma_q \mid \rIn{\vect{d}}, \rIn{\vect{q}}, \rExt{\vect{U}})
\rOut{Q^{(s)}} = \rEst{\pi^{(s)}} \exp(\rEst{\mu_q^{(s)}} + (\rEst{\sigma_q^{(s)}})^2 / 2)
```

```jax
def thinned_marked_point_process(
    detected: Bool[Array, "sample"],
    rates: Float[Array, "sample"],
    speeds: Float[Array, "sample"],
    detection_curve: Float[Array, "param"],
    *,
    draws: int = 4000,
    warmup: int = 1000,
    nodes: int = 24,
    key: PRNGKeyArray,
) -> Float[Array, "draw"]:
    # Gauss–Hermite nodes for the rate an unseen overpass could have had
    points, weights = numpy.polynomial.hermite.hermgauss(nodes)

    def logit(log_rate, speed):
        # β₀ + β₁ log(q / U), so that Pᵢ = σ(·)
        return detection_curve[0] + detection_curve[1] * (log_rate - jnp.log(speed))

    def model():
        # weak priors: π on [0, 1], and the log of a rate in kg h⁻¹
        share = numpyro.sample("share", dist.Beta(1.0, 1.0))
        location = numpyro.sample("location", dist.Normal(4.0, 2.0))
        spread = numpyro.sample("spread", dist.HalfNormal(1.0))
        # a seen overpass: π LogN(qᵢ; μ_q, σ_q) Pᵢ, with log Pᵢ kept in the tails
        safe_rates = jnp.where(detected, rates, 1.0)
        log_mark = dist.LogNormal(location, spread).log_prob(safe_rates)
        log_detected = jax.nn.log_sigmoid(logit(jnp.log(safe_rates), speeds))
        log_seen = jnp.log(share) + log_mark + log_detected
        # an unseen one: 1 − π + π ∫ (1 − P_d(q / Uᵢ)) LogN(q) dq, by quadrature
        # on log q
        log_nodes = location + jnp.sqrt(2.0) * spread * points
        node_row = einx.rearrange("node -> 1 node", log_nodes)
        speed_column = einx.rearrange("sample -> sample 1", speeds)
        log_missed = jax.nn.log_sigmoid(-logit(node_row, speed_column))
        weighted = einx.add(
            "sample node, node -> sample node", log_missed, jnp.log(weights)
        )
        log_share_missed = einx.logsumexp("sample [node]", weighted) - 0.5 * jnp.log(
            jnp.pi
        )
        log_unseen = jnp.logaddexp(jnp.log1p(-share), jnp.log(share) + log_share_missed)
        numpyro.factor("overpasses", jnp.sum(jnp.where(detected, log_seen, log_unseen)))
        # Q = π exp(μ_q + σ_q² / 2), the mean rate over every overpass
        numpyro.deterministic("total", share * jnp.exp(location + spread**2 / 2))

    # (π, μ_q, σ_q)⁽ˢ⁾ drawn by NUTS, and Q⁽ˢ⁾ for each
    sampler = MCMC(
        NUTS(model), num_warmup=warmup, num_samples=draws, progress_bar=False
    )
    sampler.run(key)
    total = sampler.get_samples()["total"]
    return total
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.
- `detection_bias`: An observation that saw nothing is not an observation of zero when the instrument misses weak signals, so the detected values are a biased sample of the true ones.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Daley and Vere-Jones (2003), An Introduction to the Theory of Point Processes, vol. I, 2nd ed., Springer, [doi:10.1007/b97277](https://doi.org/10.1007/b97277) (marks and thinning)
- Lewis and Shedler (1979), Simulation of nonhomogeneous Poisson processes by thinning, Naval Research Logistics Quarterly 26, 403–413, [doi:10.1002/nav.3800260304](https://doi.org/10.1002/nav.3800260304) (thinning a Poisson process)
