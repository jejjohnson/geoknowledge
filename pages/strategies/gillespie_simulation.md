# gillespie_simulation

Also called: stochastic simulation algorithm, SSA.

Taught in: chemistry biology (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Simulate a network of reactions one event at a time, drawing when the next reaction happens and which one it is from their propensities, for counts too small for rate equations.

## What the name hides

That it is exact for a well-mixed volume only.
That one run is one draw, so an answer is a statistic over many runs.
That every event is simulated, which is slow once the counts are large enough for the rate equations to be right.

## In maths

```text
a_j(x) = k_j Π_i C(x_i, r_ij) by mass action, C the binomial coefficient (zero when x_i < r_ij); a₀ = Σ_j a_j; τ ~ Exp(a₀); P(reaction j) = a_j / a₀; x ← x + S_{:j}. A fixed number of events: once a₀ = 0 the state stays and the clock is infinite
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `counts` | (species) | `1` |
| input | `stoichiometry` | (species, reaction) | `1` |
| input | `rate_constants` | (reaction) | `s-1` |
| input | `reactant_orders` | (species, reaction) | `1` |
| output | `path` | (event, species) | `1` |
| output | `times` | (event) | `s` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `one_draw_of_small_counts` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*R` | illustrative |
| memory | `E*S` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "gillespie", "stochastic_simulation", "propensity" and "master_equation".
No library simulates reactions event by event.

## Other notations

```tex
\rEst{a_j} = \rIn{k_j} \prod_i \binom{\rIn{x_i}}{\rIn{r_{ij}}}, \rEst{a_0} = \sum_j \rEst{a_j}, \rEst{\tau} \sim \mathrm{Exp}(\rEst{a_0})
P(j) = \rEst{a_j} / \rEst{a_0}, \rOut{\vect{x}_e} = \rOut{\vect{x}_{e-1}} + \rIn{S_{ij}}|_{j}, \rOut{t_e} = \rOut{t_{e-1}} + \rEst{\tau}
```

```numpy
tau = rng.exponential(1.0 / propensities.sum())
reaction = rng.choice(len(propensities), p=propensities / propensities.sum())
```

```jax
def gillespie_simulation(
    counts: Float[Array, "species"],
    stoichiometry: Float[Array, "species reaction"],
    rate_constants: Float[Array, "reaction"],
    reactant_orders: Float[Array, "species reaction"],
    *,
    events: int = 1000,
    key: PRNGKeyArray,
) -> tuple[Float[Array, "event species"], Float[Array, "event"]]:
    def step(carry, step_key):
        state, clock = carry
        # log C(x_i, r_ij) = log Γ(x+1) − log Γ(r+1) − log Γ(x−r+1), zero propensity when x_i < r_ij
        enough = einx.greater_equal("species, species reaction -> species reaction", state, reactant_orders)
        spare = einx.subtract("species, species reaction -> species reaction", state, reactant_orders)
        log_numerator = jax.scipy.special.gammaln(state + 1.0)
        log_denominator = jax.scipy.special.gammaln(reactant_orders + 1.0) + jax.scipy.special.gammaln(jnp.maximum(spare, 0.0) + 1.0)
        log_choose = einx.subtract("species, species reaction -> species reaction", log_numerator, log_denominator)
        log_choose = jnp.where(enough, log_choose, -jnp.inf)
        # log a_j = log k_j + Σ_i log C(x_i, r_ij)
        log_propensity = jnp.log(rate_constants) + einx.sum("[species] reaction", log_choose)
        # a₀ = Σ_j a_j
        total = jnp.sum(jnp.exp(log_propensity))
        wait_key, choice_key = jax.random.split(step_key)
        # τ ~ Exp(a₀); with a₀ = 0 the wait is infinite
        wait = jax.random.exponential(wait_key, dtype=state.dtype) / total
        # j with probability a_j / a₀
        reaction = jax.random.categorical(choice_key, log_propensity)
        # x ← x + S_{:j}, unless nothing can happen
        moved = state + stoichiometry[:, reaction]
        new_state = jnp.where(total > 0, moved, state)
        new_clock = clock + wait
        return (new_state, new_clock), (new_state, new_clock)

    keys = jax.random.split(key, events)
    start = (counts, jnp.zeros((), counts.dtype))
    _, (path, times) = jax.lax.scan(step, start, keys)
    return path, times
```

```rust
fn gillespie_simulation(
    counts: ArrayView1<f64>,
    stoichiometry: ArrayView2<f64>,
    rate_constants: ArrayView1<f64>,
    reactant_orders: ArrayView2<f64>,
    events: usize,
    rng: &mut impl Rng,
) -> (Array2<f64>, Array1<f64>) {
    let (species, reactions) = stoichiometry.dim();
    let (mut state, mut clock) = (counts.to_owned(), 0.0);
    let (mut path, mut times) = (Array2::zeros((events, species)), Array1::zeros(events));
    for e in 0..events {
        // a_j = k_j Π_i C(x_i, r_ij), C(x, r) = Π_{m<r} (x − m)/(m + 1), zero when x < r
        let propensities: Vec<f64> = (0..reactions)
            .map(|j| {
                let choose: f64 = (0..species)
                    .map(|i| (0..reactant_orders[[i, j]] as usize).map(|m| (state[i] - m as f64) / (m as f64 + 1.0)).product::<f64>())
                    .product();
                rate_constants[j] * choose
            })
            .collect();
        // a₀ = Σ_j a_j
        let total: f64 = propensities.iter().sum();
        if total > 0.0 {
            // τ ~ Exp(a₀)
            clock += -(1.0 - rng.gen_range(0.0..1.0_f64)).ln() / total;
            // j with probability a_j / a₀
            let target = rng.gen_range(0.0..1.0_f64) * total;
            let mut running = 0.0;
            let reaction = propensities
                .iter()
                .position(|&a| {
                    running += a;
                    running > target
                })
                .unwrap_or(reactions - 1);
            // x ← x + S_{:j}
            state += &stoichiometry.column(reaction);
        } else {
            // nothing can happen: the wait is infinite
            clock = f64::INFINITY;
        }
        path.row_mut(e).assign(&state);
        times[e] = clock;
    }
    (path, times)
}
```

## Sources

- Gillespie (1977), J. Phys. Chem. 81, 2340–2361, [doi:10.1021/j100540a008](https://doi.org/10.1021/j100540a008)
