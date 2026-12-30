# one_box_model

Also called: box model, residence time.

Taught in: chemistry biology (chapter 24).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Carry the burden of a well-mixed reservoir forward in time: what enters, minus the burden over its lifetime.

## What the name hides

That the reservoir is well mixed and the lifetime constant: methane's lifetime grows as methane uses up OH, so a pulse decays more slowly than the steady lifetime says.
That a hemisphere or a layer that mixes slowly needs a second box.

## In maths

```text
dM/dt = E − M / τ with E linear between its samples (as np.interp), integrated exactly: over a step h with a = h/τ, M_{k+1} = e^{−a} M_k + E_k τ (1 − e^{−a}) + (E_{k+1} − E_k)(τ − τ² (1 − e^{−a}) / h), 1 − e^{−a} by expm1; τ = 9.1 years, the entry's setting, as the default
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `emissions` | (time) | `{mass} s-1` |
| input | `initial_burden` | scalar | `{mass}` |
| input | `times` | (time) | `s` |
| output | `burden` | (time) | `{mass}` |

Settings: `lifetime_years` = `9.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `burden_over_time` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "box_model", "one_box", "lifetime" and "burden". plumax's inversions estimate sources from columns, not a global burden; no library steps a well-mixed reservoir.

## Other notations

```tex
\frac{\mathrm{d}M}{\mathrm{d}t} = E - \frac{M}{\rPar{\tau}}, \text{ so } \rOut{M_{k+1}} = e^{-\rEst{a_k}} \rOut{M_k} + \rIn{E_k} \rPar{\tau} (1 - e^{-\rEst{a_k}}) + (\rIn{E_{k+1}} - \rIn{E_k}) \left( \rPar{\tau} - \frac{\rPar{\tau}^2 (1 - e^{-\rEst{a_k}})}{\rEst{h_k}} \right)
\rEst{h_k} = \rIn{t_{k+1}} - \rIn{t_k}, \rEst{a_k} = \rEst{h_k} / \rPar{\tau}, \rOut{M_k}|_{k=0} = \rIn{M_0}
```

```numpy
burden = scipy.integrate.solve_ivp(lambda t, m: np.interp(t, times, emissions) - m / lifetime, (times[0], times[-1]), [initial_burden], t_eval=times).y[0]
```

```jax
def one_box_model(
    emissions: Float[Array, "time"],
    initial_burden: Float[Array, ""],
    times: Float[Array, "time"],
    *,
    lifetime: float = 287170560.0,
) -> Float[Array, "time"]:
    # h = t_{k+1} − t_k and 1 − e^{−a}, a = h/τ; τ defaults to 9.1 years in seconds
    steps = jnp.diff(times)
    decayed = -jnp.expm1(-steps / lifetime)
    # E_k τ (1 − e^{−a}), what a constant E adds over the step
    constant_part = emissions[:-1] * lifetime * decayed
    # (E_{k+1} − E_k)(τ − τ² (1 − e^{−a}) / h), what the ramp adds
    ramp_part = jnp.diff(emissions) * (lifetime - lifetime**2 * decayed / steps)
    forcing = constant_part + ramp_part
    retained = 1.0 - decayed

    def advance(burden, step_inputs):
        kept, added = step_inputs
        # M_{k+1} = e^{−a} M_k + forcing
        following = kept * burden + added
        return following, following

    _, later = jax.lax.scan(advance, initial_burden, (retained, forcing))
    burden = jnp.concatenate([jnp.atleast_1d(initial_burden), later])
    return burden
```

```rust
fn one_box_model(emissions: ArrayView1<f64>, initial_burden: f64, times: ArrayView1<f64>, lifetime: f64) -> Array1<f64> {
    let mut burden = Array1::zeros(times.len());
    burden[0] = initial_burden;
    for k in 0..times.len() - 1 {
        // h = t_{k+1} − t_k and 1 − e^{−a}, a = h/τ
        let step = times[k + 1] - times[k];
        let decayed = -(-step / lifetime).exp_m1();
        // E_k τ (1 − e^{−a}) + (E_{k+1} − E_k)(τ − τ² (1 − e^{−a}) / h)
        let constant_part = emissions[k] * lifetime * decayed;
        let ramp_part = (emissions[k + 1] - emissions[k]) * (lifetime - lifetime * lifetime * decayed / step);
        // M_{k+1} = e^{−a} M_k + both
        burden[k + 1] = (1.0 - decayed) * burden[k] + constant_part + ramp_part;
    }
    burden
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.

## Sources

- Jacob (1999), Introduction to Atmospheric Chemistry, Princeton University Press
