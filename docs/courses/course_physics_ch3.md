---
title: "The conservation law: the heat budget of a marine heatwave"
subtitle: "GeoStack · Physics · chapter 3 · 28 December 2026"
short_title: "3 · The conservation law"
description: "Chapter 3 of the physics course: one law, that what is inside a box changes only by what crosses its walls, worked out on the western Mediterranean marine heatwave of summer 2022. It opens the walls one at a time, writes the law for a box and for a point, finds the number that says which terms can go, and shows where the budget fails."
label: "course-physics-ch3-built"
date: "2026-12-28"
keywords: ["physics", "conservation law", "heat budget", "mixed layer", "marine heatwave", "Mediterranean"]
numbering:
  figure: true
  table: true
  equation: true
abbreviations:
  SST: Sea surface temperature
---

+++ {"part": "abstract"}

In the summer of 2022 the western Mediterranean ran almost 5 °C above its usual temperature. This page is [chapter 3](#course-physics-ch3) of the [physics course](#course-physics): the one law that heat, salt, momentum and methane all obey, used here to keep the books on that heatwave. The temperature, the heat fluxes and the currents are real, for May to July 2022.

+++

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-n">The heat in a box of sea</span> <span class="gs-cp-v">changes only by</span> <span class="gs-cp-m">what crosses its walls</span>, <span class="gs-cp-a">counted day by day</span>.
:::

:::{div}
:class: gs-cp-key
<span class="gs-cp-n">noun: what is conserved</span><span class="gs-cp-v">verb: the law</span><span class="gs-cp-m">noun phrase: what we have to supply</span><span class="gs-cp-a">adverb: how finely we count, and can be swapped</span>
:::
::::

(course-physics-ch3-built-problem)=
## The problem: a sea that got too warm

We take a box of the western Mediterranean, 3° by 3°, between the Balearic Islands and Sardinia. On 1 May 2022 its surface was at 17.1 °C. By 24 July it was at 28.0 °C. Where did that heat come from?

::::{figure}
:label: fig-course-physics-ch3-built-data

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "data",
  "alt": "Two maps of the western Mediterranean on 20 July 2022: on the left the sea surface temperature, on the right how far it is above the usual for the date. The box between the Balearic Islands and Sardinia is marked."
}
:::

The sea surface on 20 July 2022, the day the box was furthest above usual (4.7 °C), and our box. Tap or point at a cell to read it, pinch to zoom.
::::

::::{figure}
:label: fig-course-physics-ch3-built-season

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "season",
  "alt": "Mean temperature of the box from 1 May to 31 July 2022, rising from 17 to 28 degrees, above the dashed curve of a usual year."
}
:::

The mean temperature of the box, and what is usual for the date. The sea warms every spring. In 2022 it did so earlier and further.
::::

| What we have | Symbol | Value | Unit |
|:--|:--|--:|:--|
| Days, 1 May to 31 July 2022 | | 92 | |
| Area of the box | | 84,600 | km² |
| Warming, first day to last | | 9.4 | °C |
| The same in a usual year | | 7.9 | °C |
| Heat in through the surface, mean | $Q_\text{net}$ | 149 | W/m² |
| Depth of the warm layer | $h$ | not measured | m |

**The empty row is the whole problem.** We know the heat that goes in, and we know how much the surface warms. What we do not know is how much water shares that heat.

:::{note} What is real here
Everything except the depth. The temperature is [NOAA's daily OISST](https://coastwatch.pfeg.noaa.gov/erddap/info/ncdcOisst21Agg_LonPM180/index.html) [@huang2021], and *usual* is its 1971 to 2000 mean for the date. The heat fluxes are from the ERA5 reanalysis [@hersbach2020], so they come from a weather model that has seen the observations. The currents are geostrophic currents from [altimetry](https://coastwatch.pfeg.noaa.gov/erddap/info/nesdisSSH1day/index.html). The depth is a number that we fit.
:::

(course-physics-ch3-built-idea)=
## The idea: draw a box

Imagine a bath with the tap running and the drain open. You do not need to know anything about the swirls inside to say if the level goes up. You read the tap, you read the drain, and you subtract.

The sea works in the same way. We draw a box around the warm water and we only look at its walls. The heat inside can change because some of it crossed a wall, or because something made it inside (nothing does here). That is the law, and there is nothing else in it.

So the physics is in the walls. What crosses them, and how much?

:::{figure}
:label: fig-course-physics-ch3-built-walls
:no-subfigures:

```{image} ../images/course_physics_ch3/walls-light.svg
:class: gs-only-light
:alt: A box of sea that holds heat. Through the surface, sunlight comes in and glow, evaporation and contact with the air go out. Through the floor, some sunlight passes and the water below mixes in. Through the sides, currents carry heat in and out.
```

```{image} ../images/course_physics_ch3/walls-dark.svg
:class: gs-only-dark
:alt: A box of sea that holds heat. Through the surface, sunlight comes in and glow, evaporation and contact with the air go out. Through the floor, some sunlight passes and the water below mixes in. Through the sides, currents carry heat in and out.
```

The box and its walls. The top is the surface of the sea, and the floor is the bottom of the warm layer, at a depth $h$. We open the surface, the floor and the sides one at a time.
:::

(course-physics-ch3-built-walls)=
## The walls, one at a time

### The surface: what the sun and the air do

::::{figure}
:label: fig-course-physics-ch3-built-top

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "top",
  "alt": "Daily heat fluxes through the surface: sunlight near 290 watts per square metre, longwave glow near minus 80, evaporation near minus 60 with two spikes beyond minus 200, contact with the air near zero, and their sum."
}
:::

Heat through each square metre of the surface, positive into the sea. Tap a day to read the five numbers.
::::

Sunlight brings 291 W/m² on average, day and night together. The sea gives back 81 as infrared glow and 60 by evaporation. Contact with the air does almost nothing here, because the air is about as warm as the water. What is left, 149 W/m², goes into the sea.

Look at the two deepest spikes, around 8 June and 27 July. A strong dry wind evaporates more than 210 W/m², and on those days the surface gains nothing at all. We come back to them [at the end](#course-physics-ch3-built-breaks).

**How much does 150 W/m² warm the sea?** One square metre of a box 15 m deep needs $\rho_0 c_p h$ = 61 MJ to warm by 1 °C, and a day brings 13 MJ. So 0.21 °C per day, or 19 °C in three months. The sea warmed by half of that, so there is a wall we have not opened.

### The floor: light goes through it

Water is transparent. The infrared and the red are absorbed in the first metre, but the blue goes down much deeper, and what passes below the box does not warm the box.

::::{figure}
:label: fig-course-physics-ch3-built-floor

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "floor",
  "alt": "Share of the sunlight still going down against depth. It falls to 44 percent in the first metre and then slowly, with 22 percent left at 15 metres and 5 percent at 50."
}
:::

How much of the sunlight is still going down at each depth, in clear water. More than half is gone after one metre, and the rest goes deep.
::::

At 15 m, 22% of the sunlight is still on its way down. That is 64 W/m², *almost half of what the surface let in*. So the floor changes the answer from 19 °C to 11 °C.

It also means that the depth counts twice: a shallow box has less water to warm, and it catches less of the light.

::::{figure}
:label: fig-course-physics-ch3-built-depth

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "depth",
  "alt": "Temperature of a box 5, 15 and 50 metres deep with the same surface heat, against the sea. The 5 metre box ends near 37 degrees, the 50 metre box near 22, and the 15 metre box close to the sea."
}
:::

The same heat in three boxes, with the surface and the floor open. The orange curve is the sea.
::::

Too shallow, and the sea ends July at 37 °C, as warm as we are. Too deep, and there was no heatwave: a box of 50 m warms by only 5 °C. A box of 15 m follows the sea through most of the season.

### The sides: currents cancel

::::{figure}
:label: fig-course-physics-ch3-built-sides

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "sides",
  "alt": "Two maps of the box: the mean speed of the currents, and the heat they bring, in patches that gain up to 52 and lose up to 65 watts per square metre."
}
:::

The box, averaged over the season. On the left, how fast the water moves. On the right, how much heat it brings to each cell (red) or takes away (blue).
::::

In a single cell the currents matter a lot. Averaged over the season they bring up to 52 W/m² to some places and take up to 65 from others. However, the box contains both. Added over all its cells they take only 7 W/m², or 0.9 °C in three months.

**This is why we draw a big box.** What leaves one cell enters the next, so inside the box it all cancels, and only the outer walls are left.

### Together

*The heat budget of the box, in W/m²*

$$
\begin{aligned} \rho_0 c_p h \frac{\mathrm{d} T}{\mathrm{d} t} &= Q_\text{net} && \text{surface} \\ &- Q_\text{sun} r(h) && \text{floor} \\ &- \rho_0 c_p h \overline{\vect{u} \cdot \nabla T} && \text{sides} \end{aligned}
$$ (eq-course-physics-ch3-built-box)

where $T$ is the mean temperature of the box, $h$ its depth in m, $\rho_0$ = 1025 kg/m³ and $c_p$ = 3990 J/kg/K the density and specific heat of seawater, $Q_\text{net}$ the four surface fluxes together and $Q_\text{sun}$ the sunlight alone, $r(h)$ the share of the sunlight that is left at the depth $h$, $\vect{u} \in \mathbb{R}^2$ the current, and the bar is the mean over the box. Intuitively, the left side is what we have in the bank, and the right side is the list of transactions.

For the light we use the curve for the clearest ocean water in {cite:t}`paulson1977`:

$$
r(h) = 0.58 e^{-h / 0.35} + 0.42 e^{-h / 23}
$$ (eq-course-physics-ch3-built-light)

The first term is the infrared and the red, gone within a metre, and the second one is the blue.

(course-physics-ch3-built-law)=
## The law, for a box of any size

Nothing above was special to the Mediterranean, or to heat. Take any quantity with a density $\phi$ (so much of it per m³), and call $\vect{J}$ its flux, how much crosses one square metre per second and in which direction. For a box $V$ with walls $\partial V$:

*What is inside changes by what crosses the walls and what is made inside*

$$
\begin{aligned} \frac{\mathrm{d}}{\mathrm{d} t} \int_V \phi \mathrm{d} V &= - \oint_{\partial V} \vect{J} \cdot \vect{n} \mathrm{d} A && \text{walls} \\ &+ \int_V s \mathrm{d} V && \text{made} \end{aligned}
$$ (eq-course-physics-ch3-built-integral)

where $\vect{n}$ points out of the box (hence the minus sign: what goes out is lost), and $s$ is a source. Now we make the box smaller and smaller, until it is a point:

*The same law at a point*

$$
\begin{aligned} \frac{\partial \phi}{\partial t} &= - \nabla \cdot \vect{J} + s \\ \vect{J} &= \vect{u} \phi - K \nabla \phi \end{aligned}
$$ (eq-course-physics-ch3-built-point)

The divergence $\nabla \cdot \vect{J}$ is what is left of the walls of a very small box: out minus in, per m³. The second line says how things cross a wall. Either the water moves and carries them ($\vect{u} \phi$), or they spread from where there is more to where there is less ($-K \nabla \phi$), with $K$ a diffusivity in m²/s.

The first line is exact and never changes. The second line is a choice, and so is $s$. The other transport chapters each make that choice again:

| What is conserved | Density $\phi$ | How it crosses a wall | Made inside |
|:--|:--|:--|:--|
| Heat in the sea | $\rho_0 c_p T$ | currents, mixing, light | nothing |
| Salt | $\rho_0 S$ | currents, mixing | nothing |
| Methane over a gas field | its concentration | wind, turbulence | the leak |
| Momentum | $\rho_0 \vect{u}$ | currents, pressure, friction | gravity |

(course-physics-ch3-built-switch)=
## The switch: which terms can we drop?

We have used the currents and ignored the spreading $-K \nabla T$. Was that fair? We compare the two parts of the flux. If $U$ is a typical speed and $L$ the distance over which the temperature changes:

*The Péclet number*

$$
Pe = \frac{\text{carried}}{\text{spread}} = \frac{U L}{K}
$$ (eq-course-physics-ch3-built-peclet)

It has no units, and it works like a switch. When $Pe \gg 1$ the currents do the work and the spreading can go. When $Pe \ll 1$ it is the other way round. Close to 1 we have to keep both.

| Where | $U$ | $L$ | $K$ | $Pe$ | What we keep |
|:--|--:|--:|--:|--:|:--|
| Our box | 0.13 m/s | 42 km | 100 m²/s | 55 | currents |
| A thin filament | 0.13 m/s | 750 m | 100 m²/s | 1 | both |
| Still water in a glass | 0 | 10 cm | 10⁻⁷ m²/s | 0 | spreading |

For our box, $U$ and $L$ are measured on the maps, and $K$ is assumed (it stands for the eddies too small to see here).

**We can check the switch.** On the maps themselves, cell by cell, the currents bring or take 45 W/m² and the spreading 1.3. That is a ratio of 34, against the 55 we estimated. Part of the difference is that these currents often run *along* the lines of equal temperature, where they carry nothing. A dimensionless number gives you the size and not the value, but the size was enough to drop the term.

The box is a switch too. By averaging over it we gave up the map and kept only one number, $T(t)$. In exchange, the law became an equation in time only, with three walls to supply.

(course-physics-ch3-built-result)=
## What it gives

We choose the depth that follows the sea best over the 92 days, with all three walls open. It is **14.8 m**.

::::{figure}
:label: fig-course-physics-ch3-built-books

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "books",
  "alt": "Above, what each wall has added since 1 May: the surface plus 19 degrees, the floor minus 8, the sides minus 1. Below, the temperature of the box and of the sea, which stay close until late July."
}
:::

Above, the three walls, each added up since 1 May. Below, their sum against the sea.
::::

The surface adds 19.5 °C, the floor takes 8.3 and the sides take 0.9, so the box says 10.2 °C. The sea did 9.4. On a typical day the two are 0.7 °C apart, and the worst day is 1.7.

### What these numbers say about the heatwave

- **The warm layer was thin.** Depths between 12.5 and 17.8 m keep the typical miss below 1 °C. The course [assumed 15 m](#course-physics-ch1) for this heatwave, and the budget agrees with it.
- **The sun paid for all of it.** No other wall brings heat over the season. The currents, if anything, cooled the box.
- **The books close to 0.8 °C,** or 6 W/m² over three months. In between the box wanders. It is 1.7 °C too cold on 18 May, when the sea warmed faster than 15 m of water can, and too warm after each storm.
- **This does not say why 2022 was special.** The box warms by 7.9 °C in a usual year too. To explain the extra 1.5 °C we would need the same budget with the fluxes of a usual year.

(course-physics-ch3-built-build)=
## The build step

This is what the chapter adds to the [running example](#course-physics-running-example): a function from fluxes and a depth to a temperature.

```python
# Shapes: N_t = 92 days

# user
# T(t) = T(t₀) + ∫ (Q_net - Q_sun r(h)) / (ρ₀ c_p h) - mean(u·∇T) dt
# (N_t,), (N_t,), (N_t,), () → (N_t,)   [°C]
temperature = box_temperature(q_net, q_sun, carried, depth)
```

:::{dropdown} Code: inside the function
Here `carried` is $-\overline{\vect{u} \cdot \nabla T}$ in °C/s, one number per day, and `start` is the temperature on 1 May. We add up the days with the trapezoidal rule, because each temperature is the mean of a day.

```python
import numpy as np

# Shapes: N_t days

# ρ₀ c_p h   [J m⁻² K⁻¹]
# → ()
capacity = 1025.0 * 3990.0 * depth

# r(h) = 0.58 exp(-h / 0.35) + 0.42 exp(-h / 23)   [–]
# → ()
light_left = 0.58 * np.exp(-depth / 0.35) + 0.42 * np.exp(-depth / 23)

# dT/dt = (Q_net - Q_sun r(h)) / (ρ₀ c_p h) - mean(u·∇T)   [°C s⁻¹]
# → (N_t,)
rate = (q_net - q_sun * light_left) / capacity + carried

# ΔT = (dT/dt at one day + dT/dt at the next) / 2 · Δt, Δt = 86,400 s   [°C]
# → (N_t - 1,)
steps = (rate[1:] + rate[:-1]) / 2 * 86400.0

# T(t) = T(t₀) + Σ ΔT   [°C]
# → (N_t,)
temperature = start + np.concatenate([[0.0], np.cumsum(steps)])
```
:::

:::{dropdown} The contract, in words
| | |
|:--|:--|
| **Takes** | the surface fluxes and the sunlight in W/m², the warming by currents in °C/s, a depth in m |
| **Gives** | the mean temperature of the box, one number per day |
| **Needs** | a box that is well mixed from top to floor, and a depth that does not change |
| **Promises** | every joule that crosses a wall is counted once |
| **Does not promise** | that every wall was opened, or that the depth is the real one |
:::

(course-physics-ch3-built-breaks)=
## Where it breaks

**When the wind blows.** Between 25 and 29 July the sea lost 1.3 °C, and our box lost 0.1. The surface fluxes are not nearly enough to explain it: about 220 W/m² are missing.

::::{figure}
:label: fig-course-physics-ch3-built-storm

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "storm",
  "alt": "Temperature from 22 to 31 July: the sea falls by more than a degree after 26 July and the box stays level."
}
:::

The end of July, with the box started again at the temperature of the sea on the 22nd.
::::

A strong wind stirs the layer and pulls up colder water from below. That is a crossing of the floor that we drew in [the box](#fig-course-physics-ch3-built-walls) and never opened. The same happens in the storm of 8 June. Most likely the real layer got deeper in both, and ours has a fixed depth.

**When a fitted number hides a missing wall.** Close the floor and the sides and fit again. The depth becomes 27 m, and the typical miss is 0.8 °C instead of 0.7. You could not tell from the curve that two of the three walls are gone. A budget that closes with a fitted number is not a proof. Here a few Argo profiles would settle it, because 15 and 27 m are easy to tell apart.

**When two boxes disagree about their wall.** Cut the box in two at 6.5° E. The west box computes what crosses from its own last column of cells, and the east box from its first. Both are fair estimates, and they differ by 43 W/m² on average. After three months, 5.6 °C worth of heat has left one box and never arrived in the other. The fix costs nothing: *compute each crossing once*, and use it on both sides. That is what a finite-volume scheme does, and [this figure](#fig-model-stack-conservation-budget) shows why it works.

(course-physics-ch3-built-exercises)=
## Exercises

::::{exercise} By hand: one sunny day
:label: ex-course-physics-ch3-built-day
On a clear day in June the surface gains 200 W/m² and the sunlight is 330 W/m². How much does a box 15 m deep warm in that day, if the currents do nothing?
::::

::::{solution} ex-course-physics-ch3-built-day
:class: dropdown
The floor lets out 22% of the sunlight, 72 W/m², so the box keeps 128. Over 86,400 seconds that is 11 MJ per square metre. The box needs 61 MJ per degree, so it warms by 0.18 °C. A week of such days makes 1.3 °C, which is how a heatwave starts.
::::

::::{exercise} By hand: how much deeper did the storm make it?
:label: ex-course-physics-ch3-built-storm
In the storm of July the box should have stayed as it was, and the sea lost 1.3 °C. Suppose that the water just below the floor was 5 °C colder (we did not measure it). How much of it was mixed in?
::::

::::{solution} ex-course-physics-ch3-built-storm
:class: dropdown
Mix 15 m of warm water with $\Delta h$ metres of water that is 5 °C colder. Heat is conserved, so the mixture cools by $5 \Delta h / (15 + \Delta h)$. Set that to 1.3 and you get $\Delta h$ = 5.3 m. So a layer of 20 m instead of 15 explains the storm, and no heat was lost at all: it was only shared with more water.
::::

::::{exercise} By computer: change the box
:label: ex-course-physics-ch3-built-size
Make the box smaller, one cell instead of 144. Which wall becomes more important?
::::

::::{solution} ex-course-physics-ch3-built-size
:class: dropdown
The sides. Over the whole box they take 7 W/m², because most of what the currents move stays inside. In a single cell the season's mean runs from −65 to +52 W/m², which is the size of the light through the floor. Use the notebook's `side_map` to see which cells.
::::

::::{exercise} The same law, in the air
:label: ex-course-physics-ch3-built-methane
A well in the Permian Basin leaks methane at a steady rate, and the wind blows it away. Draw a box around the well. Which terms of [Eq. %s](#eq-course-physics-ch3-built-integral) are left, and how would you measure the leak from an aircraft?
::::

::::{solution} ex-course-physics-ch3-built-methane
:class: dropdown
Nothing accumulates if the leak and the wind are steady, so the left side is zero and the source equals what leaves through the walls. Fly around the box and measure the concentration and the wind on its walls: what comes out on the downwind side, minus what comes in on the upwind side, is the leak. You never need to see the well.
::::

(course-physics-ch3-built-next)=
## Every wall, and the chapter that supplies it

This chapter gives you the box. The rest of the course fills in its walls.

| Piece | Role | What we did here | Where it is done properly |
|:--|:--|:--|:--|
| $\rho_0 c_p h T$ | <span class="gs-cp-n">noun</span> | one well-mixed layer | [8 · Stratification](#course-physics-ch8) |
| the law | <span class="gs-cp-v">verb</span> | exact | [2 · Symmetry → conservation](#course-physics-ch2) says where it comes from |
| glow and sunlight | <span class="gs-cp-m">noun phrase</span> | read from ERA5 | [19 · Blackbody radiation](#course-physics-ch19), [20 · Radiative transfer](#course-physics-ch20) |
| evaporation | <span class="gs-cp-m">noun phrase</span> | read from ERA5 | [13 · Moist thermodynamics](#course-physics-ch13), [29 · Air–sea coupling](#course-physics-ch29) |
| currents | <span class="gs-cp-m">noun phrase</span> | geostrophic, from altimetry | [7 · Rotation](#course-physics-ch7) |
| mixing at the floor | <span class="gs-cp-m">noun phrase</span> | left out | [11 · Turbulence and closures](#course-physics-ch11) |
| counting by day | <span class="gs-cp-a">adverb</span> | trapezoidal rule | [Numerical methods 13 · Finite volumes](#course-numerical-methods-ch13) |

:::{admonition} Sources and status
:class: dropdown
Draft of 28 December 2026. The run is `notebooks/courses/physics_ch03_conservation.py`, and its numbers are in `docs/images/course_physics_ch3/runs.json`. ERA5 is read every third hour. The altimetry has no map for 20 May, so that day is interpolated. The currents are geostrophic only, so the part that the wind drives is missing. Not checked: the depth against Argo profiles, and the clear-water light curve against the colour of this water.
:::
