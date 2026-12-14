% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">scene catalogue</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">keep scenes in month</span><span class="gs-ahead">select</span><span class="gs-q">keep the scenes taken between the first and the last instant of the month; given scene piece first times, scene piece last times</span><span class="gs-libs">keep_scenes_in_month → pruned_scan</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">scene catalogue</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">keep scenes over site</span><span class="gs-ahead">matching</span><span class="gs-q">keep the scenes whose box meets the box around the site; given site box</span><span class="gs-libs">keep_scenes_over_site → r_tree_search</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">scene catalogue</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">order scenes newest first</span><span class="gs-ahead">ordering</span><span class="gs-q">put the scenes that are left in order of when they were taken, newest first</span><span class="gs-libs">order_scenes_newest_first → sort_by_key</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">scene listing</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
