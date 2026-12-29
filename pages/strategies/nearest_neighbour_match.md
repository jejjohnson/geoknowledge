# nearest_neighbour_match

Also called: nearest join, closest match.

Taught in: algorithms (chapter 5).

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair each element of one collection with the closest element of another, or with none if the closest is too far.

## What the name hides

The distance that counts as too far, and that the closest candidate is the likely one only when candidates lie farther apart than the thing being matched could have travelled.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`nearest_observations`](nearest_observations.md) | `select` | The few points of a set that lie closest to a given location. |

## In maths

```text
j(i) = argmin_j ‖a_i − b_j‖,  or none if min_j ‖a_i − b_j‖ > d_max
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, coord) | `{length}` |
| output | `partner` | ({left}) | `1` |

Settings: `max_distance` = `500.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `sources_well_separated` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*nl*nr` | illustrative |
| memory | `2*nr` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives one_partner_or_none).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (needs sources_well_separated = True; declared False).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives one_partner_or_none).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`nearest_neighbors`](https://github.com/jejjohnson/kernellib/blob/738e6f34b60c9aeff260b1b9c195c10cf1507193/src/kernellib/_graph/_neighbors.py#L62) in `src/kernellib/_graph/_neighbors.py`
- [`radius_neighbors`](https://github.com/jejjohnson/kernellib/blob/738e6f34b60c9aeff260b1b9c195c10cf1507193/src/kernellib/_graph/_neighbors.py#L157) in `src/kernellib/_graph/_neighbors.py`

How the code differs from this entry:
Both search one set of points for the neighbours of its own members, to build a graph.
Neither pairs the points of one set with those of another, and neither returns no partner beyond a distance.

## Other notations

```tex
\rOut{j(i)} = \mathrm{argmin}_j \Vert \rIn{\vect{a}_i} - \rIn{\vect{b}_j} \Vert, \text{ or } -1 \text{ when that is more than } \rPar{d_{\max}}
```

```scipy
distance, partner = spatial.cKDTree(right).query(left, distance_upper_bound=500.0)
```

```sql
SELECT DISTINCT ON (a.id) a.id, b.id FROM a JOIN b ON ST_DWithin(a.geom, b.geom, 500) ORDER BY a.id, ST_Distance(a.geom, b.geom)
```

```jax
def nearest_neighbour_match(
    left: Float[Array, "left coord"],
    right: Float[Array, "right coord"],
    *,
    max_distance: float,
) -> Int[Array, "left"]:
    # no candidates: nothing has a partner
    if right.shape[0] == 0:
        return jnp.full(left.shape[0], -1)
    # ‖a_i − b_j‖ for every pair
    distance = jnp.sqrt(einx.sum("i j [coord]", (left[:, None] - right[None]) ** 2))
    # j(i) = argmin_j, or −1 beyond d_max
    nearest = jnp.argmin(distance, axis=-1)
    partner = jnp.where(einx.min("i [j]", distance) <= max_distance, nearest, -1)
    return partner
```

```rust
fn nearest_neighbour_match(
    left: ArrayView2<f64>,
    right: ArrayView2<f64>,
    max_distance: f64,
) -> Array1<isize> {
    Array1::from_shape_fn(left.nrows(), |i| {
        // j(i) = argmin_j ‖a_i − b_j‖, or −1 beyond d_max
        let gap = |j: usize| (&left.row(i) - &right.row(j)).mapv(|d| d * d).sum().sqrt();
        match (0..right.nrows()).min_by(|&a, &b| gap(a).partial_cmp(&gap(b)).unwrap()) {
            Some(j) if gap(j) <= max_distance => j as isize,
            _ => -1,
        }
    })
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Shamos and Hoey (1975), Closest-point problems, 16th Annual Symposium on Foundations of Computer Science (sfcs 1975), 151–162, [doi:10.1109/SFCS.1975.8](https://doi.org/10.1109/SFCS.1975.8)
