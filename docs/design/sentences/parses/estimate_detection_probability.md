% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">known source overpasses</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">scale rates by wind</span><span class="gs-ahead">combine</span><span class="gs-q">divide the source rate by the wind speed at each overpass</span><span class="gs-libs">scale_rates_by_wind → elementwise_ratio</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">rate over wind</span><span class="gs-q">kg h-1 / (m s-1)</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit detection curve</span><span class="gs-ahead">regress</span><span class="gs-q">fit the probability of seeing a plume as a function of the rate over the wind; given known source overpasses</span><span class="gs-libs">fit_detection_curve → logistic_regression</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">detection probability curve</span><span class="gs-q">one per parameter</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
