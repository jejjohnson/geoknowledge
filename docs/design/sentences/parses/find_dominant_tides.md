% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-kb-cols gs-kb" style="max-width: 760px; margin: 0.5rem auto"><div class="gs-flow gs-kb"><div class="gs-kb-col-title">fill then spectrum then rank</div><div class="gs-step gs-step-none"><span class="gs-name">gauge record</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fill gauge gaps</span><span class="gs-ahead">map</span><span class="gs-q">estimate the sea level at every hour from the readings on either side of it; given hourly times</span><span class="gs-libs">fill_gauge_gaps</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">hourly sea level</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">estimate sea level spectrum</span><span class="gs-ahead">estimate statistics</span><span class="gs-q">estimate how much of the variance of the sea level each frequency carries</span><span class="gs-libs">estimate_sea_level_spectrum</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sea level spectrum</span><span class="gs-q">m2</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">rank tide frequencies</span><span class="gs-ahead">ordering</span><span class="gs-q">name the five frequencies that carry the most variance, strongest first</span><span class="gs-libs">rank_tide_frequencies</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">dominant tide frequencies</span><span class="gs-q">1</span></div></div>
<div class="gs-flow gs-kb"><div class="gs-kb-col-title">fit listed tides then rank</div><div class="gs-step gs-step-none"><span class="gs-name">gauge record</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit tidal harmonics</span><span class="gs-ahead">regress</span><span class="gs-q">find how much of a cosine and a sine at each listed tidal frequency leaves the smallest squared misfit to the readings; given tidal basis</span><span class="gs-libs">fit_tidal_harmonics → ordinary_least_squares</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">tidal harmonic weights</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">combine harmonic pairs</span><span class="gs-ahead">aggregate</span><span class="gs-q">turn the cosine and the sine weight of each tide into one amplitude; given tide of feature</span><span class="gs-libs">combine_harmonic_pairs → group_by_aggregate</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">tidal amplitudes</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">rank tides</span><span class="gs-ahead">ordering</span><span class="gs-q">name the five listed tides with the largest amplitude, strongest first</span><span class="gs-libs">rank_tides → top_k_selection</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">dominant tides</span><span class="gs-q">1</span></div></div></div>

:::{div}
:class: gs-figcap
Its two readings, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
