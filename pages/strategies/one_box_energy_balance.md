# one_box_energy_balance

Taught in: physics (chapter 13).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: domain.

The planet as one heat store: the heat it is gaining is the forcing less what the warming itself radiates away, and the warming is whatever that gain has filled the store with.

## What the name hides

That there is one store.
The real ocean has a fast surface layer and a slow deep one, so the warming rises faster at first and then keeps creeping up for centuries, and a single capacity cannot do both: fit it to the first fifty years and it understates the warming still owed.
It also takes the heat the planet radiates as a straight line in the warming with one fixed slope, when the slope itself changes as the warming spreads from the tropics to the poles.
And the step is its own error: a year at a time overshoots the continuous balance by about three per cent of the rise over a decade at lambda dt / C = 0.10, and past lambda dt / C = 2 it does not converge at all, which is the stability limit its precondition names.

## In maths

```text
C dT/dt = F(t) - lambda T, stepped as T_{n+1} = T_n + (F_n - lambda T_n) dt / C; the warming stops at F / lambda, and comes within 1/e of it after C / lambda
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forcing` | ({sample}) | `W m-2` |
| input | `start` | scalar | `degC` |
| input | `feedback` | scalar | `W m-2 degC-1` |
| input | `capacity` | scalar | `J m-2 degC-1` |
| input | `step` | scalar | `s` |
| output | `warming` | ({sample}) | `degC` |

## What it assumes as a model

It answers `card.climate`.

| Slot | Says |
| --- | --- |
| energy kept: as | budget |
| energy kept: held | by construction |
| space | one box |
| time | at steps |
| edge | values given |
| differences | ignored |
| sharing | one for all |
| leaves out | carbon put in and drawn down, heat going into the deep ocean, sunlight taken in |
| heat held back by the air: process | input |
| heat held back by the air: reads | another field |
| heat held back by the air: form | formula |
| heat held back by the air: enters | added term |
| heat held back by the air: grade | C |
| heat radiated to space: process | decay |
| heat radiated to space: law | a warm body glows as its temperature to the fourth |
| heat radiated to space: reads | own element |
| heat radiated to space: form | constant |
| heat radiated to space: enters | added term |
| heat radiated to space: grade | B |
| doubt in nowhere | yes |
| data: sample | a series |
| data: family | undecided |
| data: hidden | nothing hidden |
| data: grouped by | ungrouped |
| data: given | moment |
| data: joined | the average follows |
| data: memory | no past |

Read by the script from what is said above: each step: exact.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | `step_within_stability_limit` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: admitted. It is in the plan selection chose.
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: grep -rinE "energy.balance|one.box|restoring|nudg" over the src/ of sesmax (packages/*/src), gridax (packages/*/src), integrix and diagnostix: 28 hits, all but one group of them the back-and-forth nudging of data assimilation (sesmax/packages/sesmax-experiment/src/sesmax_experiment/_src/covariance_pull.py, line 170, and nudging_ensemble.py).
The one structural match is sesmax-param's `RayleighRelaxation`, dq/dt = -r (q - q_ref) (packages/sesmax-param/src/sesmax_param/_src/parameterizations/damping.py, line 16, at 2f8e91075ca9c8dbbe3d83df42993dccf36e87f0, read), which is this balance rearranged: a relaxation at rate lambda / C towards F / lambda.
It differs in that its reference is a field fixed in time, not a path that moves year by year, and that it returns a tendency for a solver rather than a path.
The step itself is integrix's (src/integrix/_src/march/_erk.py, `ForwardEulerDfx`, line 56, at d5ee6f908eef9f6d56cd950077f90463732831d9), so a stack implementation of this entry is that relaxation with a time-varying reference, marched by integrix.

## Other notations

```tex
\rOut{T_1} = \rIn{T_0}
\rOut{T_{t+1}} = \rOut{T_t} + (\rIn{F_t} - \rIn{\lambda} \rOut{T_t}) \rIn{\Delta t} / \rIn{C}
```

```numpy
warming = np.empty_like(forcing)
warming[0] = start
for t in range(1, forcing.size):
    warming[t] = warming[t - 1] + (forcing[t - 1] - feedback * warming[t - 1]) * step / capacity
```

```jax
def one_box_energy_balance(
    forcing: Float[Array, "sample"],
    start: Float[Array, ""],
    feedback: Float[Array, ""],
    capacity: Float[Array, ""],
    step: Float[Array, ""],
) -> Float[Array, "sample"]:
    # C dT/dt = F - λ T, one step at a time
    def ahead(warming, force):
        return warming + (force - feedback * warming) * step / capacity, warming
    _, path = jax.lax.scan(ahead, start, forcing)
    return path
```

```rust
fn one_box_energy_balance(forcing: ArrayView1<f64>, start: f64, feedback: f64, capacity: f64, step: f64) -> Array1<f64> {
    // C dT/dt = F - λ T, one step at a time
    let mut warming = Array1::zeros(forcing.len());
    let mut here = start;
    for (t, &force) in forcing.iter().enumerate() {
        warming[t] = here;
        here += (force - feedback * here) * step / capacity;
    }
    warming
}
```

## What would retire it

a run of a general circulation model, forced the same way and with its own feedback parameter measured from it, whose global mean warming stays outside this box's path by more than a tenth of a degree for the first fifty years

## Sources

- Gregory, Ingram, Palmer, Jones, Stott, Thorpe, Lowe, Johns and Williams (2004), A new method for diagnosing radiative forcing and climate sensitivity, Geophysical Research Letters 31, L03205, [doi:10.1029/2003GL018747](https://doi.org/10.1029/2003GL018747) (the forcing and the feedback read off one run of this balance)
- Held, Winton, Takahashi, Delworth, Zeng and Vallis (2010), Probing the fast and slow components of global warming by returning abruptly to preindustrial forcing, Journal of Climate 23, 2418-2427, [doi:10.1175/2009JCLI3466.1](https://doi.org/10.1175/2009JCLI3466.1) (the fast store and the slow one, which is what this box leaves out)
- Geoffroy, Saint-Martin, Olivie, Voldoire, Bellon and Tyteca (2013), Transient climate response in a two-layer energy-balance model. Part I, Journal of Climate 26, 1841-1857, [doi:10.1175/JCLI-D-12-00195.1](https://doi.org/10.1175/JCLI-D-12-00195.1) (the two-layer solution, and the capacities fitted to sixteen models)

Last looked up on 2026-12-30.
