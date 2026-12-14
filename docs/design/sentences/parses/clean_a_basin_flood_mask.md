% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">basin flood mask</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">cut mask into patches</span><span class="gs-ahead">tile · for each patch</span><span class="gs-q">read the next patch of the mask, with a margin of its neighbours</span><span class="gs-libs">cut_mask_into_patches → split_into_patches</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">flood mask patches</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">open each mask patch</span><span class="gs-ahead">select · for each patch</span><span class="gs-q">keep only the pieces of water that can hold a 3 by 3 square, patch by patch</span><span class="gs-libs">open_each_mask_patch → morphological_opening</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">opened mask patches</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">stitch mask patches</span><span class="gs-ahead">aggregate · for each patch</span><span class="gs-q">write the patch back into the mask</span><span class="gs-libs">stitch_mask_patches → stitch_patches</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">cleaned flood mask</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
