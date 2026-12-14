% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">daily temperature</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">estimate heat threshold</span><span class="gs-ahead">estimate statistics · by calendar day</span><span class="gs-q">for each day of the year and each cell, find the temperature that nine days in ten stay below; given calendar day</span><span class="gs-libs">estimate_heat_threshold → empirical_quantile</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">heat threshold</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">mark hot days</span><span class="gs-ahead">mask · by calendar day</span><span class="gs-q">mark the days that are above their threshold; given daily temperature, calendar day</span><span class="gs-libs">mark_hot_days → exceeds_reference</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">hot day mask</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">keep persistent heat</span><span class="gs-ahead">select</span><span class="gs-q">keep the hot days that come at least three in a row</span><span class="gs-libs">keep_persistent_heat → minimum_run_length</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">heat spell mask</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">join into heatwaves</span><span class="gs-ahead">traversal</span><span class="gs-q">join the kept days and cells that touch, in space or from one day to the next</span><span class="gs-libs">join_into_heatwaves → connected_components</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">heatwave labels</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">summarise heatwave</span><span class="gs-ahead">aggregate · by event</span><span class="gs-q">for each heatwave, say when it started, how long it lasted, how many cells it reached and how hot it got; given daily temperature</span><span class="gs-libs">summarise_heatwave → region_summary</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">heatwave events</span><span class="gs-q">K</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
