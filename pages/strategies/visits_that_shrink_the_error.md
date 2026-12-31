# visits_that_shrink_the_error

Also called: targeted observations, adaptive sampling, one-step look-ahead, greedy A-optimal design.

Lives: in memory.

Sits at: decision action (decision stack, spec tier), step observation; decision approximation (decision stack, spec tier), step one step information.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Choose where to look next from the error map of a filter: take the cell whose reading would shrink the total error variance the most, update the map as if it had been read, and choose again until the visits run out.

## What the name hides

That the error map is right, since that is all it goes by.
On real sea level across the Gulf Stream the map missed by 14.9 cm with the noise of each box learned, against 17.1 cm for the best of five fixed rotas.
With one size of noise in every box it missed by 17.2 cm, no better than a rota, and with the noise turned end to end by 19.5 cm.
That most of the gain is in knowing which half of the boxes is restless: a rota of that half alone, well spaced, missed by 15.2 cm, which counts as a tie.
That it looks one step ahead and takes one cell at a time, so another set can be better.
That the quiet cells pay: it seldom or never visits them, also where the filter only thinks it knows them.
And that the readings it brings home are no fair sample: their plain average misfit says how the interesting cells do.

## In maths

```text
repeat k times: j* = argmax_j Σ_i P_ij² / (P_jj + σ_ε²) over the cells not yet chosen, the drop in tr P from one reading of cell j; c_{j*} = 1; P ← P − P_{:j*} P_{:j*}ᵀ / (P_{j*j*} + σ_ε²)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `covariance` | (cell, cell) | `{value}2` |
| output | `chosen` | (cell) | `1` |

Settings: `visits` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `most_error_removed_by_the_visits` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*k*N**2` | derived: for each visit, the squares of the N² covariances summed by column, and one outer product taken off them |
| memory | `2*N**2` | derived: the covariance and its update |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_visits_chosen_v1` | real truth | visits_that_shrink_the_error | skill 0.36 (baseline), 0.15 (one_size_of_noise), -0.08 (noise_the_wrong_way_round), 0.37 (noise_of_the_full_maps), 0.01 (against_the_largest_error_bar), 0.06 (against_a_rota_of_the_noisy_half), 0.24 (against_a_rota_that_spreads_out), 0.00 (one_size_against_a_rota_that_spreads_out), 0.25 (against_choosing_with_one_size), 0.04 (against_the_noisy_half_spread_out) | `evidence/geobench/gulf_stream_visits_chosen_v1.json` |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives most_error_removed_by_the_visits).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives most_error_removed_by_the_visits).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives most_error_removed_by_the_visits).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: admitted. It is in the plan selection chose.
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives most_error_removed_by_the_visits).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives most_error_removed_by_the_visits).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives most_error_removed_by_the_visits).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives most_error_removed_by_the_visits).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives most_error_removed_by_the_visits).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives most_error_removed_by_the_visits).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives most_error_removed_by_the_visits).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_error_removed_by_the_visits).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives most_error_removed_by_the_visits).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_error_removed_by_the_visits).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_error_removed_by_the_visits).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_error_removed_by_the_visits).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives most_error_removed_by_the_visits).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives most_error_removed_by_the_visits).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives most_error_removed_by_the_visits).

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack 15a49f3, for "optimal_design", "sensor_placement", "acquisition", "targeted" and "a_optimal".
No function chooses where to observe from a covariance.
The nearest is argminax's bayesopt, whose acquisition functions choose the next point of an expensive cost to find its minimum, not to shrink the error of a map.

## Other notations

```tex
\rEst{g_j} = \frac{\sum_i \rIn{P_{ij}}^2}{\rIn{\mat{P}}_{jj} + \rPar{\sigma_\varepsilon^2}}, \ \rEst{j^*} = \mathrm{argmax}_{j : \rOut{c_j} = 0} \rEst{g_j}, \ \rOut{\vect{c}}_{\rEst{j^*}} = 1
\rIn{\mat{P}} \leftarrow \rIn{\mat{P}} - \frac{\rIn{\mat{P}}_{: \rEst{j^*}} \rIn{\mat{P}}_{: \rEst{j^*}}^\top}{\rIn{\mat{P}}_{\rEst{j^*} \rEst{j^*}} + \rPar{\sigma_\varepsilon^2}}
```

```numpy
P, chosen = covariance.copy(), np.zeros(len(covariance), bool)
for _ in range(visits):
    drop = np.where(chosen, -np.inf, (P**2).sum(0) / (P.diagonal() + noise_variance))
    j = drop.argmax()
    chosen[j] = True
    P -= np.outer(P[:, j], P[:, j]) / (P[j, j] + noise_variance)
```

```jax
def visits_that_shrink_the_error(
    covariance: Float[Array, "cell cell"], *, visits: int, noise_variance: float
) -> Bool[Array, "cell"]:
    def visit(state, _):
        covariance, chosen = state
        # g_j = Σ_i P_ij² / (P_jj + σ_ε²), for the cells not yet chosen
        expected = jnp.diagonal(covariance) + noise_variance
        drop = einx.sum("[i] j", covariance**2) / expected
        cell = jnp.argmax(jnp.where(chosen, -jnp.inf, drop))
        # P ← P − p pᵀ / (P_jj + σ_ε²), as if the cell had been read
        column = covariance[:, cell]
        covariance = covariance - jnp.outer(column, column) / expected[cell]
        return (covariance, chosen.at[cell].set(True)), None

    nothing = jnp.zeros(covariance.shape[0], dtype=bool)
    (_, chosen), _ = jax.lax.scan(visit, (covariance, nothing), length=visits)
    return chosen
```

```rust
fn visits_that_shrink_the_error(covariance: ArrayView2<f64>, visits: usize, noise_variance: f64) -> Array1<bool> {
    let mut p = covariance.to_owned();
    let mut chosen = Array1::from_elem(p.ncols(), false);
    for _ in 0..visits {
        // g_j = Σ_i P_ij² / (P_jj + σ_ε²), for the cells not yet chosen
        let drop = |j: usize| p.column(j).mapv(|v| v * v).sum() / (p[[j, j]] + noise_variance);
        let free = (0..p.ncols()).filter(|&j| !chosen[j]);
        let Some((j, _)) = free.map(|j| (j, drop(j))).reduce(|a, b| if b.1 > a.1 { b } else { a }) else { break };
        chosen[j] = true;
        // P ← P − p pᵀ / (P_jj + σ_ε²), as if the cell had been read
        let (column, expected) = (p.column(j).to_owned(), p[[j, j]] + noise_variance);
        for ((r, c), v) in p.indexed_iter_mut() {
            *v -= column[r] * column[c] / expected;
        }
    }
    chosen
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_bias`: A sample chosen for being informative is not a sample of the population, so rates and errors measured on it do not hold for the population.
- `marking_its_own_work`: A method that changes its own settings improves whatever score it is given, so the score has to come from data it has not used yet, and a rule that chooses the data is judged on data it did not choose; scored by its own error bars, a method learns to report small ones.

## Sources

- Berliner, Lu and Snyder (1999), Statistical Design for Adaptive Weather Observations, Journal of the Atmospheric Sciences 56, 2536–2552, [doi:10.1175/1520-0469(1999)056<2536:SDFAWO>2.0.CO;2](https://doi.org/10.1175/1520-0469%281999%29056%3C2536%3ASDFAWO%3E2.0.CO%3B2) (where to observe as a problem of statistical design)
- Bishop, Etherton and Majumdar (2001), Adaptive Sampling with the Ensemble Transform Kalman Filter. Part I: Theoretical Aspects, Monthly Weather Review 129, 420–436, [doi:10.1175/1520-0493(2001)129<0420:ASWTET>2.0.CO;2](https://doi.org/10.1175/1520-0493%282001%29129%3C0420%3AASWTET%3E2.0.CO%3B2) (the drop in forecast error variance predicted for each candidate observation)
- Krause, Singh and Guestrin (2008), Near-optimal sensor placements in Gaussian processes: theory, efficient algorithms and empirical studies, J. Mach. Learn. Res. 9, 235–284, https://jmlr.org/papers/v9/krause08a.html (sensors chosen one at a time)
