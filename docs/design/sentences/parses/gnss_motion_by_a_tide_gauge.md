% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">gnss daily lonlat</span><span class="gs-q">degree</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">gnss to earth centred</span><span class="gs-ahead">transform coordinates</span><span class="gs-q">turn each day's longitude, latitude and height into an Earth-centred position; given gnss daily height</span><span class="gs-libs">gnss_to_earth_centred → geodetic_to_ecef</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gnss daily ecef</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">gnss to east north up</span><span class="gs-ahead">transform coordinates</span><span class="gs-q">express each day's position as east, north and up from the first day's; given gnss reference position</span><span class="gs-libs">gnss_to_east_north_up → ecef_to_enu</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gnss daily enu</span><span class="gs-q">m</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
