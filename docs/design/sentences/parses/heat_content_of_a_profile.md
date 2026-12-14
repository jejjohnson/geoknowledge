% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">argo temperature levels</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">interpolate profile smoothly</span><span class="gs-ahead">map</span><span class="gs-q">give the temperature at every metre, through every measured value and smooth between them; given argo level depths, target depths</span><span class="gs-libs">interpolate_profile_smoothly → cubic_spline_interpolation</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">argo temperature on depths</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">integrate temperature over depth</span><span class="gs-ahead">integrate</span><span class="gs-q">add up the temperature over the depth of the profile; given target depths</span><span class="gs-libs">integrate_temperature_over_depth → trapezoid_integration</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">argo depth integrated temperature</span><span class="gs-q">K m</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
