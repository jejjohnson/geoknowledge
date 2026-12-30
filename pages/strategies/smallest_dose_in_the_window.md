# smallest_dose_in_the_window

Also called: dosing regimen in a therapeutic window, least total dose that stays in range.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: algorithm.
Layer: domain.

Choose how much to give and how many hours apart, as little in total as possible, so that once the levels have settled the lowest of them still works and the highest does no harm.

## What the name hides

That it plans the settled state and not the first day, so the level is below the range until it has built up, unless a larger first dose is given.
That the range it keeps to is the one published for people in general, not this person's.
That every dose is taken exactly on time.
And that it answers with the spacing it tried that is cheapest, so a spacing between two of them may be cheaper still.

## In maths

```text
for each spacing τ of the K tried, c_ss(t)/D = (k_a / V (k_a − k_e)) (e^{−k_e t} / (1 − e^{−k_e τ}) − e^{−k_a t} / (1 − e^{−k_a τ})) for 0 ≤ t ≤ τ; D(τ) = c_low / (c_ss(τ)/D), kept if D(τ) max_t c_ss(t)/D < c_high; the τ with the least D(τ)/τ, its doses written at 0, τ, 2τ, … within T
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `rates` | (param) | `{parameter}` |
| output | `doses` | (time) | `{amount}` |

Settings: `lowest` = `10.0`, `highest` = `20.0`, `spacings` = `24`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_total_cost` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `14*K + T` | derived: for each of the K spacings, the settled level per milligram at its trough and at its crest, two exponentials each, the crest itself, and the doses written once |
| memory | `T + K` | derived: the hours of the plan, and what each spacing would cost |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `which_dose_stays_in_the_safe_range`, clause `choose_the_dose`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The same ten libraries, for: optimal_control, setpoint, schedule, dose. sesmax-experiment has schedules, which say when a stage of a run is due; nothing plans a sequence of inputs that holds a state inside a range.

## Other notations

```tex
\frac{c_\text{ss}(t)}{\rEst{D}} = \frac{\rIn{\theta_1}}{\rIn{\theta_3} (\rIn{\theta_1} - \rIn{\theta_2})} \left( \frac{e^{-\rIn{\theta_2} t}}{1 - e^{-\rIn{\theta_2} \rPar{\tau}}} - \frac{e^{-\rIn{\theta_1} t}}{1 - e^{-\rIn{\theta_1} \rPar{\tau}}} \right)
t^\star(\rPar{\tau}) = \frac{1}{\rIn{\theta_1} - \rIn{\theta_2}} \log \frac{\rIn{\theta_1} (1 - e^{-\rIn{\theta_2} \rPar{\tau}})}{\rIn{\theta_2} (1 - e^{-\rIn{\theta_1} \rPar{\tau}})}
\rEst{D}(\rPar{\tau}) = \rPar{c_\text{low}} \Big/ \frac{c_\text{ss}(\rPar{\tau})}{\rEst{D}}, \text{ kept if } \rEst{D}(\rPar{\tau}) \frac{c_\text{ss}(t^\star)}{\rEst{D}} < \rPar{c_\text{high}}
\rOut{d_t} = \rEst{D}(\rPar{\tau}^\star) \text{ where } t \bmod \rPar{\tau}^\star = 0, \text{ with } \rPar{\tau}^\star = \mathrm{argmin}_{\rPar{\tau}} \rEst{D}(\rPar{\tau}) / \rPar{\tau}
```

```numpy
doses = np.where(np.arange(hours) % best_spacing == 0, best_dose, 0.0)
```

```jax
def smallest_dose_in_the_window(
    rates: Float[Array, "param"],
    *,
    hours: int,
    lowest: float = 10.0,
    highest: float = 20.0,
    spacings: int = 24,
) -> Float[Array, "time"]:
    absorption, clearance, volume = rates
    clock = jnp.arange(hours, dtype=rates.dtype)
    # two equal rates make the chain 0/0, so hold them a hair apart instead
    tiny = jnp.asarray(1e-6, rates.dtype)
    gap = absorption - clearance
    absorption = clearance + jnp.where(jnp.abs(gap) < tiny, tiny, gap)
    shape = absorption / (volume * (absorption - clearance))

    def per_milligram(hour, spacing):
        # the settled level per mg given, `hour` hours after a dose
        built_up = lambda rate: jnp.exp(-rate * hour) / -jnp.expm1(-rate * spacing)
        return shape * (built_up(clearance) - built_up(absorption))

    def cost_of(spacing):
        # the level crests between two doses, at an hour the two exponentials give
        rise = -jnp.expm1(-clearance * spacing)
        fall = -jnp.expm1(-absorption * spacing)
        crest = jnp.log(absorption * rise / (clearance * fall)) / (absorption - clearance)
        crest = jnp.clip(crest, 0.0, spacing)
        # the dose that puts the lowest level exactly where the drug starts to work
        dose = lowest / per_milligram(spacing, spacing)
        peak = dose * per_milligram(crest, spacing)
        # a spacing whose highest level reaches the harm is no use at any dose
        return jnp.where(peak < highest, dose / spacing, jnp.inf), dose

    tried = jnp.arange(1, spacings + 1, dtype=rates.dtype)
    per_hour, dose = jax.vmap(cost_of)(tried)
    best = jnp.argmin(per_hour)
    # the dose at every spacing-th hour of the plan, and nothing in between
    given = jnp.where(jnp.mod(clock, tried[best]) == 0, dose[best], 0.0)
    doses = jnp.where(jnp.isfinite(per_hour[best]), given, jnp.nan)
    return doses
```

```rust
fn smallest_dose_in_the_window(rates: ArrayView1<f64>, hours: usize, lowest: f64, highest: f64, spacings: usize) -> Array1<f64> {
    let (mut absorption, clearance, volume) = (rates[0], rates[1], rates[2]);
    // two equal rates make the chain 0/0, so hold them a hair apart instead
    let gap = absorption - clearance;
    absorption = clearance + if gap.abs() < 1e-6 { 1e-6 } else { gap };
    let shape = absorption / (volume * (absorption - clearance));
    // the settled level per mg given, at t hours after a dose given every τ hours
    let per_milligram = |t: f64, spacing: f64| {
        let built_up = |rate: f64| (-rate * t).exp() / -(-rate * spacing).exp_m1();
        shape * (built_up(clearance) - built_up(absorption))
    };
    let mut best: Option<(f64, f64, usize)> = None;
    for spacing in 1..=spacings {
        let spacing_hours = spacing as f64;
        // the level crests between two doses, at an hour the two exponentials give
        let rise = -(-clearance * spacing_hours).exp_m1();
        let fall = -(-absorption * spacing_hours).exp_m1();
        let crest = ((absorption * rise) / (clearance * fall)).ln() / (absorption - clearance);
        let crest = crest.clamp(0.0, spacing_hours);
        // the dose that puts the lowest level exactly where the drug starts to work
        let dose = lowest / per_milligram(spacing_hours, spacing_hours);
        let peak = dose * per_milligram(crest, spacing_hours);
        // a spacing whose highest level reaches the harm is no use at any dose
        if peak < highest && best.is_none_or(|(cost, _, _)| dose / spacing as f64 < cost) {
            best = Some((dose / spacing as f64, dose, spacing));
        }
    }
    match best {
        // the dose at every spacing-th hour of the plan, and nothing in between
        Some((_, dose, spacing)) => Array1::from_shape_fn(hours, |t| if t % spacing == 0 { dose } else { 0.0 }),
        None => Array1::from_elem(hours, f64::NAN),
    }
}
```

## Principles it rests on

- `first_order_rate`: A substance leaving a well-mixed store by one route leaves at a rate proportional to how much is there, so the same share of it goes in every unit of time and the amount falls by a constant factor, until something along the route saturates and the rate stops rising with the amount.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.

## What would retire it

a published range for this drug that is not a floor and a ceiling on the level, or a trial in which holding the settled trough at the floor leaves people under-treated.

## Sources

- Gibaldi and Perrier (1982), Pharmacokinetics, 2nd ed., Marcel Dekker, chapter 3 (multiple dosing and the settled state)
- Gondal and Zulfiqar (2026), Aminophylline, StatPearls, https://www.ncbi.nlm.nih.gov/books/NBK545175/ (the range of 10 to 20 mg/L in adults, and harm above 20)

Last looked up on 2026-12-29.
