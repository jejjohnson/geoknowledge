---
title: "{{The law}}: {{the question it answers on the running example}}"
subtitle: "GeoStack · {{Course}} · chapter {{N}} · {{D Month YYYY}}"
short_title: "{{N}} · {{The law}}"
description: "{{One paragraph: the law, the running example it is worked out on, and what the reader can do at the end.}}"
label: "{{prefix}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{course}}", "{{the law}}", "{{the data}}"]
numbering:
  figure: true
  table: true
  equation: true
---

<!--
The page of a course chapter that teaches a law: what it says, one term at a time, when a term can go,
and where the reduced law breaks. For a chapter that teaches a method, use overview.md.
How to fill it: .claude/skills/course-page/SKILL.md. A filled one: docs/courses/course_physics_ch3.md.
Replace {{prefix}} everywhere with course-<course>-ch<N>-built. Delete every comment.
-->

+++ {"part": "abstract"}

{{Three sentences: the situation, what this page does with a link to the chapter's card, and what is real in the data.}}

+++

<!-- THE SENTENCE. The law in plain words, coloured by role: n what it is about, v the law itself,
m what the reader has to supply, a how finely it is counted or solved. -->

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-n">{{This quantity}}</span> <span class="gs-cp-v">{{changes only by}}</span> <span class="gs-cp-m">{{these terms}}</span>, <span class="gs-cp-a">{{counted this way}}</span>.
:::

:::{div}
:class: gs-cp-key
<span class="gs-cp-n">noun: what is conserved</span><span class="gs-cp-v">verb: the law</span><span class="gs-cp-m">noun phrase: what we have to supply</span><span class="gs-cp-a">adverb: how finely we count, and can be swapped</span>
:::
::::

({{prefix}}-problem)=
## The problem: {{something that was seen, in a few words}}

{{The place, the dates and the one question the law will answer. The data come first, with no result.}}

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
| {{What was measured}} | {{$Q$}} | {{value}} | {{W/m²}} |
| {{What nobody measured}} | {{$h$}} | not measured | {{m}} |

{{The row that is the whole problem.}}

:::{note} What is real here
{{Which numbers are observed, which come from a model, and which are assumed or fitted, each with its source.}}
:::

({{prefix}}-idea)=
## The idea: {{in plain words}}

{{A picture from daily life with no symbols, then the same picture on the running example.}}

<!-- One drawing with every term of the law on it, as an SVG in light and dark. It names the terms;
the next section opens them one at a time. -->

({{prefix}}-terms)=
## The {{terms}}, one at a time

<!-- One subsection per term. Each has the term alone, drawn from the data; its size in the unit of the
law; and what it does to the answer, in a unit the reader can feel (°C, m, days). -->

### {{First term}}: {{what it does}}

::::{figure}
:label: fig-{{prefix}}-{{first}}

:::{anywidget} ../images/{{page}}/figures.mjs
:css: ../images/{{page}}/figures.css

{
  "figure": "{{first}}",
  "alt": "{{The curve or the map, in words}}"
}
:::

{{What is drawn, and the sign convention.}}
::::

{{Its size, and a sum the reader can do by hand: this much, over this long, gives that.}}

### {{Second term}}: {{what it does}}

{{The same.}}

### Together

*{{The law on the running example, in words, with its unit}}*

$$
\begin{aligned} {{what changes}} &= {{first term}} && \text{ {{name}} } \\ &+ {{second term}} && \text{ {{name}} } \end{aligned}
$$ (eq-{{prefix}}-example)

where {{every symbol, with its unit or shape}}. Intuitively, {{what it says}}.

({{prefix}}-law)=
## The law in general

{{Now take the running example away: the same law for any quantity, in its exact form. Then a table of what the letters stand for in three or four other problems.}}

$$
{{the exact law}}
$$ (eq-{{prefix}}-law)

{{Which part is exact and never changes, and which part is a choice.}}

({{prefix}}-switch)=
## The switch: which terms can we drop?

{{The dimensionless number that compares two terms, as a ratio in words.}}

$$
{{Pi}} = \frac{\text{ {{one term}} }}{\text{ {{the other}} }} = {{the scales}}
$$ (eq-{{prefix}}-switch)

| Where | {{Scale}} | {{Scale}} | {{$\Pi$}} | What we keep |
|:--|--:|--:|--:|:--|
| {{The running example}} | {{…}} | {{…}} | {{…}} | {{…}} |
| {{A case close to 1}} | {{…}} | {{…}} | 1 | both |
| {{A case on the other side}} | {{…}} | {{…}} | {{…}} | {{…}} |

{{Check it: the two terms computed from the data, against the ratio the scales gave.}}

({{prefix}}-result)=
## What it gives

{{The law against what was seen, on one axis, and the size of each term. How far they are apart, typically and at worst.}}

### What these numbers say about {{the place}}

- **{{One finding.}}** {{In the units of the field. Include one thing the result does not say.}}

({{prefix}}-build)=
## The build step

{{What this chapter adds to the course's running example, in one sentence.}}

```python
# Shapes: {{size, and what it counts}}

# {{today (package), or user}}
# {{the equation}}
# {{input shapes → output shape}}   [{{unit}}]
{{result}} = {{function}}({{inputs}})
```

:::{dropdown} Code: inside the function
{{Every symbol the block introduces. Then the body, as it was run, in the code-sketch style.}}
:::

({{prefix}}-breaks)=
## Where it breaks

{{Three short paragraphs, the one the run hit first: when the reduced law is used outside its regime, what it looks like in the data, and which term has to come back. Each with its number.}}

({{prefix}}-exercises)=
## Exercises

<!-- At least one by hand, one by computer, and one that uses the same law in another field. -->

::::{exercise} By hand: {{short title}}
:label: ex-{{prefix}}-{{hand}}
{{Two or three numbers, and a sum.}}
::::

::::{solution} ex-{{prefix}}-{{hand}}
:class: dropdown
{{The sum in sentences, and what the number means.}}
::::

::::{exercise} The same law, {{somewhere else}}
:label: ex-{{prefix}}-{{elsewhere}}
{{Another quantity, the same law.}}
::::

::::{solution} ex-{{prefix}}-{{elsewhere}}
:class: dropdown
{{Which terms are left, and what follows.}}
::::

({{prefix}}-next)=
## Every term, and the chapter that supplies it

| Piece | Role | What we did here | Where it is done properly |
|:--|:--|:--|:--|
| {{A term}} | <span class="gs-cp-m">noun phrase</span> | {{read from data, assumed, left out}} | [{{M}} · {{Chapter}}](#{{course}}-ch{{M}}) |

:::{admonition} Sources and status
:class: dropdown
{{The date, the run, and what was not checked.}}
:::
