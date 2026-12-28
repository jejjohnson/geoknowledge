---
title: "{{The method}}: {{what it gives on the running example}}"
subtitle: "GeoStack · {{Course}} · chapter {{N}}, overview · {{D Month YYYY}}"
short_title: "{{N}} · {{The method}}"
description: "{{One paragraph: the method, the running example it is shown on, and what the reader will know at the end.}}"
label: "{{prefix}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{course}}", "{{the method}}", "{{the data}}"]
numbering:
  figure: true
  table: true
  equation: true
abbreviations:
  {{ABC}}: {{What it stands for. Only the ones this page uses}}
---

<!--
The overview page of a course chapter: what the method is, what each choice does, what it costs.
How to fill it: .claude/skills/course-page/SKILL.md. A filled one: docs/courses/course_scientific_ml_ch3.md.
Replace {{prefix}} everywhere with course-<course>-ch<N>-built. Delete every comment.
-->

+++ {"part": "abstract"}

{{Three sentences: the problem, what this page covers with a link to the chapter's card, and what data the numbers come from.}}

+++

<!-- THE SENTENCE. One sentence that says what the method does, its words coloured by role: n noun,
v verb, a adverb, m noun phrase. The rest of the page explains these words. -->

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-v">{{Do this}}</span> to <span class="gs-cp-n">{{that}}</span>, using <span class="gs-cp-m">{{what we believe or hold}}</span>, <span class="gs-cp-a">{{this way}}</span>.
:::

:::{div}
:class: gs-cp-key
<span class="gs-cp-v">verb: what is done</span><span class="gs-cp-n">noun: what it acts on</span><span class="gs-cp-m">noun phrase: what we believe beforehand</span><span class="gs-cp-a">adverb: how, and can be swapped</span>
:::
::::

({{prefix}}-problem)=
## The problem: {{the situation, in a few words}}

{{What we want to know, for which place and date, and why it matters. Then what the instrument gives us instead. No result yet.}}

::::{figure}
:label: fig-{{prefix}}-data

:::{anywidget} ../images/{{page}}/figures.mjs
:css: ../images/{{page}}/figures.css

{
  "figure": "data",
  "alt": "{{What the figure shows, for someone who cannot see it}}"
}
:::

{{What one mark is, that it can be tapped, and what to notice.}}
::::

| What we have | Symbol | Value | Unit |
|:--|:--|--:|:--|
| {{Number of readings}} | $N$ | {{count}} | |
| {{The distance or gap that makes the problem hard}} | | {{value}} | {{km}} |

{{One or two sentences: the number in the table that is the whole problem.}}

:::{note} What is real here
{{Which part of the data is real, with its source, and which part is simulated or made up.}}
:::

({{prefix}}-idea)=
## The idea: {{in plain words}}

{{A picture from the field with no symbols: a buoy, a tide gauge, a satellite pass. Then the same thing with numbers, in one paragraph, and the source, cited [@key]. End on the one thing the method rests on.}}

({{prefix}}-axes)=
## {{Two}} settings, one at a time

<!-- One subsection per choice that the reader has to make. Each has the choice alone, drawn; then the
result with too little, the right amount and too much of it. The combination comes last. -->

### {{First axis}}: {{the question it answers}}

::::{figure}
:label: fig-{{prefix}}-{{first}}

:::{anywidget} ../images/{{page}}/figures.mjs
:css: ../images/{{page}}/figures.css

{
  "figure": "{{first}}",
  "alt": "{{The curve, in words}}"
}
:::

{{What is drawn, and one number to read off it.}}
::::

{{What too little does, what too much does, each with its number.}}

### {{Second axis}}: {{the question it answers}}

{{The same.}}

### Together

{{One sentence that says how they combine.}}

*{{What the equation is, in words}}*

$$
\begin{aligned} {{left}} &= {{first term}} && \text{ {{what it is}} } \\ &+ {{second term}} && \text{ {{what it is}} } \end{aligned}
$$ (eq-{{prefix}}-{{name}})

where {{every symbol, with its shape}}. Intuitively, {{what it says}}.

({{prefix}}-pieces)=
## The pieces

Now the opening sentence again, one kind of word at a time.

<span class="gs-cp-n">**The nouns.**</span> {{What it acts on, with symbols and shapes.}}

<span class="gs-cp-m">**The noun phrase.**</span> {{What is believed or held between calls.}}

<span class="gs-cp-v">**The verb.**</span> {{The question it answers, then its equation as above: at most three on the page.}}

<span class="gs-cp-a">**The adverb.**</span> {{The exact way, the cheaper way, and by how much the answer moves.}}

({{prefix}}-result)=
## What it gives

{{The solved picture, on the same data: the answer, how unsure it is, and how wrong it was if that is known. Then the numbers, and whether the error bar is honest.}}

### What these numbers say about {{the place}}

- **{{Setting}}: {{value}} {{unit}} \[{{low}}, {{high}}\].** {{What it means in kilometres, days or °C, against something the reader knows.}}

({{prefix}}-calling)=
## Calling it

{{What goes in and what comes out, in two sentences.}}

```python
# Shapes: {{size, and what it counts}}

# {{today (package), or user}}
# {{input symbols → output symbols}}   [{{unit}}]
{{result}} = {{method}}({{data}}, {{settings}})
```

:::{dropdown} Code: inside the function
{{Every symbol the block introduces. Then the body, as it was run, in the code-sketch style.}}
:::

:::{dropdown} The contract, in words
| | |
|:--|:--|
| **Takes** | {{…}} |
| **Gives** | {{…}} |
| **Needs** | {{…}} |
| **Promises** | {{…}} |
| **Does not promise** | {{…}} |
| **Costs** | {{…}} |
:::

({{prefix}}-budget)=
## Can I afford it?

{{The unit of work, and how many of them the method takes.}}

| {{Size}} | {{Memory}} | {{Time}} | What that is |
|--:|--:|--:|:--|
| {{…}} | {{…}} | {{…}} | this page |

{{The machine, and what is extrapolated (≈).}}

**The ceiling is {{memory or time}}.** {{Where it runs out, and what to change then.}}

**The floor is {{coverage, …}}.** {{The smallest problem where the data say something.}}

({{prefix}}-pitfalls)=
## Where it goes wrong

{{Three short paragraphs: what people do, why it bites, what to do instead. One the run hit comes first.}}

({{prefix}}-exercises)=
## Exercises

::::{exercise} {{Short title}}
:label: ex-{{prefix}}-{{name}}
{{A question that the page's own run can answer.}}
::::

::::{solution} ex-{{prefix}}-{{name}}
:class: dropdown
{{The answer in sentences, with the number.}}
::::

({{prefix}}-next)=
## Every piece, and where to open it

| Piece | Role | What it does | Open it |
|:--|:--|:--|:--|
| `{{name}}` | <span class="gs-cp-v">verb</span> | {{…}} | [{{N}}.1 · {{Name}}](#{{prefix}}-{{piece}}) |
| `{{name}}` | <span class="gs-cp-a">adverb</span> | {{…}} | no, it is a library call |

{{Which word of the sentence the next chapters change.}}

:::{admonition} Sources and status
:class: dropdown
{{The date, the run, the versions, and what was not checked.}}
:::
