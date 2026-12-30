% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">candidate depths</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">how close each depth comes to thawing</span><span class="gs-ahead">forecast</span><span class="gs-q">from the yearly swing at the surface, its average and how fast heat spreads, give how far the warmest day of the year falls short of freezing at each depth; given yearly swing, mean ground temperature, ground diffusivity, freezing point</span><span class="gs-libs">how_close_each_depth_comes_to_thawing → yearly_wave_in_the_ground</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">freezing margin at each depth</span><span class="gs-q">degC</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">depth the thawing stops at</span><span class="gs-ahead">detect</span><span class="gs-q">from those margins, give the first depth at which the warmest day of the year no longer reaches freezing; given candidate depths, no margin at all</span><span class="gs-libs">depth_the_thawing_stops_at → first_crossing_of_a_level</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">safe pile depth</span><span class="gs-q">m</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
