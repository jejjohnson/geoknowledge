# connected_excess_test

Also called: cluster-size test, cluster-extent threshold.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields.

## What the name hides

That the size limit has no formula: it comes from simulating fields of noise of the same shape, so the test is as good as that noise model.
And that it looks for a signal that is spread over neighbouring cells, so it is blind to one bright cell.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`threshold_above_background`](threshold_above_background.md) | `mask` | Mark the cells that stand more than k background standard deviations above the median. |
| 2 | [`connected_components`](connected_components.md) | `traversal` | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| 3 | [`empirical_null_quantile`](empirical_null_quantile.md) | `estimate_statistics` | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |

## In maths

```text
ℰ = {n : aₙ > median(a) + k σ};  d = [max_g |g| > n*],  g the groups of ℰ that touch;  n* = the (1 − α) quantile of max_g |g| over S fields of noise
```

## Contract

The contract `decision_on_a_field`, shared with [`learned_scene_classifier`](learned_scene_classifier.md), [`peak_exceedance_test`](peak_exceedance_test.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `decision` | scalar | `1` |

Settings: `false_alarm_rate` = `None`, `k` = `2.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `false_alarm_rate_at_most` | `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30.4*(P*(S + 1))` | measured, `scipy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 1.6e+06, S from 5 to 100 |
| memory | `4*P` | measured, `scipy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 1.6e+06 |
| accuracy | `data_dependent` | data dependent |
| sensitivity | `50` | read from `geobench/empty_and_leaking_scenes_v1.json` (smallest_detected 0.9) |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `empty_and_leaking_scenes_v1` | referee | matched_filter → connected_excess_test | sees 90% of sources from 50 kg h⁻¹ | `evidence/geobench/empty_and_leaking_scenes_v1.json` |

| Source rate (kg h⁻¹) | 25 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- |
| Scenes detected | 11% | 30% | 79% | 98% | 100% |

On `empty_and_leaking_scenes_v1`, 100 scenes per rate; false alarms in 2 of 200 empty scenes.

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives false_alarm_rate_at_most).
- `detect_methane_plume`, clause `detect_plume`: admitted. A feasible plan uses it, but a faster one was chosen.
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives false_alarm_rate_at_most).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives false_alarm_rate_at_most).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).

## In GeoStack

Searched for and not found.
Searched: plumax, radtrax and geotoolz at the commits above, for "cluster size", "cluster extent", "family-wise", "Bonferroni" and "Šidák".
The steps exist apart (geoops threshold_mask and label_components, plumax null_pvalue); nothing sets a size limit for a whole scene at a false-alarm rate. plumax.vetting tests one candidate's spectrum, which is a later question.

## Other notations

```tex
\rEst{\sigma} = 1.4826 \op{median}(\vert \rIn{\vect{a}} - \op{median}(\rIn{\vect{a}}) \vert)
\mathcal{E} = \{ n : \rIn{a_n} > \op{median}(\rIn{\vect{a}}) + \rPar{k} \rEst{\sigma} \}
\rEst{n^\star} = Q_{1 - \rPar{\alpha}} \{ \max_g \vert g \vert \text{ on noise field } s \}_{s=1}^{\rPar{S}}
\rOut{d} = [\max_{g \subseteq \mathcal{E}} \vert g \vert > \rEst{n^\star}]
```

```scipy
labels, n = ndimage.label(a > median + k * sigma)
np.bincount(labels.ravel())[1:].max() > n_star
```

```jax
def connected_excess_test(
    field: GeoArray["y x"],
    *,
    false_alarm_rate: float,
    k: float = 2.0,
    simulations: int = 200,
    key: PRNGKeyArray,
) -> Bool[Array, ""]:
    values = jnp.asarray(field.data)
    # S fields of white noise of the field's shape; the test is in spreads, so
    # unit noise
    keys = jax.random.split(key, simulations)
    noise = jax.vmap(lambda one: jax.random.normal(one, values.shape))(keys)
    # max_g |g| on each field of noise
    null_sizes = jax.vmap(lambda sample: largest_group_size(sample, k))(noise)
    # n* = Q_{1−α} of those sizes
    limit = jnp.quantile(null_sizes, 1 - false_alarm_rate)
    # d = [max_g |g| > n*]
    decision = largest_group_size(values, k) > limit
    return decision


def largest_group_size(values, k):
    """The size of the largest group of cells above median + k σ that touch."""
    centre = jnp.median(values)
    spread = 1.4826 * jnp.median(jnp.abs(values - centre))
    excess = values > centre + k * spread
    labels = einx.rearrange("y x -> (y x)", connected_labels(excess))
    counts = jnp.bincount(labels, length=labels.size + 1)
    return jnp.max(counts.at[0].set(0))


def face_max(values):
    """The largest of each cell and its four face neighbours, zero beyond the edge."""
    padded = jnp.pad(values, 1)
    vertical = jnp.maximum(padded[:-2, 1:-1], padded[2:, 1:-1])
    horizontal = jnp.maximum(padded[1:-1, :-2], padded[1:-1, 2:])
    return jnp.maximum(values, jnp.maximum(vertical, horizontal))


def connected_labels(excess):
    """Label each group of touching cells with the largest cell number in it."""
    height, width = excess.shape
    numbers = einx.rearrange(
        "(y x) -> y x", jnp.arange(1, height * width + 1), y=height
    )
    start = jnp.where(excess, numbers, 0)

    def spread(state):
        labels, _ = state
        merged = jnp.where(excess, face_max(labels), 0)
        return merged, jnp.any(merged != labels)

    labels, _ = jax.lax.while_loop(lambda state: state[1], spread, (start, True))
    return labels
```

```rust
fn connected_excess_test(
    field: &GeoArray<f64>,
    false_alarm_rate: f64,
    k: f64,
    simulations: usize,
    seed: u64,
) -> bool {
    let mut rng = StdRng::seed_from_u64(seed);
    // max_g |g| on S fields of white noise of the field's shape
    let mut null_sizes: Vec<f64> = (0..simulations)
        .map(|_| {
            let noise =
                Array2::from_shape_fn(field.data.raw_dim(), |_| StandardNormal.sample(&mut rng));
            largest_group_size(&noise, k) as f64
        })
        .collect();
    // n* = Q_{1−α} of those sizes, interpolated as NumPy's default quantile is
    null_sizes.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let position = (1.0 - false_alarm_rate) * (simulations - 1) as f64;
    let (below, fraction) = (position.floor() as usize, position.fract());
    let above = (below + 1).min(simulations - 1);
    let limit = null_sizes[below] + fraction * (null_sizes[above] - null_sizes[below]);
    // d = [max_g |g| > n*]
    largest_group_size(&field.data, k) as f64 > limit
}

fn largest_group_size(values: &Array2<f64>, k: f64) -> usize {
    let centre = median(values.iter().copied().collect());
    let spread = 1.4826 * median(values.iter().map(|v| (v - centre).abs()).collect());
    let excess = values.mapv(|v| v > centre + k * spread);
    let shape = excess.dim();
    let mut seen = Array2::from_elem(shape, false);
    let mut best = 0;
    for start in excess
        .indexed_iter()
        .filter(|&(_, &on)| on)
        .map(|(index, _)| index)
    {
        if seen[start] {
            continue;
        }
        seen[start] = true;
        let (mut size, mut queue) = (0, VecDeque::from([start]));
        while let Some((row, col)) = queue.pop_front() {
            size += 1;
            for next in faces(row, col, shape) {
                if excess[next] && !seen[next] {
                    seen[next] = true;
                    queue.push_back(next);
                }
            }
        }
        best = best.max(size);
    }
    best
}

fn faces(row: usize, col: usize, shape: (usize, usize)) -> Vec<(usize, usize)> {
    let mut found = Vec::new();
    if row > 0 {
        found.push((row - 1, col));
    }
    if row + 1 < shape.0 {
        found.push((row + 1, col));
    }
    if col > 0 {
        found.push((row, col - 1));
    }
    if col + 1 < shape.1 {
        found.push((row, col + 1));
    }
    found
}

fn median(mut values: Vec<f64>) -> f64 {
    values.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let middle = values.len() / 2;
    if values.len() % 2 == 0 {
        (values[middle - 1] + values[middle]) / 2.0
    } else {
        values[middle]
    }
}
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.

## Sources

- Friston et al. (1994), Assessing the significance of focal activations using their spatial extent, Human Brain Mapping 1, 210–220, [doi:10.1002/hbm.460010306](https://doi.org/10.1002/hbm.460010306)
- Forman et al. (1995), Improved Assessment of Significant Activation in Functional Magnetic Resonance Imaging (fMRI): Use of a Cluster-Size Threshold, Magnetic Resonance in Medicine 33, 636–647, [doi:10.1002/mrm.1910330508](https://doi.org/10.1002/mrm.1910330508)
