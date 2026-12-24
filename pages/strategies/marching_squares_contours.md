# marching_squares_contours

Also called: contour lines, isolines.

Taught in: visualisation (chapter 3).

Lives: in memory.

Verb: `visualise`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Draw the lines along which a gridded field equals a given value, by finding where each cell edge crosses it.

## What the name hides

That the crossing is placed by a straight line between two cell values, so the line is no finer than the grid.
Cells whose corners alternate have two valid drawings.
And the levels, which decide what the map seems to say.

## In maths

```text
{ s : f(s) = c }, with f linear along each cell edge: each square of four neighbouring values gives zero, one or two segments by which corners lie above c, the two saddles joining the low corners (as skimage.measure.find_contours, fully_connected='low'); squares with a NaN corner and segments of no length dropped, and the rest chained end to end into lines, with (row, column) scaled by the spacing; where a grid value equals c exactly, lines meeting there may be chained otherwise than skimage chains them, the segments the same
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `lines` | ({vertex}, coord) | `{length}` |

Settings: `level` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `where_the_field_equals_the_level` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `colour_a_column_for_the_viewer`, clause `colour_the_column`: wrong answer (asked for colour; it gives where_the_field_equals_the_level).
- `contours_of_the_gulf_stream`, clause `contour_ssh_every_10_cm`: admitted. It is in the plan selection chose.
- `hillshade_under_the_flood_map`, clause `shade_the_basin`: wrong answer (asked for illumination; it gives where_the_field_equals_the_level).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`FindContours`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/measure/_src/operators.py#L204) in `packages/geotoolz-ops/src/geoops/measure/_src/operators.py`

## Other notations

```tex
\rEst{\theta(a, b)} = \frac{\rPar{c} - a}{b - a}: \text{ the crossing on each edge of a square of } \rIn{f_{i,j}}, \text{ joined by which corners lie above } \rPar{c}
\rOut{\mathcal{C}} = \text{the segments chained end to end, each vertex } \rOut{\vect{s}_v} \text{ a crossing}
```

```skimage
lines = measure.find_contours(field, level)
```

```rust
fn marching_squares_contours(field: ArrayView1<f64>, shape: (usize, usize), level: f64, spacing: (f64, f64)) -> Vec<Array2<f64>> {
    let (rows, columns) = shape;
    let f = |i: usize, j: usize| field[i * columns + j];
    // θ(a, b) = (c − a) / (b − a), 0 when they are equal
    let fraction = |a: f64, b: f64| if a == b { 0.0 } else { (level - a) / (b - a) };
    let mut segments: Vec<([f64; 2], [f64; 2])> = Vec::new();
    for i in 0..rows - 1 {
        for j in 0..columns - 1 {
            let (ul, ur, ll, lr) = (f(i, j), f(i, j + 1), f(i + 1, j), f(i + 1, j + 1));
            // a square with a missing corner draws nothing
            if ul.is_nan() || ur.is_nan() || ll.is_nan() || lr.is_nan() {
                continue;
            }
            let case = (ul > level) as u8 | ((ur > level) as u8) << 1 | ((ll > level) as u8) << 2 | ((lr > level) as u8) << 3;
            let (r, c) = (i as f64, j as f64);
            // the crossings on the four edges, as (row, column)
            let top = [r, c + fraction(ul, ur)];
            let bottom = [r + 1.0, c + fraction(ll, lr)];
            let left = [r + fraction(ul, ll), c];
            let right = [r + fraction(ur, lr), c + 1.0];
            // which corners lie above c picks the segments; the saddles join the low corners
            let pairs: &[([f64; 2], [f64; 2])] = match case {
                1 => &[(top, left)],
                2 => &[(right, top)],
                3 => &[(right, left)],
                4 => &[(left, bottom)],
                5 => &[(top, bottom)],
                6 => &[(right, top), (left, bottom)],
                7 => &[(right, bottom)],
                8 => &[(bottom, right)],
                9 => &[(top, left), (bottom, right)],
                10 => &[(bottom, top)],
                11 => &[(bottom, left)],
                12 => &[(left, right)],
                13 => &[(top, right)],
                14 => &[(left, top)],
                _ => &[],
            };
            // a segment of no length (the level met at a corner) is dropped
            segments.extend(pairs.iter().filter(|(a, b)| a != b));
        }
    }
    // chain the segments end to end: each start meets at most one end
    let key = |p: [f64; 2]| (p[0].to_bits(), p[1].to_bits());
    let starts: HashMap<_, usize> = segments.iter().enumerate().map(|(k, s)| (key(s.0), k)).collect();
    let ends: HashSet<_> = segments.iter().map(|s| key(s.1)).collect();
    let mut used = vec![false; segments.len()];
    let mut lines = Vec::new();
    // open lines first, from a start that no segment ends at; then the closed loops
    let order: Vec<usize> = (0..segments.len())
        .filter(|&k| !ends.contains(&key(segments[k].0)))
        .chain(0..segments.len())
        .collect();
    for first in order {
        if used[first] {
            continue;
        }
        let mut vertices = vec![segments[first].0];
        let mut k = first;
        while !used[k] {
            used[k] = true;
            vertices.push(segments[k].1);
            match starts.get(&key(segments[k].1)) {
                Some(&next) => k = next,
                None => break,
            }
        }
        // (row, column) scaled by the spacing
        lines.push(Array2::from_shape_fn((vertices.len(), 2), |(v, a)| {
            vertices[v][a] * if a == 0 { spacing.0 } else { spacing.1 }
        }));
    }
    lines
}
```

## Sources

- Lorensen and Cline (1987), Marching cubes: A high resolution 3D surface construction algorithm, Proceedings of the 14th annual conference on Computer graphics and interactive techniques, 163–169, [doi:10.1145/37401.37422](https://doi.org/10.1145/37401.37422)
- Maple (None), Geometric design and space planning using the marching squares and marching cube algorithms, 2003 International Conference on Geometric Modeling and Graphics, 2003. Proceedings, 90–95, [doi:10.1109/GMAG.2003.1219671](https://doi.org/10.1109/GMAG.2003.1219671)
