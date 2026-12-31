---
title: "The forecast that wins has flattened the Gulf Stream front"
subtitle: "GeoKnowledge · the method loop"
short_title: "The Gulf Stream pilot"
label: "method-loop-scoring-pilot"
description: "The pilot of GeoBench's scoring step: ten-day forecasts of Gulf Stream temperature scored for error, sharpness and front position, and six rules for a win put to the same tests."
date: "2026-12-23"
keywords: [Gulf Stream, sea surface temperature, forecasts, sharpness, double penalty, GeoBench]
---

GeoBench asks two methods for the sea surface temperature ten days ahead, in a box of 40 by 40 cells across the Gulf Stream (33 to 43° N, 55 to 65° W). The method with the lower squared error passes. A forecast from thirty patterns beats keeping today's map in all four years from 2016 to 2019, and its fronts keep only 70 % of their true slope.

This page is the pilot of [the scoring step](#method-loop-scoring-proposal). It looks at the maps themselves, adds scores that explain the error, and asks which rule should decide a win. The answer it led to is on [the evaluation track](#method-loop-better).

:::{note} Where the numbers come from
The scores come from two evidence files, [the forecast's own](https://github.com/jejjohnson/geoknowledge/blob/main/evidence/geobench/diagnostics/gulf_stream_temperature_forecast_v1.json) and [the rules'](https://github.com/jejjohnson/geoknowledge/blob/main/evidence/geobench/diagnostics/deciding_rules_v1.json), copied from GeoBench commit [`eb15a13`](https://github.com/jejjohnson/geobench/commit/eb15a138d01c7d52544523ab934e5b1e67c4bdd4). The pilot's code is [pull request 86](https://github.com/jejjohnson/geobench/pull/86).
:::

(method-loop-scoring-pilot-maps)=
## What the forecasts look like

There are three forecasts to compare with what happened:

- **Today's, kept.** Today's departure from the season stays as it is for ten days. This is the rival of the test.
- **Thirty patterns.** A linear inverse model carries the departure forward with thirty spatial patterns. This is the method under test.
- **Fading.** Today's departure fades at each cell's own rate. This is a second, stronger rival.

::::::{tab-set}
:::::{tab-item} Slope
::::{figure}
:label: fig-method-loop-pilot-slopes
:no-subfigures:

```{image} ../images/method_loop/slopes-light.svg
:class: gs-only-light
:alt: Sixteen maps of the slope of sea surface temperature, one row a year from 2016 to 2019. In each row the true map and today's kept map have a bright, narrow front, and the maps from thirty patterns and from the fading departure have a dimmer, wider one.
```

```{image} ../images/method_loop/slopes-dark.svg
:class: gs-only-dark
:alt: Sixteen maps of the slope of sea surface temperature, one row a year from 2016 to 2019. In each row the true map and today's kept map have a bright, narrow front, and the maps from thirty patterns and from the fading departure have a dimmer, wider one.
```

How steep the temperature is. The front is the bright line, and it is dimmer in the two forecasts on the right.
::::
:::::

:::::{tab-item} Temperature
::::{figure}
:label: fig-method-loop-pilot-temperatures
:no-subfigures:

```{image} ../images/method_loop/temperatures-light.svg
:class: gs-only-light
:alt: The same sixteen maps as temperature, cold in the north and warm in the south. The meanders of the front are sharp in the true map and in today's kept map, and smooth in the other two.
```

```{image} ../images/method_loop/temperatures-dark.svg
:class: gs-only-dark
:alt: The same sixteen maps as temperature, cold in the north and warm in the south. The meanders of the front are sharp in the true map and in today's kept map, and smooth in the other two.
```

The same days as temperature, cold in the north and warm in the south.
::::
:::::
::::::

Each row is one day of its year: 28 April 2016, 6 October 2017, 18 January 2018 and 6 February 2019, each forecast ten days before. It is the day whose errors and slopes lie closest to that year's median, so it was picked by a rule and not by eye. The numbers under a map are for that one day. The tables below use all 1,421 days.

(method-loop-scoring-pilot-scores)=
## What the extra scores say

Three scores stand beside the squared error. **Sharpness** is the slope of the forecast's steep cells over the true map's (both at the 90th percentile), so 1 is right and lower is flatter. **Front** is how far the pattern of slopes has to move to line up with the truth. The **error by wavelength** goes from the basin's large swings down to small eddies.

:::{table} Six forecasts and their rivals. Each cell is the forecast's number, then its rival's. All are ten days ahead unless named otherwise.
:label: tbl-method-loop-pilot-scores
| Forecast, and its rival | Error (°C) | Sharpness | Front off by (km) | Above 400 km (°C) | 150 to 400 km (°C) | Below 150 km (°C) |
| --- | --- | --- | --- | --- | --- | --- |
| **Thirty patterns,** against today's kept (the one pass) | **1.28** / 1.36 | **0.70** / 1.00 | 22 / 0 | 0.86 / 0.87 | 0.88 / 0.97 | 0.35 / 0.40 |
| Thirty patterns, against fading | 1.28 / 1.22 | 0.70 / 0.70 | 22 / 0 | 0.86 / 0.83 | 0.88 / 0.83 | 0.35 / 0.34 |
| One day ahead, against today's kept | 0.80 / 0.43 | 0.81 / 1.00 | 0 / 0 | 0.38 / 0.27 | 0.62 / 0.30 | 0.33 / 0.13 |
| Ninety days to learn from, against today's kept | 1.73 / 1.36 | 0.87 / 1.00 | 88 / 0 | 1.19 / 0.87 | 1.16 / 0.97 | 0.46 / 0.40 |
| Ten patterns, against fading | 1.30 / 1.22 | 0.67 / 0.70 | 22 / 0 | 0.85 / 0.83 | 0.92 / 0.83 | 0.36 / 0.34 |
| Sixty patterns, against fading | 1.34 / 1.22 | 0.72 / 0.70 | 22 / 0 | 0.91 / 0.83 | 0.91 / 0.83 | 0.36 / 0.34 |
:::

**Blur is the price of a low squared error.** The fading departure has the lowest error of the ten-day forecasts, and it is as flat as the patterns: 0.70. A forecast that can't place an eddy loses less by smoothing it than by putting it in the wrong place. This is the double penalty known from ocean and weather forecasts.

**What this record can't show.** The truth is OISST, an interpolated product that is itself smooth, so 1 means as sharp as OISST and not as sharp as the sea. The front moves in whole cells, about 28 km north to south and 22 km east to west, with one shift for the whole map. The wavelength bands treat the box as periodic, which adds some error at its edges.

(method-loop-scoring-pilot-luck)=
## A win can also be luck

Take two copies of the same method that differ only in their noise. Under the old rule one of them passes about half the time, because something is always slightly ahead. **The margin** asks for more: the gain, averaged over the held-out parts, has to be larger than its spread between them (one standard deviation).

::::{figure}
:label: fig-method-loop-pilot-gains
:no-subfigures:

```{image} ../images/method_loop/gains-light.svg
:class: gs-only-light
:alt: The gain over the rival in four held-out years or decades. For the Gulf Stream the four dots lie between 5 and 16 per cent, with an average of 11.3 and a spread of 4.7, so it passes. For Madrid's hottest day they run from minus 17 to plus 67 per cent, with an average of 25 and a spread of 37, so it fails.
```

```{image} ../images/method_loop/gains-dark.svg
:class: gs-only-dark
:alt: The gain over the rival in four held-out years or decades. For the Gulf Stream the four dots lie between 5 and 16 per cent, with an average of 11.3 and a spread of 4.7, so it passes. For Madrid's hottest day they run from minus 17 to plus 67 per cent, with an average of 25 and a spread of 37, so it fails.
```

Each dot is the gain over the rival in one held-out part, in squared error for the Gulf Stream and in the scenario's own score for Madrid. The coloured line is the average, and the band is one spread to either side. A win needs the whole band to the right of "no gain".
::::

### Six rules, put to the same tests

The rules, their limits and the way to choose between them were written down before any result ([what each rule asks for](#tbl-method-loop-better-rules)). The tests use made-up fronts, where we know the better answer.

:::{table} Six rules for a win. The guard refuses a map more than 10 % flatter than its rival's.
:label: tbl-method-loop-pilot-rules
| Rule | A copy passes by luck (lower is better) | The better answer passes (higher is better) | A blurred front beats a sharp one 83 km off | Gulf Stream forecasts that pass |
| --- | --- | --- | --- | --- |
| One score, the old rule | 51 % | 100 % | always | 1 of 6 |
| One score with a guard | 51 % | 100 % | never | 0 of 6 |
| **One score with a margin** | **7 %** | **100 %** | always | 1 of 6 |
| One score with both | 7 % | 100 % | never | 0 of 6 |
| All three scores | 27 % | 63 % | never | 0 of 6 |
| Any one score | 100 % | 100 % | always | 4 of 6 |
:::

By the choice fixed in advance, **one score with a margin** wins. It removes most of the luck and still passes every better answer. The size of the margin matters: at half a spread a copy still passes 19 % of the time, and at two spreads 2 %.

**The guard against blur is not used.** Should the blurred front beat the sharp one that sits 83 km off? For the heat in the box, yes, since the blurred map is closer. For someone looking for the front, no. We added that test after the first run, so it did not count in the choice. The guard would also turn the one real pass into a fail. The pilot could not settle it. On 25 December 2026 it was decided that a map is never refused for being blurred, so [one score with a margin](#method-loop-better) is the whole rule.

(method-loop-scoring-pilot-spain)=
### Why the Spanish station maps keep the old rule

The margin was tested on four years. The maps of the Spanish stations are judged on up to 95 overlapping squares of the country, so their parts are not separate tests as years are, and the relative gain can explode where a rival is almost exactly right. When kriging of the mean daytime high is put against distance weights over the twelve nearest stations, one square gives a gain of −1,333,004. Kriging still wins in 68 of the 95 squares and cuts the squared error by 34 % (from [the evidence](https://github.com/jejjohnson/geoknowledge/blob/main/evidence/geobench/spain_mean_high_map_v1.json)). A fail there would come from the arithmetic and not from the map. Many small parts need a version of their own, for example squares grouped into a few separate regions, tested in the same way first.

(method-loop-scoring-pilot-wrong)=
## Predictions that were wrong

- **The patterns were expected to tie with the fading rival above 400 km.** They lose there too, by 0.03 °C.
- **Every front was expected within 28 km of its place.** With only ninety days to learn from, it is 88 km off.
- **The guard was expected to refuse a mildly blurred front** against a sharp one elsewhere. It did not.
- **Letting a method claim any one score was expected to pass three copies in four.** It passes all of them.

:::{seealso}
What the margin does to GeoBench's old wins is on [Eight wins that were within luck](#method-loop-margin-verdicts). The steps the pilot followed are in [the proposal](#method-loop-scoring-proposal). The knowledge base has the scores and the margin as entries: [front displacement](https://github.com/jejjohnson/geoknowledge/blob/main/pages/strategies/front_displacement.md), [sharpness ratio](https://github.com/jejjohnson/geoknowledge/blob/main/pages/strategies/sharpness_ratio.md) and [gain beyond spread](https://github.com/jejjohnson/geoknowledge/blob/main/pages/strategies/gain_beyond_spread.md).
:::
