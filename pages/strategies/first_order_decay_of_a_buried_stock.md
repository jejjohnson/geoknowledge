# first_order_decay_of_a_buried_stock

Also called: first-order decay model, FOD model, landfill gas model, LandGEM.

Taught in: chemistry biology (chapter 16).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The gas a buried stock of organic matter gives off in a year, and how much of it reaches the air: each deposit decays at a first-order rate, so the gas made is that rate times what each deposit still holds, summed over the deposits, and what escapes is what the cover does not eat.

## What the name hides

That the rate and the gas each unit of stock can give are fits, not measurements of this stock: for municipal waste the measured rate runs from about 0.02 a year in dry ground to 0.07 in wet, which is a factor of two and a bit in the answer, and the same tonnage can hold half as much gas again depending on how much of it was food and paper.
That the share the cover eats is taken as one number where it varies over a tip by the season and the wind.
That the stock is assumed to have been laid down and left: a tip that is dug up, flared or drained does not follow its own curve.
And that this answers the gas a stock gives off, which is what a plume would have to carry only if nothing captures it first.

## In maths

```text
G = sum_i k y M_i exp(-k t_i), the gas made in a year by deposits of mass M_i laid down t_i years ago, each decaying at the first-order rate k and holding y of gas per unit of mass; then E = (1 - x) G, with x the share the cover eats before it reaches the air
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `stock_placed` | ({deposit}) | `{mass}` |
| input | `years_since` | ({deposit}) | `{time}` |
| input | `decay_rate` | scalar | `{time}-1` |
| input | `gas_per_unit` | scalar | `{mass} {mass}-1` |
| input | `share_eaten` | scalar | `1` |
| output | `escaping` | scalar | `{mass} {time}-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gas_a_buried_stock_gives_off` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one exponential and one product per deposit |
| memory | `n` | derived: one term per deposit |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives gas_a_buried_stock_gives_off).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives gas_a_buried_stock_gives_off).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives gas_a_buried_stock_gives_off).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives gas_a_buried_stock_gives_off).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives gas_a_buried_stock_gives_off).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives gas_a_buried_stock_gives_off).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives gas_a_buried_stock_gives_off).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_buried_stock_gives_off).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives gas_a_buried_stock_gives_off).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives gas_a_buried_stock_gives_off).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives gas_a_buried_stock_gives_off).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: admitted. It is in the plan selection chose.
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives gas_a_buried_stock_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives gas_a_buried_stock_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives gas_a_buried_stock_gives_off).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives gas_a_buried_stock_gives_off).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives gas_a_buried_stock_gives_off).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives gas_a_buried_stock_gives_off).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives gas_a_buried_stock_gives_off).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives gas_a_buried_stock_gives_off).

## In GeoStack

Searched for and not found.
Searched: grep -rilE "first_order_decay|landfill|enteric|rumen" --include=*.py over every /home/user/*/src/ of the libraries cloned here matches only the letters of "instrument" (diagnostix _src/skill/parametric.py, functax _src/interp/_plan.py, geobench kb/backends/libraries/emissions.py, geobench worlds/); grep -rilE "waste|manure" over the same matches prose in filterax _smc/_tempering.py and plumax population/_src/intensity.py.
No library in the stack decays a buried stock.

## Other notations

```tex
\rEst{G} = \sum_i \rPar{k} \rPar{y} \rIn{M_i} e^{-\rPar{k} \rIn{t_i}} \text{ so } \rOut{E} = (1 - \rPar{x}) \rEst{G}
```

```numpy
made = (decay_rate * gas_per_unit * stock_placed * np.exp(-decay_rate * years_since)).sum()
escaping = (1.0 - share_eaten) * made
```

```jax
def first_order_decay_of_a_buried_stock(
    stock_placed: Float[Array, "deposit"],
    years_since: Float[Array, "deposit"],
    decay_rate: Float[Array, ""],
    gas_per_unit: Float[Array, ""],
    share_eaten: Float[Array, ""],
) -> Float[Array, ""]:
    # what each deposit still holds, decaying at the same first-order rate
    holding = stock_placed * jnp.exp(-decay_rate * years_since)
    made = decay_rate * gas_per_unit * jnp.sum(holding)
    return (1.0 - share_eaten) * made
```

```rust
fn first_order_decay_of_a_buried_stock(
    stock_placed: ArrayView1<f64>,
    years_since: ArrayView1<f64>,
    decay_rate: f64,
    gas_per_unit: f64,
    share_eaten: f64,
) -> f64 {
    // what each deposit still holds, decaying at the same first-order rate
    let holding: f64 = stock_placed
        .iter()
        .zip(years_since.iter())
        .map(|(&m, &t)| m * (-decay_rate * t).exp())
        .sum();
    (1.0 - share_eaten) * decay_rate * gas_per_unit * holding
}
```

## Principles it rests on

- `buried_matter_gives_up_its_carbon_while_it_lasts`: What microbes break down underground they break down at a rate set by how much of it is left, so a stock laid down and covered gives off gas that falls away year by year, and two stocks of the same mass give off quite different amounts depending on when they were laid down.

## Sources

- Amini, Reinhart and Mackie (2012), Determination of first-order landfill gas modeling parameters and uncertainties, Waste Management 32, 305-316, [doi:10.1016/j.wasman.2011.09.021](https://doi.org/10.1016/j.wasman.2011.09.021) (the rate and the gas per unit of mass, fitted to collected gas at several tips, with their spread)
- Chanton, Abichou, Langford, Spokas, Hater, Green, Goldsmith and Barlaz (2011), Observations on the methane oxidation capacity of landfill soils, Waste Management 31, 914-925, [doi:10.1016/j.wasman.2010.08.028](https://doi.org/10.1016/j.wasman.2010.08.028) (the share a cover eats before the gas reaches the air)
- Maasakkers, Varon, Elfarsdottir, McKeever, Jervis, Mahapatra, Pandey, Lorente, Borsdorff, Foorthuis, Schuit, Tol, van Kempen, van Hees and Aben (2022), Using satellites to uncover large methane emissions from landfills, Science Advances 8, eabn9683, [doi:10.1126/sciadv.abn9683](https://doi.org/10.1126/sciadv.abn9683) (that a tip of this size is seen from space, and what the satellites measured over four cities)
