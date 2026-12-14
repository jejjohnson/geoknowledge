% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">sentinel2 swir 20m</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">put swir on the visible grid</span><span class="gs-ahead">regrid</span><span class="gs-q">give each 10 m cell a value from the 20 m cells around it</span><span class="gs-libs">put_swir_on_the_visible_grid → reproject_resample</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sentinel2 swir on 10m grid</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
