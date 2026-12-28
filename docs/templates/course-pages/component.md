---
title: "{{The piece}}: {{what it does, in a few words}}"
subtitle: "GeoStack · {{Course}} · chapter {{N}}.{{M}}, component · {{D Month YYYY}}"
short_title: "{{N}}.{{M}} · {{The piece}}"
description: "{{One paragraph: the piece, the method it belongs to, and what the reader will be able to check at the end.}}"
label: "{{prefix}}-{{piece}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{course}}", "{{the method}}", "{{the piece}}"]
numbering:
  figure: true
  table: true
  equation: true
---

<!--
A component page opens one row of an overview's last table: what the piece does, then why that is right.
How to fill it: .claude/skills/course-page/SKILL.md. {{prefix}} is the overview's label.
Same data, same symbols, same settings as the overview. Delete every comment.
-->

+++ {"part": "abstract"}

{{Three sentences: which piece of [the overview](#{{prefix}}) this is, why it is worth opening, and what the page ends on.}}

+++

<!-- The piece has a sentence of its own. A verb on the overview is a whole sentence here. -->

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-v">{{Do this}}</span> to <span class="gs-cp-n">{{that}}</span>, <span class="gs-cp-a">{{this way}}</span>.
:::
::::

({{prefix}}-{{piece}}-where)=
## Where it sits

{{Repeat the context: the problem of the overview in two sentences, who calls this piece, how often, and what they do with its answer.}}

({{prefix}}-{{piece}}-idea)=
## The idea: {{in plain words}}

{{A field picture, then what goes in and what comes out, drawn on the overview's data.}}

({{prefix}}-{{piece}}-inside)=
## The inside

{{The plan: which steps, and which one matters most.}}

:::{prf:assumption} {{What we assume}}
:label: {{prefix}}-{{piece}}-a1
:enumerator: A1

Let's assume {{…, and why that is fair for this data}}.
:::

:::{aside}
**A1 breaks** {{when …; then use …}}.
:::

({{prefix}}-{{piece}}-step-1)=
### Step 1: {{A claim or an action}}

Uses [A1](#{{prefix}}-{{piece}}-a1).

{{Why the step is needed.}}

*{{What the equation is, in words}}*

$$
{{one equation}}
$$ (eq-{{prefix}}-{{piece}}-{{name}})

where {{every new symbol, with its shape}}. Intuitively, {{what it says, what it hides, what it costs}}.

:::{dropdown} Code: {{what it computes}}

```python
{{a snippet that was run, in the code-sketch style}}
```
:::

<!-- Two ways to do the same step, of which the reader picks one: a {tab-set}. -->

({{prefix}}-{{piece}}-result)=
## What it gives

{{The computed picture on the same data, then what the numbers mean in km, days or °C.}}

({{prefix}}-{{piece}}-check)=
## Check it

- **Units.** {{Term by term.}}
- **Numbers.** {{The steps above against the library's own call: both values.}}
- **Limits.** {{Two cases where the answer is known beforehand.}}

({{prefix}}-{{piece}}-budget)=
## What it costs, and which one to use

| {{Way to do it}} | {{Time}} | {{Error}} | Use it when |
|:--|--:|--:|:--|
| `{{name}}` | {{…}} | {{…}} | {{…}} |

({{prefix}}-{{piece}}-exercises)=
## Exercises

::::{exercise} {{Short title}}
:label: ex-{{prefix}}-{{piece}}-{{name}}
{{Break an assumption, or swap the adverb, and say what happens first.}}
::::

::::{solution} ex-{{prefix}}-{{piece}}-{{name}}
:class: dropdown
{{The answer in sentences, with the number.}}
::::

({{prefix}}-{{piece}}-next)=
## Up, across and down

- **Up:** [{{the overview}}](#{{prefix}}).
- **Across:** {{the next component}}.
- **Down:** {{the pieces of this piece that open, or that none do}}.

:::{admonition} Sources and status
:class: dropdown
{{The date, the run, the versions, and what was not checked.}}
:::
