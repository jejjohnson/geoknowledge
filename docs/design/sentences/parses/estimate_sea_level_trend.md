% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">hourly sea level</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">average sea level by month</span><span class="gs-ahead">aggregate</span><span class="gs-q">average the hourly sea level over every month of the record; given month of record</span><span class="gs-libs">average_sea_level_by_month → group_by_aggregate</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">monthly sea level</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit sea level trend</span><span class="gs-ahead">regress</span><span class="gs-q">find the straight line and the yearly cycle that best fit the monthly means, and how far the slope could be from that; given trend basis</span><span class="gs-libs">fit_sea_level_trend → residual_block_bootstrap</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sea level trend</span><span class="gs-q">m</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
