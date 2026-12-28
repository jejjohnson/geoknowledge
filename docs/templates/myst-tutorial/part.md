---
title: "2 · {{The case}}: {{what this part does}}"
subtitle: "GeoStack · courses · {{the method}}, {{name}}"
short_title: "{{The case}}"
description: "{{One sentence: the case, the schemes this page goes through, and the solved example it ends on.}}"
label: "{{prefix}}-{{part}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{the method}}", "{{name}}", "{{library}}"]
abbreviations:
  {{ABC}}: {{What it stands for}}
---

+++ {"part": "abstract"}

{{Two sentences: what becomes possible in this case, and what the page ends on.}}

+++

{{The plan of the part, in one paragraph.}}

({{prefix}}-step-2)=
### Step 2: {{A claim or an action}}

Uses [A1](#{{prefix}}-a1).

:::::{dropdown} Assumption A1, from Part 1
::::{embed} #{{prefix}}-a1
::::
:::::

{{Why}}, so we will have:

$$
{{the equation}}
$$ ({{prefix}}-eq-score)

{{What it means and what it costs.}}

:::{prf:algorithm} {{A loop that the code hides}}
:label: {{prefix}}-alg-{{name}}

**Input:** {{…}}.

1. Repeat until {{…}}:
   1. {{…}}
   2. {{…}}

**Output:** {{…}}.
:::

:::{dropdown} Code: {{what it runs}}

```python
{{a snippet that was run}}
```
:::

<!-- Two ways of doing the same step, of which the reader picks one: tabs. A step that builds
on the one before it is not a sibling, so it stays below. The label is the first step's. -->

({{prefix}}-step-3)=
### Steps 3 and 4: {{The shared question}}

{{What both have in common, and the one rule that differs.}}

:::::{tab-set}
::::{tab-item} Step 3 · {{One way}}
{{…}}
::::

::::{tab-item} Step 4 · {{The other way}}
{{…}}
::::
:::::

({{prefix}}-solved)=
### Running example: {{The answer, in a few words}}

{{Only now the solved picture, then the posteriors of the methods next to each other, then the table of settings per method with its times.}}

::::{figure}
:label: fig-{{prefix}}-{{result}}

:::{anywidget} figures/{{page}}.mjs
:css: figures/figures.css

{
  "plots": [{"name": "{{plot}}", "title": "{{Title}}", "alt": "{{What the curves show}}"}],
  "legend": [["f4", "{{one method}}"], ["f2", "{{another}}"]]
}
:::

{{Caption.}}
::::

### What these numbers say about {{the place}}

- **{{Setting}}: {{value}} {{unit}} \[{{low}}, {{high}}\].** {{What it means in kilometres, days or °C, and why it makes sense there.}}
