# time_scale_conversion

Taught in: geospatial (chapter 12).

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Convert an instant between civil time (UTC) and a uniform time scale (TAI, GPS time) by adding the leap seconds in force at that date.

## What the name hides

That UTC is not uniform: a minute can hold 61 seconds, so differences of UTC stamps are off by the leap seconds between them.
That the table of leap seconds is data, published and changing, not a formula.
That no more are added from 20 May 2027, so from then on the difference stays what it is on that day.

## In maths

```text
TAI = UTC + ΔAT(date), ΔAT = 10 s from 1972-01-01 and one more at each of the 27 leap seconds since (37 s from 2017-01-01, IERS Bulletin C 70); UTC as POSIX seconds, which skip the leap seconds, and TAI as seconds from the same epoch; before 1972 UTC was not stepped by whole seconds, and the result is NaN; GPS = TAI − 19 s
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `utc` | ({element}) | `s` |
| output | `tai` | ({element}) | `s` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_instant_on_a_uniform_scale` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: admitted. It is in the plan selection chose.
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: wrong answer (asked for dimensionless_groups; it gives same_instant_on_a_uniform_scale).
- `heights_above_the_geoid`, clause `subtract_geoid`: wrong answer (asked for height_above_the_geoid; it gives same_instant_on_a_uniform_scale).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: leap second, tai, gps time.
Plumax's TimeAxis counts UTC seconds from a start.

## Other notations

```tex
\rOut{t_{\text{TAI},i}} = \rIn{t_{\text{UTC},i}} + \rCon{\Delta_{\text{AT}}(t)}|_{t = \rIn{t_{\text{UTC},i}}}
```

```astropy
tai = Time(utc, scale='utc').tai
```

```jax
def time_scale_conversion(utc: Float[Array, "element"]) -> Float[Array, "element"]:
    # the start of each step of ΔAT, in POSIX seconds: 1972-01-01, 1972-07-01, 1973-01-01, …, 2017-01-01
    steps = jnp.array([63072000, 78796800, 94694400, 126230400, 157766400, 189302400, 220924800, 252460800, 283996800, 315532800, 362793600, 394329600, 425865600, 489024000, 567993600, 631152000, 662688000, 709948800, 741484800, 773020800, 820454400, 867715200, 915148800, 1136073600, 1230768000, 1341100800, 1435708800, 1483228800], dtype=utc.dtype)
    # ΔAT = 10 s at the first step, one more at each later one
    in_force = jnp.searchsorted(steps, utc, side="right")
    offset = 9.0 + in_force
    # TAI = UTC + ΔAT, and NaN before 1972
    tai = jnp.where(in_force > 0, utc + offset, jnp.nan)
    return tai
```

```rust
fn time_scale_conversion(utc: ArrayView1<f64>) -> Array1<f64> {
    // the start of each step of ΔAT, in POSIX seconds: 1972-01-01, 1972-07-01, 1973-01-01, …, 2017-01-01
    let steps: [f64; 28] = [63072000.0, 78796800.0, 94694400.0, 126230400.0, 157766400.0, 189302400.0, 220924800.0, 252460800.0, 283996800.0, 315532800.0, 362793600.0, 394329600.0, 425865600.0, 489024000.0, 567993600.0, 631152000.0, 662688000.0, 709948800.0, 741484800.0, 773020800.0, 820454400.0, 867715200.0, 915148800.0, 1136073600.0, 1230768000.0, 1341100800.0, 1435708800.0, 1483228800.0];
    utc.mapv(|t| {
        // ΔAT = 10 s at the first step, one more at each later one
        let in_force = steps.partition_point(|&s| s <= t);
        // TAI = UTC + ΔAT, and NaN before 1972
        if in_force == 0 { f64::NAN } else { t + 9.0 + in_force as f64 }
    })
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `leap_seconds_are_announced`: Civil time (UTC) is kept close to the turning of the Earth by adding a second when the people who measure the turning announce one, so its distance from atomic time is a table to look up and not a law to compute. Made by the International Telecommunication Union (the International Earth Rotation and Reference Systems Service announces each second), in force from 1972-01-01 until 2027-05-20.

## Sources

- Nelson et al. (2001), The leap second: its history and possible future, Metrologia 38, 509–529, [doi:10.1088/0026-1394/38/6/6](https://doi.org/10.1088/0026-1394/38/6/6)
