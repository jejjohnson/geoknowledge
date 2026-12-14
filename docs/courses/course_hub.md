---
title: "Computing for geoscience: eighteen courses, five applications"
subtitle: "GeoStack · courses · 5 December 2026"
short_title: "GeoStack courses"
description: "Eighteen courses in five layers (foundations, theory, computing, delivery, judgement), each with a running example of its own from one of the GeoStack applications: methane from the Permian Basin, the ocean surface over the Gulf Stream and the Mediterranean, land heat extremes in Spain, and sensor fusion. This page draws the whole set, places each course on the data levels, the trivium and a ladder of the sciences, says who owns which topic, and gives reading orders."
label: "course-hub"
date: "2026-12-05"
keywords: ["courses", "curriculum", "GeoStack", "data levels", "capstones"]
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

Eighteen courses, each with a {term}`running example` of its own from one of the GeoStack applications: methane from the Permian Basin (maths, operators, modelling, data structures, orchestration, geo-apps, physical systems engineering, chemistry and biology, evidence and attribution, decisions and incentives), the ocean surface over the Gulf Stream and the Mediterranean (geospatial, physics, numerical methods, scientific ML, algorithms), land heat extremes in Spain (databases, visualisation and communication) and sensor fusion (engineering).
Four are foundations: [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [physics for Earth scientists](#course-physics) and [Earth system chemistry and biology](#course-chemistry-biology). Five are theory: operators, numerical methods, mathematical modelling, scientific ML, and [physical systems engineering](#course-physical-engineering). Five are computing, each looking at the same pipeline from one side: what it holds (data structures), computes (algorithms), keeps and finds (databases), runs (orchestration), and the code that does it (engineering). Two are delivery: how results are shown (visualisation and communication) and served to people who act on them (geo-apps and serving). Two are judgement, the attribute and analyse phases every campaign ends with: whether a claim about a cause is true ([evidence and attribution](#course-evidence)), and what should be done about it ([decisions and incentives](#course-decisions)).
The courses are numbered in reading order, layer by layer.
The three science courses share one grid of modules by layers and one four-layer loop (law, limit, margin, build): physics owns the law and its reduction, physical systems engineering the margin and the build, and chemistry and biology the reaction term that physics leaves out of every transport equation.
The first four computing courses map onto the ten steps of the [data-engineering lens](#lens-data-engineering); the orchestration course draws that map.
The [capstone bank](#course-capstone-bank) gives every course a project in each of the GeoStack applications.

+++

(course-hub-set)=
## The whole set

Read top to bottom: each layer builds on the ones above it, and the colour of a course is its layer's on every figure of this page.
Every course has the same shape: a running example, a contents strata, chapters with folded sketches, and a {term}`capstone`.

(fig-course-hub-set)=
::::{div}
:class: gs-figure

<div class="gs-co-set" aria-label="The eighteen courses in five layers, foundations first">
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Foundations</span><span class="gs-co-rowsub">the maths, the place and the physical world</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-foundations" href="#course-maths"><span class="gs-co-tkind">course 1</span><span class="gs-co-tname">Maths for Earth Scientists</span><span class="gs-co-tgloss">undergraduate maths from real problems; source of the anchor methane example</span></a>
<a class="gs-co-tile gs-co-ly-foundations" href="#course-geospatial"><span class="gs-co-tkind">course 2</span><span class="gs-co-tname">Geospatial foundations</span><span class="gs-co-tgloss">the Earth's shape, datums, CRSs, georeferencing, sensor geometry, time</span></a>
<a class="gs-co-tile gs-co-ly-foundations" href="#course-physics"><span class="gs-co-tkind">course 3</span><span class="gs-co-tname">Physics for Earth scientists</span><span class="gs-co-tgloss">which law holds exactly here, and which terms you may drop</span></a>
<a class="gs-co-tile gs-co-ly-foundations" href="#course-chemistry-biology"><span class="gs-co-tkind">course 4</span><span class="gs-co-tname">Earth system chemistry and biology</span><span class="gs-co-tgloss">the reaction term: what reacts, how fast, and who does it</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Theory</span><span class="gs-co-rowsub">the objects and methods</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-theory" href="#course-operators"><span class="gs-co-tkind">course 5</span><span class="gs-co-tname">Operators</span><span class="gs-co-tgloss">the parts every model and inversion is built from</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-numerical-methods"><span class="gs-co-tkind">course 6</span><span class="gs-co-tname">Numerical methods</span><span class="gs-co-tgloss">discretising and stepping: uncertainty on the computation</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-modelling"><span class="gs-co-tkind">course 7</span><span class="gs-co-tname">Mathematical modelling</span><span class="gs-co-tgloss">the modelling cycle: from a question to a model you can defend, and when to revise it</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-scientific-ml"><span class="gs-co-tkind">course 8</span><span class="gs-co-tname">Scientific ML</span><span class="gs-co-tgloss">inference and learning, validated and calibrated: uncertainty on the world</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-physical-engineering"><span class="gs-co-tkind">course 9</span><span class="gs-co-tname">Physical systems engineering</span><span class="gs-co-tgloss">from the reduced model to a design with margin, and the test of where it broke</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Computing</span><span class="gs-co-rowsub">the code and the data</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-computing" href="#course-data-structures"><span class="gs-co-tkind">course 10</span><span class="gs-co-tname">Data structures</span><span class="gs-co-tgloss">what the pipeline holds</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-algorithms"><span class="gs-co-tkind">course 11</span><span class="gs-co-tname">Algorithms</span><span class="gs-co-tgloss">what it computes and how fast</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-databases"><span class="gs-co-tkind">course 12</span><span class="gs-co-tname">Databases</span><span class="gs-co-tgloss">where data is kept, found and served</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-orchestration"><span class="gs-co-tkind">course 13</span><span class="gs-co-tname">Orchestration</span><span class="gs-co-tgloss">running it many times, reliably</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-engineering"><span class="gs-co-tkind">course 14</span><span class="gs-co-tname">Engineering</span><span class="gs-co-tgloss">the code: tested, packaged, shipped</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Delivery</span><span class="gs-co-rowsub">to people</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-delivery" href="#course-visualisation"><span class="gs-co-tkind">course 15</span><span class="gs-co-tname">Visualisation and communication</span><span class="gs-co-tgloss">perception, colour, honest maps, uncertainty on display, figures as code, static reports</span></a>
<a class="gs-co-tile gs-co-ly-delivery" href="#course-geo-apps"><span class="gs-co-tkind">course 16</span><span class="gs-co-tname">Geo-apps and serving</span><span class="gs-co-tgloss">the read/write web boundary: direct reads, thin APIs, identity, validation and the loop back</span></a>
</div></div>
<div class="gs-arrow"><span class="gs-arrow-label">feeds</span></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Judgement</span><span class="gs-co-rowsub">is it true, and what should be done</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-judgement" href="#course-evidence"><span class="gs-co-tkind">course 17</span><span class="gs-co-tname">Evidence and attribution</span><span class="gs-co-tgloss">did X cause Y, and how do we know? Source, event and intervention attribution</span></a>
<a class="gs-co-tile gs-co-ly-judgement" href="#course-decisions"><span class="gs-co-tkind">course 18</span><span class="gs-co-tname">Decisions and incentives</span><span class="gs-co-tgloss">what should be done, what it is worth, and what people do once they are watched</span></a>
</div></div>
</div>

:::{div}
:class: gs-figcap
The eighteen courses in their five layers, read top to bottom, numbered in reading order and coloured by layer; each layer feeds the ones below it. Choose a course to read about it.
:::
::::

(course-hub-layers)=
### The five layers

Each layer answers a different question about the same work, and each one feeds the layers below it.

**Foundations: the maths, the place and the physical world.** These are the four courses every other course leans on. [Maths for Earth Scientists](#course-maths) teaches undergraduate mathematics from real problems, and its Permian methane story, drawn in [its scene](#fig-course-maths-scene) from reservoir to satellite, is the anchor the rest of the set keeps coming back to. [Geospatial foundations](#course-geospatial) is where and when, exactly: the Earth's shape, datums, projections and sensor geometry, the traps every pipeline falls into once. [Physics for Earth scientists](#course-physics) and [Earth system chemistry and biology](#course-chemistry-biology) describe the world those numbers measure: which laws hold and which terms we may drop, and the reaction term that physics leaves out of every transport equation. The chemistry course's [emergence ladder](#fig-course-chemistry-biology-ladder) draws how each science keeps the one below it and adds its own state variables. Nothing in this layer is computing yet; it is the vocabulary everything after it is written in.

**Theory: the objects and the methods.** [Operators](#course-operators) says what a forward model is made of, [numerical methods](#course-numerical-methods) how to discretise and step it, [mathematical modelling](#course-modelling) which model to build and when to revise it (one rung of the [hypothesis ladder](#fig-lens-mathematical-modelling-4) at a time), and [scientific ML](#course-scientific-ml) how to fit it to data and say how sure we are. [Physical systems engineering](#course-physical-engineering) is theory too, the theory of design: it takes a reduced model to an instrument with margin, and tests where the reduction broke, closing the [four-layer loop](#fig-course-physics-loop) that physics opens. Uncertainty runs through the layer in two forms, on the computation (numerical methods) and on the world (scientific ML), and every later course inherits both; the scientific ML lens [maps the second](#fig-lens-scientific-ml-2), from the model to the problem and its method.

**Computing: one pipeline seen from five sides.** [Data structures](#course-data-structures) is what the pipeline holds, [algorithms](#course-algorithms) what it computes and how fast, [databases](#course-databases) where its data is kept and found, [orchestration](#course-orchestration) how it runs many times and reliably, and [engineering](#course-engineering) the code itself, tested, packaged and shipped. The first four follow the ten steps of the [data-engineering lens](#lens-data-engineering), where [one carrier flows through every step](#fig-lens-data-engineering-2), and engineering wraps all of them. A topic they share (arrays, time, scale) is taught once from each side, as the [who-owns-what table](#tbl-course-hub-owners) says.

**Delivery: where results reach people.** [Visualisation and communication](#course-visualisation) is how a result is shown, honestly and with its uncertainty, to a reviewer, a planner or the public, as in [its heat report for three readers](#fig-course-visualisation-scene). [Geo-apps and serving](#course-geo-apps) is how it is served: a browser reading cloud files directly, a thin API for what has to be written, and the loop that sends vetted labels back down the stack, all drawn in [its scene](#fig-course-geo-apps-scene).

**Judgement: is it true, and what should be done.** These are the last two phases of every campaign. [Evidence and attribution](#course-evidence) asks whether a claim about a cause holds: which source made a plume, whether warming made a heatwave likelier, whether a notification cut emissions, each against a counterfactual nobody observes. [Its scene](#fig-course-evidence-scene) follows one notification from a detection to a claim. [Decisions and incentives](#course-decisions) asks what to do about it, and what people do once they know they are watched: expected loss, the value of information, the social cost of methane, incentives, markets and alerts, drawn as [one loop](#fig-course-decisions-scene) from a detection back to the next threshold. They come last because they rest on everything above them; a judgement is only as good as the measurement, the model and the pipeline behind it. The [judgement lens](#lens-judgement) reads both against the stack, and finds it mostly gaps.

:::{table} What each course owns, and whom it hands on to.
:label: tbl-course-hub-owns
| Layer | Course | Owns | Hands on to |
| --- | --- | --- | --- |
| Foundations | [Maths for Earth Scientists](#course-maths) | algebra to PDEs, probability and inverse problems, each from a real problem | every course; the anchor methane example and the Permian Methane Budget capstone |
| Foundations | [Physics for Earth scientists](#course-physics) | each law of physics a geoscientist uses and the dimensionless switch that reduces it: conservation, rotation and stratification, thermodynamics, radiation and spectroscopy, coupled budgets | physical systems engineering (every reduced model, with its validity limit), chemistry and biology (transport), operators (radiative transfer as a forward operator), numerical methods (shallow water and QG) |
| Foundations | [Earth system chemistry and biology](#course-chemistry-biology) | the reaction term $R(C)$: equilibrium, kinetics, photochemistry, metabolism, populations, cycles and isotopes, up to the methane budget | operators and numerical methods (inversion, stiff solvers), modelling (box and NPZ models), scientific ML (closures for $R$) |
| Foundations | [Geospatial foundations](#course-geospatial) | the concepts and their traps: ellipsoid and geoid, datums and frames, CRSs and axis order, projections for computing, georeferencing, sensor geometry, resampling, time, metadata conventions | data structures (storing CRSs and grids), algorithms (reprojection, spatial search), databases (spatial indexes and queries) |
| Theory | [Operators](#course-operators) | what a forward model is made of; adjoints, solution operators, learned operators, inversion | numerical methods (how to apply them), algorithms (how fast), scientific ML (what to learn) |
| Theory | [Numerical methods](#course-numerical-methods) | discretisation, time stepping, adaptive refinement, optimisation algorithms | algorithms (cost), orchestration (running them) |
| Theory | [Mathematical modelling](#course-modelling) | the modelling cycle: question, hypothesis ladder, the six steps, twins and references, model choice | operators and numerical methods (what to build), scientific ML (how to fit it), GeoBench (how to score it) |
| Theory | [Scientific ML](#course-scientific-ml) | representation, models, inference, physics in the loop, evaluation, decisions, ML methodology | orchestration (training, serving, evaluation runs), GeoBench |
| Theory | [Physical systems engineering](#course-physical-engineering) | from a reduced model to a design with margin: requirements, lumped models, structures, thermal control, optics and detectors, control and estimation, error budgets, trades, calibration and verification | operators (the instrument as observation operator), scientific ML (error budgets as likelihoods), numerical methods (FEM and CFD as referee) |
| Computing | Data structures, algorithms, databases, orchestration, engineering | held, computed, kept, run, and the code that does it | each other, by the boundaries tables on each page |
| Delivery | [Visualisation and communication](#course-visualisation) | perception and colour, honest maps, uncertainty on display, figures rebuilt by the pipeline, static web reports | geo-apps and serving (encodings), reviewers and decision-makers |
| Delivery | [Geo-apps and serving](#course-geo-apps) | the read/write web boundary: direct reads, browser compute, thin APIs, dynamic tiling, identity, signed URLs, licences, validation and concurrent writes, watchlists, the feedback loop | the geoapps platform; vetted labels back to databases, orchestration, scientific ML and GeoBench |
| Judgement | [Evidence and attribution](#course-evidence) | the attribute phase's logic: potential outcomes and causal graphs, source attribution, historical inference (baselines, records, proxies), event attribution, intervention evaluation, sensitivity analysis and the habits that stop us fooling ourselves | decisions and incentives (what a claim is worth), GeoBench (validation designs for attribution), geo-apps (the attribution app) |
| Judgement | [Decisions and incentives](#course-decisions) | from a result to an action: expected loss and the value of information, several objectives and whose values choose, the social cost of methane, damages and catastrophe risk, games, principal–agent problems, Goodhart's law and mechanism design, markets and MRV, alert thresholds | geo-apps and serving (alerts as policy), evidence and attribution (did the policy work?), the analyse phase of every campaign |
:::

No gap stays open between layers: geospatial practice has its own course; decisions start in scientific-ML chapter 20 (the value of information) and are a course of their own in [decisions and incentives](#course-decisions); and the attribute phase, which every campaign has, is taught as logic in [evidence and attribution](#course-evidence).

(course-hub-levels)=
## Processing levels: where each course acts

The GeoStack lenses describe every product by its {term}`data level`, from L0 raw counts to L5 derived quantities, and every step by the operation that moves data up a level.
The carrier changes with it: swaths at the bottom, grids in the middle, tables at the top.
Each course teaches some of these transitions; the [data levels lens](#lens-data-levels) draws the chain, one operation per level, in [its figure](#fig-lens-data-levels-3), and the table below names the courses that teach each step.

:::{table} Each transition between data levels, and the courses that teach it.
:label: tbl-course-hub-levels
| Transition | What changes | Kind of operation | Carrier | Taught in |
| --- | --- | --- | --- | --- |
| L0 → L1, calibrate and geolocate | counts become radiances on located pixels | pointwise calibration; viewing geometry | swath | [physical systems engineering](#course-physical-engineering) (detectors, noise, calibration); [geospatial foundations](#course-geospatial) (georeferencing, sensor geometry); data structures (carriers); orchestration (ingest) |
| L1 → L2, retrieve | radiance becomes a geophysical quantity per pixel | inverse of a forward model, nonlinear, pixel by pixel | swath | [physics](#course-physics) (Planck, radiative transfer, spectroscopy); operators (forward models, adjoints); maths (inverse problems); scientific ML (inference); algorithms (cost) |
| L2 → L3, grid | scattered pixels become cells on a fixed grid | resampling and aggregation; change of support | swath → grid | [geospatial foundations](#course-geospatial) (resampling); algorithms (space); data structures (grids, trees) |
| L3 → L4, map | gaps are filled into a complete field with an uncertainty | state estimation: OI, 4D-Var, learned mapping | grid | scientific ML; operators (covariance, solution operators); numerical methods (solvers) |
| L4 → L4, forecast | the field is stepped past the data | solution operator or its emulator | grid | numerical methods (stepping); operators (learned operators); orchestration (cycles) |
| L4 → L5, derive | fields become events, totals and statistics | detection, aggregation, point processes, extremes | grid → tables | [chemistry and biology](#course-chemistry-biology) (budgets, isotopes, inversion); algorithms (detection); databases (event tables); scientific ML (extremes, budgets); visualisation (showing them) |
| L5 → L5, attribute | events and totals become claims about causes | counterfactual comparison: attribution, event attribution, difference-in-differences | tables | [evidence and attribution](#course-evidence) (against the archive that sets every baseline) |
| L5 → action, decide | claims become decisions, alerts and incentives | expected loss, value of information, mechanism design | tables → alerts | [decisions and incentives](#course-decisions); scientific ML chapter 20; geo-apps and serving (alerts) |
:::

For the Permian: L1 EMIT radiances, L2 enhancement per pixel, L3 plume masks, L4 emission rates, L5 the persistence and the yearly total.

(course-hub-trivium)=
## Grammar, logic, rhetoric

The lenses' [trivium](#lens-five-lenses-trivium) is a second way to group the same courses (the lens page groups the lenses by it too, with data engineering as grammar there and its courses as rhetoric here): grammar is the vocabulary (the objects and how they are written down), logic is reasoning with them (models, methods and inference), and rhetoric is making a result stand up in front of others (served, run, shipped and shown).

:::{table} The courses grouped by the trivium.
:label: tbl-course-hub-trivium
| Part | Question | Courses |
| --- | --- | --- |
| Grammar | What are the objects, and how are they written down? | Maths for Earth Scientists, [geospatial foundations](#course-geospatial), [physics](#course-physics), [chemistry and biology](#course-chemistry-biology), data structures, operators |
| Logic | How do we reason with them: which model, which method, which inference, which cause? | mathematical modelling, numerical methods, algorithms, scientific ML, [evidence and attribution](#course-evidence) |
| Rhetoric | How does the result reach others and hold up there? | [physical systems engineering](#course-physical-engineering) (built and verified), databases (served), orchestration (rerun), engineering (shipped), visualisation and communication (shown), geo-apps and serving (served and acted on), [decisions and incentives](#course-decisions) (acted on, by people with incentives of their own) |
:::

(course-hub-ladder)=
## The ladder of the sciences

Beside the trivium, a third grouping: the ladder of the sciences, from mathematics at the base to the meta-layer of how we know and what we value at the top. Read it top to bottom. It shows where the set is deep (computation, which six courses share) and where it stops on purpose (cognitive science and general economics, which serve no phase of a campaign).

(fig-course-hub-ladder)=
::::{div}
:class: gs-figure

<div class="gs-co-set gs-co-ladder" aria-label="The ladder of the sciences, from the meta-layer at the top to mathematics at the base, with the courses on each rung coloured by layer">
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Meta-layer</span><span class="gs-co-rowsub">how we know, what happened, what we value</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-judgement" href="#course-evidence"><span class="gs-co-tkind">course 17</span><span class="gs-co-tname">Evidence and attribution</span><span class="gs-co-tgloss">causes, falsifiability, historical inference</span></a>
<a class="gs-co-tile gs-co-ly-judgement" href="#course-decisions-ch8"><span class="gs-co-tkind">course 18, ch. 8</span><span class="gs-co-tname">Whose objective?</span><span class="gs-co-tgloss">values, equity, the ethics of disclosure</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Collective systems</span><span class="gs-co-rowsub">agents, incentives, institutions</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-judgement" href="#course-decisions"><span class="gs-co-tkind">course 18</span><span class="gs-co-tname">Decisions and incentives</span><span class="gs-co-tgloss">games, incentives, MRV; externalities, damages and risk</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Cognition and learning</span><span class="gs-co-rowsub">what learning is</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-theory" href="#course-scientific-ml-part-8"><span class="gs-co-tkind">course 8, Part VIII</span><span class="gs-co-tname">Scientific ML</span><span class="gs-co-tgloss">Gupta's learning as a change in uncertainty; free energy</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-modelling"><span class="gs-co-tkind">course 7</span><span class="gs-co-tname">Mathematical modelling</span><span class="gs-co-tgloss">the hypothesis ladder</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Computation and information</span><span class="gs-co-rowsub">the deepest rung</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-theory" href="#course-numerical-methods"><span class="gs-co-tkind">course 6</span><span class="gs-co-tname">Numerical methods</span><span class="gs-co-tgloss">discretising and stepping</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-data-structures"><span class="gs-co-tkind">course 10</span><span class="gs-co-tname">Data structures</span><span class="gs-co-tgloss">held</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-algorithms"><span class="gs-co-tkind">course 11</span><span class="gs-co-tname">Algorithms</span><span class="gs-co-tgloss">computed, and information theory</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-databases"><span class="gs-co-tkind">course 12</span><span class="gs-co-tname">Databases</span><span class="gs-co-tgloss">kept and found</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-orchestration"><span class="gs-co-tkind">course 13</span><span class="gs-co-tname">Orchestration</span><span class="gs-co-tgloss">run</span></a>
<a class="gs-co-tile gs-co-ly-computing" href="#course-engineering"><span class="gs-co-tkind">course 14</span><span class="gs-co-tname">Engineering</span><span class="gs-co-tgloss">shipped</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Biology and chemistry</span><span class="gs-co-rowsub">the reaction term</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-foundations" href="#course-chemistry-biology"><span class="gs-co-tkind">course 4</span><span class="gs-co-tname">Earth system chemistry and biology</span><span class="gs-co-tgloss">what reacts, how fast, and who does it</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Physics and engineering</span><span class="gs-co-rowsub">laws, limits, margins</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-foundations" href="#course-physics"><span class="gs-co-tkind">course 3</span><span class="gs-co-tname">Physics for Earth scientists</span><span class="gs-co-tgloss">the law and its reduction</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-physical-engineering"><span class="gs-co-tkind">course 9</span><span class="gs-co-tname">Physical systems engineering</span><span class="gs-co-tgloss">the margin and the build</span></a>
</div></div>
<div class="gs-co-row"><div class="gs-co-rowlabel"><span>Mathematics</span><span class="gs-co-rowsub">the base</span></div><div class="gs-co-tiles">
<a class="gs-co-tile gs-co-ly-foundations" href="#course-maths"><span class="gs-co-tkind">course 1</span><span class="gs-co-tname">Maths for Earth Scientists</span><span class="gs-co-tgloss">every rung leans on it</span></a>
<a class="gs-co-tile gs-co-ly-theory" href="#course-operators"><span class="gs-co-tkind">course 5</span><span class="gs-co-tname">Operators</span><span class="gs-co-tgloss">the objects every model and inversion is built from, where maths meets computation</span></a>
</div></div>
</div>

<div class="gs-legend" aria-label="Layers">
<div><span class="gs-chip gs-co-ly-foundations"></span><span class="gs-who">Foundations</span></div>
<div><span class="gs-chip gs-co-ly-theory"></span><span class="gs-who">Theory</span></div>
<div><span class="gs-chip gs-co-ly-computing"></span><span class="gs-who">Computing</span></div>
<div><span class="gs-chip gs-co-ly-delivery"></span><span class="gs-who">Delivery</span></div>
<div><span class="gs-chip gs-co-ly-judgement"></span><span class="gs-who">Judgement</span></div>
</div>

:::{div}
:class: gs-figcap
The ladder of the sciences, meta-layer at the top and mathematics at the base, with the courses that sit on each rung. A course's colour is its layer, as in the whole-set figure, so the ladder also shows when in a campaign each rung is used. Three courses are interfaces and sit between rungs rather than on one: geospatial foundations (the Earth's frame), visualisation and communication (human perception) and geo-apps and serving (the web boundary). Cognitive science as a subject and general economics are left out on purpose: they serve no phase of a campaign, though visualisation draws on perception research.
:::
::::

The ladder reads the same set against the sciences, rung by rung from the top.

**Meta-layer: how we know, what happened, what we value.** Causal inference, falsifiability and historical inference sit here, in [evidence and attribution](#course-evidence), because most claims in geoscience are about a past we cannot rerun; [Pearl's ladder](#tbl-course-evidence-ladder) sorts each question by what it needs, and the [knobs table](#tbl-course-evidence-knobs) lists the choices a claim can hang on. Values sit here too: [chapter 8 of decisions and incentives](#course-decisions-ch8) asks whose costs a loss function counts, a question no optimiser answers.

**Collective systems: agents, incentives and institutions.** [Decisions and incentives](#course-decisions) covers games, principal–agent problems, Goodhart's law, mechanism design, markets and MRV, and puts a price on what is at stake (externalities, damages, risk). It is the one rung where the system we study changes because we measured it, which is why the course climbs [from one decision-maker to institutions](#tbl-course-decisions-ladder).

**Cognition and learning: what learning is.** This rung asks what the methods are doing rather than how to run them. [Part VIII of scientific ML](#course-scientific-ml-part-8) reads learning as a change in uncertainty, after Gupta, and inference and action as lowering one free energy, after Friston; the [hypothesis ladder](#fig-lens-mathematical-modelling-4) of [mathematical modelling](#course-modelling) is the same idea applied to a model's structure, and the lens reads [the whole modelling cycle as free-energy minimisation](#tbl-lens-mathematical-modelling-free-energy). Cognitive science as a subject stays out, since it serves no phase of a campaign.

**Computation and information: the deepest rung.** Six courses share it. [Numerical methods](#course-numerical-methods) discretises and steps; [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration) and [engineering](#course-engineering) hold, compute, keep, run and ship. [Information theory](#course-algorithms-ch25) says how many bits a field, a sensor or a downlink can carry. The [data levels chain](#fig-lens-data-levels-3) is this rung's map: one operation per level, from raw counts to derived products.

**Biology and chemistry: the reaction term.** [Earth system chemistry and biology](#course-chemistry-biology) adds the organising principles physics does not have (bonding and free energy, then heritable information and selection) and the state variables that come with them: concentrations, rates, biomass and populations. Its [emergence ladder](#fig-course-chemistry-biology-ladder) is this rung drawn on its own.

**Physics and engineering: laws, limits and margins.** [Physics for Earth scientists](#course-physics) owns each law and the dimensionless switch that reduces it; [physical systems engineering](#course-physical-engineering) takes the reduced model to a design with margin. The two share one [four-layer loop](#course-physics-loop): law, limit, margin, build, and back to where the limit broke.

**Mathematics: the base.** [Maths for Earth Scientists](#course-maths) teaches it from real problems, starting from [the methane scene](#fig-course-maths-scene). [Operators](#course-operators) sits on this rung as well, where mathematics meets computation, because every model and inversion in the set is built from them.

**Interfaces: between the rungs.** [Geospatial foundations](#course-geospatial), [visualisation and communication](#course-visualisation) and [geo-apps and serving](#course-geo-apps) sit between rungs rather than on one: the Earth's frame every measurement is placed in ([orbit to map](#fig-course-geospatial-scene)), the human perception every figure is read by ([one report, three readers](#fig-course-visualisation-scene)), and the web boundary every result crosses ([browser, thin API, loop back](#fig-course-geo-apps-scene)). They are where the rungs touch the world.

Read the two figures together. A tile's colour is its layer, so the ladder also shows when in a campaign each rung is used: computation all the way through, the meta-layer and collective systems only at the end.

(course-hub-capstones)=
## Capstones and campaigns

Every course ends in a {term}`capstone`: its row in a {term}`campaign`.
A campaign works one GeoStack application through six {term}`phases <phase>` (explore, reference, learn, monitor, attribute, analyse), with its own data, model, pipeline and app at each phase.
The [capstone bank](#course-capstone-bank) is the entry point; the [methane](#campaign-methane), [land-extremes](#campaign-land-extremes) and [ocean-surface](#campaign-ocean-surface) campaigns are written out, and the [tech stack](xref:geostack#design-tech-stack) page lists the libraries behind them and which course meets which.
Every project is scored against a [GeoBench](#lens-geobench) card, and can be climbed from an identical twin to real data with an independent reference.

(course-hub-courses)=
## All courses

In the order of the layers, foundations first: for each course, the question it answers, its size, each of its parts with the topics it covers, and where to start.

(course-hub-maths)=
### [1 · Maths for Earth Scientists](#course-maths)

::::{div}
:class: gs-co-course gs-co-ly-foundations

> Which mathematics does the Permian methane problem need, from algebra to PDEs and inverse problems?

{span .gs-co-meta}`16 modules · capstone · foundations`

**Algebra and functions.** Modules 1 to 3: the physics of planetary conditions, fluid dynamics and particle settling, and modelling Earth's scales. {span .gs-co-topics}`Algebra, functions, scales.`

**Geometry and waves.** Modules 4 and 5: navigation and crustal geometry, and waves and oscillations. {span .gs-co-topics}`Geometry, waves and map projections.`

**Calculus.** Modules 6, 7 and 9: rates of change, accumulation and the subsurface, and cyclicity and climate. {span .gs-co-topics}`Derivatives, integration, series, Fourier analysis.`

**Vectors, matrices and networks.** Modules 10 to 12: forces and fields, systems and vibrations, and networks, grids and meshes. {span .gs-co-topics}`Vectors, matrices and networks.`

**Differential equations.** Modules 13 and 14: dynamic processes, and heat and diffusion. {span .gs-co-topics}`Ordinary and partial differential equations.`

**Data and computation.** Modules 0, 8 and 15: the computational lab, measurement and error, and randomness, hazard and space. {span .gs-co-topics}`Probability, statistics and inverse problems.`

{span .gs-co-start}`Start here` Module 0, the computational lab.
::::

(course-hub-geospatial)=
### [2 · Geospatial foundations](#course-geospatial)

::::{div}
:class: gs-co-course gs-co-ly-foundations

> Where and when, exactly: the Earth's shape, coordinates, sensor geometry and time that every other course leans on.

{span .gs-co-meta}`17 chapters · 14 core · 5 parts · foundations`

**The Earth's shape.** What the Earth's surface is, mathematically: a sphere, an ellipsoid, a geoid, and the datums and frames that pin coordinates to it. {span .gs-co-topics}`Ellipsoid, geoid, heights, datums.`

**Coordinates.** How a position is written down and computed with: coordinate reference systems, projections, distances and local frames. {span .gs-co-topics}`CRSs and axis order, projections, geodesics, local frames.`

**Rasters and sensors.** How an image gets its place on the ground: georeferencing, viewing geometry, terrain, and moving pixels from one grid to another. {span .gs-co-topics}`Georeferencing, viewing geometry, terrain, resampling.`

**Time.** When, exactly: the time scales instruments use, and the Sun's position that every optical measurement depends on. {span .gs-co-topics}`UTC, TAI and GPS time, the Sun's position.`

**Describing and checking.** How a file says where and when its values are, the global grids that tile the Earth, and how wrong a position may be. {span .gs-co-topics}`CF metadata, global grids, position error.`

{span .gs-co-start}`Start here` [Chapter 4, coordinate reference systems in practice](#course-geospatial-ch4).
::::

(course-hub-physics)=
### [3 · Physics for Earth scientists](#course-physics)

::::{div}
:class: gs-co-course gs-co-ly-foundations

> Which law holds exactly here, and which terms am I allowed to drop?

{span .gs-co-meta}`30 chapters · 22 core · 7 parts · foundations`

**Laws and what they conserve.** The skeleton every later chapter hangs on: the question, units and Buckingham Π, symmetry and conservation, and the one template all transport obeys. {span .gs-co-topics}`Bronstein cube, Π groups, Noether, ∂ₜφ + ∇·J = s.`

**Mechanics and fluids.** From Newton to continua; on the geo route, rotation and stratification reduce Navier–Stokes to shallow water and QG. {span .gs-co-topics}`Oscillators, elasticity, Reynolds and Mach, Rossby and geostrophy, N² and Richardson, QG, waves, closures.`

**Thermodynamics and statistical mechanics.** Energy, entropy and moisture, and where the transport constants come from. {span .gs-co-topics}`Potential temperature, Clausius–Clapeyron, Boltzmann, kinetic theory, Langevin.`

**Electromagnetism and radiation.** How the sea glows and what the air does to it. {span .gs-co-topics}`Maxwell, scattering regimes, Planck, radiative transfer, what each band sees.`

**Quantum physics and matter.** The lines that fingerprint a gas, and the detector that sees them. {span .gs-co-topics}`Energy levels, line shapes, methane's SWIR band, band gaps.`

**Relativity, gravity and the nucleus.** The edges, each kept for a geo payoff. {span .gs-co-topics}`GNSS clocks, the geoid and GRACE, decay and dating.`

**Coupled systems.** Where the abstractions meet, and fail. {span .gs-co-topics}`Energy balance, air–sea coupling.`

{span .gs-co-start}`Start here` [Chapter 3, the conservation template](#course-physics-ch3).
::::

(course-hub-chemistry-biology)=
### [4 · Earth system chemistry and biology](#course-chemistry-biology)

::::{div}
:class: gs-co-course gs-co-ly-foundations

> What reacts, how fast, and who is doing it?

{span .gs-co-meta}`27 chapters · 22 core · 7 parts · foundations`

**What's new beyond physics.** The question, the emergence ladder, and why molecules have shapes. {span .gs-co-topics}`The budget as specification, new state variables, Born–Oppenheimer.`

**Equilibrium.** Where reactions want to go. {span .gs-co-topics}`Free energy, Henry's law and gas exchange, the carbonate system, the redox ladder.`

**Kinetics.** How fast they get there, and the reaction term put back into transport. {span .gs-co-topics}`Mass action, Arrhenius, QSSA and stiffness, reaction networks, the Damköhler number.`

**Atmospheric chemistry.** Sunlight makes OH, and OH sets methane's lifetime. {span .gs-co-topics}`Photolysis, the methane–OH feedback, aerosols.`

**Life as chemistry.** The microbes that make and eat methane. {span .gs-co-topics}`Metabolism as redox, methanogens and methanotrophs, Q₁₀, Michaelis–Menten, switches, evolution.`

**Populations and ecosystems.** Blooms, crashes and the heatwave's plankton. {span .gs-co-topics}`Bifurcations, NPZ, thermal tolerance, small numbers.`

**Cycles and fingerprints.** The budget from both ends. {span .gs-co-topics}`Box models, isotopes and Keeling plots, top-down inversion.`

{span .gs-co-start}`Start here` [Chapter 11, the reaction term](#course-chemistry-biology-ch11).
::::

(course-hub-operators)=
### [5 · Operators](#course-operators)

::::{div}
:class: gs-co-course gs-co-ly-theory

> What are forward models, learned models and inversions made of?

{span .gs-co-meta}`16 chapters · 14 core · 4 parts · theory`

**Core operators.** The operators everything else is made of, sorted by what they do to a function: give it linear structure, act locally or non-locally, change its basis or its domain, or break linearity. {span .gs-co-topics}`Properties, linear, local, non-local, transforms, change of domain, nonlinear.`

**Composite operators.** The operators built from Part I that applications use, and what is lost when a model cannot resolve every scale. {span .gs-co-topics}`Solution operators, covariance and point processes, composition, closures.`

**Approximating and learning operators.** Cheaper stand-ins for the composites of Part II: compressed by projection, learned from data, or built as hybrids that keep the physics where it is trusted. {span .gs-co-topics}`Reduced-order, neural operators, emulators.`

**Inverting operators.** The forward model run backwards, from observations to states and parameters, and the argmin map that every estimate is. {span .gs-co-topics}`Inverse operators, optimisation as an operator.`

{span .gs-co-start}`Start here` Chapter 0, operator properties.
::::

(course-hub-numerical-methods)=
### [6 · Numerical methods](#course-numerical-methods)

::::{div}
:class: gs-co-course gs-co-ly-theory

> How are operators discretised, stepped and solved, and how is the forward model run backwards?

{span .gs-co-meta}`30 chapters · 25 core · 6 parts · theory`

**Foundations.** The operations every later chapter calls: differentiate and change variables, solve, approximate, integrate, transform, and describe uncertainty, each with one library that does it. {span .gs-co-topics}`Autodiff, linear algebra, approximation, quadrature, transforms, probability, random fields.`

**The equation and its geometry.** The equation and its variables decide the method; the geometry decides what structure the method can use and where each value lives. {span .gs-co-topics}`Advection, diffusion, waves, sources, boundary conditions, which terms matter, which variables, what to keep, points, meshes, structured grids, groupings, what lives on nodes, edges, faces and cells.`

**Discretising space and other coordinates.** Point values, cell averages, modes, weak forms and moving points; then the coordinates that are neither space nor time: wavenumber, angle and particle size. {span .gs-co-topics}`FD, FV, spectral, FE, particles, spectral and angular axes.`

**Time.** Sampling and frequency on the time axis, then stepping: stability, splitting, and steps with a random increment. {span .gs-co-topics}`Sampling, frequency, steppers, splitting, stochastic stepping.`

**Solve and verify.** The operator the discretisation produces, the structure a solver uses, and the checks that the code computes what the equation says. {span .gs-co-topics}`The operator the discretisation produces, observed order, conservation, manufactured solutions.`

**Inverse problems.** Run the forward model backwards: optimisation and adjoints, then the state (variational and sequential assimilation), then the parameters (forward UQ, then calibration). {span .gs-co-topics}`Optimisation, adjoints, variational and sequential DA, UQ, calibration.`

{span .gs-co-start}`Start here` Chapter 1, calculus and changes of variables.
::::

(course-hub-modelling)=
### [7 · Mathematical modelling](#course-modelling)

::::{div}
:class: gs-co-course gs-co-ly-theory

> How do you go from a question to a model you can defend, and know which part to revise when it fails?

{span .gs-co-meta}`21 chapters · all core · 6 parts · theory`

**What a model is for.** A model answers a question; the question decides how big it must be, and dimensional analysis decides what it can leave out. {span .gs-co-topics}`The question, the cycle, scaling.`

**The first model.** Write the simplest model that could answer the question: a budget, a plume, the sensor that sees it, and the errors on what it sees. {span .gs-co-topics}`Budgets, a simple plume, the sensor, error models.`

**Comparing with data.** Is the misfit noise or structure? Estimate with the model fixed, or change the model; and know what the data can tell you at all. {span .gs-co-topics}`Random or systematic, inner and outer loops, the hypothesis ladder, identifiability.`

**Trust.** A result is trusted only against a reference: a twin whose truth is known, a slow method that referees, a test designed not to leak. {span .gs-co-topics}`Twins, the oracle, validation designs.`

**Fast without wrong.** The six-step cycle: from a trusted slow method to an emulator and an amortized network, each step scored against the one before. {span .gs-co-topics}`Emulator, emulator inference, amortized inference, improve.`

**Three worked cycles.** Retrieval, quantification and persistency, each taken round both cycles; the last is the capstone. {span .gs-co-topics}`Retrieval, quantification, persistency.`

{span .gs-co-start}`Start here` Chapter 1, the modelling cycle.
::::

(course-hub-scientific-ml)=
### [8 · Scientific ML](#course-scientific-ml)

::::{div}
:class: gs-co-course gs-co-ly-theory

> How do we learn from geoscience data honestly: which model, which inference, and how do we know it worked?

{span .gs-co-meta}`23 chapters · 19 core · 8 parts · theory`

**Foundations.** Why learning from geoscience data needs physics and uncertainty, and probability as the language for both. {span .gs-co-topics}`Data, physics, uncertainty; probability as a language.`

**Representation.** How a function is written down before anything is learned: fixed bases, kernels, networks. {span .gs-co-topics}`Bases, kernels, networks.`

**The model.** What you believe before the data arrive: how the uncertainty is held, and which family holds it. {span .gs-co-topics}`One Gaussian in four forms, beyond, families.`

**The problem.** What you compute once the data arrive: the target (a state, a parameter, both, or the computation itself) and the method, exact, approximate or amortized. {span .gs-co-topics}`Estimation, learning, bilevel; exact, approximate, amortized inference; probabilistic numerics.`

**Physics in the loop.** Differentiable physics as layers, and hybrids that learn only what the physics misses. {span .gs-co-topics}`Differentiable physics, hybrids.`

**Methodology.** How to know it worked on geoscience data: labels, validation without leakage, shift, calibration. {span .gs-co-topics}`Labels and validation without leakage, shift, calibration.`

**Evaluate and decide.** Scores against baselines, and turning a posterior into an action. {span .gs-co-topics}`Scores, value of information, bandits.`

**What learning is.** Two theories of what the methods are doing: learning as a change in uncertainty, and inference and action as lowering one free energy. {span .gs-co-topics}`Gupta's hypothesis ladder in bits; variational free energy, active inference.`

{span .gs-co-start}`Start here` Chapter 16, validation without leakage, if you already train models.
::::

(course-hub-physical-engineering)=
### [9 · Physical systems engineering](#course-physical-engineering)

::::{div}
:class: gs-co-course gs-co-ly-theory

> Given the physics, how do I build something that works, with margin, and prove it?

{span .gs-co-meta}`28 chapters · 21 core · 7 parts · theory`

**From law to design.** Requirements first, then the two unifiers: scaling and the lumped ODE every discipline shares. {span .gs-co-topics}`Flow-down, Π groups, one ODE in four disciplines, transfer functions.`

**Structures and mechanisms.** Hold its shape through launch and orbit. {span .gs-co-topics}`Beams and buckling, modes and Miles' equation, fatigue and factors of safety.`

**Thermal and fluid systems.** Keep the detector cold, and aim the same tools at the atmosphere. {span .gs-co-topics}`Heat and mass transfer, radiators, cryocoolers, eddy covariance, the reactor view.`

**Optics, detectors and signals.** Photons in, electrons out, bits down. {span .gs-co-topics}`Circuits and power, imaging optics, spectrometers, the SNR equation, digitisation, link budgets.`

**Materials.** Stiffness, expansion and the band gap. {span .gs-co-topics}`Ashby charts, detector semiconductors.`

**Control and estimation.** Hold the aim, and know where you are. {span .gs-co-topics}`PID and margins, pointing and jitter, the Kalman filter.`

**Margins, trades and verification.** Sums shown, operating point chosen, truth checked. {span .gs-co-topics}`Error budgets, Pareto fronts, calibration, reliability, V&V.`

{span .gs-co-start}`Start here` [Chapter 2, one ODE, four disciplines](#course-physical-engineering-ch2).
::::

(course-hub-data-structures)=
### [10 · Data structures](#course-data-structures)

::::{div}
:class: gs-co-course gs-co-ly-computing

> What does the pipeline hold, and what does each operation on it cost?

{span .gs-co-meta}`22 chapters · 18 core · 6 parts · computing`

**Foundations.** What geoscience data is for and how it moves through processing levels, then the bits and layouts that hold it, then the linear structures (dynamic arrays, stacks, queues, ring buffers) that every later chapter is built from. {span .gs-co-topics}`Data levels, memory, linear structures.`

**Arrays.** Most geoscience computation runs on arrays. {span .gs-co-topics}`Shape, strides, views, broadcasting, contractions, the six carriers, affine transforms, CRS, conversions, NaN, masked arrays, bit-packed flags, valid counts, offsets and values, segment ids, padding with masks, COO and CSR, matrix-free, Kronecker, low rank plus diagonal.`

**Geometry and discretisation.** How the Earth is cut into pieces a computer can hold: shapes as vertices, grids and swaths, meshes and global grids, and clouds of points with no grid at all. {span .gs-co-topics}`Simple features, rings and holes, columnar coordinate buffers, regular, curvilinear and staggered grids; swath geometry, connectivity tables, half-edges, H3, S2, HEALPix, struct-of-arrays points, alive masks, cell lists.`

**Lookup and order.** The classic structures of a data-structures course, each with its geoscience job: hash tables for identity, search trees for order and ranges, heaps for urgency, spatial trees for nearness, graphs and union-find for connection. {span .gs-co-topics}`Hashing, collisions, load factor, Bloom filters, sketches, balanced trees, B-trees, tries, interval, segment and Fenwick trees, binary heaps, decrease-key, bounded top-k, event queues, quadtrees, k-d and ball trees, R-trees, BVHs, Morton keys, adjacency, CSR, DAGs, disjoint sets.`

**Time and hierarchy.** Structures for the two axes that run through everything else: time, as indexes, intervals and event tables, and scale, as pyramids, trees of levels and hierarchical grids. {span .gs-co-topics}`Datetimes, sorted time indexes, intervals, track tables, pyramids, adaptive trees, level hierarchies, hierarchical grids.`

**On disk, across devices, inside solvers.** The same arrays once they no longer fit in one memory: chunked on disk, sharded across devices, and laid out for the solvers of a physical model. {span .gs-co-topics}`Chunk grids, codecs, shards, HDF5, NetCDF, Zarr, COG, sharding, device meshes, halos, lazy chunked arrays, stencils, staggered state, connectivity, assembly, matrix-free.`

{span .gs-co-start}`Start here` Chapter 0, the data levels, and chapter 4, the carriers.
::::

(course-hub-algorithms)=
### [11 · Algorithms](#course-algorithms)

::::{div}
:class: gs-co-course gs-co-ly-computing

> What does the pipeline compute, and how fast?

{span .gs-co-meta}`26 chapters · 17 core · 8 parts · computing`

**Foundations.** What comes before any axis: cost on real hardware, the numbers themselves, scale, and the strings that name every granule. {span .gs-co-topics}`Cost, quantities, scale, strings.`

**Space.** Algorithms over where things are: ordering cells and keys, finding neighbours, working on rasters, connecting pixels into objects and measuring shapes. {span .gs-co-topics}`Sorting, quantiles, top-k, space-filling curves, cell lists, k-d and ball trees, R-trees, global grids, opening and closing, distance to features, rank filters, integral images, traversal, components, paths, flow, partition, hulls, triangulations, Voronoi, polygons, k-means, DBSCAN and HDBSCAN, hierarchical, spectral.`

**Time.** Algorithms over when things happen: irregular sampling, windows, joins and calendars first, then comparing whole sequences, then recursions that carry a state forward through time. {span .gs-co-topics}`Resampling, rolling windows, as-of joins, Lomb–Scargle, calendars, DTW, change points, motifs, codecs, Bellman, Viterbi, Kalman smoothing, memoised models.`

**Spectra and variables.** The third axis of remote-sensing data: bands and variables at one place and time. {span .gs-co-topics}`Spectral angle, NNLS unmixing, continuum removal, band reduction.`

**Couplings.** Algorithms that only exist on combined axes of space and time. {span .gs-co-topics}`Matchups, swath to grid, reprojection, point location, space–time labelling, linking, gated assignment, NMS, greedy tasking, submodular placement, set cover, batching, bandits, P and NP, reductions, computability and Landauer's bound, LP and duality, branch and bound, local search.`

**Fields and distributions.** The bridge to continuous fields and probability, where the hierarchy itself becomes the algorithm. {span .gs-co-topics}`FFT, wavelets, multigrid, fast multipole, U-Nets, downscaling, fixed points, Krylov, preconditioning, Newton, gradient, quasi-Newton, Gauss–Newton, proximal, polynomials, splines, scattered data, least squares, sampling, importance, quasi-random, HMC, SMC, randomised SVD, random projections, Bloom filters, reservoirs.`

**Parallel and streaming.** What makes the other chapters run on an archive instead of a scene. {span .gs-co-topics}`Reductions, scans, mergeable summaries, one-pass algorithms.`

**Information.** What a bit is, and how many a field, a sensor or a downlink can carry. {span .gs-co-topics}`Entropy, mutual information, channel capacity, rate–distortion.`

{span .gs-co-start}`Start here` Chapter 2, scale and resolution, which every axis needs.
::::

(course-hub-databases)=
### [12 · Databases](#course-databases)

::::{div}
:class: gs-co-course gs-co-ly-computing

> Where is data kept, how is it found, and how does it stay correct while it changes?

{span .gs-co-meta}`26 chapters · 20 core · 6 parts · computing`

**Foundations.** Why a database at all, the handful of table operations that answer almost every question (in SQL and in pandas side by side), and how to design tables so each fact lives once. {span .gs-co-topics}`Tables, operations, schemas.`

**Spatiotemporal data models.** One chapter per pattern of how space and time behave, each with one schema and one query: static reference data, fixed sites, gridded fields, moving platforms, events, hierarchies and networks. {span .gs-co-topics}`Static space, static time; exchange formats, static space, dynamic time; buckets and retention, gridded data, extraction, metadata plus arrays, runs, members, lead times, model–observation pairs, dynamic space, dynamic time; space–time boxes, append-only events, sources, provenance keys, nested regions, hierarchical keys, ROLLUP, node and edge tables, recursive queries.`

**Querying.** How an engine turns a declarative question into a plan, then the two kinds of query geoscience asks most: spatial and temporal joins, and analytical windows and roll-ups. {span .gs-co-topics}`Push-down, join algorithms, EXPLAIN, filter and refine, spatial joins, as-of joins, ranks, lags, roll-ups, approximate answers.`

**Storage and indexing.** What is underneath: row and column stores, the indexes that let a query jump, and the partitioning and sorting that decide which files a query never opens. {span .gs-co-topics}`Row vs column stores, WAL, LSM vs B-tree, B+-tree, hash, GiST, BRIN, composite, partial, time and space partitions, Hilbert sorting, file sizes.`

**Change and correctness.** Data that many jobs write and that gets reprocessed: transactions, versions in valid and transaction time, and the constraints that keep bad rows out. {span .gs-co-topics}`ACID, isolation levels, MVCC, idempotent writes, valid vs transaction time, snapshots, provenance, CHECK and keys, QC as rows, migrations.`

**Storage containers, catalogues and serving.** The containers geoscience data actually lives in, treated as the databases they are, and the catalogues that make them findable. {span .gs-co-topics}`The key–value store under everything, arrays as a database: commits, branches, time travel, Parquet and GeoParquet, table formats, metadata plus files, STAC, source and product catalogues, search, replication, sharding, consistency, query engines, what the database owes Geo-Apps & Serving.`

{span .gs-co-start}`Start here` Chapter 1, the operations side by side in SQL and pandas.
::::

(course-hub-orchestration)=
### [13 · Orchestration](#course-orchestration)

::::{div}
:class: gs-co-course gs-co-ly-computing

> How does the computation run many times, on many machines, reliably?

{span .gs-co-meta}`22 chapters · 15 core · 6 parts · computing`

**Foundations.** Why one run becomes many, what the machine underneath costs, and the boundary between host code and compiled code that every later chapter has to respect. {span .gs-co-topics}`Many runs, the machine, the jit boundary.`

**The Process steps.** The four steps of the Process group in the data-engineering lens, modelled on split, apply and combine. {span .gs-co-topics}`Range reads, concurrency, prefetch, back-pressure, patchers, samplers, halo overhead, map, executors, Amdahl, overlap-add, halos cropped, mergeable reductions.`

**Parallel runtimes.** The ways Apply actually runs in parallel: threads, processes and async on one machine, accelerators, task graphs across machines, and the places those machines live. {span .gs-co-topics}`The GIL, pools, event loops, batching, device meshes, collectives, futures, lazy graphs, schedulers, queues, containers, cost per node-hour.`

**Pipelines.** The orchestrate shelf: composing operators into pipelines, scheduling and backfilling them, caching what does not need to run again, and cycling models that feed their own output back in. {span .gs-co-topics}`One signature, configs, registries, partitions, triggers, backfills, content-addressed results, invalidation, cycles, late data, restarts.`

**Reliability.** What makes thousands of runs trustworthy: surviving failure without double counting, recording enough to rerun anything, and watching throughput, errors and cost. {span .gs-co-topics}`Backoff, dead letters, atomic outputs, run records, seeds, provenance, logs, metrics, traces, cost per product.`

**Evaluation and serving.** The runs that decide and deliver: scoring every method on the same benchmark cards, training at scale, and serving answers in batch or online. {span .gs-co-topics}`Methods × cards, floors and bars, loaders, checkpoints, data parallelism, latency budgets, APIs, endpoints.`

{span .gs-co-start}`Start here` Chapter 2, the jit boundary.
::::

(course-hub-engineering)=
### [14 · Engineering](#course-engineering)

::::{div}
:class: gs-co-course gs-co-ly-computing

> How is the code that does all this tested, packaged, shipped and kept working?

{span .gs-co-meta}`22 chapters · 17 core · 6 parts · computing`

**Foundations.** From a notebook to a package with a history and an environment that anyone can rebuild. {span .gs-co-topics}`Version control, packaging, environments.`

**Correctness.** How to know the code computes what it claims: tests for ordinary code, for floating point, for invariants, for randomness, and for shapes. {span .gs-co-topics}`Numerical, property and stochastic tests.`

**Design.** Code that others can call, change and read: interfaces, versions, errors, configuration and documentation. {span .gs-co-topics}`Interfaces, versions, docs.`

**Automation.** Let machines run the checks and the releases, so every change is tested the same way and every version is built the same way. {span .gs-co-topics}`CI, releases, benchmarks.`

**Deployment.** The DevOps part: images, infrastructure as code, promoting versions safely, and keeping the supply chain honest. {span .gs-co-topics}`Images, infrastructure, canaries, supply chain.`

**Many people, many packages.** What changes when the code is a stack of packages with many contributors. {span .gs-co-topics}`Monorepo or many repos, CI across repos, compatibility matrices, licences, contribution guides, triage, governance.`

{span .gs-co-start}`Start here` Chapter 5, testing numerical code.
::::

(course-hub-visualisation)=
### [15 · Visualisation and communication](#course-visualisation)

::::{div}
:class: gs-co-course gs-co-ly-delivery

> A figure is a measurement instrument: how do you show results, and how sure you are, honestly?

{span .gs-co-meta}`15 chapters · all core · 5 parts · for everyone`

**Seeing.** What the eye reads well and badly; colour as a measurement; maps that do not lie about area. {span .gs-co-topics}`Channels, colour, honest maps.`

**Uncertainty on display.** Two kinds of uncertainty, and how to show each on fields, series and extremes without hiding the signal. {span .gs-co-topics}`Two kinds; fields, series, extremes.`

**Figures as code.** Every figure regenerated from the pipeline's outputs, never edited by hand. {span .gs-co-topics}`Grammar of graphics, rasters inside crisp vectors, figures as build products.`

**Exploring without a backend.** Interaction only where it adds insight, shipped as static pages that read cloud files directly. {span .gs-co-topics}`Linked views, sliders, hover, no backend: COG, Zarr, PMTiles read directly.`

**Audience.** The same numbers drawn for a reviewer, a planner and the public, readable by everyone. {span .gs-co-topics}`A reviewer, a planner, the public, colour, contrast, text alternatives.`

{span .gs-co-start}`Start here` Chapter 2, colour.
::::

(course-hub-geo-apps)=
### [16 · Geo-apps and serving](#course-geo-apps)

::::{div}
:class: gs-co-course gs-co-ly-delivery

> Where does the compute live, and how do people safely read, decide and write?

{span .gs-co-meta}`19 chapters · all core · 6 parts · for builders`

**Where does the compute live?.** The seam between what a browser can do alone and what needs a thin server, and the HTTP that both stand on. {span .gs-co-topics}`Browser or thin server; HTTP for geo.`

**Reading directly from storage.** Files laid out for browsers, spatial SQL and GPU rendering in the page, and measuring where the browser breaks. {span .gs-co-topics}`Browser layouts, DuckDB-Wasm, GPU maps.`

**A thin server.** Strict contracts, dynamic tiles and a STAC API, kept stateless and testable. {span .gs-co-topics}`Contracts, tiling, stateless.`

**Who may see and do what.** Identity, roles, signed URLs and licences, without rolling your own crypto. {span .gs-co-topics}`OIDC, JWT, roles, authorise on the server, read from storage, who may see, reuse and redistribute what.`

**State: the apps that write.** Labelling and validation, concurrent writes, attribution, analysis and research: where people change the data. {span .gs-co-topics}`Validation, concurrent writes, attribution, research.`

**Loops and operations.** Watchlists and alerts, the loop back to the rest of the stack, and running it for one person or a small team. {span .gs-co-topics}`Push: webhooks, email, websockets, vetted truth back down the stack, containers, logs, dashboards, smoke tests.`

{span .gs-co-start}`Start here` Chapter 0, the seam.
::::

(course-hub-evidence)=
### [17 · Evidence and attribution](#course-evidence)

::::{div}
:class: gs-co-course gs-co-ly-judgement

> Did X cause Y, how sure are we, and how do we know we are not fooling ourselves?

{span .gs-co-meta}`28 chapters · 23 core · 6 parts · judgement`

**What a cause is.** Two languages for causes and the trap they exist to avoid. {span .gs-co-topics}`Estimands, confounding and Simpson's paradox, potential outcomes, causal graphs and the do-operator, identification.`

**Source attribution.** Which facility made this plume, and how sure. {span .gs-co-topics}`Forward models as causal models, a posterior over sources, confusers, from facility to operator.`

**Historical inference.** The past every claim leans on. {span .gs-co-topics}`Baselines and reference periods, homogenisation, proxies and dating, reanalysis, path dependence.`

**Event attribution.** Did warming make this heatwave likelier, or worse? {span .gs-co-topics}`Factual and counterfactual worlds, PR and FAR, extremes, conditional attribution (storylines).`

**Intervention evaluation.** Did the notifications work? {span .gs-co-topics}`Experiments, difference-in-differences, synthetic controls, natural experiments, persistence as the outcome.`

**Not fooling ourselves.** The habits that make a causal claim worth believing. {span .gs-co-topics}`Pre-registration, forking paths, sensitivity analysis and the multiverse, selection by detection, provenance.`

{span .gs-co-start}`Start here` [Chapter 2, potential outcomes](#course-evidence-ch2).
::::

(course-hub-decisions)=
### [18 · Decisions and incentives](#course-decisions)

::::{div}
:class: gs-co-course gs-co-ly-judgement

> Given what we know and how sure we are, what should be done, and what will people do once they know we are watching?

{span .gs-co-meta}`24 chapters · 19 core · 6 parts · judgement`

**Deciding under uncertainty.** One decision-maker and an uncertain world. {span .gs-co-topics}`Loss and expected utility, value of information, bandits and expected free energy, minimax regret.`

**Choosing among objectives.** Trade-offs, costs, time and whose values pick. {span .gs-co-topics}`Pareto fronts, abatement curves, discounting and methane's lifetime, Arrow's theorem, equity.`

**Valuing the environment and its risks.** What a tonne, a heatwave and a risk are worth. {span .gs-co-topics}`Externalities, the social cost of methane, damages and ecosystem services, catastrophe models, parametric insurance, integrated assessment.`

**Strategic agents.** People who respond to the rules. {span .gs-co-topics}`Inspection games, principal–agent problems, Goodhart's law, mechanism design.`

**Markets and institutions.** Coordinating many agents. {span .gs-co-topics}`Prices as information, methane markets and additionality, MRV, commons and public goods.`

**Acting on alerts.** Where a detection becomes an alert. {span .gs-co-topics}`Operating points and false alarms, uncertainty for decision-makers, the effects of transparency.`

{span .gs-co-start}`Start here` [Chapter 1, loss and expected utility](#course-decisions-ch1).
::::

(course-hub-shared)=
## What every course shares

A running example per course
: Each course follows one example from a GeoStack application, drawn as a scene at the top with six numbered {term}`stages <stage>`; every chapter names the stages it serves, every {term}`build step` works on that example's data, and the capstone is the course's cell in the capstone bank. The methane story from Maths for Earth Scientists is the anchor, told at the top of the [methane campaign](#campaign-methane).

One data-level ladder
: Data levels are the first GeoStack lens; every chapter is tagged with the transitions it serves: retrieve, grid, map, forecast, derive. Raster carriers hold L0 to L2, and xarray holds L3 to L5.

One theme across every axis: scale
: Introduced early (algorithms chapter 2, data structures chapter 0), returned to as hierarchical and learned methods (algorithms chapter 18), and carried on every chapter as an "Across scales" or "Scaling out" line.

One page shape
: A contents strata, the chain the running example follows, a table from a traditional course to the chapters with free resources, and chapters with a lead, concepts, trade-offs, geoscience and ML uses, the chapters each builds on, links to the other courses, a pitfall and a build step.

One code style
: The maths lives in the {term}`sketches <sketch>`, folded under each chapter: a sentence defining every symbol, a shapes header, then above each line its Unicode equation with units in brackets and its shape. Nothing is claimed to run.

One loop for the three science courses
: Physics, chemistry and biology, and physical systems engineering share a grid of modules (mechanics, flow, thermodynamics, radiation, quantum, control, coupled) by four layers (law, limit, margin, build), drawn on the [physics page](#course-physics-loop), and one maths spine that links each layer to the Maths for Earth Scientists modules it needs. Each of their chapters names its cell in the grid.

Core and elective
: The {term}`core chapters <core chapter>` of each course make up a standard course in that subject with a geoscience tinge; {term}`elective chapters <elective chapter>` serve geoscience data, modelling or platforms.

(course-hub-owners)=
## Who owns what

The same topic appears in several courses from different sides.
Each row says which side each computing course teaches, so nothing is taught twice.

:::{table} Topics shared by the computing courses, and which side each teaches.
:label: tbl-course-hub-owners
| Topic | Data structures | Algorithms | Databases | Orchestration | Engineering |
| --- | --- | --- | --- | --- | --- |
| Arrays | layout, carriers, conversions | operations on them and their cost | datacubes, array stores, Icechunk | streamed, patched, sharded | shape and dtype contracts, tests |
| Trees and indexes | B-trees, spatial trees as structures | searches that use them | indexes on pages, chosen by a planner | — | — |
| Time | time indexes, event tables | irregular series, recursions | time series, valid and transaction time | partitions, cycles, backfills | versions and deprecation timelines |
| Scale | pyramids, global grids | resolution, fast and learned methods | roll-ups, materialised levels | scaling out | from one author to many packages |
| Chunked data | formats and chunk layout | mergeable reductions, scans | object storage and stores | Stream, Split, Combine | — |
| Change | immutable arrays, pytrees | — | transactions, versions | retries, idempotence, provenance | version control, semantic versioning, releases |
| Parallelism | distributed and device arrays | work, span, scans | sharding and replication of data | runtimes, platforms, task graphs | CI matrices |
| Environments and images | — | — | — | recorded in run records, run on platforms | locked, built, tagged |
| Correctness | invariants of a structure | error analysis | constraints on data | retries and idempotence | tests on code |
:::

The theory and judgement courses share topics too, and the same rule holds.

:::{table} Topics shared by the theory and judgement courses, and which side each teaches.
:label: tbl-course-hub-owners-theory
| Topic | Mathematical modelling | Scientific ML | Evidence and attribution | Decisions and incentives |
| --- | --- | --- | --- | --- |
| Attribution | the hypothesis ladder: which rung a misfit points at | posterior inference over sources and states | the causal question: what is compared with what, and what it assumes | what is done with the answer |
| Decisions | the question that specifies the model | Bayes decisions from a posterior (chapter 20) | the effect of a policy, measured | losses, incentives, institutions |
| Learning | the ladder and the maximum-entropy route | what learning is (Part VIII) | — | — |
| Sensitivity | identifiability and sensitivity of one model | — | the multiverse: every choice behind a claim | robust decisions when the probabilities are disputed |
:::

(course-hub-orders)=
## Reading orders

The standard computer-science sequence
: The core of data structures, then algorithms, then databases, then orchestration, with engineering Parts I and II alongside from the start.

Everyone, first
: [Geospatial foundations](#course-geospatial) chapters [0](#course-geospatial-ch0), [4](#course-geospatial-ch4) and [8](#course-geospatial-ch8) (positions, CRSs, georeferencing), before any computing course.

Research software engineer
: Engineering Parts I to IV; algorithms chapters 0 and 1; orchestration chapters 2 and 16.

Satellite data engineer
: Data structures Parts I and II; databases Parts I and VI; orchestration Parts II and IV.

Numerical modelling
: Maths and operators first; then algorithms chapter 2 and Parts IV and VI; then orchestration Parts I and VI.

Modeller
: Data structures chapters 9, 18 and 21; algorithms Part VI; databases chapter 6; orchestration chapters 14 and 18.

Scientific ML in practice
: Maths Modules 8 and 15, then scientific ML Parts III, IV and VI, with the operators course's Part III for what is learned; then orchestration Part VI.

Physical scientist
: Maths Modules 6, 10, 13 and 14 alongside physics Parts I and II, then physics Parts III and IV; then chemistry and biology Parts III and IV, and modelling chapters 2 and 3.

Instrument and retrieval scientist
: Physics chapters 18–20 and 23; physical systems engineering Parts IV and VII; then operators chapters 3 and 14, and modelling chapter 5.

Attribution and policy analyst
: [Evidence and attribution](#course-evidence) Parts I, V and VI; [decisions and incentives](#course-decisions) Parts I, III and VI; scientific ML chapters 18 and 20.

Analyst and tool builder
: Visualisation and communication Parts I and II, then geo-apps and serving; scientific ML chapter 18 for what uncertainty means before drawing it.

(course-hub-docs)=
## The courses and the rest of the docs

- [Maths for Earth Scientists](#course-maths): the mathematics every course assumes, and the source of the anchor methane example and of the Permian Methane Budget.
- [Geospatial foundations](#course-geospatial): where and when, exactly; every computing course leans on it.
- [Physics for Earth scientists](#course-physics): the laws and the switches that reduce them; home of the four-layer loop and the maths spine the science courses share.
- [Earth system chemistry and biology](#course-chemistry-biology): the reaction term, from free energy to the methane budget.
- [Physical systems engineering](#course-physical-engineering): from a reduced model to an instrument with margin, verified.
- [Evidence and attribution](#course-evidence): the logic of the attribute phase: causes, counterfactuals, the past, and not fooling ourselves.
- [Decisions and incentives](#course-decisions): what a result is worth and what people do with it: decisions, valuation, incentives and alerts.
- [Operators](#course-operators): the objects every forward model, learned model and inversion is built from. Numerical methods applies them, algorithms costs them, scientific ML learns and fits them, orchestration runs them.
- [Numerical methods](#course-numerical-methods): discretisation, stepping, solving and classical inverse problems, with probabilistic-numerics counterparts; the course form of the [numerical methods lens](#lens-numerical-methods).
- [Mathematical modelling](#course-modelling): the course form of the [mathematical modelling lens](#lens-mathematical-modelling) and its [modelling cycle](#bg-modeling-cycle): which model, which loop, which referee.
- [Scientific ML](#course-scientific-ml): the course form of the [scientific ML lens](#lens-scientific-ml).
- The [six lenses](#lens-five-lenses) and the [data-engineering lens](#lens-data-engineering): the design these courses teach towards; [GeoBench](#lens-geobench) for the benchmark cards the courses score against.
- Background pages the chapters lean on: the [geo pipeline](#bg-geo-pipeline), [object storage](#bg-object-storage), [databases and catalogs](#bg-databases-catalogs), [backends and APIs](#bg-backends-apis), [one Jacobian, five ways to use it](#bg-jacobian-products), [kinds and roles](#bg-kinds-and-roles) and the [role ladder](#bg-role-ladder).
- Design pages: the [tech stack](xref:geostack#design-tech-stack), what [geoapps owns and borrows](xref:geostack#design-geoapps) and its [methane schema](xref:geostack#design-geoapps-schema), the [product catalog](https://jejjohnson.github.io/geostack/product-catalog), [missing operators](https://jejjohnson.github.io/geostack/missing-operators) and [probabilistic numerics](https://jejjohnson.github.io/geostack/probabilistic-numerics).
- The words the courses share: the [course glossary](#course-glossary).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Computing for geoscience: thirteen courses, five applications", the course overview of 5 December 2026, converted on 7 December 2026.
The three science courses (physics, physical systems engineering, chemistry and biology) were added on 14 December 2026, with their cards, a row of the layer table each, and places in the levels, trivium, shared-shape and reading-order sections. Evidence and attribution and decisions and incentives were added the same day, from the design doc "Design: evidence, decisions and the gaps in the GeoStack courses", with the ladder of the sciences, a second who-owns-what table, and the new parts of scientific ML (What learning is) and algorithms (Information). Later that day, after a review, the courses were renumbered in reading order, the two new courses became a fifth layer (judgement), every course took its layer's colour on the hub's figures, and operators moved to the mathematics rung of the ladder.
Kept: the whole set as a figure and a table, the data-level transitions, the trivium, the capstones, every course card, what the courses share, who owns what, and the reading orders.
Changed in conversion: the course cards are in course order rather than the artifact's; the "Status" column of the layer table, which said "course" on every row, is dropped; the processing-levels section embeds the data levels lens's figure in place of a one-line ladder; and the "Docs and notes" list keeps only the pages that are on this site.
Left as artifacts, so not listed: the knowledge base, the skill tree audit, meshax, the interpolation package, the filterax and vardax realignment, the numerical methods design doc, the operator curriculum's gap list, the maths curriculum notes, the notation guide, kernels to attention, Navier–Stokes nine ways, dimensionality reduction, the persistency point process, and the drafts the campaigns replaced.
:::
