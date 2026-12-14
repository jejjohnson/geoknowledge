% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">sla daily maps</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">mark eddy cells</span><span class="gs-ahead">mask</span><span class="gs-q">mark the cells on each day whose anomaly is farther from zero than the threshold; given eddy amplitude threshold</span><span class="gs-libs">mark_eddy_cells → exceeds_reference</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">eddy cell mask</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">label eddies each day</span><span class="gs-ahead">traversal</span><span class="gs-q">on each day, join the marked cells that touch into one eddy each</span><span class="gs-libs">label_eddies_each_day → connected_components</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">eddy day labels</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">link eddies in time</span><span class="gs-ahead">track</span><span class="gs-q">give each eddy on each day the number of the same eddy on the day before</span><span class="gs-libs">link_eddies_in_time → overlap_tracking</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">eddy track labels</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">summarise eddy</span><span class="gs-ahead">aggregate · by eddy</span><span class="gs-q">for each eddy, say when it was first seen, how long it lived, how large it grew and its peak anomaly; given sla daily maps</span><span class="gs-libs">summarise_eddy → region_summary</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">eddy tracks</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
