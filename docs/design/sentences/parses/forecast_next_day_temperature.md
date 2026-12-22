% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">latest weeks temperatures</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">learn next day from past week</span><span class="gs-ahead">regress</span><span class="gs-q">learn the next day's highest temperature from the seven days before it, then give it for every day asked; given past weeks and day after</span><span class="gs-libs">learn_next_day_from_past_week → multilayer_perceptron_regression</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">day ahead temperatures</span><span class="gs-q">K</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
