% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">plume detections</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">cluster plumes into sources</span><span class="gs-ahead">cluster</span><span class="gs-q">group the plume detections whose origins lie close together, one group per source</span><span class="gs-libs">cluster_plumes_into_sources → density_clustering</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">source labels</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">locate sources</span><span class="gs-ahead">aggregate · by source</span><span class="gs-q">for each source, place it at the mean origin of its plumes; given plume detections</span><span class="gs-libs">locate_sources → sample_mean</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">source locations</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">flag new sources</span><span class="gs-ahead">select</span><span class="gs-q">keep the sources with no watchlisted source within the radius; given watchlist locations</span><span class="gs-libs">flag_new_sources → distance_anti_join</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">new source flags</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
