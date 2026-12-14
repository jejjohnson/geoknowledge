% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">xch4 soundings</span><span class="gs-q">ppb</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">select valid soundings</span><span class="gs-ahead">select · for each overpass</span><span class="gs-q">keep the soundings whose quality flag is good</span><span class="gs-libs">select_valid_soundings → flag_predicate</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">xch4 soundings</span><span class="gs-q">ppb</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">map xch4</span><span class="gs-ahead">map</span><span class="gs-q">estimate the methane column in every grid cell, with its error; given regional grid</span><span class="gs-libs">map_xch4 → local_optimal_interpolation</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">xch4 map estimate</span><span class="gs-q">ppb</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
