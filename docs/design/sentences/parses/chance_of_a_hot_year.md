% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">regional daily temperature</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">set high threshold</span><span class="gs-ahead">estimate statistics</span><span class="gs-q">find the temperature that 19 days in 20 stay below</span><span class="gs-libs">set_high_threshold → empirical_quantile</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">high threshold</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">mark exceedances</span><span class="gs-ahead">mask</span><span class="gs-q">mark the days above the threshold; given regional daily temperature</span><span class="gs-libs">mark_exceedances → exceeds_reference</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">exceedance mask</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">keep cluster peaks</span><span class="gs-ahead">select</span><span class="gs-q">from each run of marked days, keep the hottest; given regional daily temperature, time in years</span><span class="gs-libs">keep_cluster_peaks → runs_declustering</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">cluster peaks</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit threshold excesses</span><span class="gs-ahead">fit distribution</span><span class="gs-q">fit how often peaks occur and how far they pass the threshold, letting the rate move with time</span><span class="gs-libs">fit_threshold_excesses → maximum_likelihood</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gpd fit</span><span class="gs-q">one per parameter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">read exceedance return period</span><span class="gs-ahead">summarise distribution</span><span class="gs-q">say how many years pass between two peaks that reach the level, at each time asked; given reference level, epoch years</span><span class="gs-libs">read_exceedance_return_period → gpd_poisson_return_period</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">return period estimate</span><span class="gs-q">yr</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
