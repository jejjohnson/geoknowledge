---
title: "Evidence"
subtitle: "Knowledge base · design · built · 14 December 2026"
short_title: "Evidence"
label: "design-knowledge-base-evidence"
description: "Where the knowledge base stops and the bench starts: five rules, a ladder of realism, and how a result in geobench reaches an entry as a pointer."
date: "2026-12-10"
---

+++ {"part": "abstract"}

The knowledge base says what methods are and what they claim; the bench, in geobench, tests a claim in a world it builds; neither speaks for the other.
This page sets the line between them, and between them and the stack and the courses, and says how a bench result reaches an entry: as a pointer to a file, never as a number.

+++

## The knowledge base and the bench

The knowledge base says what methods are and what they claim; the bench tests a claim in a world it builds; neither speaks for the other.
The knowledge base is a language, and its contents are true by definition, derivation or citation.
The bench (geobench) is an experiment: it chooses a truth, simulates what an instrument would see, runs a plan and scores it, and its results are true of the world it built, at the realism that world has, and no further.
Around these two sit the stack, the code the knowledge base points to and the bench runs, and the courses, which teach the language.

|  | Knowledge base | Bench | Stack | Courses |
| --- | --- | --- | --- | --- |
| Is | a language | an experiment | code | teaching |
| Answers | what is this method, what does its name hide, when does it apply, how do methods chain to answer a question | how does this method behave in this world, at this realism | how do I run it | how do I learn to use it |
| Holds | nouns, verbs, properties, strategies, sentences, preconditions, declared claims with their basis, links to code | scenarios, referees, observers, runners, metrics, realism labels | functions, classes, tests | chapters, exercises, generated blocks from the knowledge base |
| Its truth is | by definition, derivation or citation | true of the world it built | true when its tests pass | true when it matches the knowledge base |
| Grows by | new applications and sentences, decomposing named methods, reviewing the structure | new scenarios, climbing the realism ladder | new functions, closing gaps | new chapters that include more blocks |
| Never holds | simulations, scores, its own measurements | definitions of methods, or numbers stripped of their realism | which method to choose | its own copy of a definition |
| Lives in | geoknowledge, `kb/` and `src/geokb/` | geobench | each library's repository | geoknowledge, `docs/courses/` |

A bench result is only as true as the world that produced it, so every result carries its realism, on a ladder of three rungs.
The first is a referee: today's scenarios, a steady Gaussian plume seen through a linear spectrometer with white noise, simple on purpose so that a mechanism can be isolated (the mask misses the faint edges, so the flux comes out low).
The second is an independent model: real scenes with injected plumes, full radiative transfer, puff or LES plumes.
The third is real truth: controlled releases.

(kb-bench-rules)=
Five rules keep the pieces apart.

1. **The knowledge base holds no simulation, score or run.** It may hold a pointer to a bench result, labelled with the scenario, its realism and the commit that produced it.
2. **The bench defines no method.** It runs the plan the knowledge base selects through the code the knowledge base links. A step the bench needs and the knowledge base lacks is a gap in the knowledge base (or in a library), filed there.
3. **A bench number never overrules a claim on its own.** A claim changes when a researcher reviews the evidence and writes a new claim with its basis, for example "measured in `permian_point_source_v1` at the referee rung".
4. **Each piece keeps its own progress board.** The knowledge base counts what the language covers (the Lexicon, below); the bench counts what it has tested (geobench's results page).
5. **A gap goes to its owner.** A missing word or precondition goes to the knowledge base; missing code goes to an issue in the library; a missing test goes to the bench as a scenario.

(fig-kb-pieces)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="The knowledge base, the bench, the stack and the courses" style="max-width: 640px"><div class="gs-step gs-step-data"><a class="gs-name" href="#design-knowledge-base">Knowledge base</a><span class="gs-q">the language: what methods are, what they claim, when they apply</span></div>
<div class="gs-src-split3"><span class="gs-src-split3-l"></span><span class="gs-src-split3-c"></span><span class="gs-src-split3-r"></span></div>
<div class="gs-kb-grid gs-kb-grid-3"><div class="gs-step gs-step-fit"><a class="gs-name" href="#course-hub">Courses</a><span class="gs-q">teach the language, with generated blocks</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">Bench</span><span class="gs-q">a chosen truth, a simulated instrument, a score</span></div><div class="gs-step gs-step-assemble"><span class="gs-name">Stack</span><span class="gs-q">radtrax, plumax, kernellib, gaussx and the rest</span></div></div>
<div class="gs-arrow"><span class="gs-arrow-label">the bench runs the stack's code</span></div>
<div class="gs-step gs-step-physics gs-step-dashed"><span class="gs-name">Back to the knowledge base</span><span class="gs-q">its evidence, with its realism, only after a researcher's review</span></div></div>

:::{div}
:class: gs-figcap
Everything flows out of the knowledge base: generated blocks to the courses, plans and claims to the bench, links to the stack. The only thing that flows back is evidence, and only through review.
:::
::::

Rule 4 holds since the Lexicon, and rules 1 and 3 since two decisions of 10 Dec 2026.
Until then selection let a measured error replace a declared one, and the entries held the bench's numbers.
The numbers were reproducible from a geobench commit; the problem was what they could do.
A number from the referee rung that replaces a declared claim swaps an honest guess for an optimistic one, because the referee's world is the one the matched filter assumes.
Now selection ranks on declared claims and shows bench results beside a plan as caveats with their realism ([Selection](#design-knowledge-base-selection)), and the entries hold pointers (`exercised_in`), with the numbers in the bench's files ([below](#kb-bench-results)).
The choice for the methane flux moved from the mass enhancement to the cross-sectional flux as a result.

### The Lexicon

The Lexicon is the page that shows the knowledge base: one HTML file in the four books, one tab each, with a progress board per book as its landing page.
Its dictionary counts the language only; bench runs and measurements are claims in its encyclopedia, and the bench's progress is geobench's results page.
[The Lexicon](#design-knowledge-base-lexicon) says what each tab and board shows and how the page is written from the entries at every docs build.

(kb-bench-results)=
## Bench results in the entries

The entries state what a method claims; the bench tests a claim in a world it builds.
An entry holds no bench number.
It holds a pointer, `exercised_in`, to each run: the scenario, its rung of realism, and the evidence file that run wrote; a strategy's pointer also names the sentence and the plan, and a code link's names what it called.

The runs come from a bench: scenarios with known truth that run a selected plan and score it.
The bench is a separate task from the knowledge base, and lives in the [geobench](https://github.com/jejjohnson/geobench) repository: each scenario is a DVC stage there that writes a metrics file, committed, and nothing here imports its code.
A scenario named in a pointer is a name only.

`evidence/geobench/` mirrors those files.
`python -m geokb evidence --geobench <checkout>` copies each metrics file committed in a geobench checkout there, with the commit it came from, and then checks every pointer: its rung is one of `referee`, `independent_model` and `real_truth`, its file is there and is its scenario's, a strategy's file holds a measurement of the plan's last step (or of the strategy itself, when the bench tested a step inside the plan), and a code link's file has every variant as expected.
Without `--geobench` it only checks; a test runs the same check.
Every page that shows what the bench found (a strategy page, a caveat in selection, a claim in the Lexicon) reads the numbers from the mirror at the moment it is written, so a number traces to a file, and the file to the geobench commit whose `dvc.lock` pins the code, the scenario, the libraries and the knowledge base it ran against.

| Pointer of | Evidence file | What is read from it |
| --- | --- | --- |
| a flux strategy | `geobench/permian_point_source_v1.json` | the relative error (smallest and largest over the seeds), and the seeds |
| a plume test | `geobench/empty_and_leaking_scenes_v1.json` | the detection rate per source rate, the scenes, the false alarms |
| a code link that ran | `geobench/geostack/<scenario>.json` | whether every variant behaved as expected |

Eight code links point at a run of the linked GeoStack code, in geobench's `kb_geostack` stage: a pixi environment there installs each library at the commit geostack's submodule holds (geobench pins geostack, and this repository, as submodules), so a link's `commit` is the code that ran.
The files under `geobench/geostack/` are those runs.
