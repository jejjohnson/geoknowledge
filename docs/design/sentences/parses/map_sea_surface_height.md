% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-kb-cols gs-kb" style="max-width: 760px; margin: 0.5rem auto"><div class="gs-flow gs-kb"><div class="gs-kb-col-title">interpolate</div><div class="gs-step gs-step-none"><span class="gs-name">along track sla</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">select valid tracks</span><span class="gs-ahead">select · for each satellite</span><span class="gs-q">keep the along-track measurements whose quality flag is good</span><span class="gs-libs">select_valid_tracks → flag_predicate</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">along track sla</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">map sla</span><span class="gs-ahead">map</span><span class="gs-q">estimate the sea level anomaly in every grid cell, with its error; given regional grid</span><span class="gs-libs">map_sla → local_optimal_interpolation</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sla map estimate</span><span class="gs-q">m</span></div></div>
<div class="gs-flow gs-kb"><div class="gs-kb-col-title">assimilate</div><div class="gs-step gs-step-none"><span class="gs-name">along track sla</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">select valid tracks</span><span class="gs-ahead">select · for each satellite</span><span class="gs-q">keep the along-track measurements whose quality flag is good</span><span class="gs-libs">select_valid_tracks</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">along track sla</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">assimilate sla</span><span class="gs-ahead">assimilate</span><span class="gs-q">recover the sea level anomaly in every grid cell, with its error, through an ocean model; given regional grid, sla background</span><span class="gs-libs">assimilate_sla</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sla map estimate</span><span class="gs-q">m</span></div></div></div>

:::{div}
:class: gs-figcap
Its two readings, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
