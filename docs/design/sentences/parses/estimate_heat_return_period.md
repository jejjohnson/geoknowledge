% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-kb-cols gs-kb" style="max-width: 760px; margin: 0.5rem auto"><div class="gs-flow gs-kb"><div class="gs-kb-col-title">block maxima</div><div class="gs-step gs-step-none"><span class="gs-name">regional daily temperature</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">take annual maximum</span><span class="gs-ahead">aggregate · by year</span><span class="gs-q">for each year, take the hottest day; given calendar year, year index</span><span class="gs-libs">take_annual_maximum → sample_maximum</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">annual maxima</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit annual maxima</span><span class="gs-ahead">fit distribution</span><span class="gs-q">fit the distribution of the annual maxima, letting its location move with time</span><span class="gs-libs">fit_annual_maxima → posterior_sampling</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gev fit</span><span class="gs-q">one per parameter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">read block return period</span><span class="gs-ahead">summarise distribution</span><span class="gs-q">say how many years pass between two years that reach the level, at each time asked; given reference level, epoch years</span><span class="gs-libs">read_block_return_period → gev_return_period</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">return period estimate</span><span class="gs-q">yr</span></div></div>
<div class="gs-flow gs-kb"><div class="gs-kb-col-title">peaks over threshold</div><div class="gs-step gs-step-none"><span class="gs-name">regional daily temperature</span><span class="gs-q">K</span></div>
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
<div class="gs-step gs-step-describe"><span class="gs-name">fit threshold excesses</span><span class="gs-ahead">fit distribution</span><span class="gs-q">fit how often peaks occur and how far they pass the threshold, letting the rate move with time</span><span class="gs-libs">fit_threshold_excesses → posterior_sampling</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gpd fit</span><span class="gs-q">one per parameter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">read exceedance return period</span><span class="gs-ahead">summarise distribution</span><span class="gs-q">say how many years pass between two peaks that reach the level, at each time asked; given reference level, epoch years</span><span class="gs-libs">read_exceedance_return_period → gpd_poisson_return_period</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">return period estimate</span><span class="gs-q">yr</span></div></div></div>

:::{div}
:class: gs-figcap
Its two readings, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
