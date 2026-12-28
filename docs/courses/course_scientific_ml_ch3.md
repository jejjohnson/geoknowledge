---
title: "Optimal interpolation: a map of sea level from two satellites"
subtitle: "GeoStack · Scientific ML · chapter 3, overview · 28 December 2026"
short_title: "3 · Optimal interpolation"
description: "The overview page of chapter 3 of the scientific-ML course: optimal interpolation (a Gaussian process under its oceanographic name) turns two satellites' tracks over the Gulf Stream into a map of sea level with an error bar in every cell. It names the pieces, shows what each setting does on its own, and says what the method costs and where it goes wrong."
label: "course-scientific-ml-ch3-built"
date: "2026-12-28"
keywords: ["scientific machine learning", "optimal interpolation", "Gaussian process", "altimetry", "Gulf Stream"]
numbering:
  figure: true
  table: true
  equation: true
abbreviations:
  OI: Optimal interpolation
  GP: Gaussian process
  SLA: Sea-level anomaly
---

+++ {"part": "abstract"}

Altimeters see the ocean along narrow tracks, and the eddies live between them. This page is the overview of [chapter 3](#course-scientific-ml-ch3) of the [scientific-ML course](#course-scientific-ml): what optimal interpolation does with those tracks, the pieces it is made of, what each setting changes, and what it costs. Every number comes from a run on ten degrees of the Gulf Stream.

+++

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-v">Average</span> <span class="gs-cp-n">the satellites' readings</span> into every cell of the map, weighted by <span class="gs-cp-m">how alike two places and two days are</span>, <span class="gs-cp-a">with one linear solve</span>.
:::

:::{div}
:class: gs-cp-key
<span class="gs-cp-v">verb: what is done</span><span class="gs-cp-n">noun: what it acts on</span><span class="gs-cp-m">noun phrase: what we believe beforehand</span><span class="gs-cp-a">adverb: how, and can be swapped</span>
:::
::::

(course-scientific-ml-ch3-built-problem)=
## The problem: a sea seen along lines

We want a map of sea level for 2 March 2019, over a box of the Gulf Stream between 65° and 55° W. Sea level matters here because its slope gives the surface current, so an eddy missing from the map is a current missing from the forecast.

Two altimeters cross the box in the ten days on either side of that date. Each one reads a line, moves on, and comes back on another line. We use the readings before *and* after the date, as a delayed product would.

::::{figure}
:label: fig-course-scientific-ml-ch3-built-data

:::{anywidget} ../images/course_scientific_ml_ch3/figures.mjs
:css: ../images/course_scientific_ml_ch3/figures.css

{
  "figure": "data",
  "alt": "Two maps of the same satellite tracks over the Gulf Stream: on the left the sea-level anomaly of every reading, on the right the day it was read."
}
:::

One dot is one reading. Tap or point at a dot to read it, pinch to zoom. On the left, sea level: the high and low patches are eddies cut by the tracks. On the right, the day: neighbouring tracks can be more than a week apart, and by then the eddy has moved.
::::

| What we have | Symbol | Value | Unit |
|:--|:--|--:|:--|
| Readings, both satellites | $N$ | 1,436 | |
| Readings within a day of the map | | 144 | |
| Spread of the readings (one standard deviation) | | 23 | cm |
| From a cell to the nearest reading, any day: median, largest | | 13, 71 | km |
| The same, within a day of the map | | 79, 409 | km |
| Cells of the map (1/4°) | $N_*$ | 1,600 | |

**The last two distances are the whole problem.** With every day pooled, the box looks well covered. On the day itself, the nearest reading is typically 79 km away, about the radius of an eddy.

:::{note} What is real here
The ocean is real: daily maps of sea-level anomaly from [NOAA CoastWatch](https://coastwatch.pfeg.noaa.gov/erddap/info/nesdisSSH1day/index.html). The satellites are simulated: we fly the orbits of Jason-3 and Sentinel-3A over those maps, with made-up starting points, and add 3 cm of noise to each reading. So we know the ocean between the tracks, and we can say how wrong the map is.
:::

(course-scientific-ml-ch3-built-idea)=
## The idea: ask the neighbours

Imagine you need the sea level at a spot with no instrument. A buoy 20 km away read +30 cm this morning. Another one, 300 km away, read −10 cm. A third sits right next to you, but its reading is three weeks old. You would lean on the first, mostly ignore the second, and not trust the third very much either, because the eddy it saw has left.

OI does the same with numbers. We write down how alike the sea is at two places and on two days, and the weights follow from that. When no reading is close, the weights go to zero and the map falls back to the mean, with a large error bar. In oceanography this goes back at least to {cite:t}`bretherton1976`. In machine learning the same equations are called Gaussian process regression.

So everything rests on one curve: how fast does *alike* fade? We look at it one axis at a time.

(course-scientific-ml-ch3-built-axes)=
## Two settings, one at a time

### Distance: how far one reading speaks

::::{figure}
:label: fig-course-scientific-ml-ch3-built-space

:::{anywidget} ../images/course_scientific_ml_ch3/figures.mjs
:css: ../images/course_scientific_ml_ch3/figures.css

{
  "figure": "space",
  "alt": "Correlation between two places on the same day against their distance. It starts at one, reaches a half at about 130 km and is almost zero at 400 km."
}
:::

How alike two places are on the same day, with the length $\ell$ fitted to the readings. Half of the correlation is left at 131 km.
::::

The length $\ell$ decides the *size of what the map draws* between the tracks. We keep the other settings and change only this one:

::::{figure}
:label: fig-course-scientific-ml-ch3-built-length

:::{anywidget} ../images/course_scientific_ml_ch3/figures.mjs
:css: ../images/course_scientific_ml_ch3/figures.css

{
  "figure": "length",
  "alt": "Three maps of the same readings with a length of 40, 135 and 400 km. The short one fades between the tracks, the fitted one draws whole eddies, the long one is smooth and connects what should stay apart."
}
:::

The same readings with three lengths. They share one view: move or zoom one map and the others follow.
::::

Too short, and a reading speaks only for its own track, so the map fades back to the mean in the gaps. Too long, and it speaks for the next eddy as well. The surprise is in the error bars: with 400 km the map is wrong by 11 cm but claims 4 cm. **A length that is too long does not only blur the map, it makes it overconfident.**

### Time: how long one reading lasts

::::{figure}
:label: fig-course-scientific-ml-ch3-built-time

:::{anywidget} ../images/course_scientific_ml_ch3/figures.mjs
:css: ../images/course_scientific_ml_ch3/figures.css

{
  "figure": "time",
  "alt": "Correlation between two days at the same place against the days between them. It starts at one, reaches a half at about five and a half days and is almost zero at fifteen."
}
:::

How alike the same place is on two days, with the memory $\ell_t$ fitted to the readings. Half of the correlation is left after 5.5 days.
::::

The memory $\ell_t$ decides *which tracks count*. With a memory of 1 day, only the 144 readings around the date matter and the error grows to 17 cm. With 60 days, a track from last week is treated as if it were from today: the error is 11 cm, and again the map claims far less (3 cm).

### Together

A reading counts when it is close in both, so we multiply the two curves:

*How alike two readings are*

$$
\begin{aligned} k(\vect{s}, t; \vect{s}', t') &= \sigma_k^2 && \text{swing} \\ &\times \rho(\Vert \vect{s} - \vect{s}' \Vert / \ell) && \text{near} \\ &\times \rho(\vert t - t' \vert / \ell_t) && \text{recent} \end{aligned}
$$ (eq-course-scientific-ml-ch3-built-kernel)

where $\sigma_k$ is the size of a typical swing, $\vect{s} \in \mathbb{R}^2$ is a position in km, $t$ a day, and $\rho(r) = (1 + \sqrt{3} r) \exp(-\sqrt{3} r)$ is the curve in both figures (Matérn-3/2). Intuitively, an old reading next door and a fresh one far away can count the same.

(course-scientific-ml-ch3-built-pieces)=
## The pieces

Now the opening sentence again, one kind of word at a time.

<span class="gs-cp-n">**The nouns.**</span> The readings $\vect{y} \in \mathbb{R}^{N}$ in metres, each with its place and day, stacked in $\mat{S} \in \mathbb{R}^{N \times 3}$. The cells of the map, $\mat{S}_* \in \mathbb{R}^{N_* \times 3}$, all on the same day.

<span class="gs-cp-m">**The noun phrase.**</span> What we believe about the sea before we look: a mean $\mu_x$ and the covariance $k$ above. Evaluated between readings it is a matrix $\mat{K}_{SS} \in \mathbb{R}^{N \times N}$, and between cells and readings it is $\mat{K}_{*S} \in \mathbb{R}^{N_* \times N}$.

<span class="gs-cp-v">**The verb.**</span> Condition: given the readings, what is the sea level in each cell?

*The map*

$$
\begin{aligned} \gmat{\Sigma}_y &= \mat{K}_{SS} + \sigma_\varepsilon^2 \mat{I} && \text{sea, noise} \\ \hat{\vect{x}}_* &= \mu_x + \mat{K}_{*S} \gmat{\Sigma}_y^{-1} (\vect{y} - \mu_x) && \text{map} \end{aligned}
$$ (eq-course-scientific-ml-ch3-built-map)

where $\sigma_\varepsilon$ is the noise of one reading and $\hat{\vect{x}}_* \in \mathbb{R}^{N_*}$ is the map. Intuitively, $\mat{K}_{*S}$ asks how alike, and $\gmat{\Sigma}_y^{-1}$ stops ten readings of the same eddy from counting as ten opinions.

*Its error bar, cell by cell*

$$
\hat{\gvect{\sigma}}_*^2 = \sigma_k^2 - \op{diag}(\mat{K}_{*S} \gmat{\Sigma}_y^{-1} \mat{K}_{S*})
$$ (eq-course-scientific-ml-ch3-built-spread)

We start from not knowing anything ($\sigma_k^2$) and take away what the readings tell us. Note that $\vect{y}$ is not in this equation: the error bar depends on where and when the satellites flew, not on what they saw.

<span class="gs-cp-a">**The adverb.**</span> How we do the solve. All readings at once is exact. The usual shortcut gives each cell only the readings most alike to it. With 100 per cell, the map moves by 1.7 cm on average.

(course-scientific-ml-ch3-built-result)=
## What it gives

::::{figure}
:label: fig-course-scientific-ml-ch3-built-result

:::{anywidget} ../images/course_scientific_ml_ch3/figures.mjs
:css: ../images/course_scientific_ml_ch3/figures.css

{
  "figure": "result",
  "alt": "Four maps over the Gulf Stream: the mapped sea level, the ocean the tracks were sampled from, the map's standard deviation and the map's error."
}
:::

The map, the ocean it came from, how unsure the map is, and how wrong it was. The map gets the large eddies in the right place. The error bar is lowest along the tracks closest to the date and highest where nobody looked, and the misses are larger where sea level is steep, on the edges of eddies. The two worst spots touch the sides of the box, where we have no tracks from the other side.
::::

The map is wrong by 9.6 cm on average (root mean square), in an ocean that varies by 26 cm, so it explains 86% of the variance. In the worst cell it is off by 55 cm.

**Is the error bar honest?** Almost. The ocean is within two standard deviations in 92% of the cells, where we would like 95%.

### What these numbers say about the Gulf Stream

We did not choose the settings by hand. They are the ones that make the readings most likely, with a 95% range for each:

- **Length $\ell$: 135 km [120, 151].** Two places an eddy apart are still related, two eddies apart they are not. The tracks pin this down well because each one crosses several eddies.
- **Memory $\ell_t$: 5.6 days [5.0, 6.4].** The sea here changes in about a week, which is *less* than the ten days Jason-3 needs to come back to the same line. So one satellite alone cannot keep up.
- **Swing $\sigma_k$: 24 cm [22, 28].** The size of a typical eddy in the box.
- **Noise $\sigma_\varepsilon$: 2.5 cm [2.3, 2.7].** We put in 3 cm, so this range misses the truth. The Matérn-3/2 curve allows a rougher sea than this one, and takes part of the noise for ocean ([exercise 3](#ex-course-scientific-ml-ch3-built-smoother)).

(course-scientific-ml-ch3-built-calling)=
## Calling it

Seen from outside, the method is one function. It takes the readings, where and when they were made, the cells we want and the four settings. It gives a map and an error bar.

```python
# Shapes: N = 1,436 readings; N_* = 1,600 cells

# θ = (σ_k, ℓ, ℓ_t, σ_ε)   [m, km, days, m]
settings = np.array([0.245, 135.0, 5.6, 0.025])

# user
# (S, y, S_*, θ) → (x̂_*, σ̂_*)   [m]
# → (N_*,), (N_*,)
estimate, deviation = interpolate(obs_at, readings, grid_at, settings)
```

:::{dropdown} Code: inside the function
The first four lines build $\gmat{\Sigma}_y$ and $\mat{K}_{S*}$. The Cholesky factor $\mat{L}_\Sigma$ is computed once and used twice, for the weights $\vect{a} = \gmat{\Sigma}_y^{-1} (\vect{y} - \mu_x)$ and for $\mat{A} = \gmat{\Sigma}_y^{-1} \mat{K}_{S*}$. We never form an inverse.

```python
import einx
import numpy as np
from scipy.linalg import cho_factor, cho_solve

# Shapes: N readings; N_* cells

# μ_x
mean = readings.mean()

# user
# Σ_y = K_SS + σ_ε² I
# (N, 3), (N, 3) → (N, N)
noise_cov = settings[3] ** 2 * np.eye(len(readings))
data_cov = covariance(obs_at, obs_at, settings) + noise_cov

# user
# K_S*
# (N, 3), (N_*, 3) → (N, N_*)
cross_cov = covariance(obs_at, grid_at, settings)

# Σ_y = L_Σ L_Σᵀ
factor = cho_factor(data_cov, lower=True)

# a = Σ_y⁻¹ (y - μ_x)
# → (N,)
weights = cho_solve(factor, readings - mean)

# x̂_* = μ_x + K_*S a
# (N, N_*), (N,) → (N_*,)
estimate = mean + einx.dot("obs cell, obs -> cell", cross_cov, weights)

# A = Σ_y⁻¹ K_S*
# → (N, N_*)
gain = cho_solve(factor, cross_cov)

# σ̂²_* = σ_k² - diag(K_*S A)
# → (N_*,)
removed = einx.dot("obs cell, obs cell -> cell", cross_cov, gain)
deviation = np.sqrt(settings[0] ** 2 - removed)
```
:::

:::{dropdown} The contract, in words
| | |
|:--|:--|
| **Takes** | readings in metres with their place (km) and day; cells; four settings |
| **Gives** | a map and one standard deviation per cell, both in metres |
| **Needs** | a sea that behaves alike across the box, and noise that is independent from one reading to the next |
| **Promises** | far from every reading, the map is the mean and the error bar is $\sigma_k$ |
| **Does not promise** | that nearby errors are independent, or that the settings hold in another region |
| **Costs** | time grows as $N^3$ and memory as $N^2$; each cell's error bar adds $N^2$ |
:::

(course-scientific-ml-ch3-built-budget)=
## Can I afford it?

One solve of $\gmat{\Sigma}_y$ is the unit of work. The map needs one. Fitting the settings needed 60 here.

| Readings | Memory for $\gmat{\Sigma}_y$ | One solve | What that is |
|--:|--:|--:|:--|
| 1,436 | 16 MB | 0.05 s ≈ | this page |
| 4,000 | 128 MB | 0.4 s | |
| 12,000 | 1.2 GB | 6.5 s | |
| 45,000 ≈ | 16 GB | 6 min ≈ | what a laptop holds |
| 98,000 ≈ | 77 GB | 1 hour ≈ | |

Measured on 4 cores of a cloud machine; ≈ is extrapolated with $N^3$, and assumes that the matrix gets all of the memory.

**The ceiling is memory.** It runs out near 45,000 readings, long before patience does. Doubling the memory buys only 41% more readings, so change the adverb instead: with 100 readings per cell the cost no longer grows as $N^3$. On this small box that shortcut is about three times *slower* (1.6 s against 0.5 s), so it is not worth it before you need it.

**The floor is coverage.** With only the 90 readings of the day itself, 58% of our initial uncertainty is still there and the map is wrong by 23 cm, which is hardly better than drawing nothing. With three days on either side (417 readings) it is 12 cm.

(course-scientific-ml-ch3-built-pitfalls)=
## Where it goes wrong

**Settings from somewhere else.** This is the common one. A length fitted in the open ocean and used on the Gulf Stream can be too long, and we saw what that does: a smooth map that looks fine, with error bars that are far too small. Refit per region, and check how often the truth falls inside.

**Errors that travel along the track.** We assumed that every reading has its own noise. A real altimeter has errors that are shared along a whole pass, and OI will draw them as a long thin ridge of sea level.

**An ocean that was already smooth.** Our ocean is itself a gridded map from altimeters, so the small eddies were gone before we started. I would expect a real satellite, held out of the map, to give a larger error than 9.6 cm.

(course-scientific-ml-ch3-built-exercises)=
## Exercises

::::{exercise} Lose a satellite
:label: ex-course-scientific-ml-ch3-built-satellite
Jason-3 gives 783 readings on few lines, each seen twice. Sentinel-3A gives 653 on many lines, each seen once. If you could keep only one, which gives the better map?
::::

::::{solution} ex-course-scientific-ml-ch3-built-satellite
:class: dropdown
Sentinel-3A, with fewer readings: the map is wrong by 13.6 cm against 14.9 cm for Jason-3 (and 9.6 cm for both). However, the average error *bar* says the opposite: Jason-3 leaves 25% of the initial variance and Sentinel-3A leaves 33%. The error bar is a statement about oceans in general, and this is one ocean on one day, so one map cannot settle it. Repeat it for many dates before buying a satellite.
::::

::::{exercise} Plan without data
:label: ex-course-scientific-ml-ch3-built-plan
You want to know where a third satellite would help the most, but it has not flown yet. Can OI tell you?
::::

::::{solution} ex-course-scientific-ml-ch3-built-plan
:class: dropdown
Yes. The readings $\vect{y}$ are not in [Eq. %s](#eq-course-scientific-ml-ch3-built-spread), so we can add the planned tracks to $\mat{S}$, compute the error bar and see where it drops. What we cannot know in advance is whether the settings are right for that place, and the answer is only as good as they are.
::::

::::{exercise} A smoother sea
:label: ex-course-scientific-ml-ch3-built-smoother
Replace the curve in space by a smoother one, $\rho(r) = (1 + \sqrt{5} r + 5 r^2 / 3) \exp(-\sqrt{5} r)$ (Matérn-5/2), and fit again. What do you expect to happen to the noise?
::::

::::{solution} ex-course-scientific-ml-ch3-built-smoother
:class: dropdown
A smoother sea cannot wiggle from one reading to the next, so the wiggles have to be noise. The fitted noise goes up from 2.5 to 2.9 cm, close to the 3 cm we put in. The readings are also more likely under this curve (the log evidence rises by 31), so it is the better choice here. The length becomes 107 km, but do not compare it with 135 km directly: it is the length of a different curve.
::::

(course-scientific-ml-ch3-built-next)=
## Every piece, and where to open it

This page says what the method does. The pieces that deserve a closer look get a component page of their own, on the same 1,436 readings.

| Piece | Role | What it does | Open it |
|:--|:--|:--|:--|
| `readings`, `obs_at` | <span class="gs-cp-n">noun</span> | what was read, where and when | no, it is the data |
| `covariance` | <span class="gs-cp-m">noun phrase</span> | how alike two readings are | 3.1, to write |
| `interpolate` | <span class="gs-cp-v">verb</span> | conditions the sea on the readings | 3.2, to write |
| `cho_factor`, `cho_solve` | <span class="gs-cp-a">adverb</span> | the exact solve | no, it is a library call |
| `nearby` | <span class="gs-cp-a">adverb</span> | the solve with the closest readings only | 3.3, to write |
| `misfit` | <span class="gs-cp-v">verb</span> | scores the settings against the readings | 3.4, to write |

The next chapters change one word of the sentence each: [5 · One Gaussian, four forms](#course-scientific-ml-ch5) stores the same belief in cheaper ways, and [8 · Estimation](#course-scientific-ml-ch8) replaces the curve $\rho$ by a model of the ocean.

:::{admonition} Sources and status
:class: dropdown
Draft of 28 December 2026, the first page made from the course-page blanks (`docs/templates/course-pages/`). The run is `notebooks/courses/scientific_ml_ch03_optimal_interpolation.py`, and its numbers are in `docs/images/course_scientific_ml_ch3/runs.json`. Run with NumPy 2.5 and SciPy 1.18. Not checked: real along-track data, and the GeoStack libraries (vardax has an OI, kernellib has the kernels), which the code here does not call yet.
:::
