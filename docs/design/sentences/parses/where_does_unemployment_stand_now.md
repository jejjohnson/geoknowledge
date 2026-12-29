% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">month each slot is about</span><span class="gs-q">s</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">which reading was out on the day</span><span class="gs-ahead">matching</span><span class="gs-q">from the month each slot is about, the day each figure was published and the day the question is asked, give for each slot the latest figure published on or before that day; given publication days, decision day</span><span class="gs-libs">which_reading_was_out_on_the_day → as_of_join</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">reading to use</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">take the readings that were out</span><span class="gs-ahead">select</span><span class="gs-q">from the published figures and which of them was the one out on the day for each month, give those figures; given published figures</span><span class="gs-libs">take_the_readings_that_were_out → take_at_positions</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">figures known on the day</span><span class="gs-q">%</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fold the late figures in</span><span class="gs-ahead">assimilate</span><span class="gs-q">from the figures that were out on the day, give where the rate stands this month and how uncertain that is</span><span class="gs-libs">fold_the_late_figures_in → nowcast_from_a_local_level</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">indicator now</span><span class="gs-q">%</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
