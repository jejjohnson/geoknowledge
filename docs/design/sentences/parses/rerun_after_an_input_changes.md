% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">changed steps</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">find stale steps</span><span class="gs-ahead">traversal</span><span class="gs-q">mark every step downstream of a step that changed; given pipeline dependencies</span><span class="gs-libs">find_stale_steps → incremental_recompute</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">stale steps</span><span class="gs-q">1</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">order stale steps</span><span class="gs-ahead">ordering</span><span class="gs-q">put the stale steps in an order that runs each after the steps it reads; given pipeline dependencies</span><span class="gs-libs">order_stale_steps → topological_sort</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">rerun order</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
