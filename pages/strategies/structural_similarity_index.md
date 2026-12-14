# structural_similarity_index

Also called: SSIM.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How alike two maps are in local mean, local contrast and local pattern, compared in a sliding window and averaged over the map, one number per map from −1 to 1.

## What the name hides

The window, which sets the scale the patterns are compared at, and the constants that keep it finite in flat regions, which depend on the range of the data.
That it was built for images seen by an eye, not for a physical field: it has no units, weighs every window alike, and needs the gaps filled or masked first.

## In maths

```text
SSIM(x, y) = (2 μ_x μ_y + c₁)(2 σ_xy + c₂) / ((μ_x² + μ_y² + c₁)(σ_x² + σ_y² + c₂))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `{value}` |
| output | `score` | (time) | `1` |

Settings: `window` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `pattern_similarity` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*n*w**2` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives pattern_similarity).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives pattern_similarity).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives pattern_similarity).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives pattern_similarity).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives pattern_similarity).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives pattern_similarity).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives pattern_similarity).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ssim`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/structural.py#L55) in `packages/xrtoolz-ops/src/xrops/metrics/_src/structural.py`

How the code differs from this entry:
Calls scikit-image's structural_similarity on each slice over the named image dims; the window is scikit-image's default unless given.

## Other notations

```tex
\op{SSIM}(x, y) = \frac{(2 \mu_x \mu_y + c_1)(2 \sigma_{xy} + c_2)}{(\mu_x^2 + \mu_y^2 + c_1)(\sigma_x^2 + \sigma_y^2 + c_2)}
```

```numpy
score = np.array([skimage.metrics.structural_similarity(p, o, win_size=7, data_range=np.ptp(o)) for p, o in zip(predicted, observed)])
```

## Principles it rests on

- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Wang et al. (2004), IEEE Trans. Image Process. 13, 600–612
- Alvera-Azcárate et al. (2026), EGUsphere, doi:10.5194/egusphere-2026-7469
