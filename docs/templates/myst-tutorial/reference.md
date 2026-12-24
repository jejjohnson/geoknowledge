---
title: "{{Name}}: words, symbols, checks and costs"
subtitle: "GeoStack · courses · {{the method}}, {{name}}"
short_title: "Reference"
description: "The reference page of the {{name}} walkthrough: glossary, symbols, when each assumption breaks, checks, budget, contract, and every piece with the step that uses it."
label: "{{prefix}}-reference"
date: "{{YYYY-MM-DD}}"
keywords: ["{{the method}}", "{{name}}", "{{library}}"]
abbreviations:
  {{ABC}}: {{What it stands for}}
---

+++ {"part": "abstract"}

Everything the {{three}} parts lean on, in one place: look things up here, there is no need to read it through.

+++

({{prefix}}-glossary)=
## Words

Point at any of these words where they first appear on a page to read its meaning there.

<!-- A word that another glossary of the site already defines is not defined again: link it with
{term} and it finds that one. -->

:::{glossary}
{{Word}}
: {{One or two sentences, in terms of this data.}}
:::

({{prefix}}-symbols)=
## Symbols

| Symbol | Meaning | Shape | Unit |
|:--|:--|:--|:--|
| $\vect{y}$ | {{readings}} | $\mathbb{R}^{N}$ | {{°C}} |

({{prefix}}-assumptions)=
## When the assumptions break

| Assumption | Fails when | Then use |
|:--|:--|:--|
| A1 {{…}} | {{…}} | {{…}} |

({{prefix}}-check)=
## Check

### Units: {{one line}}

- {{term by term, with its unit}}

### Numbers: {{the example, and the library commit}}

- {{what was computed two ways}}: {{both values}} ✓

{{Lastly, two limits and what the method does there.}}

({{prefix}}-budget)=
## The budget

The unit of work is **{{one score with its gradient}}**.

| {{Scheme}} | {{Scores}} | {{Time on the example}} |
|:--|--:|--:|
| {{…}} | {{…}} | {{…}} |

**The ceiling.** {{Where it stops being affordable, and what to use then.}}

**The floor.** {{Where something simpler is enough.}}

({{prefix}}-contract)=
## The contract

- **Takes**: {{…}}
- **Gives**: {{…}}
- **Needs**: {{…}}
- **Promises**: {{…}}
- **Does not promise**: {{…}}
- **Costs**: {{…}}

:::{dropdown} Code: the contract

```python
{{types, inputs, parameters, outputs, functions, in the code-sketch style}}
```
:::

({{prefix}}-pieces)=
## The pieces

{{The method in one sentence, then one kind of word at a time.}}

### The nouns

### The verbs

### The adverbs

### The noun phrases

({{prefix}}-every-piece)=
## Every piece in one table

:::{dropdown} Table: {{N}} rows: each piece, its role, and the step that uses it

| Piece | Rung | Kind | Used in | Open it? |
|:--|:--|:--|:--|:--|
| `{{object}}` | {{① primitive}} | {{method}} | [Step 1](#{{prefix}}-step-1) | {{floor or opens}} |
:::

## How it was run

{{The library commit, the machine, the imports, and what comes from an earlier run.}}
