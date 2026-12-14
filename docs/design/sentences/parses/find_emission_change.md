% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">reference flux series</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">estimate baseline flux</span><span class="gs-ahead">estimate statistics</span><span class="gs-q">find the usual emission rate of the facility over the year before, and how much it varied</span><span class="gs-libs">estimate_baseline_flux → median_and_mad</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">baseline flux</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">detect flux change</span><span class="gs-ahead">detect</span><span class="gs-q">add up how far each new rate is above the usual one, and mark the overpass where the sum crosses its limit; given facility flux series</span><span class="gs-libs">detect_flux_change → cusum_change_point</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">emission change alarms</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
