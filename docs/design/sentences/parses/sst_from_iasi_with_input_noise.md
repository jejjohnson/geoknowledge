% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">iasi retrieval inputs</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">retrieve sst with input noise</span><span class="gs-ahead">regress</span><span class="gs-q">retrieve the SST at every pixel from its principal components, with a variance that carries the instrument noise</span><span class="gs-libs">retrieve_sst_with_input_noise → error_propagated_gaussian_process</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">iasi sst estimate</span><span class="gs-q">K</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
