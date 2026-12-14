% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">xch4 soundings</span><span class="gs-q">ppb</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">select valid soundings</span><span class="gs-ahead">select</span><span class="gs-q">keep the soundings whose quality flag is good</span><span class="gs-libs">select_valid_soundings → flag_predicate</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">xch4 soundings</span><span class="gs-q">ppb</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">build transport jacobian</span><span class="gs-ahead">observe</span><span class="gs-q">run the transport model once for each grid cell's emission, and record how much each sounding's column rises</span><span class="gs-libs">build_transport_jacobian → perturbation_jacobian</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">transport jacobian</span><span class="gs-q">ppb / (kg h-1)</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">invert emissions analytically</span><span class="gs-ahead">quantify source</span><span class="gs-q">combine the inventory with the soundings through the Jacobian, and give each cell's emission with its error and the averaging kernel; given xch4 soundings, prior inventory</span><span class="gs-libs">invert_emissions_analytically → analytical_bayesian_inversion</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">posterior emission estimate</span><span class="gs-q">kg h-1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
