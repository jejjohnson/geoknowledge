# one_sample_t_statistic

Also called: Student's t, one-sample t-test.

Taught in: maths (chapter 8).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `verify`, a kind of `estimation`.
Rung: primitive.
Layer: general.

How far the mean of some samples lies from a claimed value, counted in standard errors of the mean: past about two and a third for nine samples, chance alone would give so wide a gap less than one time in twenty.

## What the name hides

That it does not say the claim is right when the number is small: a few scattered samples agree with almost anything, and more of them at the same mean and spread would sooner or later disagree.
That the limit to hold it against depends on how many samples there are, 2.306 for nine and falling towards 1.96.
That the samples are drawn apart from one another and not too lopsided, where nine dates from one valley may be worth fewer.
The spread is the one that divides by one less than the count.

## In maths

```text
t = (x̄ − μ₀) / (s / √n)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample_mean` | scalar | `{value}` |
| input | `sample_spread` | scalar | `{value}` |
| input | `sample_count` | scalar | `1` |
| input | `claimed_value` | scalar | `{value}` |
| output | `gap` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gap_in_standard_errors` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/diagnostix** (GeoNumerics), read.
- [`diebold_mariano`](https://github.com/jejjohnson/diagnostix/blob/cf1eeeb60994fcd362ad3d53e4cc04866000595b/src/diagnostix/_src/skill/comparison.py#L81) in `src/diagnostix/_src/skill/comparison.py`

How the code differs from this entry:
It compares two forecasts by the mean of the difference of their losses.
For a forecast one step ahead its statistic is this one with a claimed value of nought, worked out from the samples and not from their mean and spread.

## Other notations

```tex
\rOut{t} = \frac{\rIn{\bar{x}} - \rIn{\mu_0}}{\rIn{s} / \sqrt{\rIn{n}}}
```

```numpy
# s / √n, the standard error of the mean
standard_error = sample_spread / np.sqrt(sample_count)
# t = (x̄ − μ₀) / (s / √n)
gap = (sample_mean - claimed_value) / standard_error
```

```jax
def one_sample_t_statistic(
    sample_mean: Float[Array, ""],
    sample_spread: Float[Array, ""],
    sample_count: Float[Array, ""],
    claimed_value: Float[Array, ""],
) -> Float[Array, ""]:
    # s / √n, the standard error of the mean
    standard_error = sample_spread / jnp.sqrt(sample_count)
    # t = (x̄ − μ₀) / (s / √n)
    gap = (sample_mean - claimed_value) / standard_error
    return gap
```

```rust
fn one_sample_t_statistic(
    sample_mean: f64,
    sample_spread: f64,
    sample_count: f64,
    claimed_value: f64,
) -> f64 {
    // t = (x̄ − μ₀) / (s / √n), the gap over the standard error of the mean
    (sample_mean - claimed_value) / (sample_spread / sample_count.sqrt())
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Student (1908), The probable error of a mean, Biometrika 6, 1-25, [doi:10.1093/biomet/6.1.1](https://doi.org/10.1093/biomet/6.1.1)

Last looked up on 2026-12-30.
