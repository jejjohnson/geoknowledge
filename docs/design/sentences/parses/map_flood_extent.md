% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">sar scene pair</span><span class="gs-q">dB</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">difference backscatter</span><span class="gs-ahead">combine</span><span class="gs-q">subtract the backscatter before the flood from the backscatter after it, cell by cell</span><span class="gs-libs">difference_backscatter → elementwise_difference</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">backscatter change</span><span class="gs-q">dB</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">classify flooded cells</span><span class="gs-ahead">mask</span><span class="gs-q">give each cell the probability that its fall in backscatter is that of new water</span><span class="gs-libs">classify_flooded_cells → split_based_mixture</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">flood probability</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
