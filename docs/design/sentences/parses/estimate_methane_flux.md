% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">hyperspectral scene</span><span class="gs-q">uW cm-2 sr-1 nm-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">retrieve column</span><span class="gs-ahead">retrieve</span><span class="gs-q">retrieve the methane column enhancement from the scene; given unit absorption spectrum</span><span class="gs-libs">retrieve_column → matched_filter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">column enhancement field</span><span class="gs-q">ppm m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">convert column units</span><span class="gs-ahead">convert units</span><span class="gs-q">convert the column enhancement from a mixing-ratio path to mass per area</span><span class="gs-libs">convert_column_units → scale_by_constant</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">column mass field</span><span class="gs-q">kg m-2</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">mask plume</span><span class="gs-ahead">mask</span><span class="gs-q">mark the pixels that belong to the plume</span><span class="gs-libs">mask_plume → threshold_mask</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">plume</span><span class="gs-q">kg m-2</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">quantify flux</span><span class="gs-ahead">quantify source</span><span class="gs-q">recover the source rate from the plume, given the wind; given wind estimate</span><span class="gs-libs">quantify_flux → cross_sectional_flux</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">flux estimate</span><span class="gs-q">kg s-1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
