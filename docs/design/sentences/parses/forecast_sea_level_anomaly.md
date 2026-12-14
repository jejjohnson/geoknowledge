% Written by `python -m geokb sentences` from the entries in kb/. Do not edit by hand: edit the entry and write the pages again.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" style="max-width: 560px"><div class="gs-step gs-step-none"><span class="gs-name">sla record</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">forecast sla ten days</span><span class="gs-ahead">forecast</span><span class="gs-q">from the maps of the month before each day, forecast the map ten days later</span><span class="gs-libs">forecast_sla_ten_days → linear_inverse_model</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">sla hindcasts</span><span class="gs-q">m</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">score against persistence</span><span class="gs-ahead">combine</span><span class="gs-q">compare the forecasts with what happened, and with persisting the map of the day each started; given sla record</span><span class="gs-libs">score_against_persistence → mse_skill_score</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">forecast beats persistence</span><span class="gs-q">1</span></div></div>

:::{div}
:class: gs-figcap
Its reading, from the entries: nouns are plain boxes, clauses are in the grammar's colour with their verb, and the mono line names the method the best plan of the reading chose.
:::
::::
