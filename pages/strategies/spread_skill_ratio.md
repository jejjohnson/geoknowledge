# spread_skill_ratio

Also called: spread–error ratio, dispersion ratio.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The spread of an ensemble over the error of its mean, both as root mean squares over many cases, corrected for the size of the ensemble so that a reliable one scores 1.

## What the name hides

That it is an average: an ensemble too wide in calm water and too narrow at the fronts can score 1.
That the reference has errors of its own, which add to the error and make an honest ensemble look under-dispersed unless they are added to the spread.

## In maths

```text
SSR = √((E + 1)/E) · √(mean σ²_ens) / √(mean (x̄ − y)²)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | ({element}, member) | `{value}` |
| input | `observed` | ({element}) | `{value}` |
| output | `ratio` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `spread_matches_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives spread_matches_error).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives spread_matches_error).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives spread_matches_error).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives spread_matches_error).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives spread_matches_error).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives spread_matches_error).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: admitted. It is in the plan selection chose.
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives spread_matches_error).

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`spread_skill_ratio`](https://github.com/jejjohnson/filterax/blob/306fc9279ef9a5e99de9ad739611e611b8d8b3cd/src/filterax/_diagnostics.py#L215) in `src/filterax/_diagnostics.py`

**jejjohnson/geotoolz** (GeoStack), read.
- [`spread_skill_ratio`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py#L82) in `packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py`

## Other notations

```tex
\op{SSR} = \sqrt{\frac{E + 1}{E}} \frac{\sqrt{\overline{\sigma^2_\text{ens}}}}{\sqrt{\overline{(\bar{x} - y)^2}}}
```

```numpy
ratio = np.sqrt((k + 1) / k) * np.sqrt(members.var(1, ddof=1).mean()) / np.sqrt(((members.mean(1) - observed) ** 2).mean())
```

## Principles it rests on

- `under_dispersion`: An ensemble that leaves out sources of error spreads less than its error, so intervals read from it are too narrow.

## Sources

- Fortin et al. (2014), J. Hydrometeorol. 15, 1708–1713
- Alvera-Azcárate et al. (2026), EGUsphere, doi:10.5194/egusphere-2026-7469
