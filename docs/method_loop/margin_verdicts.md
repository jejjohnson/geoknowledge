---
title: "Eight wins in GeoBench were within luck"
subtitle: "GeoKnowledge · the method loop"
short_title: "What the margin changed"
label: "method-loop-margin-verdicts"
description: "GeoBench's old wins judged again with the margin: eight become fails, twenty-eight hold, and seven on the Spanish station maps keep the old rule."
date: "2026-12-23"
keywords: [verdicts, margin, held-out data, GeoBench, Argo, El Niño, extremes]
---

In GeoBench a method wins when it beats its rival. Since 23 December 2026 that is not enough where a problem is judged on a few comparable parts, such as decades or years: the average gain over the rival also has to exceed the spread of that gain between the parts. [The pilot](#method-loop-scoring-pilot) shows why, and this page shows what it does to the wins we already had.

**No forecast, error or skill changes, only the verdict.** Of 43 wins over a rival, 28 still pass, 8 become fails, and 7 on the Spanish station maps [keep the old rule](#method-loop-scoring-pilot-spain).

:::{note} Where the numbers come from
The new verdicts are GeoBench commit [`eb15a13`](https://github.com/jejjohnson/geobench/commit/eb15a138d01c7d52544523ab934e5b1e67c4bdd4), from [pull request 87](https://github.com/jejjohnson/geobench/pull/87). It builds on [pull request 86](https://github.com/jejjohnson/geobench/pull/86), the pilot. The gains in the figures are read from [GeoKnowledge's evidence files](https://github.com/jejjohnson/geoknowledge/tree/main/evidence/geobench), which now show the eight as fails.
:::

(method-loop-margin-verdicts-fails)=
## The eight that change

::::{figure}
:label: fig-method-loop-margin-fails
:no-subfigures:

```{image} ../images/method_loop/fails-light.svg
:class: gs-only-light
:alt: The gains of the eight wins that become fails, one dot per held-out part. In each row the band of one spread around the average reaches past the line of no gain. The table below gives the averages and spreads.
```

```{image} ../images/method_loop/fails-dark.svg
:class: gs-only-dark
:alt: The gains of the eight wins that become fails, one dot per held-out part. In each row the band of one spread around the average reaches past the line of no gain. The table below gives the averages and spreads.
```

Each dot is the gain over the rival in one held-out part. The red line is the average and the band one spread (standard deviation) to either side, and both numbers are on the right. A win needs the whole band to the right of "no gain". The last three rows are drawn on a finer scale.
::::

:::{table} The eight wins that become fails: average gain, plus or minus its spread between the parts.
:label: tbl-method-loop-margin-fails
| Question | The method, against its rival | Gain | What we read from it |
| --- | --- | --- | --- |
| **Madrid's hottest day of the year** | A distribution that shifts with global warming, against one that does not | 25 ± 37 % | Warming is likely part of the answer, but the gain comes from the last two decades, and one earlier decade got worse. One station and four decades can't settle it |
| **The same, from the last fifteen years** | A short recent record with warming, against the long one without | −20 ± 104 % | It wins on the total and loses on average, since it was far worse in 1996–2005 |
| **Global temperature from El Niño of the same month** | Warming and El Niño together, against warming alone | 8 ± 12 % | The version with a delay of three months still passes. This one has no delay |
| **The same, from El Niño a year before** | The same fit, with a delay that is too long | 1 ± 11 % | It passed on half a per cent. We had predicted the fail |
| **The same, without the Pinatubo years** | The fit without the eruption, against the fit with it | 5 ± 10 % | Leaving the eruption out helps in some periods and hurts in the 2000s |
| **An Argo profile between its readings** | A smooth curve (cubic spline) through sixty depths, against straight lines | 2.1 ± 3.4 % | A 3 % gain in total. With sixty depths kept, straight lines do about as well |
| **The same, in the upper 200 dbar** | The same two, where the base of the mixed layer is | 3.2 ± 3.5 % | A 4 % gain in total, and a loss in the first quarter of the float's life |
| **Permian methane plumes in crowded places** | A linking distance of their own, against the same one everywhere | 1.7 ± 1.9 % | GeoBench's results page already called it a tie |
:::

One more Argo win looks like the eight and keeps its pass. There the curve is judged on how often it overshoots and not on beating a rival, so the margin doesn't apply.

(method-loop-margin-verdicts-holds)=
## What still passes, closest calls first

::::{figure}
:label: fig-method-loop-margin-holds
:no-subfigures:

```{image} ../images/method_loop/holds-light.svg
:class: gs-only-light
:alt: The closest win of each of twelve questions, one dot per held-out part, ordered from the narrowest margin to the widest. In every row the band of one spread around the average stays to the right of no gain. The closest is the global temperature from El Niño three months before, 17 plus or minus 15 per cent. The clearest is the currents from the sea surface height, 34 plus or minus 10.
```

```{image} ../images/method_loop/holds-dark.svg
:class: gs-only-dark
:alt: The closest win of each of twelve questions, one dot per held-out part, ordered from the narrowest margin to the widest. In every row the band of one spread around the average stays to the right of no gain. The closest is the global temperature from El Niño three months before, 17 plus or minus 15 per cent. The clearest is the currents from the sea surface height, 34 plus or minus 10.
```

The closest win of each question, with the number of wins it has in all.
::::

A small gain can be a clear win. Rain in Madrid gains only 3.6 %, but it gains in every part, by 2 to 4 %. A gain of 25 % on the hottest day is seven times larger and still fails, because the four decades disagree.

(method-loop-margin-verdicts-reading)=
## How to read a fail

- **It means "not shown on this record",** and not "the method is wrong". Madrid's hottest day gains 37 % in total and still fails. More stations would be the way to find out.
- **The margin is strict with few parts.** One bad decade out of four is enough to widen the spread past the average.
- **Four questions were run again later.** They read files from NOAA's CoastWatch server, which could not be reached at first. They were run again on 23 December from the project's own copy of the data. Every number came out the same, and none of their verdicts changes.

:::{seealso}
The rule itself, and the questions still open about it, are on [the evaluation track](#method-loop-better).
:::
