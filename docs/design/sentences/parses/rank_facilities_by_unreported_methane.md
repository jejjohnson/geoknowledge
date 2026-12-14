% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">plume detections</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">attribute plumes</span><span class="gs-ahead">matching</span><span class="gs-q">put each plume down to the facility it most likely came from; given facility register, plume wind directions</span><span class="gs-libs">attribute_plumes → upwind_weighted_match</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">attributed plumes</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">average detected rate</span><span class="gs-ahead">aggregate · by facility</span><span class="gs-q">for each facility, average the rates of its plumes</span><span class="gs-libs">average_detected_rate → sample_mean</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">facility detected rates</span><span class="gs-q">kg h-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">convert rate to annual</span><span class="gs-ahead">convert units</span><span class="gs-q">express the average rate as a yearly amount</span><span class="gs-libs">convert_rate_to_annual → scale_by_constant</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">facility detected annual</span><span class="gs-q">t yr-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">compute excess over reported</span><span class="gs-ahead">combine</span><span class="gs-q">subtract what each facility reported; given facility register</span><span class="gs-libs">compute_excess_over_reported → elementwise_difference</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">facility excess</span><span class="gs-q">t yr-1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">rank facilities</span><span class="gs-ahead">ordering</span><span class="gs-q">put the facilities in order of that excess, largest first</span><span class="gs-libs">rank_facilities → sort_by_key</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">facility ranking</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
