---
title: GeoKnowledge
subtitle: "What the GeoStack teaches and what it knows"
label: geoknowledge-home
---

GeoKnowledge holds what the [GeoStack](xref:geostack#why) teaches and what it knows, apart from the libraries that implement it.
The libraries live in [jejjohnson/geostack](https://github.com/jejjohnson/geostack) and its submodules; this site holds what is built on top of them.

(fig-geoknowledge-home)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="What GeoKnowledge holds" style="max-width: 640px"><div class="gs-step gs-step-none gs-step-dashed"><a class="gs-name" href="https://jejjohnson.github.io/geostack/">The GeoStack libraries</a><span class="gs-ahead">GeoStack site</span><span class="gs-q">the code: twenty-two libraries in four layers, on their own site</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">taught and described here</span></div>
<div class="gs-src-split3"><span class="gs-src-split3-l"></span><span class="gs-src-split3-c"></span><span class="gs-src-split3-r"></span></div>
<div class="gs-kb-grid gs-kb-grid-3"><div class="gs-step gs-step-describe"><a class="gs-name" href="#lens-five-lenses">Lenses</a><span class="gs-q">six ways of looking at a problem, with the background pages under them</span></div><div class="gs-step gs-step-fit"><a class="gs-name" href="#course-hub">Courses</a><span class="gs-q">eighteen courses, a card per chapter, and built chapters that run</span></div><div class="gs-step gs-step-data"><a class="gs-name" href="#knowledge-base-hub">Knowledge base</a><span class="gs-q">a grammar of problems: a sentence parsed, a method chosen for each step</span></div></div>
<div class="gs-arrow"><span class="gs-arrow-label">their running examples come from</span></div>
<div class="gs-step gs-step-assemble"><a class="gs-name" href="#app-application-stack">Applications</a><span class="gs-q">sources and methane, the ocean surface, sensor fusion, land extremes, calibration; scored by GeoBench</span></div></div>

:::{div}
:class: gs-figcap
The libraries live on the GeoStack site (dashed); this site holds what is built on top of them. The lenses say how to look at a problem, the courses teach it, and the knowledge base says which method answers it; all three take their examples from the applications.
:::
::::

## Where to start

- **If you are new here**, read [what the Lexicon is](#what-is-the-lexicon), then [one question, all the way through](#lexicon-example): the idea in plain words, and one methane question followed from the words someone typed to a tested plan.
- **To see how everything fits together**, start with the [system map](xref:geostack#system-map), the entry page this site shares with GeoStack, GeoBench and geoapps: the knowledge base says what a method is and why it works, the libraries do it, the bench checks it, and the apps put it in front of people.
- **To see how a problem is looked at**, start with the [six lenses](#lens-five-lenses): data levels, numerical methods, mathematical modelling, scientific ML, data engineering and judgement, each with the background pages that develop it.
- **To learn a subject**, start at the [course hub](#course-hub): from the maths and geospatial foundations to databases, orchestration and geo apps, with a card per chapter and, for the chapters built so far, a prose page with a build that runs.
- **To find which method answers a question**, start at the [knowledge base](#knowledge-base-hub) and its [Lexicon](#design-knowledge-base-lexicon): a problem is a sentence, parsed into clauses, and a method is chosen for each clause from a small typed vocabulary. Its entries live in `kb/`, and the `geokb` package checks, selects and renders them.
- **To see it all on one problem**, read the [applications](#app-application-stack), each run end to end with its own suite of benchmark cards in [GeoBench](#lens-geobench).
- **To see how a new method gets in**, read [the method loop](#method-loop), a draft of how a method is taken apart, examined against a rival and built properly only if it earns its place, with a page each on how the parts grow, what they produce and how the loop improves itself.

Links to the stack's own design pages and reports go to the GeoStack site.
