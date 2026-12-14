---
title: "Earth system chemistry and biology: what reacts, how fast, and who does it"
subtitle: "GeoStack · course 16 of 16 · 14 December 2026"
short_title: "16 · Chemistry and biology"
description: "Every Earth-system tracer obeys ∂C/∂t + u·∇C = D∇²C + R(C). Physics for Earth scientists teaches every term but R; this course teaches R: first as chemistry (equilibrium, kinetics, photochemistry), then as biology (metabolism, populations), then both together as global cycles measured from space. Twenty-seven chapters in seven parts. The running example is the methane budget, from the microbes and rocks that make methane to the OH radical that destroys it, with an ocean route through the carbon chemistry and plankton of the Mediterranean marine heatwave."
label: "course-chemistry-biology"
date: "2026-12-14"
keywords: ["biogeochemistry", "atmospheric chemistry", "kinetics", "redox", "microbial methane", "ecosystems", "isotopes", "methane budget"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Every Earth-system tracer obeys ∂C/∂t + u·∇C = D∇²C + R(C). Physics for Earth scientists teaches every term but R; this course teaches R: first as chemistry (equilibrium, kinetics, photochemistry), then as biology (metabolism, populations), then both together as global cycles measured from space. Twenty-seven chapters in seven parts. The running example is the methane budget, from the microbes and rocks that make methane to the OH radical that destroys it, with an ocean route through the carbon chemistry and plankton of the Mediterranean marine heatwave.

+++

(course-chemistry-biology-why)=
## Why this course

Physics tells you where the river carries the dye; this course tells you why the dye fades, who is eating it, and who keeps pouring more in. In the transport equation every tracer shares, the reaction term $R(C)$ is where chemistry and biology live, and it is usually the term that decides the answer: methane's lifetime is set by OH chemistry, a wetland's emission by microbes, a bloom's size by nutrient uptake.

Chemistry and biology are not complicated physics. Each adds an organising principle that physics does not have: chemistry adds bonding, free energy and reaction networks; biology adds heritable information, homeostasis held far from equilibrium, and selection. Each also adds new state variables (concentrations and rates; biomass and populations) and new ways to fail. The course climbs that ladder once, keeping only what the Earth system needs.

(course-chemistry-biology-how)=
## How the course works

Every chapter adds to R(C)
: A law (free energy, rate laws, photolysis, metabolism, growth), the reduction that makes it usable (mass action, QSSA, Michaelis–Menten, box models), and a build step on the methane budget or the ocean route.

Two routes
: The **atmosphere route** follows methane end to end: source, sink, fingerprint, budget. The **ocean route** follows carbon, gas exchange and plankton in the [physics course](#course-physics)'s marine heatwave. Each card names its route: `both`, `atm` or `ocean`.

Builds on physics
: The four-layer loop is drawn in the [physics course](#course-physics-loop); this course works in layers 1 to 3 and hands layer 4 (inversion) on. Transport, thermodynamics and spectroscopy come from physics chapters 3, 12–14 and 23.

How it is assessed
: Each part ends in a one-page memo on the methane budget. The capstone closes a regional budget bottom-up and top-down.

(course-chemistry-biology-ladder)=
## The emergence ladder

Each rung keeps the physics below it, but swaps intractable microscopic detail for new state variables.

(fig-course-chemistry-biology-ladder)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Physics` {span .gs-lvl}`conservation and symmetry` {span .gs-q}`state: fields, particles, continua`
:::

<div class=r"gs-arrow"><span class=r"gs-arrow-label">+ many electrons + statistical ensembles</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Chemistry` {span .gs-lvl}`bonding, free energy, reaction networks` {span .gs-q}`state: concentrations and rates`
:::

<div class=r"gs-arrow"><span class=r"gs-arrow-label">+ heritable code + fuel burning + selection</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Biology` {span .gs-lvl}`information, homeostasis, evolution` {span .gs-q}`state: biomass and populations`
:::

<div class=r"gs-arrow"><span class=r"gs-arrow-label">+ planetary transport</span></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Earth system` {span .gs-lvl}`biogeochemical cycles` {span .gs-q}`state: reservoirs, fluxes, lifetimes, isotope ratios`
:::
::::

:::{div}
:class: gs-figcap
The emergence ladder, read top to bottom: each rung adds a principle and new state variables, and keeps the rungs above it.
:::
:::::

(course-chemistry-biology-loop)=
## The four-layer loop here

The loop is drawn in the [physics course](#course-physics-loop); in this course it reads as follows.

:::{table} The four-layer loop in chemistry and in biology.
:label: tbl-course-chemistry-biology-loop
| Layer | In chemistry | In biology |
| --- | --- | --- |
| 1 · Laws | free energy and chemical potential; transition-state theory | far-from-equilibrium thermodynamics; information flow; selection |
| 2 · Limits | Born–Oppenheimer ($m_e \ll m_N$); mass action ($N \to \infty$); QSSA; the Damköhler number | Michaelis–Menten and Monod; Hill functions; compartment and population models |
| 3 · Margins | thermodynamics against kinetics; lifetimes and feedbacks; runaway | growth against robustness; thermal tolerance; when $N$ is too small for ODEs |
| 4 · Build | handed on: top-down inversion (chapter 26) is the only layer-4 chapter | handed on to [modelling](#course-modelling) and [operators](#course-operators) |
:::

Here $m_e$ is the electron mass, $m_N$ a nuclear mass and $N$ the number of molecules or organisms.

(course-chemistry-biology-spine)=
## The maths spine, extended

The shared spine is drawn in the [physics course](#course-physics-spine). Chemistry and biology bring four tools to the centre.

:::{table} The maths tools chemistry and biology add to the spine.
:label: tbl-course-chemistry-biology-spine
| Tool | In chemistry | In biology | Maths for Earth Scientists | Maths box |
| --- | --- | --- | --- | --- |
| nullspaces, $\vect{w}^\top\mat{S} = 0$ and $\mat{S}\vect{v} = 0$ | the conserved quantities of a reaction network, from the left nullspace ($\vect{w}^\top\mat{S} = 0$) | steady-state metabolism (flux balance), from the right nullspace ($\mat{S}\vect{v} = 0$) | [11](#course-maths-m11) | linear programming, in [chapter 10](#course-chemistry-biology-ch10) |
| dynamical systems and bifurcations | autocatalysis, oscillating reactions, runaway | blooms, crashes, tipping points | [13](#course-maths-m13) | bifurcations, in [chapter 20](#course-chemistry-biology-ch20) |
| stochastic processes | rare barrier crossings | small populations and extinction | [15](#course-maths-m15) | the master equation and Gillespie, in [chapter 23](#course-chemistry-biology-ch23) |
| graphs and networks | reaction mechanisms | food webs and metabolic networks | [12](#course-maths-m12) | — |
:::

Here $\mat{S}$ is the stoichiometry matrix (species by reactions) and $\vect{v}$ the vector of reaction rates. Information theory and evolutionary game theory appear only in elective chapter 19.

(course-chemistry-biology-running-example)=
## The running example: the methane budget, from source to sink

Follow one molecule of methane. It was made either by microbes in the mud of a wetland, breathing carbon dioxide because every better electron acceptor was used up, or by heat and pressure in rock millions of years ago and released through a leaking valve in the Permian Basin. It escapes as a bubble or through a pipe, the wind mixes it into the air, and for about nine years it drifts around the planet until an OH radical, made fresh each day by sunlight, strips a hydrogen from it. Its carbon carries a fingerprint of where it was made: microbial methane is lighter in ¹³C than fossil methane. Multiply by the planet and you have the methane budget, which inventories estimate from the bottom up and satellites from the top down; the two do not yet agree.

The ocean route follows the [physics course](#course-physics)'s Mediterranean marine heatwave instead: carbon chemistry, gas exchange and the plankton bloom that the heat first starts and then kills.

:::{figure} ../images/course_chemistry_biology/scene.svg
:label: fig-course-chemistry-biology-scene
:alt: The methane budget in cross-section: a wetland with microbes and bubbles, an oil and gas facility with a plume, the wind carrying methane upward, OH radicals made by sunlight destroying it, an isotope fingerprint and a satellite measuring the column
:width: 100%

The running example, from source to sink.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The stages of the running example, and the chapters that serve each.
:label: tbl-course-chemistry-biology-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Source | Microbes in a wetland, or heat and pressure in rock, make methane | [6](#course-chemistry-biology-ch6), [15](#course-chemistry-biology-ch15), [16](#course-chemistry-biology-ch16), [17](#course-chemistry-biology-ch17) |
| 2 · Release | Bubbles, diffusion and leaks carry it out of soil, water or a pipe | [4](#course-chemistry-biology-ch4), [11](#course-chemistry-biology-ch11), [16](#course-chemistry-biology-ch16) |
| 3 · Air | Wind mixes it, and chemistry starts working on it | [11](#course-chemistry-biology-ch11), [12](#course-chemistry-biology-ch12) |
| 4 · Sink | OH radicals destroy most of it within about a decade | [8](#course-chemistry-biology-ch8), [9](#course-chemistry-biology-ch9), [12](#course-chemistry-biology-ch12), [13](#course-chemistry-biology-ch13) |
| 5 · Fingerprint | Isotopes and ethane say which kind of source it came from | [2](#course-chemistry-biology-ch2), [25](#course-chemistry-biology-ch25) |
| 6 · Budget | Bottom-up inventories meet top-down atmospheric inversions | [0](#course-chemistry-biology-ch0), [10](#course-chemistry-biology-ch10), [24](#course-chemistry-biology-ch24), [26](#course-chemistry-biology-ch26), [capstone](#course-chemistry-biology-capstone) |
:::

Running-example data: [NOAA GML](https://gml.noaa.gov/ccgg/trends_ch4/) methane and its δ¹³C; the [Global Carbon Project methane budget](https://www.globalcarbonproject.org/methanebudget/); [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes; [TROPOMI](https://sentinels.copernicus.eu/) columns; [Copernicus Marine](https://marine.copernicus.eu/) biogeochemistry for the ocean route.

(course-chemistry-biology-contents)=
## Twenty-seven chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-chemistry-biology-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-chemistry-biology-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Question first</span><span class="gs-co-lshort">what reacts, how fast, who does it, and how sure we need to be</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-chemistry-biology-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">The emergence ladder</span><span class="gs-co-lshort">new state variables at each rung, and what each one hides</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-chemistry-biology-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Bonds in one chapter</span><span class="gs-co-lshort">Born–Oppenheimer, potential energy surfaces, why molecules have shapes and absorb light</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-chemistry-biology-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Free energy and chemical potential</span><span class="gs-co-lshort">ΔG = ΔH − TΔS and equilibrium constants</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-chemistry-biology-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Gases and solutions</span><span class="gs-co-lshort">Henry's law, solubility, air–sea and soil–air exchange</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-chemistry-biology-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">The carbonate system</span><span class="gs-co-lshort">pH, alkalinity and ocean acidification</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-chemistry-biology-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">The redox ladder</span><span class="gs-co-lshort">O₂ → NO₃⁻ → SO₄²⁻ → CO₂: why methane is made last</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-chemistry-biology-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Mass action and rate laws</span><span class="gs-co-lshort">collisions become ODEs in the limit N → ∞</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-chemistry-biology-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Barriers</span><span class="gs-co-lshort">Arrhenius, transition-state theory, catalysts; thermodynamics against kinetics</span></span><span class="gs-co-lneeds">builds on 2, 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-chemistry-biology-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Fast and slow</span><span class="gs-co-lshort">QSSA, chemical families and stiffness</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-chemistry-biology-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Reaction networks</span><span class="gs-co-lshort">stoichiometry matrices, conserved quantities, Sv = 0</span></span><span class="gs-co-lneeds">builds on 7, 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-chemistry-biology-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">The reaction term</span><span class="gs-co-lshort">advection–diffusion–reaction, the Damköhler number and box models</span></span><span class="gs-co-lneeds">builds on 7, 10</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-chemistry-biology-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Photochemistry</span><span class="gs-co-lshort">photolysis, actinic flux, the ozone–OH engine</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-chemistry-biology-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Methane's lifetime</span><span class="gs-co-lshort">the OH sink, the methane–OH feedback, lifetime against perturbation time</span></span><span class="gs-co-lneeds">builds on 8, 12</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-chemistry-biology-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Aerosols and surfaces (elective)</span><span class="gs-co-lshort">heterogeneous chemistry, particles as reactors</span></span><span class="gs-co-lneeds">builds on 7, 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-chemistry-biology-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Metabolism as redox</span><span class="gs-co-lshort">ATP, and life as a dissipative engine</span></span><span class="gs-co-lneeds">builds on 3, 6</span></a>
<a class="gs-co-layer gs-co-int" href="#course-chemistry-biology-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Microbial methane</span><span class="gs-co-lshort">methanogens, methanotrophs and temperature sensitivity (Q₁₀)</span></span><span class="gs-co-lneeds">builds on 6, 8, 15</span></a>
<a class="gs-co-layer gs-co-int" href="#course-chemistry-biology-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Uptake kinetics</span><span class="gs-co-lshort">Michaelis–Menten and Monod, derived from QSSA</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-int" href="#course-chemistry-biology-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Binding and switches (elective)</span><span class="gs-co-lshort">dissociation constants, Hill functions and feedback motifs</span></span><span class="gs-co-lneeds">builds on 17</span></a>
<a class="gs-co-layer gs-co-int" href="#course-chemistry-biology-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Information and evolution (elective)</span><span class="gs-co-lshort">sequence → structure → function; the replicator equation</span></span><span class="gs-co-lneeds">builds on 1, 15</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-chemistry-biology-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Population dynamics</span><span class="gs-co-lshort">logistic growth, predator–prey and bifurcations</span></span><span class="gs-co-lneeds">builds on 17</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-chemistry-biology-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">NPZ models</span><span class="gs-co-lshort">blooms, light and nutrient limitation</span></span><span class="gs-co-lneeds">builds on 17, 20</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-chemistry-biology-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Heat and ecosystems (elective)</span><span class="gs-co-lshort">thermal tolerance, bloom collapse and mass mortality</span></span><span class="gs-co-lneeds">builds on 8, 20</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-chemistry-biology-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Small numbers (elective)</span><span class="gs-co-lshort">master equations, Gillespie and extinction risk</span></span><span class="gs-co-lneeds">builds on 7, 20</span></a>
<a class="gs-co-layer gs-co-par" href="#course-chemistry-biology-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Global cycles</span><span class="gs-co-lshort">carbon, nitrogen and methane as box models; residence time</span></span><span class="gs-co-lneeds">builds on 11, 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-chemistry-biology-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Isotopes</span><span class="gs-co-lshort">fractionation, δ notation, Keeling plots and source attribution</span></span><span class="gs-co-lneeds">builds on 8, 24</span></a>
<a class="gs-co-layer gs-co-par" href="#course-chemistry-biology-ch26"><span class="gs-co-n">26</span><span class="gs-co-lt"><span class="gs-co-lname">Top-down meets bottom-up</span><span class="gs-co-lshort">inverting the methane budget</span></span><span class="gs-co-lneeds">builds on 24, 25</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-chemistry-biology-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">Close a regional methane budget</span><span class="gs-co-lshort">bottom-up, top-down, and the isotope check</span></span><span class="gs-co-lneeds">builds on every part</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · What's new beyond physics</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Equilibrium: where things want to go</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Kinetics: how fast it gets there</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Atmospheric chemistry</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Life as chemistry</span></div>
<div><span class="gs-chip gs-co-sol"></span><span class="gs-who">Part VI · Populations and ecosystems</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VII · Cycles and fingerprints</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-chemistry-biology-chain)=
## The chain

The course follows a methane molecule from where it is made to where it is destroyed, and then multiplies it by a planet; each box is one part, with the chapters that teach it.

(fig-course-chemistry-biology-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`What's new beyond physics` {span .gs-lvl}`ch. 0–2` {span .gs-q}`the question, the ladder, and why molecules have shapes`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Equilibrium: where things want to go` {span .gs-lvl}`ch. 3–6` {span .gs-q}`free energy, partitioning, carbonate and the redox ladder`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Kinetics: how fast it gets there` {span .gs-lvl}`ch. 7–11` {span .gs-q}`rate laws, barriers, fast and slow, networks, and R(C) in the transport equation`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Atmospheric chemistry` {span .gs-lvl}`ch. 12–14` {span .gs-q}`sunlight makes OH, and OH sets methane's lifetime`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Life as chemistry` {span .gs-lvl}`ch. 15–19` {span .gs-q}`metabolism as redox; the microbes that make and eat methane`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-sol
{span .gs-name}`Populations and ecosystems` {span .gs-lvl}`ch. 20–23` {span .gs-q}`blooms, crashes and the heatwave's plankton`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Cycles and fingerprints` {span .gs-lvl}`ch. 24–26` {span .gs-q}`reservoirs, isotopes, and the budget from both ends`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then the budget is inverted, modelled and learned</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then inversion and learning` {span .gs-lvl}`operators · modelling · scientific ML` {span .gs-q}`top-down inversion; box and NPZ models as first models; learned closures for R(C)`
:::
::::

:::{div}
:class: gs-figcap
Each box is one part of the course, coloured as in the contents and labelled with its chapters.
The dashed box is where this course hands over.
:::
:::::

(course-chemistry-biology-how-to-read)=
## How to read a chapter

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves; below it, its cell in the module-by-layer grid, its route (`both`, `atm` or `ocean`), its pass and the traditional course it replaces.

Lead and plain words
: One paragraph on what the chapter is for, and the same idea without equations.

Law and limit
: The exact law (layer 1) and the reduction that makes it usable (layer 2); a margin (layer 3) where the chapter has one.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each reduction costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, maths, the other courses and scales
: Folded: the tools, where the topic stands in GeoStack today, the Maths for Earth Scientists modules it pulls in, the chapters of other courses it touches, and how it changes across scales.

Pitfall
: Where the reduction is used outside its regime.

Build and sketch
: The {term}`build step` on the methane budget or the ocean route, and its {term}`sketch`, folded.

(course-chemistry-biology-routes)=
## Routes

:::{table} The two routes through the course.
:label: tbl-course-chemistry-biology-routes
| Route | Takes | Leaves as electives |
| --- | --- | --- |
| atm | photochemistry, methane's lifetime, aerosols, microbial methane, isotopes, the inversion | the carbonate system, NPZ, heat and ecosystems |
| ocean | the carbonate system, NPZ, heat and ecosystems | aerosols; photochemistry, lifetime and isotopes stay core |
:::

(course-chemistry-biology-trad)=
## From a traditional course to our chapters

:::{table} From a traditional course to our chapters.
:label: tbl-course-chemistry-biology-trad
| Traditional course | Here | Free or standard resource |
| --- | --- | --- |
| Physical chemistry | [2](#course-chemistry-biology-ch2), [3](#course-chemistry-biology-ch3), [4](#course-chemistry-biology-ch4) | [MIT 5.60 Thermodynamics and Kinetics](https://ocw.mit.edu/courses/5-60-thermodynamics-kinetics-spring-2008/) |
| Aquatic chemistry and geochemistry | [5](#course-chemistry-biology-ch5), [6](#course-chemistry-biology-ch6) | [Emerson and Hedges, Chemical Oceanography and the Marine Carbon Cycle](https://www.cambridge.org/core/books/chemical-oceanography-and-the-marine-carbon-cycle/) |
| Chemical kinetics and reaction engineering | [7](#course-chemistry-biology-ch7)–[11](#course-chemistry-biology-ch11) | [MIT 10.37 Chemical and Biological Reaction Engineering](https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/) |
| Atmospheric chemistry | [12](#course-chemistry-biology-ch12), [13](#course-chemistry-biology-ch13), [14](#course-chemistry-biology-ch14) | [Jacob, Introduction to Atmospheric Chemistry (free)](https://acmg.seas.harvard.edu/education/introduction-atmospheric-chemistry) |
| Biochemistry and microbial ecology | [15](#course-chemistry-biology-ch15), [16](#course-chemistry-biology-ch16), [17](#course-chemistry-biology-ch17) | [MIT 7.05 General Biochemistry](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/) |
| Systems and evolutionary biology | [18](#course-chemistry-biology-ch18), [19](#course-chemistry-biology-ch19) | [Alon, An Introduction to Systems Biology](https://www.routledge.com/An-Introduction-to-Systems-Biology-Design-Principles-of-Biological-Circuits/Alon/p/book/9781439837177) |
| Mathematical biology and biological oceanography | [20](#course-chemistry-biology-ch20)–[23](#course-chemistry-biology-ch23) | [Murray, Mathematical Biology I](https://link.springer.com/book/10.1007/b98868) |
| Biogeochemistry and isotope geochemistry | [24](#course-chemistry-biology-ch24), [25](#course-chemistry-biology-ch25) | [Sarmiento and Gruber, Ocean Biogeochemical Dynamics](https://press.princeton.edu/books/hardcover/9780691017075/ocean-biogeochemical-dynamics) |
| Inverse modelling | [26](#course-chemistry-biology-ch26) | [Brasseur and Jacob, Modeling of Atmospheric Chemistry, ch. 11](https://www.cambridge.org/core/books/modeling-of-atmospheric-chemistry/) |
:::

Not covered on purpose: pharmaceutical synthesis, battery chemistry, synthetic gene circuits, neuroscience, pharmacokinetics and industrial separations. None of them touches a GeoStack application.

(course-chemistry-biology-pillars)=
## The pillars, checked

:::{table} The organising principles of chemistry and biology, and the chapters that teach them.
:label: tbl-course-chemistry-biology-pillars
| Pillar | Chapters | Note |
| --- | --- | --- |
| Bonding and molecular structure; Born–Oppenheimer | [2](#course-chemistry-biology-ch2) | only as far as spectroscopy and barriers need |
| Free energy and chemical potential | [3](#course-chemistry-biology-ch3)–[6](#course-chemistry-biology-ch6) | |
| Transition-state theory, catalysis, thermodynamics against kinetics, runaway | [8](#course-chemistry-biology-ch8), [13](#course-chemistry-biology-ch13) | |
| Mass action and QSSA | [7](#course-chemistry-biology-ch7), [9](#course-chemistry-biology-ch9), [17](#course-chemistry-biology-ch17) | QSSA reused to derive Michaelis–Menten |
| Reaction networks | [10](#course-chemistry-biology-ch10) | with flux balance as the biological case |
| Far-from-equilibrium life | [15](#course-chemistry-biology-ch15) | |
| Information and evolution | [19](#course-chemistry-biology-ch19) | elective |
| Binding, cooperativity, motifs | [18](#course-chemistry-biology-ch18) | elective |
| Compartment and population models | [20](#course-chemistry-biology-ch20)–[22](#course-chemistry-biology-ch22), [24](#course-chemistry-biology-ch24) | NPZ and box models instead of neurons and epidemics |
| Small-number breakdown | [23](#course-chemistry-biology-ch23) | elective: at geo scales $N$ is usually huge |
| Growth against robustness; thermal margins | [16](#course-chemistry-biology-ch16), [22](#course-chemistry-biology-ch22) | |
| Advection–diffusion–reaction | [11](#course-chemistry-biology-ch11) | the hinge of the course |
:::

(course-chemistry-biology-stack)=
## Where GeoStack meets this course

:::{table} Where GeoStack meets this course.
:label: tbl-course-chemistry-biology-stack
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| transport | **plumax, finitevolX** | [11](#course-chemistry-biology-ch11) | the reaction term and the Damköhler number that says when it matters |
| inversion | **vardax, filterax** | [26](#course-chemistry-biology-ch26) | the budget as a Bayesian inversion, with the inventory as prior |
| spectroscopy | **radtrax** | [2](#course-chemistry-biology-ch2), [25](#course-chemistry-biology-ch25) | why methane absorbs, and the isotope fingerprint |
| knowledge base | the barriers, uptake, isotopes, small-numbers, global-cycles and reaction-networks strategies | [8](#course-chemistry-biology-ch8), [10](#course-chemistry-biology-ch10), [17](#course-chemistry-biology-ch17), [23](#course-chemistry-biology-ch23)–[25](#course-chemistry-biology-ch25) | the reusable steps |
| No home yet | **chemistry solvers, carbonate system, NPZ, wetland emission models** | [5](#course-chemistry-biology-ch5), [9](#course-chemistry-biology-ch9), [16](#course-chemistry-biology-ch16), [21](#course-chemistry-biology-ch21) | biogeochemistry the stack does not carry |
:::

(course-chemistry-biology-code-conventions)=
## Code conventions

Each card's sketch is its build step on the methane budget or the ocean route: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, and the shape it produces. Values are illustrative, of the right size for today's methane budget and the Mediterranean; nothing has been run. The imports and constants are those of the [physics course](#course-physics-code-conventions).

(course-chemistry-biology-part-1)=
## Part I · What's new beyond physics

Why chemistry and biology need their own state variables: the question first, then the emergence ladder, then the one quantum result chemistry stands on.

**TL;DR.** Why chemistry and biology need their own state variables. The question comes first, then the emergence ladder, then the one quantum result chemistry stands on: nuclei are so much heavier than electrons that molecules have definite shapes and energy landscapes.

**ELI5.** Atoms are Lego bricks with sticky studs. Physics explains the stickiness. Chemistry is what you can build with it, and biology is the bricks building copies of themselves.

(course-chemistry-biology-ch0)=
### 0 · Question first

**Core** · what reacts, how fast, who does it, and how sure we need to be · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L1 · route both · pass 1`

The methane budget asks several questions with different needs: how much a basin emits (a total with an error bar), which kind of source dominates (an attribution), and why the global growth rate changed (a cause). Each needs a different part of $R(C)$ and a different tolerance; writing them down first decides which chapters matter for each.

:::{tip} In plain words
Before studying reactions, say what you want to know. How much methane? From where? Why is it rising? Each question needs different tools.
:::

Builds on
: nothing: start here

Law (layer 1)
: the global budget $dM/dt = E - M/\tau$, with burden $M$, emissions $E$ and lifetime $\tau$: three quantities, each a question

Limit (layer 2)
: in steady state $E = M/\tau$, so a known burden and lifetime give the total emission without counting a single source

Concepts
: the budget as the specification; bottom-up against top-down; attribution; tolerance set by the decision; which parts of $R(C)$ each question needs.

Trade-offs
: A global total is well constrained and says nothing about where; a facility estimate says where and adds up badly.

Geoscience
: The global burden is about 5 Gt CH₄ and the lifetime about 9 years, so emissions are about 550–600 Mt a year; the uncertainty in the split between sources is far larger than in the total.

ML
: A learned attribution model's question is a classification with costs: calling a wetland a leak is a different mistake from the reverse.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; the Global Carbon Project tables.

In GeoStack
: The methane campaign's phases; the modelling course's question-first chapter.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [13 · Dynamic Processes](#course-maths-m13)

Mathematical modelling
: [0 · Question first](#course-modelling-ch0); [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: A facility (kg h⁻¹), a basin (kt a year), the planet (Mt a year).
:::

:::{caution} Pitfall
Asking an attribution question with data that constrain only the total.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-0
:nonumber:
From the global burden and lifetime, compute the total emission and the growth rate an imbalance of 3 % gives.
::::

::::{solution} course-chemistry-biology-build-0
:class: dropdown
M is the global methane burden, τ its lifetime, E the emission; dM/dt = E − M / τ.

```python
# Shapes: scalars

# steady emission E = M / τ   [Tg yr⁻¹]
burden = 5.1e3
lifetime = 9.1
emission = burden / lifetime
# → ()

# growth from a 3 % imbalance: dM/dt = 0.03 E   [Tg yr⁻¹]
growth = 0.03 * emission
# → ()

# as a mixing-ratio trend, with 2.78 Tg per ppb   [ppb yr⁻¹]
trend = growth / 2.78
# → ()
```
::::

(course-chemistry-biology-ch1)=
### 1 · The emergence ladder

**Core** · new state variables at each rung, and what each one hides

{span .gs-co-meta}`cell Coupled · L1–L2 · route both · pass 1 · traditionally philosophy of science`

Moving from physics to chemistry to biology does not discard the laws below; it replaces microscopic degrees of freedom that cannot be tracked with new variables that can: concentrations and rates, then biomass and populations. Each replacement is a layer-2 reduction with its own switch, and each hides something that can come back (fluctuations at small numbers, structure inside a cell, evolution on long timescales).

:::{tip} In plain words
You do not need to follow every atom to understand a fire, or every molecule to understand a fish. Each level of science keeps track of bigger things, and only goes back down a level when it has to.
:::

Builds on
: [0 · Question first](#course-chemistry-biology-ch0)

Law (layer 1)
: the rungs: fields and particles → concentrations $C_i$ and rates $v_j$ → biomass $B$ and populations $N$ → reservoirs and fluxes

Limit (layer 2)
: each rung holds when its units are many and well mixed: $N \to \infty$ for concentrations; fast internal dynamics for biomass

Concepts
: emergence; coarse-grained state variables; what each rung hides; when to go back down; the Earth system as a fourth rung.

Trade-offs
: Higher rungs are cheaper and more predictive at their scale, and blind to the mechanisms below.

Geoscience
: A wetland emission model can track microbes, microbial functional groups, or just a temperature-dependent rate: three rungs, three costs, three failure modes.

ML
: Learned models at a high rung (a basin's emission from satellite data) cannot explain their predictions at a lower one.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper.

In GeoStack
: The lenses' processing levels do the same for data.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3)

Mathematical modelling
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9)

Operators
: [10 · Coarse-graining and closures](#course-operators-ch10)

Across scales
: A molecule, a cell, a population, the planet.
:::

:::{caution} Pitfall
Explaining a high-rung pattern by one low-rung mechanism without checking the rungs in between.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-1
:nonumber:
For the wetland, write the state variables of three models at three rungs and what each hides.
::::

::::{solution} course-chemistry-biology-build-1
:class: dropdown
Three models of one wetland's methane emission, from microbes to a bulk rate.

```python
# Shapes: three models

# state at each rung, and what it hides
rungs = {
    "model": ["microbial", "functional groups", "bulk rate"],
    "state": ["cells of each species", "methanogen and methanotroph biomass", "E(T, water table)"],
    "hides": ["nothing above molecules", "species, adaptation", "who does it, and lags"],
    "cost": ["high", "medium", "low"],
}
# → 3 rows
```
::::

(course-chemistry-biology-ch2)=
### 2 · Bonds in one chapter

**Core** · Born–Oppenheimer, potential energy surfaces, why molecules have shapes and absorb light · stages 5 · Fingerprint

{span .gs-co-meta}`cell Quantum · L2 · route both · pass 2 · traditionally physical chemistry`

Electrons are thousands of times lighter than nuclei, so they rearrange instantly as nuclei move: that separation (Born–Oppenheimer) gives every molecule a potential energy surface whose minima are its shapes, whose curvatures are its vibrations, and whose saddles are the barriers of its reactions. It is the one quantum result the rest of the course stands on.

:::{tip} In plain words
In a molecule the light electrons move so fast that the heavy atoms feel a smooth landscape. The valleys of that landscape are the molecule's shape; the passes between valleys are the reactions it can have.
:::

Builds on
: [1 · The emergence ladder](#course-chemistry-biology-ch1)

Law (layer 1)
: Born–Oppenheimer: the molecular wavefunction separates, $\Psi \approx \psi_{el}(\vect{r}; \vect{R})\chi(\vect{R})$, giving a potential energy surface $V(\vect{R})$ for nuclear positions $\vect{R}$

Limit (layer 2)
: valid when $m_e/m_N \ll 1$ (about $1/1836$ for hydrogen); fails where surfaces cross, in some photochemistry

Concepts
: the potential energy surface; minima as geometries; curvature as vibrational frequency; saddle points as transition states; why methane is a tetrahedron and absorbs at 3.3 and 7.7 µm (and in overtones at 2.3 µm).

Trade-offs
: A full surface is exact and only computable for small molecules; force fields approximate it for large ones.

Geoscience
: Methane's tetrahedral symmetry decides which vibrations absorb infrared light: the bands the [physics course](#course-physics-ch23) uses to see it from orbit.

ML
: Machine-learned interatomic potentials fit $V(\vect{R})$ from quantum calculations; they are now a mainstream chemistry tool.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; a 1D Morse potential in JAX.

In GeoStack
: Line positions enter through radtrax.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [11 · Systems and Vibrations](#course-maths-m11)

Physics for Earth scientists
: [22 · Quantum basics](#course-physics-ch22); [23 · Molecular spectroscopy](#course-physics-ch23)

Across scales
: Bond lengths (0.1 nm); vibrations (10 fs); reactions (barriers of tens to hundreds of kJ mol⁻¹).
:::

:::{caution} Pitfall
Reading a potential energy surface's minimum as the only shape a warm molecule has.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-2
:nonumber:
Find the equilibrium length and vibrational wavenumber of a C–H bond from a Morse potential, using autodiff for the curvature.
::::

::::{solution} course-chemistry-biology-build-2
:class: dropdown
The Morse potential V(r) = D_e (1 − exp(−a (r − r_e)))² with well depth D_e, width a and equilibrium r_e; the force constant is V″(r_e) and the wavenumber ν̃ = √(k/μ) / (2π c).

```python
# Shapes: scalars

# V(r) = D_e (1 − e^(−a (r − r_e)))²   [J]
def morse(r):
    return d_e * (1.0 - jnp.exp(-a_m * (r - r_e))) ** 2

# force constant k = V″(r_e), by autodiff   [N m⁻¹]
k_force = jax.grad(jax.grad(morse))(r_e)
# → ()

# wavenumber ν̃ = √(k / μ) / (2π c)   [cm⁻¹]
wavenumber = jnp.sqrt(k_force / mu_ch) / (2.0 * jnp.pi * c) / 100.0
# → ()
```
::::

(course-chemistry-biology-part-2)=
## Part II · Equilibrium: where things want to go

Free energy decides which way a reaction would go given forever; then gas–liquid partitioning, the carbonate system that sets ocean pH, and the redox ladder that explains when microbes make methane.

**TL;DR.** Free energy decides which way a reaction would go if given forever. This part covers gas–liquid partitioning (how methane and CO₂ move between air and water), the carbonate system that sets ocean pH, and the redox ladder. The ladder explains why microbes only make methane once every better electron acceptor is used up.

**ELI5.** Every reaction is a ball on a hillside, and equilibrium is the bottom of the valley. Microbes are hungry and always pick the steepest slope first. Methane is what they make when only the gentlest slope is left.

(course-chemistry-biology-ch3)=
### 3 · Free energy and chemical potential

**Core** · ΔG = ΔH − TΔS and equilibrium constants

{span .gs-co-meta}`cell Thermo · L1 · route both · pass 1 · traditionally chemical thermodynamics`

At fixed temperature and pressure, a reaction runs in the direction that lowers the Gibbs free energy; at equilibrium the free energy is at a minimum and the concentrations satisfy the equilibrium constant. Free energy combines the energy released (enthalpy) with the disorder gained (entropy), and the chemical potential is its share per molecule of each species.

:::{tip} In plain words
Reactions roll downhill in a quantity called free energy, which counts both the heat released and how much more mixed-up things become. At the bottom, things stop changing on average.
:::

Builds on
: [1 · The emergence ladder](#course-chemistry-biology-ch1)

Law (layer 1)
: $\Delta G = \Delta H - T\Delta S$; $\Delta G = \Delta G^\circ + RT\ln Q$; at equilibrium $\Delta G = 0$, so $K = e^{-\Delta G^\circ/(RT)}$; chemical potential $\mu_i = \mu_i^\circ + RT\ln a_i$

Limit (layer 2)
: ideal solutions and gases, $a_i \approx C_i/C^\circ$; activity coefficients for seawater's ionic strength

Concepts
: enthalpy and entropy; Gibbs free energy; the reaction quotient; equilibrium constants; van 't Hoff temperature dependence; chemical potential; activities.

Trade-offs
: Equilibrium says where, not when: methane and oxygen are far from equilibrium in air and stay so for years (chapter 8).

Geoscience
: Methane oxidation, $\mathrm{CH_4 + 2O_2 \to CO_2 + 2H_2O}$, has $\Delta G^\circ \approx -800$ kJ mol⁻¹: strongly favoured, and slow without OH.

ML
: Energy-based models and the softmax are the Boltzmann factor behind $K = e^{-\Delta G/RT}$.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Thermodynamic tables; JAX for van 't Hoff.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [6 · Rates of Change](#course-maths-m6)

Physics for Earth scientists
: [12 · The laws of thermodynamics](#course-physics-ch12); [14 · Boltzmann and ensembles](#course-physics-ch14)

Across scales
: A reaction in a beaker, a lake, the ocean.
:::

:::{caution} Pitfall
Reading a negative $\Delta G$ as a statement about speed.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-3
:nonumber:
Compute the equilibrium constant of methane oxidation at 288 K, and the free energy available to a methanotroph at typical concentrations.
::::

::::{solution} course-chemistry-biology-build-3
:class: dropdown
ΔG° is the standard free energy of the reaction, R the gas constant, T the temperature, Q the reaction quotient from activities of CH₄, O₂ and CO₂ (water at unit activity).

```python
# Shapes: scalars

# K = exp(−ΔG° / R T)   [–]  (as log₁₀ to stay finite)
log10_k = -dg_standard / (8.314 * 288.0) / jnp.log(10.0)
# → ()

# ΔG = ΔG° + R T ln Q,  Q = a_CO2 / (a_CH4 a_O2²)   [J mol⁻¹]
q_ratio = a_co2 / (a_ch4 * a_o2**2)
dg = dg_standard + 8.314 * 288.0 * jnp.log(q_ratio)
# → ()
```
::::

(course-chemistry-biology-ch4)=
### 4 · Gases and solutions

**Core** · Henry's law, solubility, air–sea and soil–air exchange · stages 2 · Release

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally physical chemistry`

A dissolved gas is in equilibrium with the air above it when its concentration equals Henry's constant times its partial pressure; away from equilibrium, it crosses the interface at a rate set by a transfer velocity. Methane is poorly soluble, so it leaves water easily; CO₂ reacts with water (chapter 5), so the ocean holds far more of it.

:::{tip} In plain words
Fizzy drinks hold gas under pressure and lose it when opened. Water and air swap gases until they are in balance, faster when it is windy and slower when it is calm.
:::

Builds on
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3)

Law (layer 1)
: Henry's law $C_{aq} = K_H p$; flux $F = k_w(C_{aq} - K_H p_{air})$ with transfer velocity $k_w$

Limit (layer 2)
: $k_w$ from wind speed, $k_w \approx 0.25U^2(Sc/660)^{-1/2}$ cm h⁻¹; Henry's constant falls with temperature (van 't Hoff)

Concepts
: partial pressure; Henry's law and its temperature dependence; solubility of CH₄, CO₂ and O₂; transfer velocity and the Schmidt number; bubbles and ebullition; soil–air diffusion.

Trade-offs
: Wind-based transfer velocities are simple and scatter by a factor of two in low winds, where much of the heatwave sat.

Geoscience
: In the heatwave, warmer water held less gas: the Mediterranean outgassed CO₂ while it warmed. In a wetland, methane mostly leaves as bubbles, because it is too insoluble to diffuse out fast.

ML
: Learned air–sea CO₂ flux maps fill gaps between ship tracks; they inherit the uncertainty of $k_w$.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Henry's constants from Sander's compilation; JAX.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [6 · Rates of Change](#course-maths-m6)

Physics for Earth scientists
: [13 · Moist thermodynamics](#course-physics-ch13); [15 · Transport from kinetics](#course-physics-ch15); [29 · Air–sea coupling](#course-physics-ch29)

Physical systems engineering
: [7 · Heat and mass transfer](#course-physical-engineering-ch7)

Across scales
: A bubble (mm), the ocean's skin (µm to mm), a basin.
:::

:::{caution} Pitfall
Using Henry's constant at 25 °C for a 28 °C sea without the temperature correction.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-4
:nonumber:
Compute the equilibrium CH₄ and CO₂ concentrations in Mediterranean water before and during the heatwave, and the CO₂ flux the warming drove.
::::

::::{solution} course-chemistry-biology-build-4
:class: dropdown
K_H(T) = K_H° exp(d (1/T − 1/298.15)) for each gas with reference K_H° and van 't Hoff coefficient d; p the partial pressures; k_w the transfer velocity.

```python
# Shapes: two temperatures; two gases

# K_H(T) = K_H° exp(d (1/T − 1/298.15))   [mol m⁻³ Pa⁻¹]
temps = jnp.array([297.0, 301.0])
k_h = einx.multiply("g, g t -> g t", k_h_ref, jnp.exp(einx.multiply("g, t -> g t", d_vth, 1.0 / temps - 1.0 / 298.15)))
# → (2, 2)

# equilibrium concentration C = K_H p   [mol m⁻³]
c_eq = einx.multiply("g t, g -> g t", k_h, p_partial)
# → (2, 2)

# CO₂ flux F = k_w (C_aq − K_H p_air) at the warmer temperature   [mol m⁻² s⁻¹]
flux = k_w * (c_co2_water - c_eq[1, 1])
# → ()
```
::::

(course-chemistry-biology-ch5)=
### 5 · The carbonate system

**Core** · pH, alkalinity and ocean acidification

{span .gs-co-meta}`cell Thermo · L2 · route ocean · pass 1 · traditionally aquatic chemistry`

Dissolved CO₂ reacts with water to make carbonic acid, bicarbonate and carbonate; two equilibria and two conserved quantities (dissolved inorganic carbon and alkalinity) fix the rest, including pH. That is why the ocean holds fifty times the atmosphere's carbon, and why adding CO₂ makes it more acidic.

:::{tip} In plain words
Carbon dioxide in seawater does not just dissolve; it turns into other forms that the sea can hold in large amounts. Adding more makes the sea slightly more acidic.
:::

Builds on
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3); [4 · Gases and solutions](#course-chemistry-biology-ch4)

Law (layer 1)
: $\mathrm{CO_2 + H_2O \rightleftharpoons HCO_3^- + H^+}$ ($K_1$); $\mathrm{HCO_3^- \rightleftharpoons CO_3^{2-} + H^+}$ ($K_2$); $DIC = [\mathrm{CO_2}] + [\mathrm{HCO_3^-}] + [\mathrm{CO_3^{2-}}]$; $TA \approx [\mathrm{HCO_3^-}] + 2[\mathrm{CO_3^{2-}}]$

Limit (layer 2)
: at seawater pH (about 8.1) bicarbonate dominates; the Revelle factor $R = (\Delta p\mathrm{CO_2}/p\mathrm{CO_2})/(\Delta DIC/DIC) \approx 10$ says the ocean's CO₂ uptake capacity

Concepts
: carbonic acid equilibria; DIC and total alkalinity as conserved quantities; pH; the Revelle factor; calcium carbonate saturation; ocean acidification.

Trade-offs
: Two measured quantities fix the system; which two (pH, DIC, TA, pCO₂) changes the error of the rest.

Geoscience
: The Mediterranean's high alkalinity buffers it; warming during the heatwave raised surface pCO₂, reversing the sea's usual summer uptake.

ML
: Learned regressions from temperature, salinity and location to TA are standard and fail where rivers change the alkalinity.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: PyCO2SYS.

In GeoStack
: No home yet; candidate for the ocean campaign's biogeochemistry.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [11 · Systems and Vibrations](#course-maths-m11)

Elsewhere in this course
: [4 · Gases and solutions](#course-chemistry-biology-ch4)

Scientific ML
: [7 · Model families](#course-scientific-ml-ch7)

Across scales
: A sample bottle; the mixed layer; the deep ocean over centuries.
:::

:::{caution} Pitfall
Solving the system with constants for the wrong temperature or pressure scale.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-5
:nonumber:
Solve the carbonate system for pH from DIC and alkalinity at the heatwave's surface temperature.
::::

::::{solution} course-chemistry-biology-build-5
:class: dropdown
Given DIC and TA, solve TA = DIC (K₁ h + 2 K₁ K₂) / (h² + K₁ h + K₁ K₂) for h = [H⁺] by bisection on log h; K₁ and K₂ at the in-situ temperature.

```python
# Shapes: scalars; bisection on log₁₀ h

# TA(h) = DIC (K₁ h + 2 K₁ K₂) / (h² + K₁ h + K₁ K₂)   [mol kg⁻¹]
def alkalinity(log_h):
    h_ion = 10.0**log_h
    return dic * (k1 * h_ion + 2.0 * k1 * k2) / (h_ion**2 + k1 * h_ion + k1 * k2)

# bisection: TA falls as h rises
low, high = -9.0, -7.0
for _ in range(40):
    mid = 0.5 * (low + high)
    too_much = alkalinity(mid) > ta
    low = jnp.where(too_much, mid, low)
    high = jnp.where(too_much, high, mid)

# pH = −log₁₀ h   [–]
ph = -0.5 * (low + high)
# → ()
```
::::

(course-chemistry-biology-ch6)=
### 6 · The redox ladder

**Core** · O₂ → NO₃⁻ → SO₄²⁻ → CO₂: why methane is made last · stages 1 · Source

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally geochemistry`

Microbes oxidise organic matter by passing electrons to an acceptor, and they use the acceptor that yields the most energy first: oxygen, then nitrate, manganese and iron oxides, sulfate, and finally carbon dioxide itself, which gives methane. The ladder explains why methane is made in waterlogged soils and deep sediments, and why sulfate in seawater keeps most marine sediments from emitting it.

:::{tip} In plain words
Microbes eat by moving electrons, and they always pick the most rewarding way first. Only when every better option is used up do some of them make methane, which is why it comes from soggy, airless places.
:::

Builds on
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3)

Law (layer 1)
: free energy per electron for each acceptor, from chapter 3: $\Delta G = -nF\Delta E$ with $n$ electrons, Faraday's constant $F$ and redox potential difference $\Delta E$

Limit (layer 2)
: acceptors are used in order of $\Delta G$ when each is plentiful; methanogenesis takes over once sulfate falls to a fraction of a millimolar

Concepts
: oxidation and reduction; electron donors and acceptors; redox potential; the energy yield of each acceptor; the redox ladder in soils and sediments; why marine sediments rarely emit methane.

Trade-offs
: The ladder is sharp in a model and blurred in real soil, where micro-sites of different redox sit centimetres apart.

Geoscience
: A wetland's water table sets the depth below which oxygen is gone; methane is made below it and partly eaten by methanotrophs above it on the way out (chapter 16).

ML
: Learned wetland-emission models use water-table depth as their strongest predictor, the ladder's control variable.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Redox tables.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [3 · Modeling Earth's Scales](#course-maths-m3)

Elsewhere in this course
: [15 · Metabolism as redox](#course-chemistry-biology-ch15); [16 · Microbial methane](#course-chemistry-biology-ch16)

Across scales
: A soil pore (mm), a sediment core (m), a wetland (km).
:::

:::{caution} Pitfall
Predicting methane from temperature alone where the water table, not the temperature, decides whether oxygen is present.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-6
:nonumber:
Rank the acceptors by free energy per electron and find where methanogenesis sits.
::::

::::{solution} course-chemistry-biology-build-6
:class: dropdown
ΔG per electron for each acceptor oxidising organic carbon at pH 7, from tabulated half-reactions; the ladder is the sort from most to least negative.

```python
# Shapes: five acceptors

# ΔG per electron at pH 7   [kJ per mol e⁻]
acceptors = ["O2", "NO3-", "Fe(III)", "SO4^2-", "CO2"]
dg_per_e = jnp.array([-119.0, -113.0, -27.0, -26.0, -23.0])
# → (5,)

# the ladder: most energy first
order = jnp.argsort(dg_per_e)
# → (5,)
```
::::

(course-chemistry-biology-part-3)=
## Part III · Kinetics: how fast it gets there

Equilibrium says where, kinetics says when: rate laws from collisions, the barrier that keeps favourable reactions frozen, timescale separation, networks as matrices, and the reaction term put back into transport.

**TL;DR.** Equilibrium says where, kinetics says when. This part covers rate laws from counting collisions, the Arrhenius barrier that keeps favourable reactions frozen, and timescale separation (QSSA, stiffness). It builds reaction networks as matrices and ends by putting R(C) into the transport equation, where the Damköhler number (reaction speed against transport speed) decides which wins.

**ELI5.** A ball can sit behind a little bump for ages even though the valley is right there. Kinetics is the study of bumps. Catalysts are tunnels through them.

(course-chemistry-biology-ch7)=
### 7 · Mass action and rate laws

**Core** · collisions become ODEs in the limit N → ∞

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally chemical kinetics`

When molecules are many and well mixed, the rate of a reaction is proportional to the product of the reactants' concentrations: mass action. A network of reactions becomes a system of ODEs, one per species. First-order loss gives exponential decay and a lifetime; second-order reactions make the lifetime depend on the partner's concentration.

:::{tip} In plain words
The more of each ingredient there is, the more often they bump into each other, and the faster they react. Writing that down turns chemistry into a set of simple rate equations.
:::

Builds on
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3)

Law (layer 1)
: for $A + B \to C$, rate $v = k[A][B]$; first order $d[A]/dt = -k[A]$ gives $[A] = [A]_0e^{-kt}$ and lifetime $\tau = 1/k$

Limit (layer 2)
: mass action holds for $N \to \infty$ in a well-mixed volume; pseudo-first order when one partner is fixed, $k' = k[B]$

Concepts
: reaction order; rate constants and their units; elementary reactions; mass action; pseudo-first-order rates; lifetimes and half-lives; the ODE system of a network.

Trade-offs
: Mass action is exact for elementary steps in a well-mixed gas and only empirical for overall reactions.

Geoscience
: Methane's loss to OH is second order, $k[\mathrm{OH}][\mathrm{CH_4}]$; since OH is set by sunlight, it is pseudo-first order with a lifetime of about nine years.

ML
: Chemical reaction networks are a classic test case for learned ODE solvers, because they are stiff (chapter 9).

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax.

In GeoStack
: Numerical-methods chapter 20 for the solvers.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Physics for Earth scientists
: [15 · Transport from kinetics](#course-physics-ch15)

Across scales
: Radicals that live microseconds; methane that lives a decade.
:::

:::{caution} Pitfall
Using an overall rate law outside the conditions it was fitted for.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-7
:nonumber:
Compute methane's lifetime against OH from the rate constant and a mean OH concentration.
::::

::::{solution} course-chemistry-biology-build-7
:class: dropdown
k(T) is the CH₄ + OH rate constant, k = 2.45e-12 exp(−1775 / T) cm³ s⁻¹; [OH] the mean concentration in molecules cm⁻³; τ = 1 / (k [OH]).

```python
# Shapes: scalars

# k(T) = 2.45e-12 exp(−1775 / T)   [cm³ molecule⁻¹ s⁻¹]
k_oh = 2.45e-12 * jnp.exp(-1775.0 / 272.0)
# → ()

# pseudo-first-order rate k′ = k [OH]   [s⁻¹]
k_prime = k_oh * 1.0e6
# → ()

# lifetime τ = 1 / k′   [yr]
lifetime = 1.0 / k_prime / (365.25 * 86400.0)
# → ()
```
::::

(course-chemistry-biology-ch8)=
### 8 · Barriers

**Core** · Arrhenius, transition-state theory, catalysts; thermodynamics against kinetics · stages 4 · Sink

{span .gs-co-meta}`cell Thermo · L1–L3 · route both · pass 1 · traditionally chemical kinetics`

A reaction passes over an energy barrier, the saddle of chapter 2's surface; the fraction of collisions with enough energy is a Boltzmann factor, so rates rise steeply with temperature (Arrhenius). Transition-state theory gives the prefactor. Catalysts lower the barrier without changing the free energy, which is why a strongly favoured reaction can sit frozen until something opens a tunnel. When heat released speeds the reaction faster than it is removed, the result is runaway.

:::{tip} In plain words
Even reactions that want to happen need a push over a hump first. Heat gives that push, so warm things react faster. A catalyst digs a shortcut under the hump.
:::

Builds on
: [2 · Bonds in one chapter](#course-chemistry-biology-ch2); [7 · Mass action and rate laws](#course-chemistry-biology-ch7)

Law (layer 1)
: Arrhenius $k = Ae^{-E_a/(RT)}$; transition-state theory $k = \frac{k_BT}{h}e^{-\Delta G^\ddagger/(RT)}$

Limit (layer 2)
: a reaction is frozen on timescale $t$ when $kt \ll 1$ even with $\Delta G \ll 0$; runaway when heat release grows faster with $T$ than heat loss, $\partial(\dot{q}_{rxn})/\partial T > \partial(\dot{q}_{loss})/\partial T$

Concepts
: activation energy; the Arrhenius law; transition-state theory; catalysis; thermodynamic against kinetic control; thermal runaway as a margin.

Trade-offs
: An Arrhenius fit over a narrow range extrapolates badly; two pathways with different barriers can swap dominance with temperature.

Geoscience
: Methane and oxygen sit together in air for years despite $\Delta G \approx -800$ kJ mol⁻¹, because the direct reaction's barrier is huge; OH is the catalyst-like radical that opens the path.

ML
: Temperature sensitivity is the first thing a learned process model must get right to extrapolate to a warmer climate.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Arrhenius fits in JAX.

In GeoStack
: The kb's barriers strategy.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [6 · Rates of Change](#course-maths-m6)

Physics for Earth scientists
: [14 · Boltzmann and ensembles](#course-physics-ch14)

Elsewhere in this course
: [16 · Microbial methane](#course-chemistry-biology-ch16)

Across scales
: Combustion (ms), atmospheric chemistry (seconds to years), rock weathering (millennia).
:::

:::{caution} Pitfall
Reading a large negative ΔG as a prediction that the reaction happens.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-8
:nonumber:
Compare the rate of CH₄ + OH at the surface and at the cold tropopause, and the rate of direct CH₄ + O₂ at room temperature.
::::

::::{solution} course-chemistry-biology-build-8
:class: dropdown
A and E_a are the Arrhenius parameters; the CH₄ + OH reaction has E_a / R = 1775 K; the direct reaction with O₂ has E_a of a few hundred kJ mol⁻¹.

```python
# Shapes: two temperatures

# k = A exp(−E_a / R T) for CH₄ + OH   [cm³ molecule⁻¹ s⁻¹]
temps = jnp.array([288.0, 210.0])
k_oh = 2.45e-12 * jnp.exp(-1775.0 / temps)
# → (2,)

# ratio surface / tropopause   [–]
ratio = k_oh[0] / k_oh[1]
# → ()

# direct CH₄ + O₂ at 298 K, E_a ≈ 240 kJ mol⁻¹: Boltzmann factor   [–]
frozen = jnp.exp(-240.0e3 / (8.314 * 298.0))
# → ()
```
::::

(course-chemistry-biology-ch9)=
### 9 · Fast and slow

**Core** · QSSA, chemical families and stiffness · stages 4 · Sink

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally chemical kinetics`

Real networks mix lifetimes from microseconds to decades. A species that is made and destroyed fast can be set to its steady state at every moment (the quasi-steady-state approximation), which turns its ODE into an algebraic equation; species that exchange quickly can be lumped into families. What is left is still stiff, and needs implicit solvers.

:::{tip} In plain words
Some chemicals appear and vanish in a blink, others hang around for years. Treat the quick ones as always in balance, follow only the slow ones, and the problem becomes much easier.
:::

Builds on
: [7 · Mass action and rate laws](#course-chemistry-biology-ch7)

Law (layer 1)
: for a fast intermediate $X$, $d[X]/dt = P - L[X]$ with lifetime $1/L$ much shorter than the others: QSSA sets $[X] = P/L$

Limit (layer 2)
: QSSA holds when $1/L$ is much shorter than the timescale of $P$ and $L$; stiffness ratio = slowest / fastest lifetime

Concepts
: timescale separation; quasi-steady state; families (NOx, Ox); stiffness; implicit and Rosenbrock solvers; the slow manifold.

Trade-offs
: QSSA removes the fast scales and with them any transient the fast species carry.

Geoscience
: OH lives about a second; its concentration is in steady state with sunlight, ozone and water vapour, which is why it can be computed from those and not followed in time.

ML
: Learned chemistry solvers that predict only slow species and compute fast ones by QSSA are more stable than ones that predict everything.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax with Kvaerno solvers.

In GeoStack
: Numerical-methods chapter 21 for splitting and multirate.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20); [21 · Splitting, multirate and semi-Lagrangian](#course-numerical-methods-ch21)

Operators
: [11 · Reduced-order operators](#course-operators-ch11)

Across scales
: Microseconds (radicals), hours (ozone), years (methane).
:::

:::{caution} Pitfall
Applying QSSA to a species whose lifetime is not short compared with the forcing (OH at sunrise).
:::

::::{exercise} Build
:label: course-chemistry-biology-build-9
:nonumber:
Compute OH by QSSA from its production and loss, and the stiffness ratio of a three-species network.
::::

::::{solution} course-chemistry-biology-build-9
:class: dropdown
P_OH = 2 J_O1D [O₃] f(H₂O) is OH production from ozone photolysis; L_OH = k_CO [CO] + k_CH4 [CH₄] its loss rate; QSSA gives [OH] = P / L.

```python
# Shapes: scalars; three lifetimes

# QSSA: [OH] = P_OH / L_OH   [molecules cm⁻³]
loss = k_co * conc_co + k_ch4 * conc_ch4
oh = p_oh / loss
# → ()

# stiffness ratio = slowest / fastest lifetime   [–]
lifetimes = jnp.array([1.0, 3.0e6, 2.8e8])
stiffness = jnp.max(lifetimes) / jnp.min(lifetimes)
# → ()
```
::::

(course-chemistry-biology-ch10)=
### 10 · Reaction networks

**Core** · stoichiometry matrices, conserved quantities, Sv = 0 · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L2 · route both · pass 2 · traditionally systems chemistry`

Write a network as a stoichiometry matrix, species by reactions, and its dynamics become $d\vect{c}/dt = \mat{S}\vect{v}(\vect{c})$. The left nullspace of $\mat{S}$ gives the conserved quantities (atoms, charge); the right nullspace gives the steady states, $\mat{S}\vect{v} = 0$. In biology the same algebra, with linear programming on top, is flux balance analysis.

:::{tip} In plain words
Write down which chemicals each reaction uses and makes as a table. Simple maths on that table tells you what is never lost (like carbon atoms) and which mixes of reactions can keep everything balanced.
:::

Builds on
: [7 · Mass action and rate laws](#course-chemistry-biology-ch7); [9 · Fast and slow](#course-chemistry-biology-ch9)

Law (layer 1)
: $d\vect{c}/dt = \mat{S}\vect{v}(\vect{c})$; conserved $\vect{w}^\top\vect{c}$ for every $\vect{w}$ with $\vect{w}^\top\mat{S} = 0$; steady states satisfy $\mat{S}\vect{v} = 0$

Limit (layer 2)
: flux balance: maximise an objective $\vect{f}^\top\vect{v}$ subject to $\mat{S}\vect{v} = 0$ and bounds on $\vect{v}$ (linear programming, maths box)

Concepts
: stoichiometry matrices; conservation laws from the left nullspace; steady states from the right nullspace; network graphs; flux balance analysis; linear programming.

Trade-offs
: Stoichiometry alone gives what is possible, not what happens; rates are needed for that.

Geoscience
: The methane oxidation chain, CH₄ → CH₃O₂ → HCHO → CO → CO₂, conserves carbon atoms: the left nullspace says so, and the budget can be checked against it.

ML
: Graph networks on reaction graphs predict rates; they should respect the conservation laws the nullspace gives.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: jnp.linalg.svd for nullspaces; an LP solver.

In GeoStack
: The kb's reaction-networks strategy; maths module 11.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [12 · Networks, Grids and Meshes](#course-maths-m12)

Algorithms
: [7 · Graphs and networks](#course-algorithms-ch7); [17 · Hard problems](#course-algorithms-ch17)

Operators
: [1 · Linear structure](#course-operators-ch1)

Across scales
: A few reactions in the methane chain; thousands in a chemistry model; a cell's metabolism.
:::

:::{caution} Pitfall
Missing a conservation law and letting a solver drift away from it.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-10
:nonumber:
Build the stoichiometry matrix of the methane oxidation chain and find its conserved quantity.
::::

::::{solution} course-chemistry-biology-build-10
:class: dropdown
Species CH₄, CH₃O₂, HCHO, CO, CO₂ and four reactions turning each into the next; the left nullspace of S is the set of weights that no reaction changes.

```python
# Shapes: 5 species × 4 reactions

# S[i, j] = net molecules of species i made by reaction j   [–]
stoich = jnp.array([
    [-1, 0, 0, 0],
    [1, -1, 0, 0],
    [0, 1, -1, 0],
    [0, 0, 1, -1],
    [0, 0, 0, 1],
], dtype=jnp.float32)
# → (5, 4)

# left nullspace: w with wᵀ S = 0, from the SVD of Sᵀ   [–]
_, sing, vt = jnp.linalg.svd(stoich.T)
conserved = vt[-1] / vt[-1, 0]
# → (5,)  all ones: carbon atoms
```
::::

(course-chemistry-biology-ch11)=
### 11 · The reaction term

**Core** · advection–diffusion–reaction, the Damköhler number and box models · stages 2 · Release, 3 · Air

{span .gs-co-meta}`cell Flow · L2 · route both · pass 1 · traditionally chemical reaction engineering`

Put $R(C)$ back into the transport equation and every earlier chapter becomes a term in one PDE. The Damköhler number compares reaction speed with transport speed: when it is small, the tracer is spread before it reacts and transport alone sets its pattern; when it is large, it reacts where it is made. Integrated over a volume, the equation becomes a box model, the chemist's well-mixed reactor.

:::{tip} In plain words
Gas is blown about and mixed while it reacts. Whether the blowing or the reacting matters more depends on which is faster. Average over a big box and you get one simple equation for the whole box.
:::

Builds on
: [7 · Mass action and rate laws](#course-chemistry-biology-ch7); [10 · Reaction networks](#course-chemistry-biology-ch10)

Law (layer 1)
: $\partial_tC + \vect{u}\cdot\nabla C = D\nabla^2C + R(C)$; integrated over a box of volume $V$: $V\dot{C} = F(C_{in} - C) + VR(C) + E$

Limit (layer 2)
: $Da = \tau_{transport}/\tau_{reaction}$: $Da \ll 1$ passive tracer; $Da \gg 1$ reacts at its source; a box is well mixed when its mixing time is short against its residence time

Concepts
: the advection–diffusion–reaction equation; the Damköhler number; operator splitting; continuous stirred and plug-flow reactors; box models; residence time.

Trade-offs
: A box gives one number cheaply and hides every gradient inside it.

Geoscience
: Methane in a Permian plume has $Da \approx 10^{-5}$ over the hours it takes to leave the basin: chemistry plays no part in the plume, and the plume model of the [maths course](#course-maths) is pure transport. Globally, over a decade, $Da \sim 1$ and chemistry sets the burden.

ML
: Learned closures for $R(C)$ are trained offline and coupled to transport; the coupling, not the closure, is where they usually fail.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: finitevolX for transport; diffrax for the reaction step; Strang splitting.

In GeoStack
: plumax solves the transport-only case; [physics chapter 3](#course-physics-ch3) the template.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [14 · Heat and Diffusion](#course-maths-m14)

Physics for Earth scientists
: [3 · The conservation template](#course-physics-ch3)

Numerical methods
: [21 · Splitting, multirate and semi-Lagrangian](#course-numerical-methods-ch21)

Operators
: [9 · Composition, splitting and coupling](#course-operators-ch9)

Physical systems engineering
: [11 · Reaction and transport (pointer)](#course-physical-engineering-ch11)

Across scales
: A plume (hours, $Da \ll 1$), a basin (days), the planet (a decade, $Da \sim 1$).
:::

:::{caution} Pitfall
Adding chemistry to a plume model where it cannot matter, or leaving it out of a global one where it decides everything.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-11
:nonumber:
Compute the Damköhler number of methane for a plume, a basin and the globe, and step a one-box global model forward ten years.
::::

::::{solution} course-chemistry-biology-build-11
:class: dropdown
τ_tr is each scale's transport time, τ_chem = 9 years the chemical lifetime; the global box has burden M, emission E and loss M / τ_chem.

```python
# Shapes: three scales; N_t years

# Da = τ_transport / τ_chemistry   [–]
tau_transport = jnp.array([3.0 / 8766.0, 5.0 / 365.25, 9.0])
damkohler = tau_transport / 9.1
# → (3,)

# global box dM/dt = E − M / τ, forward Euler one year at a time   [Tg]
def step(burden, emission):
    burden_new = burden + emission - burden / 9.1
    return burden_new, burden_new

_, path = jax.lax.scan(step, 5100.0, emissions)
# → (N_t,)
```
::::

(course-chemistry-biology-part-4)=
## Part IV · Atmospheric chemistry

Sunlight splits molecules and creates OH, the atmosphere's detergent; OH destroys most methane, and methane uses up OH, so its lifetime depends on itself.

**TL;DR.** Sunlight splits molecules and creates OH, the atmosphere's detergent. OH destroys most methane, so methane's lifetime is set by OH. There is a feedback: more methane uses up OH, which lengthens methane's own lifetime, so the time a pulse of methane takes to decay is not the same as methane's average lifetime.

**ELI5.** The sky has a cleaning crew (OH) made fresh every day by sunlight. Methane is one of the messes it cleans. Make more mess and the crew is spread thinner, so every mess sticks around longer.

(course-chemistry-biology-ch12)=
### 12 · Photochemistry

**Core** · photolysis, actinic flux, the ozone–OH engine · stages 3 · Air, 4 · Sink

{span .gs-co-meta}`cell E&M · L2 · route atm · pass 2 · traditionally atmospheric chemistry`

Ultraviolet sunlight breaks molecules apart at a rate set by the actinic flux (light from every direction, from the [physics course](#course-physics-ch20)'s radiative transfer), the molecule's absorption cross-section and the chance that absorbing breaks it. Ozone photolysis to an excited oxygen atom, which then reacts with water vapour, is the main source of OH.

:::{tip} In plain words
Strong sunlight can snap molecules in two. Snapping ozone in humid air makes OH, a very reactive molecule that cleans the air of many gases, methane included.
:::

Builds on
: [9 · Fast and slow](#course-chemistry-biology-ch9)

Law (layer 1)
: photolysis rate $J = \int F(\lambda)\sigma(\lambda)\phi(\lambda)d\lambda$ with actinic flux $F$, cross-section $\sigma$ and quantum yield $\phi$; $\mathrm{O_3} + h\nu \to \mathrm{O(^1D)} + \mathrm{O_2}$, $\mathrm{O(^1D) + H_2O \to 2OH}$

Limit (layer 2)
: OH production $P_{OH} = 2J_{O^1D}[\mathrm{O_3}]f$ with $f$ the fraction of O(¹D) that meets water rather than being quenched; QSSA for O(¹D) and OH (chapter 9)

Concepts
: actinic flux; absorption cross-sections and quantum yields; photolysis rates; the ozone–OH engine; NOx and its role; the daily cycle of OH.

Trade-offs
: Clear-sky photolysis rates are easy; clouds and aerosols change them by tens of percent.

Geoscience
: OH peaks in the humid, sunny tropics: most methane is destroyed there, which is why tropical OH is the biggest uncertainty in the budget.

ML
: Learned photolysis-rate emulators replace expensive radiative transfer in chemistry models.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Tabulated cross-sections; a radiative transfer code for $F(\lambda)$.

In GeoStack
: radtrax computes radiances, not actinic fluxes; no home yet for photolysis.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [18 · Waves in matter](#course-physics-ch18); [20 · Radiative transfer](#course-physics-ch20)

Across scales
: A cloud's shadow (minutes); a day; the tropical belt.
:::

:::{caution} Pitfall
Computing photolysis from irradiance on a flat surface rather than actinic flux from all directions.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-12
:nonumber:
Compute the OH production rate and its QSSA concentration at noon over the tropics and over the Mediterranean in summer.
::::

::::{solution} course-chemistry-biology-build-12
:class: dropdown
J_O1D is the ozone photolysis rate to O(¹D), [O₃] and [H₂O] the concentrations, k_w and k_q the rate constants for O(¹D) with water and with air (quenching); f = k_w [H₂O] / (k_w [H₂O] + k_q [M]).

```python
# Shapes: two sites

# fraction of O(¹D) that makes OH   [–]
f_oh = k_w * h2o / (k_w * h2o + k_q * air)
# → (2,)

# production P_OH = 2 J [O₃] f   [molecules cm⁻³ s⁻¹]
p_oh = 2.0 * j_o1d * o3 * f_oh
# → (2,)

# QSSA [OH] = P / L   [molecules cm⁻³]
oh = p_oh / loss_oh
# → (2,)
```
::::

(course-chemistry-biology-ch13)=
### 13 · Methane's lifetime

**Core** · the OH sink, the methane–OH feedback, lifetime against perturbation time · stages 4 · Sink

{span .gs-co-meta}`cell Thermo · L2–L3 · route atm · pass 1 · traditionally atmospheric chemistry`

Methane's lifetime is its burden divided by its loss, mostly to OH, with smaller sinks in soils and the stratosphere. Because methane is one of OH's main sinks, adding methane lowers OH and lengthens the lifetime: the decay time of a pulse (the perturbation time, about 12 years) is longer than the burden lifetime (about 9). That feedback is the course's layer-3 margin.

:::{tip} In plain words
On average, methane lasts about nine years. But adding a lot at once uses up some of the cleaning crew, so that extra methane hangs around a few years longer.
:::

Builds on
: [8 · Barriers](#course-chemistry-biology-ch8); [12 · Photochemistry](#course-chemistry-biology-ch12)

Law (layer 1)
: lifetime $\tau = M/L$ with $L = \sum_i k_i[X_i]M$ over sinks; the feedback $s = \partial\ln\tau/\partial\ln M \approx 0.3$

Limit (layer 2)
: perturbation time $\tau_{pert} = \tau/(1 - s)$ for a small pulse; linear for perturbations small against the burden

Concepts
: burden and lifetime; multiple sinks; soil uptake; stratospheric loss; the methane–OH feedback; perturbation time; why it matters for warming metrics (GWP).

Trade-offs
: A fixed lifetime is simple and underestimates how long extra methane persists.

Geoscience
: The recent rise in methane growth may come partly from lower OH, not only higher emissions: the budget's top-down inversions cannot separate the two without the feedback.

ML
: Learned attributions of the growth rate must carry OH as a variable or they assign its effect to emissions.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Box models in JAX.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Mathematical modelling
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9); [10 · Identifiability and sensitivity](#course-modelling-ch10)

Across scales
: The global mean; the tropics; a decade.
:::

:::{caution} Pitfall
Converting a methane pulse to warming with the burden lifetime instead of the perturbation time.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-13
:nonumber:
Step a one-box methane model with the OH feedback after a 10 % emission pulse and fit its decay time.
::::

::::{solution} course-chemistry-biology-build-13
:class: dropdown
τ(M) = τ₀ (M / M₀)^s with s = 0.3; dM/dt = E − M / τ(M); the pulse adds 10 % of the burden at t = 0; fit the decay time of the excess.

```python
# Shapes: N_t years

# lifetime with feedback τ(M) = τ₀ (M/M₀)^s   [yr]
def tau(burden):
    return 9.1 * (burden / 5100.0) ** 0.3

# dM/dt = E − M / τ(M), with steady E = M₀ / τ₀   [Tg yr⁻¹]
def step(burden, _):
    burden_new = burden + 5100.0 / 9.1 - burden / tau(burden)
    return burden_new, burden_new - 5100.0

_, excess = jax.lax.scan(step, 5100.0 * 1.1, None, length=60)
# → (60,)

# perturbation time from the log slope of the excess   [yr]
slope = jnp.polyfit(jnp.arange(60.0), jnp.log(excess), 1)[0]
t_pert = -1.0 / slope
# → ()
```
::::

(course-chemistry-biology-ch14)=
### 14 · Aerosols and surfaces

*Elective* · heterogeneous chemistry, particles as reactors

{span .gs-co-meta}`cell Thermo · L2 · route atm · pass 2 · traditionally aerosol science`

Some reactions happen on or in particles: on ice in polar stratospheric clouds, in cloud droplets, on dust and sea salt. The rate depends on how often molecules hit a surface and how often a hit reacts (the uptake coefficient). Chlorine released from sea salt is a small but debated methane sink over the ocean.

:::{tip} In plain words
Tiny particles in the air are like little workbenches where some reactions happen much faster than in open air.
:::

Builds on
: [7 · Mass action and rate laws](#course-chemistry-biology-ch7); [12 · Photochemistry](#course-chemistry-biology-ch12)

Law (layer 1)
: loss rate to particles $k = \frac{1}{4}\gamma\bar{c}A$ with uptake coefficient $\gamma$, mean molecular speed $\bar{c}$ and particle surface area per volume $A$

Limit (layer 2)
: free-molecular regime when particles are small against the mean free path; diffusion-limited for large ones

Concepts
: aerosol surface area; uptake coefficients; heterogeneous and multiphase chemistry; chlorine from sea salt; the ozone hole as surface chemistry.

Trade-offs
: Uptake coefficients are measured in the lab on idealised surfaces; real particles are mixtures.

Geoscience
: Chlorine atoms from sea salt may remove a few percent of methane, with a strong isotope effect that matters for chapter 25.

ML
: None specific.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [7 · Accumulation and Subsurface](#course-maths-m7)

Physics for Earth scientists
: [15 · Transport from kinetics](#course-physics-ch15)

Across scales
: A droplet (µm); a cloud; the marine boundary layer.
:::

:::{caution} Pitfall
Ignoring a small sink with a large isotope effect when the budget is closed with isotopes.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-14
:nonumber:
Compute the loss rate of a gas to sea-salt aerosol over the Mediterranean for a given uptake coefficient.
::::

::::{solution} course-chemistry-biology-build-14
:class: dropdown
γ is the uptake coefficient, c̄ the gas's mean speed from the physics course, A the sea-salt surface area per volume.

```python
# Shapes: scalars

# k = ¼ γ c̄ A   [s⁻¹]
k_het = 0.25 * gamma_uptake * mean_speed * area_density
# → ()

# lifetime against uptake   [days]
lifetime = 1.0 / k_het / 86400.0
# → ()
```
::::

(course-chemistry-biology-part-5)=
## Part V · Life as chemistry

Living things are chemical engines held far from equilibrium by burning fuel: metabolism as redox, the microbes that make and eat methane, and uptake kinetics derived from QSSA.

**TL;DR.** Living things are chemical engines held far from equilibrium by burning fuel. This part treats metabolism as redox, then follows the microbes that make methane (methanogens) and eat it (methanotrophs). It derives Michaelis–Menten uptake from QSSA, so biology arrives as a reduced model rather than a new set of facts. The electives cover the pillars specific to biology: switches, information and evolution.

**ELI5.** A living cell is a tiny factory that has to keep the lights on. Some of the Earth's tiniest factories run on leftovers and breathe out methane; others eat it. The balance between them decides how much reaches the sky.

(course-chemistry-biology-ch15)=
### 15 · Metabolism as redox

**Core** · ATP, and life as a dissipative engine · stages 1 · Source

{span .gs-co-meta}`cell Thermo · L1 · route both · pass 1 · traditionally biochemistry`

A cell is an open system that stays far from equilibrium by passing electrons from a donor to an acceptor and capturing part of the free energy in ATP. Equilibrium is death. Metabolism is the redox ladder of chapter 6 run by enzymes, and the energy a microbe gets per reaction decides how fast it can grow.

:::{tip} In plain words
Living things keep themselves going by moving electrons from food to something that accepts them, like oxygen, and storing a bit of the energy to spend later.
:::

Builds on
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3); [6 · The redox ladder](#course-chemistry-biology-ch6)

Law (layer 1)
: far-from-equilibrium thermodynamics: a steady state with entropy production $\dot{S}_{int} > 0$ exported to the surroundings; ATP synthesis $\Delta G_{ATP} \approx +50$ kJ mol⁻¹ in cells

Limit (layer 2)
: a metabolism is viable when its $\Delta G$ per reaction is more negative than about −10 to −20 kJ mol⁻¹, the smallest step a cell can couple to ATP synthesis; methanogens live near this limit

Concepts
: open systems; dissipative structures; ATP as the energy currency; catabolism and anabolism; respiration and fermentation; the minimum energy for life.

Trade-offs
: A thermodynamic view says what is possible; enzymes decide the rate.

Geoscience
: Methanogens work at the bottom of the redox ladder with very little energy per reaction, which is why they are outcompeted wherever sulfate or oxygen is present.

ML
: None specific.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3)

Elsewhere in this course
: [6 · The redox ladder](#course-chemistry-biology-ch6)

Across scales
: A cell (µm, seconds); a soil profile (cm, seasons).
:::

:::{caution} Pitfall
Predicting where a metabolism occurs from what it produces, not from the energy available to it.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-15
:nonumber:
Compare the free energy per mole of methane made from acetate and from hydrogen with the minimum a cell needs.
::::

::::{solution} course-chemistry-biology-build-15
:class: dropdown
ΔG° for the two methanogenic pathways and the concentrations in a wetland give ΔG = ΔG° + R T ln Q; the minimum for life is about −15 kJ mol⁻¹.

```python
# Shapes: two pathways

# ΔG = ΔG° + R T ln Q   [kJ mol⁻¹]
dg = dg_standard + 8.314e-3 * 288.0 * jnp.log(q_wetland)
# → (2,)

# viable if ΔG < −15 kJ mol⁻¹
viable = dg < -15.0
# → (2,) bool
```
::::

(course-chemistry-biology-ch16)=
### 16 · Microbial methane

**Core** · methanogens, methanotrophs and temperature sensitivity (Q₁₀) · stages 1 · Source, 2 · Release

{span .gs-co-meta}`cell Thermo · L2–L3 · route atm · pass 1 · traditionally microbial ecology`

Wetland methane is the difference between two microbial processes: production by methanogens below the water table and consumption by methanotrophs in the oxic layer above it. Both rise with temperature, production faster, so a warmer wetland emits disproportionately more. $Q_{10}$, the factor per 10 °C, is the course's simplest temperature law, and a margin for a warming climate.

:::{tip} In plain words
Deep in soggy soil, microbes make methane; nearer the surface, other microbes eat some of it as it rises. Warm both up and the makers speed up more than the eaters, so more escapes.
:::

Builds on
: [6 · The redox ladder](#course-chemistry-biology-ch6); [8 · Barriers](#course-chemistry-biology-ch8); [15 · Metabolism as redox](#course-chemistry-biology-ch15)

Law (layer 1)
: net emission $E = P - O$ with production $P$ and oxidation $O$; temperature sensitivity $P(T) = P_{ref}Q_{10}^{(T - T_{ref})/10}$

Limit (layer 2)
: $Q_{10}$ is an empirical reduction of Arrhenius over a narrow range; for methanogenesis it is typically 2–4, higher than for respiration

Concepts
: methanogens and methanotrophs; production and oxidation profiles; plant-mediated transport; ebullition; $Q_{10}$ and its link to Arrhenius; the water table as switch.

Trade-offs
: A $Q_{10}$ fit to one season extrapolates badly; the water table often matters more than temperature.

Geoscience
: Tropical and boreal wetlands are the largest natural methane source, about a third of the total; their response to warming is the largest uncertainty in future emissions.

ML
: Learned wetland emission models from flux towers (engineering chapter 10) use temperature and water table; they extrapolate poorly beyond the climates they saw.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Arrhenius and $Q_{10}$ fits; eddy-covariance data.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [6 · Rates of Change](#course-maths-m6)

Physical systems engineering
: [10 · Sampling the atmosphere](#course-physical-engineering-ch10)

Elsewhere in this course
: [8 · Barriers](#course-chemistry-biology-ch8)

Across scales
: A soil column; a wetland; the boreal belt.
:::

:::{caution} Pitfall
Converting $Q_{10}$ to an activation energy at one temperature and using it at another.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-16
:nonumber:
Compute a wetland's net emission at two temperatures with different $Q_{10}$ for production and oxidation.
::::

::::{solution} course-chemistry-biology-build-16
:class: dropdown
P_ref and O_ref are production and oxidation at T_ref = 15 °C; Q10_p and Q10_o their sensitivities; E = P − O.

```python
# Shapes: two temperatures

# P(T) = P_ref Q10_p^((T − T_ref)/10)   [mg m⁻² d⁻¹]
temps = jnp.array([15.0, 20.0])
production = p_ref * q10_p ** ((temps - 15.0) / 10.0)
oxidation = o_ref * q10_o ** ((temps - 15.0) / 10.0)
# → (2,)

# net emission E = P − O, and its relative change   [mg m⁻² d⁻¹], [–]
emission = production - oxidation
change = emission[1] / emission[0]
# → ()
```
::::

(course-chemistry-biology-ch17)=
### 17 · Uptake kinetics

**Core** · Michaelis–Menten and Monod, derived from QSSA · stages 1 · Source

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally enzyme kinetics`

An enzyme binds its substrate, forms a complex and releases a product. Applying QSSA (chapter 9) to the complex gives the Michaelis–Menten law: the rate rises linearly at low substrate and saturates at high. Monod's growth law for microbes and the uptake of nutrients by plankton (chapter 21) are the same equation.

:::{tip} In plain words
A worker can only handle so much at once. With little to do they work in proportion to what arrives; with a lot, they max out. Enzymes, microbes and plankton all work this way.
:::

Builds on
: [9 · Fast and slow](#course-chemistry-biology-ch9)

Law (layer 1)
: $E + S \rightleftharpoons ES \to E + P$; QSSA on $ES$ gives $v = V_{max}\frac{S}{K_m + S}$, with $V_{max} = k_{cat}E_0$ and $K_m = (k_{-1} + k_{cat})/k_1$

Limit (layer 2)
: $S \ll K_m$: first order, $v \approx (V_{max}/K_m)S$; $S \gg K_m$: zero order, $v \approx V_{max}$; Monod growth $\mu = \mu_{max}S/(K_s + S)$

Concepts
: enzyme–substrate complexes; QSSA derivation; $V_{max}$ and $K_m$; saturation; Monod growth; affinity; high- and low-affinity methanotrophs.

Trade-offs
: A Michaelis–Menten fit hides multiple enzymes and inhibition; it is a reduction, not a mechanism.

Geoscience
: Soil methanotrophs that eat atmospheric methane (about 2 ppm) need a high affinity (low $K_m$): they are a small, steady global sink of about 30 Tg a year.

ML
: Michaelis–Menten is a natural inductive bias for learned uptake laws: monotonic and saturating.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Nonlinear least squares in JAX.

In GeoStack
: The kb's uptake-kinetics strategy.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [13 · Dynamic Processes](#course-maths-m13)

Elsewhere in this course
: [21 · NPZ models](#course-chemistry-biology-ch21)

Scientific ML
: [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9)

Across scales
: An enzyme (ms); a soil (hours); a bloom (days).
:::

:::{caution} Pitfall
Fitting $V_{max}$ and $K_m$ from data that never reach saturation.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-17
:nonumber:
Derive Michaelis–Menten by simulating the full mechanism and comparing with the QSSA law, then compute soil uptake at atmospheric methane.
::::

::::{solution} course-chemistry-biology-build-17
:class: dropdown
The full mechanism: dES/dt = k₁ E S − (k₋₁ + k_cat) ES with E = E₀ − ES; the QSSA rate is V_max S / (K_m + S); S_atm is atmospheric methane in the soil air.

```python
# Shapes: N_S substrate levels

# QSSA law v = V_max S / (K_m + S)   [nmol g⁻¹ h⁻¹]
k_m = (k_rev + k_cat) / k_fwd
v_max = k_cat * e_total
rate = v_max * substrate / (k_m + substrate)
# → (N_S,)

# uptake at atmospheric methane   [nmol g⁻¹ h⁻¹]
uptake = v_max * s_atm / (k_m + s_atm)
# → ()
```
::::

(course-chemistry-biology-ch18)=
### 18 · Binding and switches

*Elective* · dissociation constants, Hill functions and feedback motifs

{span .gs-co-meta}`cell Control · L2 · route both · pass 2 · traditionally systems biology`

Molecules that bind cooperatively respond like switches: a Hill function with a high coefficient turns a gradual change in concentration into an on–off response. Combined in small networks, switches make the control primitives of biology: negative feedback for homeostasis, positive feedback for memory, delayed negative feedback for clocks. They are the [engineering course](#course-physical-engineering-ch20)'s feedback loops built from molecules.

:::{tip} In plain words
Some biological parts work like light switches: nothing happens until a signal passes a threshold, then everything happens. Wire a few together and you get thermostats, memories and clocks.
:::

Builds on
: [17 · Uptake kinetics](#course-chemistry-biology-ch17)

Law (layer 1)
: binding $\theta = [L]/(K_d + [L])$; Hill $\theta = [L]^n/(K^n + [L]^n)$ with Hill coefficient $n$

Limit (layer 2)
: $n = 1$: graded; $n \gg 1$: switch-like; positive feedback with $n > 1$ gives bistability (two stable states)

Concepts
: dissociation constants; cooperativity and Hill functions; network motifs; negative feedback and homeostasis; positive feedback and bistability; oscillators.

Trade-offs
: Motif models are qualitative guides; quantitative prediction needs the full kinetics.

Geoscience
: Circadian clocks in plankton and plants set when photosynthesis and respiration happen through the day, which shapes daily CO₂ and O₂ cycles in the mixed layer.

ML
: Sigmoid activations are Hill functions; the network motifs are the same as small recurrent circuits.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Physical systems engineering
: [20 · Feedback](#course-physical-engineering-ch20)

Across scales
: Molecules (seconds), cells (hours), organisms (days).
:::

:::{caution} Pitfall
Reading a steep dose–response as a threshold without checking for bistability and hysteresis.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-18
:nonumber:
Show bistability in a positive-feedback switch by stepping it from two starting points.
::::

::::{solution} course-chemistry-biology-build-18
:class: dropdown
dx/dt = α xⁿ / (Kⁿ + xⁿ) − δ x with Hill coefficient n = 4; two initial states end at different steady states.

```python
# Shapes: two initial states; N_t steps

# dx/dt = α xⁿ/(Kⁿ + xⁿ) − δ x   [concentration s⁻¹]
def rhs(x):
    return alpha * x**4 / (k_half**4 + x**4) - delta * x

def step(x, _):
    x_new = x + dt * rhs(x)
    return x_new, x_new

_, paths = jax.lax.scan(step, jnp.array([0.2, 1.5]), None, length=2000)
# → (2000, 2): one path settles low, the other high
```
::::

(course-chemistry-biology-ch19)=
### 19 · Information and evolution

*Elective* · sequence → structure → function; the replicator equation

{span .gs-co-meta}`cell Coupled · L1 · route both · pass 2 · traditionally evolutionary biology`

Biology stores information in sequences that fold into machines, and populations change as variants with higher fitness spread. The replicator equation is the simplest law of selection; information theory measures how much a sequence or a signal can carry. Together they explain why microbial communities adapt to new conditions faster than a fixed-parameter model can follow.

:::{tip} In plain words
Living things carry instructions written in DNA. Those that do better leave more copies, so populations gradually change to suit where they live.
:::

Builds on
: [1 · The emergence ladder](#course-chemistry-biology-ch1); [15 · Metabolism as redox](#course-chemistry-biology-ch15)

Law (layer 1)
: replicator equation $\dot{x}_i = x_i(f_i - \bar{f})$ with mean fitness $\bar{f} = \sum_jx_jf_j$; information $H = -\sum_ip_i\log_2p_i$

Limit (layer 2)
: constant fitness gives logistic replacement on a timescale $1/(f_i - f_j)$; frequency-dependent fitness gives games (maths box)

Concepts
: sequence, structure and function; mutation and selection; the replicator equation; fitness; Shannon information; adaptation of microbial communities.

Trade-offs
: Selection models predict direction, rarely rates, which depend on mutation supply.

Geoscience
: Microbial communities in thawing permafrost shift towards methanogens within years: an adaptation that fixed-parameter emission models miss.

ML
: Evolutionary algorithms and genetic programming borrow the replicator dynamic for search.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; diffrax.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [13 · Dynamic Processes](#course-maths-m13)

Algorithms
: [17 · Hard problems](#course-algorithms-ch17)

Across scales
: Generations of minutes (bacteria) to years.
:::

:::{caution} Pitfall
Holding microbial parameters fixed over decades of changing climate.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-19
:nonumber:
Step the replicator equation for two methanogen strains with a fitness difference of 5 % per day and find the replacement time.
::::

::::{solution} course-chemistry-biology-build-19
:class: dropdown
x is the fraction of the fitter strain, s its fitness advantage per day; dx/dt = s x (1 − x).

```python
# Shapes: N_t days

# dx/dt = s x (1 − x)   [day⁻¹]
def step(frac, _):
    frac_new = frac + 0.05 * frac * (1.0 - frac)
    return frac_new, frac_new

_, path = jax.lax.scan(step, 0.01, None, length=300)
# → (300,)

# days to pass one half; −1 if it does not within the run   [days]
past_half = path > 0.5
half_time = jnp.where(jnp.any(past_half), jnp.argmax(past_half), -1)
# → ()
```
::::

(course-chemistry-biology-part-6)=
## Part VI · Populations and ecosystems

From cells to populations: ODEs with bifurcations, the ocean's minimal ecosystem, how physics switches biology on and off, and what happens when populations are small.

**TL;DR.** Scale from cells to populations, and the ODEs start to show bifurcations: blooms, crashes and tipping points. NPZ models (nutrient–phytoplankton–zooplankton) are the ocean's minimal ecosystem. The marine heatwave shows how physics (stratification) switches biology on and off. When populations get small, the ODEs fail and stochastic models are needed.

**ELI5.** Plankton are the ocean's grass and zooplankton its sheep. Warm, still water is like a sunny field with too little rain: the grass booms, uses up the nutrients, and then everything crashes.

(course-chemistry-biology-ch20)=
### 20 · Population dynamics

**Core** · logistic growth, predator–prey and bifurcations

{span .gs-co-meta}`cell Control · L2 · route both · pass 1 · traditionally mathematical biology`

A population grows in proportion to itself until resources limit it (logistic growth); a predator and its prey oscillate (Lotka–Volterra). As a parameter changes, steady states can appear, vanish or swap stability: bifurcations, the mathematics of blooms, collapses and tipping points (maths box).

:::{tip} In plain words
Populations grow fast when there is room and slow as they fill up. Hunters and hunted rise and fall in turn. Push a system far enough and it can suddenly flip to a very different state.
:::

Builds on
: [17 · Uptake kinetics](#course-chemistry-biology-ch17)

Law (layer 1)
: logistic $\dot{N} = rN(1 - N/K)$; Lotka–Volterra $\dot{P} = aP - bPZ$, $\dot{Z} = cPZ - dZ$

Limit (layer 2)
: linearising about a steady state gives its stability (eigenvalues of the Jacobian, the maths spine's eigenvalue row); a bifurcation where an eigenvalue crosses zero

Concepts
: exponential and logistic growth; carrying capacity; predator–prey cycles; equilibria and their stability; saddle-node and Hopf bifurcations; hysteresis and tipping points.

Trade-offs
: Two-species models show the mechanisms and rarely fit real data.

Geoscience
: Mass mortality of seagrass and corals in Mediterranean heatwaves looks like a tipping point: past a temperature threshold, the system does not recover when the heat ends.

ML
: Early-warning indicators of tipping (rising variance and autocorrelation) are used to flag learned forecasts that approach a bifurcation.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax; eigenvalues of the Jacobian with jax.jacfwd.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [6 · Nonlinear operators and linearisation](#course-operators-ch6)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Across scales
: Bacteria (hours), plankton (days), fish (years).
:::

:::{caution} Pitfall
Fitting a smooth model to a system that has crossed a bifurcation.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-20
:nonumber:
Find the steady states of a predator–prey model and their stability from the Jacobian's eigenvalues.
::::

::::{solution} course-chemistry-biology-build-20
:class: dropdown
Logistic prey with predation: dP/dt = r P (1 − P/K) − a P Z / (1 + P), dZ/dt = e a P Z / (1 + P) − m Z; the Jacobian at a steady state is computed with jax.jacfwd.

```python
# Shapes: state (2,)

# f(P, Z)   [biomass day⁻¹]
def rhs(state):
    prey, pred = state
    graze = a_g * prey * pred / (1.0 + prey)
    return jnp.array([r_g * prey * (1.0 - prey / k_cap) - graze, e_g * graze - m_z * pred])

# Jacobian at the coexistence steady state, and its eigenvalues   [day⁻¹]
jacobian = jax.jacfwd(rhs)(steady)
eigs = jnp.linalg.eigvals(jacobian)
# → (2,)

# stable if every Re(λ) < 0
stable = jnp.all(jnp.real(eigs) < 0.0)
# → ()
```
::::

(course-chemistry-biology-ch21)=
### 21 · NPZ models

**Core** · blooms, light and nutrient limitation

{span .gs-co-meta}`cell Flow · L2 · route ocean · pass 1 · traditionally biological oceanography`

The minimal ocean ecosystem has three boxes: nutrients, phytoplankton and zooplankton. Phytoplankton grow on light and nutrients (Monod, chapter 17), zooplankton graze them, and both return nutrients when they die. In the mixed layer of the [physics course](#course-physics-ch8), stratification decides how much light and how many nutrients the phytoplankton get.

:::{tip} In plain words
Tiny plants in the sea need sunlight and fertiliser. Tiny animals eat them. When the water is layered, the plants get lots of light but run out of fertiliser; when it is mixed, they get fertiliser but less light.
:::

Builds on
: [17 · Uptake kinetics](#course-chemistry-biology-ch17); [20 · Population dynamics](#course-chemistry-biology-ch20)

Law (layer 1)
: $\dot{N} = -\mu\frac{N}{K_N + N}f(I)P + m_PP + m_ZZ + (1 - \gamma)gZ\frac{P}{K_P + P}$; $\dot{P} = \mu\frac{N}{K_N + N}f(I)P - gZ\frac{P}{K_P + P} - m_PP$; $\dot{Z} = \gamma gZ\frac{P}{K_P + P} - m_ZZ$

Limit (layer 2)
: light limitation $f(I) = I/(K_I + I)$ averaged over the mixed layer depth $h$; nutrient limitation when $N \ll K_N$; total nitrogen $N + P + Z$ conserved in a closed box

Concepts
: nutrients, phytoplankton, zooplankton; Monod uptake; grazing; light limitation in a mixed layer; the critical depth; bloom onset and termination; conservation of nitrogen.

Trade-offs
: Three boxes show bloom timing; they cannot show which species blooms.

Geoscience
: In the heatwave, a shallow mixed layer gave plenty of light but cut off nutrients from below: surface chlorophyll fell, a signal ocean-colour satellites saw.

ML
: Learned NPZ parameterisations and emulators are trained on BGC-Argo floats; they must conserve nitrogen.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax; BGC-Argo data.

In GeoStack
: No home yet; candidate for the ocean campaign.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [8 · Stratification](#course-physics-ch8); [11 · Turbulence and closures](#course-physics-ch11)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: A mixed layer (days to weeks); a basin's seasonal cycle.
:::

:::{caution} Pitfall
Driving an NPZ model with surface light instead of light averaged over the mixed layer.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-21
:nonumber:
Step an NPZ model through the heatwave with a shallow mixed layer and check that total nitrogen is conserved.
::::

::::{solution} course-chemistry-biology-build-21
:class: dropdown
State (N, P, Z) in mmol N m⁻³; light limitation from the mixed-layer-mean light; total nitrogen N + P + Z must stay constant.

```python
# Shapes: state (3,); N_t days

# d(N, P, Z)/dt   [mmol N m⁻³ day⁻¹]
def rhs(state):
    nut, phy, zoo = state
    growth = mu_max * nut / (k_n + nut) * light_lim * phy
    graze = g_max * zoo * phy / (k_p + phy)
    loss = m_p * phy + m_z * zoo + (1.0 - gamma_z) * graze
    return jnp.array([-growth + loss, growth - graze - m_p * phy, gamma_z * graze - m_z * zoo])

def step(state, _):
    state_new = state + 0.1 * rhs(state)
    return state_new, state_new

_, path = jax.lax.scan(step, jnp.array([2.0, 0.3, 0.1]), None, length=600)
# → (600, 3)

# conservation check: Σ(N + P + Z) constant   [mmol N m⁻³]
drift = jnp.ptp(jnp.sum(path, axis=1))
# → ()
```
::::

(course-chemistry-biology-ch22)=
### 22 · Heat and ecosystems

*Elective* · thermal tolerance, bloom collapse and mass mortality

{span .gs-co-meta}`cell Coupled · L3 · route ocean · pass 1 · traditionally marine ecology`

Every organism has a thermal performance curve: rates rise with temperature to an optimum, then fall steeply. A heatwave pushes populations past the optimum; for long-lived species, the damage accumulates as degree heating days. The margin between typical summer temperature and the tolerance limit is the ecological version of a factor of safety.

:::{tip} In plain words
Living things work best at a certain temperature and get stressed when it is too hot for too long. Heatwaves can push sea life past its limit.
:::

Builds on
: [8 · Barriers](#course-chemistry-biology-ch8); [20 · Population dynamics](#course-chemistry-biology-ch20)

Law (layer 1)
: thermal performance curve, rising as Arrhenius and falling past $T_{opt}$; cumulative stress as degree heating days $DHD = \sum_t\max(T_t - T_{thr}, 0)$

Limit (layer 2)
: mortality when $DHD$ exceeds a species' threshold; recovery time set by the slowest life cycle

Concepts
: thermal performance curves; optimum and critical temperatures; cumulative heat stress; marine heatwave metrics; mass mortality events; recovery.

Trade-offs
: Threshold metrics are simple and ignore acclimation and refuges at depth.

Geoscience
: The 2022 Mediterranean heatwave caused mass mortality of gorgonians and seagrass down to 45 m: the heat reached them as the mixed layer finally deepened.

ML
: Learned mortality-risk maps from SST need labelled events, which are rare and patchily recorded.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Marine heatwave detection code.

In GeoStack
: The extremes campaign's event metrics.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physics for Earth scientists
: [16 · Fluctuations](#course-physics-ch16); [29 · Air–sea coupling](#course-physics-ch29)

Across scales
: Hours of exposure; a season; decades of recovery.
:::

:::{caution} Pitfall
Measuring heat stress at the surface for organisms living at 30 m.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-22
:nonumber:
Compute degree heating days at 5 m and at 30 m through the heatwave and compare with a tolerance threshold.
::::

::::{solution} course-chemistry-biology-build-22
:class: dropdown
T(t, z) is the daily temperature at two depths, T_thr the species' threshold; DHD is the sum of daily exceedances.

```python
# Shapes: N_t days × 2 depths

# exceedance max(T − T_thr, 0)   [K]
exceed = jnp.maximum(temp_daily - t_threshold, 0.0)
# → (N_t, 2)

# degree heating days   [K day]
dhd = jnp.sum(exceed, axis=0)
# → (2,)
```
::::

(course-chemistry-biology-ch23)=
### 23 · Small numbers

*Elective* · master equations, Gillespie and extinction risk

{span .gs-co-meta}`cell Thermo · L2–L3 · route both · pass 2 · traditionally stochastic processes`

The ODEs of this course assume many molecules or organisms. When there are few (a transcription factor in one cell, a founding population, a rare species after a heatwave) the deterministic limit fails and chance decides. The chemical master equation describes the probabilities exactly, and the Gillespie algorithm samples it.

:::{tip} In plain words
With millions of individuals, averages work. With a handful, luck matters: one unlucky day can wipe out a small population that the average says should survive.
:::

Builds on
: [7 · Mass action and rate laws](#course-chemistry-biology-ch7); [20 · Population dynamics](#course-chemistry-biology-ch20)

Law (layer 1)
: chemical master equation $\partial_tP(\vect{n}, t) = \sum_j[a_j(\vect{n} - \vect{s}_j)P(\vect{n} - \vect{s}_j, t) - a_j(\vect{n})P(\vect{n}, t)]$ with propensities $a_j$ and stoichiometric changes $\vect{s}_j$

Limit (layer 2)
: relative fluctuations scale as $N^{-1/2}$: the ODE is good for $N \gg 100$; extinction probability matters for $N \lesssim 10$–$100$

Concepts
: propensities; the chemical master equation; the Gillespie algorithm; birth–death processes; extinction probabilities; demographic noise.

Trade-offs
: Exact stochastic simulation is costly for large $N$; tau-leaping approximates.

Geoscience
: At geo scales $N$ is usually huge, so this chapter is elective; it matters for rare species after a die-off and for single-cell processes inside microbial models.

ML
: Diffusion models and stochastic generative models sample the same kind of process with a learned propensity.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A Gillespie loop in JAX.

In GeoStack
: The kb's small-numbers strategy; [physics chapter 16](#course-physics-ch16) for fluctuations.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Physics for Earth scientists
: [16 · Fluctuations](#course-physics-ch16)

Algorithms
: [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22)

Numerical methods
: [22 · Stochastic stepping](#course-numerical-methods-ch22)

Across scales
: Molecules in a cell; a population of tens.
:::

:::{caution} Pitfall
Using an ODE for a population of ten and reading its non-zero steady state as survival.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-23
:nonumber:
Simulate a birth–death process with Gillespie from ten individuals and estimate the extinction probability.
::::

::::{solution} course-chemistry-biology-build-23
:class: dropdown
Birth rate b and death rate d per individual; propensities a = (b n, d n); each step draws the time to the next event and which event happens.

```python
# Shapes: one trajectory; repeat over keys for the probability

# one Gillespie step: τ ~ Exp(a₀), event j with probability a_j / a₀
def step(carry, key):
    n, t = carry
    rates = jnp.array([birth * n, death * n])
    total = jnp.sum(rates)
    key_t, key_j = jax.random.split(key)
    wait = jax.random.exponential(key_t) / jnp.maximum(total, 1.0e-12)
    birth_event = jax.random.uniform(key_j) < rates[0] / jnp.maximum(total, 1.0e-12)
    n_new = jnp.where(total > 0, n + jnp.where(birth_event, 1, -1), n)
    return (n_new, t + wait), n_new

_, path = jax.lax.scan(step, (10, 0.0), jax.random.split(key, 500))
# → (500,): extinct if it reaches 0
```
::::

(course-chemistry-biology-part-7)=
## Part VII · Cycles and fingerprints

Zoom out to the planet: reservoirs, fluxes and residence times; isotopes as fingerprints of source; and the end of the course where monitoring work lives, reconciling inventories with satellites.

**TL;DR.** Zoom out to the planet: reservoirs, fluxes, residence times. Isotopes are the fingerprint: microbial, fossil and fire methane carry different δ¹³C, so mixing lines can attribute an atmospheric signal to its sources. The course ends where monitoring work lives: reconciling bottom-up inventories with top-down inversions from satellites.

**ELI5.** Count the money in each bank, how fast it moves between banks, and stamp each coin with where it was minted. Then check whether the bank statements agree with what you see in the street.

(course-chemistry-biology-ch24)=
### 24 · Global cycles

**Core** · carbon, nitrogen and methane as box models; residence time · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L2 · route both · pass 1 · traditionally biogeochemistry`

A biogeochemical cycle is a set of reservoirs connected by fluxes; each reservoir's residence time is its size over its outflow. A few boxes (atmosphere, ocean surface and deep, land) reproduce how the carbon cycle responds to emissions; methane is a fast loop inside it, and nitrogen a slower one that limits both.

:::{tip} In plain words
Carbon and nitrogen move around the planet between air, sea, land and rock, like money between bank accounts. Knowing how big each account is and how fast money moves tells you how long a deposit stays put.
:::

Builds on
: [11 · The reaction term](#course-chemistry-biology-ch11); [13 · Methane's lifetime](#course-chemistry-biology-ch13)

Law (layer 1)
: box model $d\vect{M}/dt = \mat{K}\vect{M} + \vect{E}$ with exchange matrix $\mat{K}$ and sources $\vect{E}$; residence time $\tau_i = M_i/F_i^{out}$

Limit (layer 2)
: linear exchanges for small perturbations; the eigenvalues $\lambda_i$ of $\mat{K}$ give the cycle's response times $-1/\lambda_i$ (the maths spine's eigenvalue row)

Concepts
: reservoirs and fluxes; residence times; multi-box models; response times as eigenvalues; the carbon, methane and nitrogen cycles; anthropogenic perturbations.

Trade-offs
: A few boxes capture the global response and none of its geography.

Geoscience
: Atmospheric CO₂ responds to a pulse on several timescales (years to millennia) because of the ocean's mixing; methane responds on one, about a decade.

ML
: Simple box models are the backbone of climate emulators used in impact studies; learned corrections sit on top.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX; eigenvalues of $\mat{K}$.

In GeoStack
: The kb's global-cycles strategy; [physics chapter 28](#course-physics-ch28).

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [28 · Earth's energy balance](#course-physics-ch28)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Operators
: [7 · Solution operators and propagators](#course-operators-ch7)

Across scales
: Methane's decade; carbon's centuries to millennia.
:::

:::{caution} Pitfall
Using one residence time for CO₂, which has several response times.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-24
:nonumber:
Build a three-box carbon model, find its response times from the eigenvalues, and step a pulse.
::::

::::{solution} course-chemistry-biology-build-24
:class: dropdown
Boxes: atmosphere, surface ocean, deep ocean; K holds the first-order exchange rates; its eigenvalues λ give response times −1/λ.

```python
# Shapes: 3 boxes

# exchange matrix K   [yr⁻¹]
k_mat = jnp.array([
    [-k_as, k_sa, 0.0],
    [k_as, -k_sa - k_sd, k_ds],
    [0.0, k_sd, -k_ds],
])
# → (3, 3)

# response times −1/λ   [yr]
eigs = jnp.linalg.eigvals(k_mat)
times = -1.0 / jnp.real(eigs)
# → (3,)  one is infinite: carbon is conserved
```
::::

(course-chemistry-biology-ch25)=
### 25 · Isotopes

**Core** · fractionation, δ notation, Keeling plots and source attribution · stages 5 · Fingerprint

{span .gs-co-meta}`cell Quantum · L2–L3 · route atm · pass 1 · traditionally isotope geochemistry`

Heavier isotopes react slightly more slowly and evaporate slightly less, so every process leaves a fingerprint in the isotope ratio. For methane, microbial sources are lighter in ¹³C than fossil ones, and fire is heavier still. Mixing a source into background air moves its δ¹³C along a line whose intercept (a Keeling plot) is the source's signature: attribution by algebra.

:::{tip} In plain words
Carbon comes in slightly heavier and lighter forms. Microbes prefer the lighter one, so microbial methane is lighter than methane from oil and gas. Measure the mix and you can tell where it came from.
:::

Builds on
: [8 · Barriers](#course-chemistry-biology-ch8); [24 · Global cycles](#course-chemistry-biology-ch24)

Law (layer 1)
: $\delta^{13}C = (R_{sample}/R_{std} - 1)\times 1000$ ‰ with $R = {}^{13}C/{}^{12}C$; fractionation factor $\alpha = k_{12}/k_{13}$; two-source mixing $\delta_{mix} = f\delta_1 + (1 - f)\delta_2$

Limit (layer 2)
: Keeling plot: $\delta_{obs} = \delta_{source} + C_{bg}(\delta_{bg} - \delta_{source})/C_{obs}$, linear in $1/C_{obs}$ with intercept $\delta_{source}$

Concepts
: isotopes and their ratios; δ notation; kinetic and equilibrium fractionation; source signatures (microbial about −60 ‰, fossil about −44 ‰, fire about −22 ‰); Keeling plots; isotope budgets.

Trade-offs
: Isotopes separate source types, not individual sources; signatures overlap by several per mil.

Geoscience
: Atmospheric methane's δ¹³C has been falling since about 2007 while its amount rose: a sign that microbial sources (wetlands, agriculture) drove much of the recent growth.

ML
: Bayesian source attribution with isotopes is a mixing model with uncertain end-members, a natural fit for probabilistic programming.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Linear regression on $1/C$; NumPyro for Bayesian mixing.

In GeoStack
: The kb's isotopes strategy.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physics for Earth scientists
: [27 · The nucleus](#course-physics-ch27)

Scientific ML
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Across scales
: A plume's Keeling plot (hours); the global trend (decades).
:::

:::{caution} Pitfall
Ignoring the sink's fractionation (OH prefers ¹²C), which makes the atmosphere heavier than its sources.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-25
:nonumber:
Fit a Keeling plot to samples across a Permian plume and attribute the source.
::::

::::{solution} course-chemistry-biology-build-25
:class: dropdown
C_obs and δ_obs are concentrations and δ¹³C across the plume; regress δ_obs on 1/C_obs; the intercept is the source signature.

```python
# Shapes: N_s samples

# δ_obs = δ_source + b / C_obs: a line in 1/C   [‰]
inv_c = 1.0 / conc_obs
slope, intercept = jnp.polyfit(inv_c, delta_obs, 1)
# → (), ()

# fossil (about −44 ‰) or microbial (about −60 ‰)?
source = jnp.where(intercept > -52.0, 1, 0)
# → ()  1 = fossil
```
::::

(course-chemistry-biology-ch26)=
### 26 · Top-down meets bottom-up

**Core** · inverting the methane budget · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L3–L4 · route atm · pass 2 · traditionally inverse modelling`

Bottom-up estimates add up activity data times emission factors; top-down estimates invert atmospheric observations through a transport model to find the emissions that explain them. Each has its own errors, and the gap between them is the budget's most informative number. The Bayesian inversion is the meeting point: the inventory is the prior, the satellite is the data, and the posterior says how far the data moved the inventory.

:::{tip} In plain words
One way to count methane is to list every source and add them up. Another is to measure the air and work backwards. The two rarely agree, and finding out why is how the numbers improve.
:::

Builds on
: [24 · Global cycles](#course-chemistry-biology-ch24); [25 · Isotopes](#course-chemistry-biology-ch25)

Law (layer 1)
: Bayesian inversion: minimise $J(\vect{x}) = (\vect{y} - \mat{H}\vect{x})^\top\mat{R}^{-1}(\vect{y} - \mat{H}\vect{x}) + (\vect{x} - \vect{x}_a)^\top\mat{B}^{-1}(\vect{x} - \vect{x}_a)$, with emissions $\vect{x}$, prior $\vect{x}_a$, observations $\vect{y}$ and transport operator $\mat{H}$

Limit (layer 2)
: linear Gaussian: $\hat{\vect{x}} = \vect{x}_a + \mat{B}\mat{H}^\top(\mat{H}\mat{B}\mat{H}^\top + \mat{R})^{-1}(\vect{y} - \mat{H}\vect{x}_a)$; averaging kernel $\mat{A} = \mat{B}\mat{H}^\top(\mat{H}\mat{B}\mat{H}^\top + \mat{R})^{-1}\mat{H}$ says where data informed the answer

Margin (layer 3)
: the degrees of freedom for signal, $\mathrm{tr}(\mat{A})$, against the number of unknowns: how much the data actually constrained

Concepts
: inventories and emission factors; atmospheric inversion; prior and posterior; the averaging kernel; degrees of freedom for signal; reconciling the two estimates.

Trade-offs
: A fine-resolution inversion has more unknowns than the data can constrain; the averaging kernel shows where the answer is just the prior.

Geoscience
: For the Permian, TROPOMI inversions have found emissions well above the inventory; facility-scale imagers (the [engineering course](#course-physical-engineering)'s instrument) see which sources make up the gap.

ML
: Amortized inversion networks trained on simulated inversions deliver posteriors in seconds; they must reproduce the averaging kernel to be trusted.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX linear algebra; lineax for the solve.

In GeoStack
: vardax and filterax; operators chapter 14; numerical-methods chapter 27.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [11 · Systems and Vibrations](#course-maths-m11); [15 · Randomness, Hazard and Space](#course-maths-m15)

Operators
: [14 · Inverse operators and regularisation](#course-operators-ch14)

Numerical methods
: [27 · Variational data assimilation](#course-numerical-methods-ch27)

Mathematical modelling
: [8 · The inner loop](#course-modelling-ch8)

Scientific ML
: [12 · Amortized inference](#course-scientific-ml-ch12)

Across scales
: A facility, a basin, the globe.
:::

:::{caution} Pitfall
Reporting a posterior that equals the prior where the averaging kernel is near zero as if the data had confirmed it.
:::

::::{exercise} Build
:label: course-chemistry-biology-build-26
:nonumber:
Invert a toy Permian basin of four source regions from twelve column observations, and report the averaging kernel's trace.
::::

::::{solution} course-chemistry-biology-build-26
:class: dropdown
x are the emissions of four regions, x_a the inventory prior with covariance B, y twelve column enhancements with noise covariance R, H the transport operator mapping emissions to columns.

```python
# Shapes: 4 regions; 12 observations

# innovation covariance S = H B Hᵀ + R   [ppb²]
innovation_cov = h_op @ b_cov @ h_op.T + r_cov
# → (12, 12)

# gain K = B Hᵀ S⁻¹, as the solve Kᵀ = S⁻¹ H B (S and B symmetric)   [Tg yr⁻¹ ppb⁻¹]
gain = jnp.linalg.solve(innovation_cov, h_op @ b_cov).T
# → (4, 12)

# posterior x̂ = x_a + K (y − H x_a)   [Tg yr⁻¹]
x_post = x_prior + gain @ (y_obs - h_op @ x_prior)
# → (4,)

# averaging kernel A = K H, and its trace (degrees of freedom for signal)   [–]
kernel = gain @ h_op
dofs = jnp.trace(kernel)
# → ()
```
::::

(course-chemistry-biology-capstone)=
## Capstone · Close a regional methane budget

Close the methane budget of one region, for example the Permian Basin, from both ends. Bottom-up: an oil-and-gas inventory plus a wetland model with $Q_{10}$ and water table (chapters 6, 16). Top-down: a Bayesian inversion of satellite columns through a transport model (chapters 11, 26), with the inventory as prior. Use isotopes (chapter 25) to check the split between fossil and microbial sources, and the lifetime (chapter 13) for the regional sink. Then say which reduction (QSSA for OH, Monod for uptake, box mixing for the region) is most likely to be breaking, and how you would test it.

::::{exercise} Capstone
:label: course-chemistry-biology-build-capstone
:nonumber:
Close the methane budget of one region, for example the Permian Basin, from both ends.
::::

::::{solution} course-chemistry-biology-build-capstone
:class: dropdown
The two estimates and their gap: x_bu is the bottom-up sum of sectors, x_td the posterior total from chapter 26 with its standard deviation σ_td; the gap in units of σ says whether they disagree.

```python
# Shapes: N_sec sectors; scalars

# bottom-up total Σ activity × emission factor   [Tg yr⁻¹]
x_bu = jnp.sum(activity * emission_factor)
# → ()

# gap between the estimates, in posterior standard deviations   [–]
gap = (x_td - x_bu) / sigma_td
# → ()
```
::::

(course-chemistry-biology-hands-on)=
## Whom this course hands on to

:::{table} What this course hands on, and to whom.
:label: tbl-course-chemistry-biology-hands-on
| To | What |
| --- | --- |
| [Operators](#course-operators) | the top-down inversion; transport plus chemistry as one forward operator |
| [Mathematical modelling](#course-modelling) | box and NPZ models as first models; the budget as a modelling cycle |
| [Numerical methods](#course-numerical-methods) | stiff chemistry solvers; operator splitting of transport and reaction |
| [Scientific ML](#course-scientific-ml) | learned closures for $R(C)$; emulators of chemistry; Bayesian source attribution |
| [Physical systems engineering](#course-physical-engineering) | chapter 11's reactor view of the atmosphere points here |
:::

:::{admonition} Sources and status
:class: dropdown
From the outline drafted on 14 December 2026 (the course TOC in the GeoStack project), written out to the card format of the other courses on the same day.
Chapter numbers are those of the outline, so the knowledge base's seed strategies that point at them still resolve.
No chapter is built yet: every sketch is a sketch, with illustrative values and nothing run.
:::
