---
title: "A satellite watching the sea"
subtitle: "Knowledge base · literature · 3 sentences"
short_title: "A satellite watching the sea"
label: "literature-satellite"
description: "The 3 sentences of the satellite application, each with its parse, its plan and its verdicts, written from the entries."
---

% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

The 3 sentences filed under `satellite`, by id. Each is drawn from its entry, selected as `python -m geokb select` selects it, and written again whenever the entries change.

(sentence-how-noisy-a-pixel-is-over-the-sea)=
## How noisy a pixel is over the sea

> Give the noise of the two thermal bands over a sea at 290 K, as a covariance, from the noise the maker quotes at a 300 K blackbody.

```{include} parses/how_noisy_a_pixel_is_over_the_sea.md
```

**The chosen plan.** `linear_error_propagation`: 8e-09 s, 96 bytes at most, an error that depends on the data.

**Set aside by the parse:** `optics_and_electronics_noise`, `drift_between_calibrations`, `pixel_to_pixel_spread`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `carry_it_to_the_scene` | `noise_over_the_sea_it_looks_at` | `linear_error_propagation` | admitted |  |
| `carry_it_to_the_scene` | `noise_over_the_sea_it_looks_at` | `importance_sampling` | wrong_answer | asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event |
| `carry_it_to_the_scene` | `noise_over_the_sea_it_looks_at` | `monte_carlo_estimate` | wrong_answer | asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event |
| `carry_it_to_the_scene` | `noise_over_the_sea_it_looks_at` | `monte_carlo_propagation` | unbound | no binding from the clause's nouns to its contract |
| `carry_it_to_the_scene` | `noise_over_the_sea_it_looks_at` | `variance_based_sensitivity` | wrong_answer | asked for spread_through_a_function; it gives share_of_output_variance |
:::

(sentence-how-wide-the-mirror-may-sweep)=
## How wide the mirror may sweep

> Give the widest the mirror may sweep either side of straight down while no pixel is more than twice as wide across the track as the pixel straight below the satellite.

```{include} parses/how_wide_the_mirror_may_sweep.md
```

**The chosen plan.** `widest_scan_within_the_pixel_limit`: 3.6e-07 s, 24 bytes at most, a relative error of 9.09e-13.

**Set aside by the parse:** `passes_to_cover_the_sea`, `along_track_overlap`, `pointing_limits`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `halve_the_angles` | `widest_sweep_still_allowed` | `widest_scan_within_the_pixel_limit` | admitted |  |
| `halve_the_angles` | `widest_sweep_still_allowed` | `cholesky_solve` | wrong_answer | asked for residual_below_tolerance; it gives exact_to_rounding, solves_a_positive_definite_system |
| `halve_the_angles` | `widest_sweep_still_allowed` | `conjugate_gradient` | unbound | no binding from the clause's nouns to its contract |
| `halve_the_angles` | `widest_sweep_still_allowed` | `radiative_equilibrium_temperature` | wrong_answer | asked for residual_below_tolerance; it gives temperature_of_a_black_body |
| `halve_the_angles` | `widest_sweep_still_allowed` | `tikhonov_regularisation` | wrong_answer | asked for residual_below_tolerance; it gives penalised_least_squares, stable_least_squares |
| `halve_the_angles` | `widest_sweep_still_allowed` | `truncated_svd_solve` | wrong_answer | asked for residual_below_tolerance; it gives least_squares_in_the_kept_directions, stable_least_squares |
:::

(sentence-how-wide-the-pixels-of-one-sweep-are)=
## How wide the pixels of one sweep are

> Give how wide across the track the footprint of each column of one sweep is on the ground, from how far either side of straight down the mirror sweeps.

```{include} parses/how_wide_the_pixels_of_one_sweep_are.md
```

**The chosen plan.** `whiskbroom_sweep_model`: 1.35e-05 s, 21 700 bytes at most, a relative error of 0.

**Set aside by the parse:** `optical_blur`, `terrain_height`, `along_track_growth`.

:::{dropdown} Every verdict
| Reading | Clause | Method | Verdict | Reason |
| --- | --- | --- | --- | --- |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `whiskbroom_sweep_model` | admitted |  |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `backward_footprint` | wrong_answer | asked for smallest_resolved_scale; it gives linear_response_matrix |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `convolution` | wrong_answer | asked for smallest_resolved_scale; it gives same_weights_everywhere |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `fft_convolution` | wrong_answer | asked for smallest_resolved_scale; it gives same_weights_everywhere |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `footprint_emulator` | wrong_answer | asked for smallest_resolved_scale; it gives linear_response_matrix |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `green_function_superposition` | wrong_answer | asked for smallest_resolved_scale; it gives sum_of_unit_responses |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `perturbation_jacobian` | wrong_answer | asked for smallest_resolved_scale; it gives linear_response_matrix |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `sparse_matvec` | wrong_answer | asked for smallest_resolved_scale; it gives exact_product |
| `geometry_of_the_sweep` | `widths_across_the_sweep` | `whiskbroom_pixel_growth` | unbound | no binding from the clause's nouns to its contract |
:::
