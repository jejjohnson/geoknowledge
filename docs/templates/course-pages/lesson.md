---
title: "{{The idea}}, from {{something everyday}} to {{the running example}}"
subtitle: "GeoStack · {{Course}} · chapter {{N}} · {{D Month YYYY}}"
short_title: "{{N}} · {{The idea}}"
description: "{{One paragraph: who the page is for, the everyday example it starts from, and the real question it ends with.}}"
label: "{{prefix}}"
date: "{{YYYY-MM-DD}}"
keywords: ["{{course}}", "{{the idea}}", "{{the data}}"]
numbering:
  figure: true
  table: true
  equation: true
---

<!--
A lesson: a course chapter for someone who meets the idea for the first time.
Each step brings one new thing, and always in this order: a question the reader can try, the answer
folded, a small example worked by hand, and only then the name, the symbol and the equation.
How to fill it: .claude/skills/course-page/SKILL.md. A filled one: docs/courses/course_physics_ch3.md.
Replace {{prefix}} everywhere with course-<course>-ch<N>-built. Delete every comment.
-->

+++ {"part": "abstract"}

{{Three sentences: the one thing we learn, where we start, and the real question we can answer at the end.}}

+++

:::{note} Before you start
**You need** {{the two or three things the page does not explain}}. We rebuild everything else.

**At the end you can** {{do two or three things, as verbs}}.

**How to read it.** Every step starts with a question. Try it before you open the answer.
:::

({{prefix}}-{{toy}})=
## Step 1 · {{The everyday example}}

{{The same idea where everybody already has the right intuition, with numbers small enough for the head. No symbols.}}

::::{exercise} {{A question the reader can answer now}}
:label: ex-{{prefix}}-{{toy}}
{{Ask before you explain.}}
::::

::::{solution} ex-{{prefix}}-{{toy}}
:class: dropdown
{{The answer, and how one gets there.}}
::::

{{What the reader just did, said back to them, with a small table that shows every line of the sum.}}

<!-- Something to try: a slider or a button, in docs/images/{{page}}/tries.mjs. Ask for a guess first. -->

::::{figure}
:label: fig-{{prefix}}-{{toy}}

:::{anywidget} ../images/{{page}}/tries.mjs

{
  "try": "{{toy}}",
  "alt": "{{What can be moved, and what it shows}}"
}
:::

{{What to look for.}}
::::

{{Now the names: the one or two words the rest of the page uses, each with its unit. Then the rule in words, as an equation.}}

$$
\text{ {{the rule, in words}} }
$$ (eq-{{prefix}}-words)

({{prefix}}-{{second}})=
## Step 2 · {{The same thing, in the field}}

{{The first real quantity. What is different from the everyday example, asked as a question. Then one number, worked in five short numbered lines, each with its unit.}}

({{prefix}}-{{third}})=
## Step 3 · {{The next idea}}

{{One new thing again. As many steps as there are ideas, and never two in one step.}}

({{prefix}}-derive)=
## Step {{4}} · {{Where the equation comes from}}

### With numbers

{{The limit, the average or the balance, done on a table of real numbers until the pattern shows.}}

### With letters

{{Each new letter, in words and with its unit, before it is used. Then one move per equation, and a sentence between them that says what we did and why we may.}}

$$
{{the first line, which is the rule in words with letters in it}}
$$ (eq-{{prefix}}-start)

{{What we do next, and why.}}

$$
{{the result}}
$$ (eq-{{prefix}}-law)

**Read it out loud:** *{{the equation as a sentence}}*.

({{prefix}}-real)=
## Step {{5}} · {{The real question}}

{{The data, and what the reader has to explain. Only now, because now they have what they need.}}

:::{note} What is real here
{{What is observed, what comes from a model, and what is assumed or fitted.}}
:::

### First try: {{the simplest version}}

{{Let the reader predict the number with the earlier steps. Let it be wrong, and use that: what did we forget?}}

### {{What was missing}}

{{Add it, and look again. One at a time, until the numbers agree well enough.}}

### Write it as one equation

{{The full equation, and under it a list: every term, with the step it came from and its number.}}

({{prefix}}-wrong)=
## Step {{6}} · When it does not work

{{The place where our own example fails, as a puzzle. What the failure says is missing.}}

({{prefix}}-practice)=
## Practice

### 1. Solved: {{title}}

{{Every line shown, in the order of the steps.}}

### 2. Half done: {{title}}

{{The same kind of problem. We start it and the reader finishes it.}}

### 3. On your own

{{Two or three: one from daily life, one from another field, one that needs thinking and no sums. Solutions folded.}}

({{prefix}}-recap)=
## What you know now

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-n">{{This}}</span> <span class="gs-cp-v">{{does that}}</span>, <span class="gs-cp-m">{{given these}}</span>.
:::
::::

| {{In the everyday example}} | {{In the field}} | {{In the equation}} |
|:--|:--|:--|
| {{…}} | {{…}} | {{…}} |

{{The two or three mistakes that almost everybody makes once. Then where to go next.}}

:::{admonition} Sources and status
:class: dropdown
{{The date, the run, and what was assumed or not checked.}}
:::
