# containment_join

Also called: point in polygon, spatial join.

Taught in: databases (chapter 12), algorithms (chapter 8).

Verb: `matching`.
Rung: primitive.
Layer: general.

Pair each point with the outline it falls inside, or with none.

## What the name hides

That a point on an edge, or inside two outlines that overlap, has no single partner, and that the points and the outlines must be in the same coordinate reference system.

## In maths

```text
j(i) = the first j with a_i inside polygon B_j, or −1: a point is inside when a ray from it crosses the polygon's edges an odd number of times (even–odd rule); the polygons' vertices padded with NaN to one length
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, vertex, coord) | `{length}` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `footprints_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `50*nl` | illustrative |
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
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (needs footprints_available = True; declared False).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives one_partner_or_none).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "attribut", "match", "join", "contains" and "within". georeader reads the raster inside a polygon (read_from_polygon); nothing pairs points with the outlines that hold them.

## Other notations

```tex
\rEst{c_{ij}} = \vert \{ \text{edges of } \rIn{B_j} \text{ crossed by the ray from } \rIn{\vect{a}_i} \text{ going right} \} \vert
\rOut{j(i)} = \text{the first } j \text{ with } \rEst{c_{ij}} \text{ odd, or } -1
```

```sql
SELECT a.id, b.id FROM a LEFT JOIN b ON ST_Contains(b.geom, a.geom)
```

```jax
def containment_join(
    left: Float[Array, "left coord"], right: Float[Array, "right vertex coord"]
) -> Int[Array, "left"]:
    # no polygons: no point is inside one
    if right.shape[0] == 0:
        return jnp.full(left.shape[0], -1)
    # each polygon's edges, vertex v to v + 1 and the last back to the first; NaN padding makes no edge
    start = right
    end = jnp.roll(right, -1, axis=1)
    count = jnp.sum(~jnp.isnan(right[..., 0]), axis=1)
    closing = jnp.arange(right.shape[1])[None, :] == count[:, None] - 1
    end = jnp.where(closing[..., None], right[:, :1], end)

    def crossings(point):
        # an edge is crossed when it spans the point's y and meets the ray right of the point
        y0, y1 = start[..., 1], end[..., 1]
        spans = (y0 > point[1]) != (y1 > point[1])
        at_x = start[..., 0] + (point[1] - y0) * (
            end[..., 0] - start[..., 0]
        ) / jnp.where(spans, y1 - y0, 1.0)
        crossed = spans & (point[0] < at_x)
        # c_ij, edges crossed by the ray from a_i
        return jnp.sum(crossed, axis=1)

    inside = jax.vmap(crossings)(left) % 2 == 1
    # j(i): the first polygon holding the point, or −1
    partner = jnp.where(jnp.any(inside, axis=1), jnp.argmax(inside, axis=1), -1)
    return partner
```

```rust
fn containment_join(left: ArrayView2<f64>, right: ArrayView3<f64>) -> Array1<isize> {
    let inside = |i: usize, j: usize| {
        // the polygon's vertices, NaN padding left out
        let vertices: Vec<(f64, f64)> = (0..right.dim().1)
            .map(|v| (right[[j, v, 0]], right[[j, v, 1]]))
            .filter(|(x, _)| !x.is_nan())
            .collect();
        let (px, py) = (left[[i, 0]], left[[i, 1]]);
        // c_ij, edges crossed by the ray going right; inside when odd
        let mut odd = false;
        for v in 0..vertices.len() {
            let ((x0, y0), (x1, y1)) = (vertices[v], vertices[(v + 1) % vertices.len()]);
            if (y0 > py) != (y1 > py) && px < x0 + (py - y0) * (x1 - x0) / (y1 - y0) {
                odd = !odd;
            }
        }
        odd
    };
    // j(i): the first polygon holding the point, or −1
    Array1::from_shape_fn(left.nrows(), |i| {
        (0..right.dim().0)
            .find(|&j| inside(i, j))
            .map_or(-1, |j| j as isize)
    })
}
```

## Sources

- Shimrat (1962), Algorithm 112: position of point relative to polygon, Communications of the ACM 5, 434, [doi:10.1145/368637.368653](https://doi.org/10.1145/368637.368653)
- Hormann and Agathos (2001), The point in polygon problem for arbitrary polygons, Computational Geometry 20, 131–144, [doi:10.1016/S0925-7721(01)00012-8](https://doi.org/10.1016/S0925-7721%2801%2900012-8)
