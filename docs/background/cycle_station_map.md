---
title: "Daytime highs over Spain: a real record through the cycle"
subtitle: "GeoStack · background · the modeling cycle · on real data"
short_title: "On real data · Station map"
description: "The modeling cycle followed from the first model to the stop on a real record: the mean daytime high at 149 Spanish stations, mapped by kriging. Two systematic misfits change the model, one set of narrow error bars changes the inference, and a map in a third of a second is why the emulator is skipped. Ends with the table to fill in for another problem."
label: bg-cycle-station-map
date: "2026-12-22"
keywords:
  - kriging
  - optimal interpolation
  - station network
  - cross-validation
  - modeling cycle
  - geobench
---

+++ {"part": "abstract"}

[The modeling cycle](#bg-modeling-cycle) says how a model improves, and its three examples follow a facility we made up. Here we follow the cycle on a real record: the mean daytime high of 2010 to 2019 at 149 Spanish weather stations, from which we want a map of the whole country with an error bar everywhere. We start with the simplest model we can write, hold out one square of the country at a time, and let the misfit there decide what to do next. It sends us round the outer loop twice (the temperature falls with height, and it does not fall along a line) and then points at the inference, whose error bars were too narrow in the mountains. The result takes a third of a second, so the emulator is skipped, and the page says what would bring it back. The last section is the table to fill in for another problem.

+++

:::{important} TL;DR: four laps, two changes to the model, one to the inference, then stop
- **The first misfit is a map of the mountains.** With a constant and a smooth field, the error at stations in squares the map never saw is 3.65 °C, and the ten stations above 2 000 m are on average 11.8 °C colder than the map. Tuning cannot fix that. A line in height brings the error to 1.14 °C.
- **A good score can hide the second one.** At 1.14 °C the map already beats its simple rival (1.68 °C), but the same ten stations are still 2.9 °C colder than it says. A curve in height brings the error to 0.93 °C.
- **The third problem is in the error bars.** The 90 % bars hold only 62 % of the readings above 2 000 m, because the curve was treated as known. When its own error is carried into the bars they hold 90 %, and the error hardly moves (0.94 °C).
- **Then we stop.** The inversion is closed form and one map takes 0.3 s. Steps 3, 4 and 5 would make a fast thing faster.
- **One thing is not settled.** We chose the curve after seeing the misfit at these stations, so 0.94 °C is a little flattering until the curve is scored on stations it was not chosen on.
:::

(fig-bg-cycle-station-map-1)=
:::::{div}
:class: gs-figure

```{image} ../images/background_cycle_station_map/station_map_route-light.svg
:class: gs-only-light
:alt: Four laps of the modeling cycle. Lap 1, a constant and a field, error 3.65 degrees, the misfit follows the mountains, so add a line in height. Lap 2, error 1.14, ten stations are 3 degrees colder than the map, so bend the line. Lap 3, error 0.93, little pattern left, but the error bars are too narrow up high, so carry the error of the curve. Lap 4, error 0.94, the bars hold 90 percent up high, stop.
```

```{image} ../images/background_cycle_station_map/station_map_route-dark.svg
:class: gs-only-dark
:alt: Four laps of the modeling cycle. Lap 1, a constant and a field, error 3.65 degrees, the misfit follows the mountains, so add a line in height. Lap 2, error 1.14, ten stations are 3 degrees colder than the map, so bend the line. Lap 3, error 0.93, little pattern left, but the error bars are too narrow up high, so carry the error of the curve. Lap 4, error 0.94, the bars hold 90 percent up high, stop.
```

:::{div}
:class: gs-figcap

The whole page in one figure. Each lap is a model, its error at held-out stations, what the misfit still shows, and the decision that follows from it.
:::
:::::

(bg-cycle-station-map-operators)=
## The operators

**1 · The simple model**

A story of how the reading at a station comes about. There is a trend that depends on the height of the station, a smooth field that nearby stations share, and something each station has of its own (its street, its slope, its thermometer).

$$
\rOut{\vect{y}} = \mat{\Phi} \rPar{\gvect{\beta}} + \rSta{\gvect{\eta}} + \gvect{\varepsilon}
$$

$$
\rSta{\gvect{\eta}} \sim \mathcal{N}\left(\vect{0}, \mat{K}_{XX}\right), \quad \gvect{\varepsilon} \sim \mathcal{N}\left(\vect{0}, \rPar{\sigma_\varepsilon}^2 \mat{I}\right)
$$

$$
k(d) = \rPar{s}^2 \left(1 + \frac{\sqrt{3} d}{\rPar{\ell}}\right) \exp\left(-\frac{\sqrt{3} d}{\rPar{\ell}}\right)
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-ext">External input</span> | $\mat{\Phi}$ | trend features of the height | `(station, feature)` | — | the part that the laps change |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\gvect{\beta}}$ | trend coefficients | `(feature,)` | °C, °C km⁻¹, … | |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{s}, \rPar{\ell}, \rPar{\sigma_\varepsilon}$ | field spread, length scale, station spread | `()` | °C, km, °C | read from the semivariance |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{y}}$ | mean daytime high | `(station,)` | °C | |

**2 · The inversion**

Given the readings, estimate the value at places with none. The model is linear and Gaussian, so once the covariance is given the posterior has a closed form, and there is nothing to iterate. This is optimal interpolation, or kriging [@cressie1993].

$$
\rEst{\hat{\vect{y}}_*} = \mat{\Phi}_* \rEst{\hat{\gvect{\beta}}} + \mat{W}^\top \left(\rIn{\vect{y}} - \mat{\Phi} \rEst{\hat{\gvect{\beta}}}\right), \quad \mat{W} = \left(\mat{K}_{XX} + \sigma_\varepsilon^2 \mat{I}\right)^{-1} \mat{K}_{X*}
$$

$$
\rEst{\vect{v}_*} = s^2 + \sigma_\varepsilon^2 - \mathrm{diag}\left(\mat{K}_{*X} \mat{W}\right)
$$

| Role | Symbol | Name | Shape | Unit | Note |
|---|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}}$ | readings | `(station,)` | °C | |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\gvect{\beta}}}$ | fitted trend | `(feature,)` | °C, … | least squares |
| | $\rEst{\hat{\vect{y}}_*}$ | the map | `(place,)` | °C | |
| | $\rEst{\vect{v}_*}$ | variance of a new reading there | `(place,)` | °C² | includes $\sigma_\varepsilon^2$ |

**3 · Compare**

Hide a square of the country, map it from the stations outside it, and look at what is left: reading minus map.

$$
\rOut{\vect{r}} = \rIn{\vect{y}_*} - \rEst{\hat{\vect{y}}_*}
$$

The size of $\vect{r}$ is the score. Its pattern decides the next lap, and $\vect{r}$ against $\sqrt{\vect{v}_*}$ says whether the error bars are honest.

(bg-cycle-station-map-example)=
## The running example

:::{admonition} Running example: ten years of daily highs at 149 stations
:class: seealso
The readings are from GHCN-Daily [@menne2012]. Each station's value is the mean of its daily highs from 2010 to 2019 (the mean of the twelve calendar months' means, so that a gap in one summer does not tilt it). Some dates of the record have day and month swapped, and geobench's reader puts them right. The stations, the squares and the first two models are those of geobench's scenario `spain_mean_high_map_v1`, whose [results page](https://jejjohnson.github.io/geobench/results/) has the variants this page leaves out.

| Quantity | Symbol | Value | Unit |
|---|---|---|---|
| Stations | $N$ | 149 | — |
| Mean daytime high: lowest, highest | $y$ | 5.5, 25.9 | °C |
| Height: lowest, highest | $h$ | 1, 2 535 | m |
| Stations above 2 000 m, all in the Pyrenees | — | 10 | — |
| Side of a held-out square | — | 200 | km |
| Grids of squares, each moved by half a square | — | 4 | — |
| Held-out squares with a station, over the four grids | — | 95 | — |
:::

(fig-bg-cycle-station-map-2)=
:::::{div}
:class: gs-figure

```{image} ../images/background_cycle_station_map/station_map_network-light.svg
:class: gs-only-light
:alt: Left, the 149 stations on a map with one grid of 200 km squares; half crowd into the north-east, and the ten above 2000 m stand together in the Pyrenees. Right, their mean daytime high against height: it falls slowly near the sea and faster in the mountains, so a curve follows it and a line does not.
```

```{image} ../images/background_cycle_station_map/station_map_network-dark.svg
:class: gs-only-dark
:alt: Left, the 149 stations on a map with one grid of 200 km squares; half crowd into the north-east, and the ten above 2000 m stand together in the Pyrenees. Right, their mean daytime high against height: it falls slowly near the sea and faster in the mountains, so a curve follows it and a line does not.
```

:::{div}
:class: gs-figcap

The record. Half of the stations are in Catalonia, so a held-out square counts once however many stations it has. The line and the curve on the right are fitted to all 149 stations.
:::
:::::

Why hide squares and not random stations? A random station usually has a neighbour a few kilometres away, so the map would be asked an easier question than the one we care about, which is the value where there is no station.

(bg-cycle-station-map-notation)=
## Notation

$i$ indexes stations, and a star marks the places we want. Every score is the root of the mean squared misfit, taken over the stations of a square first and then over the squares.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{y}$ | observation · mean daytime high at the stations | $\mathbb{R}^N$ | °C |
| $h$ | input · height of a station | $\mathbb{R}$ | km in $\mat{\Phi}$ |
| $\mat{\Phi}, \mat{\Phi}_*$ | input · trend features at the stations, at the places | $\mathbb{R}^{N \times D_\beta}$, $\mathbb{R}^{N_* \times D_\beta}$ | — |
| $\gvect{\beta}$ | parameter · trend coefficients | $\mathbb{R}^{D_\beta}$ | °C, °C km⁻¹, °C km⁻² |
| $\gvect{\eta}$ | state · smooth field at the stations | $\mathbb{R}^N$ | °C |
| $\mat{K}_{XX}, \mat{K}_{X*}$ | covariance of the field, station to station and station to place | $\mathbb{R}^{N \times N}$, $\mathbb{R}^{N \times N_*}$ | °C² |
| $s, \ell, \sigma_\varepsilon$ | parameter · spread and length scale of the field, spread of a station's own part | $\mathbb{R}_{>0}$ | °C, km, °C |
| $\mat{W}$ | est · weights of the stations, a column per place | $\mathbb{R}^{N \times N_*}$ | — |
| $\hat{\vect{y}}_*, \vect{v}_*$ | est · map, and variance of a new reading | $\mathbb{R}^{N_*}$ | °C, °C² |
| $\vect{r}$ | out · misfit, reading minus map | $\mathbb{R}^{N_*}$ | °C |

(bg-cycle-station-map-lap-1)=
## Lap 1 · A constant and a smooth field

The simplest trend is a constant, $\phi(h) = (1)$. So the model says that the country has one mean temperature, and that nearby stations depart from it together. We know that this is wrong, but it is the model we would write for a flat country, and the point is to see how the misfit tells us.

The error is 3.65 °C. A rival with no statistics in it (weights that fall with the square of the distance) does better, at 2.62 °C. The misfit has a clear pattern: its correlation with height is −0.87, the stations below 200 m are 2.4 °C warmer than the map and those above 2 000 m are 11.8 °C colder.

(fig-bg-cycle-station-map-3)=
:::::{div}
:class: gs-figure

```{image} ../images/background_cycle_station_map/station_map_misfit-light.svg
:class: gs-only-light
:alt: The misfit at held-out stations against height, for three laps. With a constant trend it falls steadily with height, to 12 degrees below zero above 2000 m. With a line it is near zero except above 2000 m, where the readings are 3 degrees colder than the map. With a curve the misfit stays within about 3 degrees of zero at every height, and those ten average 0.8 degrees warmer than the map.
```

```{image} ../images/background_cycle_station_map/station_map_misfit-dark.svg
:class: gs-only-dark
:alt: The misfit at held-out stations against height, for three laps. With a constant trend it falls steadily with height, to 12 degrees below zero above 2000 m. With a line it is near zero except above 2000 m, where the readings are 3 degrees colder than the map. With a curve the misfit stays within about 3 degrees of zero at every height, and those ten average 0.8 degrees warmer than the map.
```

:::{div}
:class: gs-figcap

Compare, three times. Each dot is a station, its misfit averaged over the four grids. The stations above 2 000 m are the larger dots.
:::
:::::

**Decision: systematic, change the model.** The inner loop has already chosen the best covariance for this model, and no length scale turns a constant into a mountain.

(bg-cycle-station-map-lap-2)=
## Lap 2 · A line in height

The change is one more feature, $\phi(h) = (1, h)$. The error falls to 1.14 °C, and the distance weights, given the same line, reach 1.68 °C. The model claims an error of 1.20 °C on average, which is close to what it makes. This is where geobench's scenario stands today, and by its score we could stop here.

However, the pattern is not gone. The stations between 500 and 1 000 m are 0.6 °C warmer than the map, those below 200 m are 0.4 °C colder, and the ten above 2 000 m are 2.9 °C colder. The signs go minus, plus, minus with height, which is what a line leaves when the truth bends. The 90 % error bars hold 23 % of the readings of those ten stations.

**Decision: systematic, change the model again.** The ten stations fall in one to three of the squares of each grid, so the mean score hardly sees them. We found them by plotting the misfit against what the model reads.

(bg-cycle-station-map-lap-3)=
## Lap 3 · A curve in height

Again one feature, $\phi(h) = (1, h, h^2)$. Fitted to all the stations (with $h$ in km),

$$
\hat{y}(h) = 22.0 - 2.1 h - 1.9 h^2
$$

so the temperature falls by 2.1 °C per km at the coast and by 5.9 °C per km at 1 000 m. The error falls to 0.93 °C. The curve does better than the line in 66 of the 95 squares and on each of the four grids, and the gain is not only at the top: over the stations below 2 000 m the error goes from 1.05 to 0.91 °C. The ten high stations are now 0.8 °C warmer than the map.

We also tried other changes, and they were worse. Adding the distance north to the line gives 1.35 °C, north and east 1.34 °C, and north added to the curve 1.20 °C.

:::{warning} Watch out: the curve describes these stations, it is not physics
Its slope at 2 500 m is 11.6 °C per km, which is steeper than dry air cools when it rises (9.8 °C per km). A likely reason for the bend is that the sea keeps the daytime highs of the low stations down, and we did not test it. So the curve should not be used above the highest station: at the 3 479 m of Mulhacén it says −8.3 °C and the line says 1.6 °C, and the record cannot tell us which is closer.
:::

One thing is still wrong. The 90 % bars hold 62 % of the readings above 2 000 m.

**Decision: the misfit is small, but the bars are wrong, so look at the inference.**

(bg-cycle-station-map-lap-4)=
## Lap 4 · Carry the error of the curve

When the Pyrenees are hidden, the curve has to reach 2 500 m from stations that are nearly all below 2 000 m. Its coefficients are then uncertain, and laps 1 to 3 used them as if they were known. The model does not change. We weight the stations by their covariance when we fit $\gvect{\beta}$, and we add the error of $\hat{\gvect{\beta}}$ to the variance (universal kriging [@cressie1993]):

$$
\hat{\gvect{\beta}} = \mat{\Sigma}_\beta \mat{\Phi}^\top \left(\mat{K}_{XX} + \sigma_\varepsilon^2 \mat{I}\right)^{-1} \vect{y}, \quad \mat{\Sigma}_\beta = \left(\mat{\Phi}^\top \left(\mat{K}_{XX} + \sigma_\varepsilon^2 \mat{I}\right)^{-1} \mat{\Phi}\right)^{-1}
$$

$$
\vect{v}_* = s^2 + \sigma_\varepsilon^2 - \mathrm{diag}\left(\mat{K}_{*X} \mat{W}\right) + \mathrm{diag}\left(\mat{D} \mat{\Sigma}_\beta \mat{D}^\top\right), \quad \mat{D} = \mat{\Phi}_* - \mat{W}^\top \mat{\Phi}
$$

where $\mat{\Sigma}_\beta \in \mathbb{R}^{D_\beta \times D_\beta}$ is the covariance of the coefficients, and $\mat{D} \in \mathbb{R}^{N_* \times D_\beta}$ is the part of the trend that the neighbours do not already supply. It is large where the map leaves the heights it has seen. This is also the posterior we get from a flat prior on $\gvect{\beta}$, so it is step 2 done in full and not a correction on top of it.

The bars above 2 000 m now hold 90 % of the readings. The error is 0.94 °C, about the same.

(bg-cycle-station-map-known-answer)=
### Does it recover a known answer?

Before trusting step 2 on real readings we give it readings whose truth we know. We draw 20 sets from lap 4's own model at the same 149 stations, and map each one with everything fitted again.

| | Readings drawn from the model | The real readings |
|---|---|---|
| Error at held-out stations | 0.90 °C | 0.94 °C |
| Readings inside the 90 % bars | 86 % | 86 % |
| The same, above 2 000 m | 96 % | 90 % |

So the real misfit is about as large as the model expects of itself, which is what we mean by random. The bars are a little narrow over the whole country (86 % for 90 %), and they are just as narrow when the model is exactly right. The shortfall is then in the inference, and what it still treats as known is the covariance. Giving $s$, $\ell$ and $\sigma_\varepsilon$ a posterior of their own is the next change if those four points matter.

**Decision: stop.**

(bg-cycle-station-map-laps)=
## The laps side by side

| | 1 · constant | 2 · line | 3 · curve | 4 · curve, error carried |
|---|---|---|---|---|
| Error at held-out stations | 3.65 °C | 1.14 °C | 0.93 °C | 0.94 °C |
| Distance weights after the same trend | 2.62 °C | 1.68 °C | 1.36 °C | — |
| Mean misfit above 2 000 m | −11.8 °C | −2.9 °C | +0.8 °C | +0.8 °C |
| Correlation of the misfit with height | −0.87 | −0.35 | +0.15 | +0.21 |
| Readings inside the 90 % bars | 97 % | 91 % | 86 % | 86 % |
| The same, above 2 000 m | 5 % | 23 % | 62 % | 90 % |
| What changed | — | the model | the model | the inference |

(bg-cycle-station-map-six-steps)=
## The six steps, for this problem

| Step | In this problem | Trained on | Scored against | Status |
|---|---|---|---|---|
| **1 · Simple model** | Trend in height, plus a field | — | — | run |
| **2 · Model-based inference** | Kriging, closed form | — | Known answers, held-out squares | run |
| **3 · Emulator** | Of a costlier step 1 | Runs of step 1 | Step 1 | skipped |
| **4 · Emulator-based inference** | Kriging on the emulator | — | Step 2 | skipped |
| **5 · Amortized inference** | Readings straight to a map | Draws of step 1 | Step 2, held-out squares | skipped |
| **6 · Improve** | The four laps | — | The lap before | run |

**Step 1 · Simple model.** It can be run forward, which is how the known answers above were made. No GeoStack library is needed for it.

**Step 2 · Model-based inference.** This is the oracle, and we should say how strong it is. It is exact for a linear and Gaussian model with a known covariance. Our covariance is fitted, and the known answers say that this is enough to explain the four missing points of the bars. The code is geobench's plain NumPy version (`optimal_interpolation`, `fit_variogram`), with the trend's error added in this page's notebook. GeoStack has the same estimator as `functax.interp.Kriging` (give it a `drift`), and a separate check on the square that holds the Pyrenees gave the same map and error bars, to better than 10⁻⁶ °C.

**Steps 3 and 4 · Emulator.** Skipped, because there is no slow model to replace. One map takes 0.3 s for 20 000 places (Spain on a 5 km grid), covariance fit included. A map for each day of the ten years would take about 20 minutes. What would bring them back is a costlier step 1, for example a regional weather model in place of the trend and the field, where one run takes hours.

**Step 5 · Amortized inference.** Skipped, and for this model there is little left for it to do. With the covariance held fixed the map is a matrix times the readings, so a new set of readings at the same stations already costs one product. What would bring it back is a question that is not Gaussian and is asked many times, such as the chance of a day above 40 °C at every place and every day.

**Step 6 · Improve.** One change at a time, each tied to a pattern in the misfit, and the score of the lap before kept beside it.

:::{tip} What the two cycles did here
- **Modeling cycle:** two laps of the outer loop (the model), then one change to the inference. The decision was never made on the score alone.
- **Six steps:** 1, 2 and 6. We time step 2 first, and only then ask whether we need the others.
- **What stays open:** the curve needs an exam it was not chosen on, for example the stations of another country. Until then geobench's committed result is lap 2.
:::

(bg-cycle-station-map-template)=
## To do the same for another problem

Fill in the second column before running anything, except the last three rows, which the runs fill in. The third column is what we wrote here.

| Question | For your problem | Here |
|---|---|---|
| What do we want, and where is there no observation of it? | | The mean daytime high between stations |
| What is the simplest model that predicts the observations? | | A constant and a smooth field |
| What is hidden, so that the test is as hard as the use? | | A 200 km square, on four grids |
| What is the simple rival? | | Inverse-distance weights |
| What will the misfit be plotted against? | | Height, then north and east |
| What known answer must step 2 recover? | | Draws of the model at the same stations |
| Each lap: what pattern is left, and what one thing changes? | | Height, then its bend, then the bars |
| Are the error bars honest where it is hardest? | | 90 % above 2 000 m, 86 % overall |
| How long does one query take, and what would bring steps 3 to 5 back? | | 0.3 s; a weather model, or a question that is not Gaussian |

For a map of sea surface height from altimeters the first column reads the same: the simplest model is a mean and a field with a covariance in space and time, a whole satellite is hidden, and the misfit is plotted against the distance to the coast and the strength of the eddies.

:::{admonition} Sources and status
:class: dropdown
Every number is computed by `notebooks/background/cycle_station_map.py` and stored in `docs/images/background_cycle_station_map/results.json`. The notebook reads the record, the squares and the covariance settings from geobench, and stops if laps 1 and 2 do not return the scores committed there (the variants `height_left_in` and `baseline`). The error over the squares is as geobench scores it; the numbers above 2 000 m are over the ten stations and the four grids. The laps are the order in which this page takes the models. In geobench the line in height came first, and the constant was run beside it as a variant expected to fail. The known answers use the first of the four grids. The time is the median of five runs on one core of a cloud machine.
:::
