% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">rain regression inputs</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">learn yearly rain from climate</span><span class="gs-ahead">regress</span><span class="gs-q">learn how far the logarithm of the yearly rain departs from the network's mean, from position, height and temperature, then give it with its variance where there is no gauge</span><span class="gs-libs">learn_yearly_rain_from_climate → gaussian_process_regression</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">ungauged rain estimate</span><span class="gs-q">ln mm</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
