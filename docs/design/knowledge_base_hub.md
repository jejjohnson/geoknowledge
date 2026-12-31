---
title: "The knowledge base"
subtitle: "Knowledge base · overview · built · 14 December 2026"
short_title: "Overview"
description: "A grammar for geoscience problems: a problem in plain words is parsed into steps, a method is chosen for each by rule, and the same entries document, learn, decipher and improve. It is kept as four books: grammar, dictionary, literature and encyclopedia. This page is the way in."
label: "knowledge-base-hub"
date: "2026-12-09"
keywords: ["knowledge base", "grammar", "sentences", "strategies", "selection"]
---

+++ {"part": "abstract"}

The knowledge base turns a geoscience problem written in plain words into steps someone can act on, and picks a method for each step by rule, keeping the reason for every method it turns down.
Every method, noun and step is stored once, as an entry, and pages are generated from entries.
This page is the way in: what to read, in what order, and how to look at the entries yourself.

+++

The knowledge base says what methods are and what they claim; the bench, in the geobench repository, tests a claim in a world it builds; neither speaks for the other.
The knowledge base is a language, true by definition, derivation or citation; the bench is an experiment, true of the world it built and no further.

## The idea in one picture

A problem is a **sentence**.
It is parsed into **clauses**, each a noun, a verb and a question.
**Selection** gives every method that could answer a clause one verdict, and costs the whole chain.

(fig-kb-idea)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="A sentence parsed into clauses and given methods" style="max-width: 520px"><div class="gs-step gs-step-fit"><span class="gs-name">Sentence</span><span class="gs-ahead">literature</span><span class="gs-q">From a year of tide gauge readings, name the five strongest tides</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">parse</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">Clauses</span><span class="gs-ahead">grammar</span><span class="gs-q">fit the listed tides, then combine each pair, then rank</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">select</span></div>
<div class="gs-step gs-step-data"><span class="gs-name">Methods</span><span class="gs-ahead">dictionary</span><span class="gs-q">least squares, group by, top-k</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><a class="gs-name" href="#design-knowledge-base">Four uses</a><span class="gs-q">document, learn, decipher, improve</span></div><div class="gs-step gs-step-none gs-step-dashed"><a class="gs-name" href="#design-knowledge-base-planning">Passes</a><span class="gs-ahead">proposal</span><span class="gs-q">what is read, in what order</span></div></div></div>

:::{div}
:class: gs-figcap
A problem in words is a sentence; parsing it into clauses is the grammar's work, and selection gives each clause a method from the dictionary. The four uses read the result. Rewriting the methods into passes over the data is a [proposal](#design-knowledge-base-planning) (dashed).
:::
::::

## Four books

The knowledge base is a language, kept in four books: a **grammar** (how concepts combine), a **dictionary** (one entry per word and method), a **literature** (the sentences said with it) and an **encyclopedia** (claims about methods in the world, each with its source).
The bench is not a fifth book: it is an experiment in the geobench repository, and its results enter the encyclopedia as claims labelled with their scenario.
[The design](#kb-four-books) says what each book holds and who changes it.

## What to read

Open the [Lexicon](#design-knowledge-base-lexicon) and the [first sentence worked](#design-knowledge-base-worked) if you have ten minutes; read [the design](#design-knowledge-base) first if you have an hour.

**Built, and kept current.**

- [The Lexicon](#design-knowledge-base-lexicon): the entries read as four books, each with a progress board; [open it](https://jejjohnson.github.io/geoknowledge/lexicon.html).
- [The design](#design-knowledge-base): why a grammar, the four books, the four uses and how the design improves with use.
- [The grammar](#design-knowledge-base-grammar): parts of speech, layers, rungs and connectives, grain.
- [The shapes that come back](#design-knowledge-base-patterns): a behaviour seen in more than one system, stored as maths, with the one number that decides what it does.
- [Entries](#design-knowledge-base-entries): the entry format, notations, links to code and the rules against bloat.
- [Selection](#design-knowledge-base-selection): constraints, verdicts per clause, plans for the chain.
- [Evidence](#design-knowledge-base-evidence): where the knowledge base stops and the bench starts.
- [Intake](#design-intake): from a request in loose words to a sentence.
- [Browsing views](#design-knowledge-base-views): the Thesaurus and unseparated rivals, Field Guide, Concordance, Usage Guide, Rosetta Stone, Phrasebook, Atlas and Syllabus, computed from the entries.
- [The sentences](#design-knowledge-base-sentences): every sentence, written from the entries, with its parse drawn, its plan and its verdicts.
- [Seven sentences, worked](#design-knowledge-base-worked): the first seven told in full, as the design was built on them.

**Proposals, nothing built yet.**

- [From a plan to a run](#design-knowledge-base-planning): pushing a selection down, fusing clauses into passes, reductions as folds.
- [Which model for intake](#design-knowledge-base-intake-models): which intake steps a cheap model can do, and a harness to measure it.

**Papers read.**

- [Deep learning for oceanography](#design-knowledge-base-paper-dl-oceanography): what a review paper becomes as entries, and ten ideas the knowledge base cannot yet say.
- [A body of work](#design-knowledge-base-body-of-work): one author's papers and thesis, and four new gaps.

**What comes next.** The [roadmap](#design-knowledge-base-roadmap): what exists, the gaps, the next steps, the open questions and every decision by date.

## The literature

Two hundred and seventeen sentences, in sixteen applications. Ten are about the Earth: 79 for the ocean, which gained its chemistry and its biology on 30 December 2026, 49 for methane, which gained its biology and its behaviour the same day, 30 for extremes, 12 for geoapps, 11 for floods, 5 for the catalogue, 3 for the solid Earth, 3 for the ice, 3 for the climate, the one application that is the whole planet rather than a part of it, and 4 for the water in the ground, which shares the land with extremes and floods. The eleventh, the epidemic, is the first about a population, with 3; the twelfth and thirteenth are about one person's body, a drug in the blood and a person in training, with 3 each; the fourteenth, a satellite watching the sea, the first about an instrument we build rather than a system we find, with 3; the fifteenth, cooking a joint of meat, the first about a kitchen, with 3; and the sixteenth, prices and jobs, the first about an economy, whose rates are nobody's law of nature, with 3.
The Lexicon's literature tab lists every one, and [the sentences pages](#design-knowledge-base-sentences) draw each one from the entries.
An application may not build on another: what two of them share has to be an entry of the general layer or of their system ([the four levels](#design-knowledge-base-levels)).

## Where it comes from and where it goes

Everything flows out of the knowledge base; the only thing that flows back is evidence, and only through review.

The [figure on the Evidence page](#fig-kb-pieces) draws it: generated blocks go to the courses, plans and claims to the bench, links to the stack, and evidence comes back only through review.

- **The courses** take a generated block of the method a chapter teaches, as the three built chapters of [Operators](#course-operators) do; a course names the fundamental methods of its subject, which enter as seeds until a sentence uses them ([seeds](#design-knowledge-base-seeds)). A course never holds its own copy of a definition.
- **The stack** is linked from every method: code that was read, or a recorded search that found nothing. A gap found in the code becomes an issue in its library. The stack never says which method to choose.
- **The bench** in geobench runs the selected chains against a truth it built, and each result comes back as a claim labelled with its scenario and realism. It never overrules a declared claim on its own, so selection shows it beside a plan as a caveat.

The rules, and where the knowledge base still crosses them, are on the [Evidence](#design-knowledge-base-evidence) page.

## Look at it yourself

The entries and the tool are in the [geoknowledge](https://github.com/jejjohnson/geoknowledge) repository: the entries under `kb/`, the tool in `src/geokb/`.
From that folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
python -m geokb lexicon    # the Lexicon: dictionary, encyclopedia, grammar, literature
python -m geokb render     # one Markdown page per method
```

`lexicon` writes [the Lexicon](#design-knowledge-base-lexicon), one page for a phone or a laptop: a progress board, then a tab for each book.
The docs build writes it from the entries at every push to `main`, so [the copy on this site](https://jejjohnson.github.io/geoknowledge/lexicon.html) is always current.

The counts, the tests and what each command checks are on the [roadmap](#design-knowledge-base-roadmap), under "What exists".
