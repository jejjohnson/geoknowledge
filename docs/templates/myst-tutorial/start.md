---
title: "1 · {{Name}}: the data and the model"
subtitle: "GeoStack · courses · {{the method}}, {{name}}"
short_title: "{{Name}}"
description: "{{One sentence: the start of an N-page walkthrough of the method, on which data, with which library.}}"
label: "{{prefix}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{the method}}", "{{name}}", "{{library}}"]
abbreviations:
  {{ABC}}: {{What it stands for. Only the abbreviations this page uses}}
---

<!--
How to use these blanks: .claude/skills/myst-tutorial/SKILL.md.
Copy start.md once, part.md once per part, reference.md once. Replace {{prefix}} everywhere
(gp-moment, say; the file name is the label with _ for -). Delete every comment.
-->

+++ {"part": "abstract"}

{{Two or three sentences: what we do, on which data, and that every snippet was run on it.}}
[Part 1](#{{prefix}}) has the data and the model, [Part 2](#{{prefix}}-gaussian) {{the simple case}}, [Part 3](#{{prefix}}-other) {{the harder one}}, and [the reference](#{{prefix}}-reference) has the words, symbols, checks and costs.

+++

({{prefix}}-problem)=
## The problem

{{One paragraph: the question on the real data, and why the obvious way is too slow or wrong.}}

### Running example: {{the data, in a few words}}

{{What was measured, by which instrument, where and when, and what we want to know. No results yet.}}

::::{figure}
:label: fig-{{prefix}}-data

:::{anywidget} figures/{{page}}.mjs
:css: figures/figures.css

{
  "figure": "{{data}}",
  "alt": "{{What the figure shows, for someone who cannot see it}}"
}
:::

{{Caption: what one dot or cell is, what the box or the ring marks, and one thing to notice.}}
::::

| Quantity | Symbol | Value | Unit |
|:--|:--|--:|:--|
| {{Number of readings}} | $N$ | {{149}} | — |

{{The source of the data, cited [@key].}}

({{prefix}}-idea)=
## The idea

**ELI5: {{a question}}?** {{A picture from the field: a buoy, a tide gauge, a satellite pass. One paragraph, no symbols.}}

{{The method in one paragraph, down to the equation that everything leans on. Embed it from the page that derives it:}} This is [Eq. %s](#{{prefix}}-eq-score) of Part 2, where we derive it:

:::{embed} #{{prefix}}-eq-score
:::

We need {{N}} assumptions: 1) {{…}}, 2) {{…}}. {{Then what it costs in practice, in one or two sentences.}}

:::{prf:algorithm} {{The whole method}}
:label: {{prefix}}-alg-method

**Input:** {{the data, the model and its priors}}.

1. {{Write the score of one setting}} ([Step 2](#{{prefix}}-step-2)).
2. {{Draw settings}} ([Step 3](#{{prefix}}-step-3)).
3. {{Predict with each, and average.}}

**Output:** {{what comes back}}.
:::

({{prefix}}-model)=
## The model in {{library}}

{{The plan of this part in one paragraph.}}

:::{prf:assumption} {{What we assume}}
:label: {{prefix}}-a1
:enumerator: A1

Let's assume {{…, and why that is fair for this data}}.

$$
{{the assumption as an equation}}
$$
:::

:::{aside}
**A1 breaks** {{when …; then use …}}.
:::

({{prefix}}-step-1)=
### Step 1: {{A claim or an action}}

Uses [A1](#{{prefix}}-a1).

{{Why the step is needed}}, so we will have:

$$
{{one equation per block}}
$$ ({{prefix}}-eq-{{model}})

{{What it means, what it hides, what it costs.}}

:::{dropdown} Code: {{what it builds}}

```python
{{a snippet that was run, in the code-sketch style}}
```
:::

### Running example: The model we give {{the data}}

| Piece | {{Meant for}} | {{Library object}} | Prior |
|:--|:--|:--|:--|
| {{…}} | {{…}} | {{…}} | {{…}} |

({{prefix}}-map)=
## Every scheme on one map

| {{outer}} ↓ · {{inner}} → | {{Exact}} | {{Approximate}} |
|:--|:--|:--|
| **{{A point}}** | `{{object}}` | `{{object}}` |

({{prefix}}-which)=
## Which one to use

| Situation | Use | Why |
|:--|:--|:--|
| {{…}} | {{…}} | {{…}} |

({{prefix}}-forms)=
## {{The same method, elsewhere}}

- **[{{A sibling series}}](#{{its-label}})**: {{what is different there, in a few words}}
