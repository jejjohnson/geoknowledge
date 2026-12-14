% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">hottest day by year</span><span class="gs-q">K</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">fit maxima against warming</span><span class="gs-ahead">fit distribution</span><span class="gs-q">fit the distribution of the hottest days, letting its location move with global warming</span><span class="gs-libs">fit_maxima_against_warming → posterior_sampling</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">gev fit</span><span class="gs-q">one per parameter</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">read probability ratio</span><span class="gs-ahead">summarise distribution</span><span class="gs-q">say how many times more likely a day this hot is now than in a climate cooler by the warming since then; given reference level, warming levels</span><span class="gs-libs">read_probability_ratio → gev_probability_ratio</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">probability ratio draws</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
