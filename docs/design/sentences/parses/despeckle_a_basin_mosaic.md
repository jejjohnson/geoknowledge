% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">sar mosaic db</span><span class="gs-q">dB</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">cut mosaic into patches</span><span class="gs-ahead">tile · for each patch</span><span class="gs-q">read the next patch of the mosaic, with a margin of its neighbours</span><span class="gs-libs">cut_mosaic_into_patches → split_into_patches</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sar mosaic patches</span><span class="gs-q">dB</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">despeckle each patch</span><span class="gs-ahead">smooth · for each patch</span><span class="gs-q">replace each cell by the median of its 5 by 5 neighbourhood, patch by patch</span><span class="gs-libs">despeckle_each_patch → median_filter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">despeckled patches</span><span class="gs-q">dB</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">stitch despeckled patches</span><span class="gs-ahead">aggregate · for each patch</span><span class="gs-q">write the patch back into the mosaic, blending it where its margin overlaps its neighbours</span><span class="gs-libs">stitch_despeckled_patches → stitch_patches</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">despeckled mosaic</span><span class="gs-q">dB</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
