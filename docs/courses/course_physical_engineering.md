---
title: "Physical systems engineering: from a reduced model to a design with margin"
subtitle: "GeoStack · course 15 of 18 · 14 December 2026"
short_title: "15 · Physical engineering"
description: "Given the physics, how do you build something that works, with margin, and prove it? This course takes the reduced models that Physics for Earth scientists ends with and sizes, budgets, controls and verifies them, with one Earth-observation instrument as the thread: a SWIR imaging spectrometer that must see methane plumes down to a target detection limit. Twenty-eight chapters in seven parts: from law to design, structures, thermal and fluid systems, optics, detectors and signals, materials, control and estimation, and margins, trades and verification. It is about physical hardware and measurement; software engineering for scientific code is the Engineering course."
label: "course-physical-engineering"
date: "2026-12-14"
keywords: ["engineering", "scaling", "lumped models", "optics", "detectors", "noise", "control", "error budgets", "verification"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Given the physics, how do you build something that works, with margin, and prove it? This course takes the reduced models that Physics for Earth scientists ends with and sizes, budgets, controls and verifies them, with one Earth-observation instrument as the thread: a SWIR imaging spectrometer that must see methane plumes down to a target detection limit. Twenty-eight chapters in seven parts: from law to design, structures, thermal and fluid systems, optics, detectors and signals, materials, control and estimation, and margins, trades and verification. It is about physical hardware and measurement; software engineering for scientific code is the Engineering course.

+++

(course-physical-engineering-why)=
## Why this course

A physicist hands over a reduced model and its validity limit: Beer–Lambert holds where the optical depth is small, a body heats as one lump where the Biot number is small, a circuit is lumped where it is much smaller than a wavelength. An engineer has to turn that into something that works, which means three things the physics does not say: how big each part must be to meet a requirement, how much margin to keep for what the model leaves out, and how to test the built thing so that a failure points back at the reduction that broke. This course teaches those three steps, layers 3 and 4 of the loop, on one instrument.

The instrument is a SWIR imaging spectrometer in low orbit, the kind that sees methane plumes from oil and gas facilities: the Permian plume of [Maths for Earth Scientists](#course-maths) seen from the other side. Every chapter sizes one part of it, and the capstone is its design review.

(course-physical-engineering-how)=
## How the course works

Every chapter starts from a physics chapter
: Each card names the [physics](#course-physics) chapter that supplies its reduced model (layer 2), then adds the margin (layer 3) and the build (layer 4). The four-layer loop is drawn in the [physics course](#course-physics-loop); this course owns its last two layers and the arrow back.

One instrument, sized end to end
: The requirement (chapter 0) is a detection limit; the trade study (chapter 24) chooses the operating point; every chapter in between sizes one subsystem against it, so a change in one shows up in the budgets of the others.

Two routes
: The **classic route** follows a mechanical or electrical degree (structures, pipe flow, circuits, RF, materials selection). The **geo route** follows the instrument, the platform and the field station (thermal control, spectrometers, pointing, calibration, flux towers). Each card names its route.

Computation from the first chapter
: Every build step is a short JAX {term}`sketch` on the imager's numbers, with the equation and its units above each line.

How it is assessed
: Each part adds a page to the imager's design file. The capstone is the design review: requirements traced, budgets closed with margin, and the test plan that would show which reduction broke.

```{embed} #fig-course-physics-loop
```

(course-physical-engineering-spine)=
## The maths spine

The maths spine is shared with the other science courses and drawn in the [physics course](#course-physics-spine): what each layer needs, where [Maths for Earth Scientists](#course-maths) teaches it, and the table of tools that recur across domains. This course uses its last three rows most.

:::{table} The maths this course uses most, and the boxes it adds.
:label: tbl-course-physical-engineering-spine
| Layer | Maths used most here | Maths for Earth Scientists | Maths boxes in this course |
| --- | --- | --- | --- |
| 2 · Limits | scaling; lumped ODEs; linearisation; Fourier and Laplace transforms | [1](#course-maths-m1), [9](#course-maths-m9), [13](#course-maths-m13) | the Laplace transform, in [chapter 3](#course-physical-engineering-ch3) |
| 3 · Margins | uncertainty propagation; sensitivities; eigenvalue stability; constrained optimisation | [8](#course-maths-m8), [11](#course-maths-m11), [6](#course-maths-m6) | Lagrange multipliers and Pareto fronts, in [chapter 24](#course-physical-engineering-ch24) |
| 4 · Build | discretisation; linear solves; state estimation | [11](#course-maths-m11), [13](#course-maths-m13), [15](#course-maths-m15) | — (handed on to [numerical methods](#course-numerical-methods) and [operators](#course-operators)) |
:::

(course-physical-engineering-running-example)=
## The running example: a SWIR point-source imager

A methane plume from a leaking well pad absorbs a few percent of the sunlight that crosses it twice at 2.3 µm. To see it from 500 km up, an instrument must collect enough of that light through a small telescope, split it finely enough to resolve methane's band, count the photons with a detector cold enough that its own heat does not drown them, hold its aim steady while the spacecraft moves at 7 km s⁻¹, and send the result to the ground, all while proving that a pixel's dimming is methane and not a dark roof. Every one of those words is a subsystem, and every subsystem has a budget.

By the end of the course you can trace a detection limit of about 100 kg h⁻¹ back to the aperture, detector, thermal, pointing and data requirements it implies, and show the margin on each.

:::{figure} ../images/course_physical_engineering/scene.svg
:label: fig-course-physical-engineering-scene
:alt: The imager in orbit above a methane plume: sunlight down and back up through the plume, a telescope, spectrometer and cooled detector on a spacecraft with radiators and solar arrays, a downlink to a ground station, and a calibration source
:width: 100%

The running example, from requirement to trust.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The stages of the running example, and the chapters that serve each.
:label: tbl-course-physical-engineering-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Requirement | The science question becomes a detection limit in kg h⁻¹, a swath and a revisit | [0](#course-physical-engineering-ch0), [1](#course-physical-engineering-ch1), [11](#course-physical-engineering-ch11), [24](#course-physical-engineering-ch24) |
| 2 · Light | Aperture, spectrometer and detector turn photons into electrons above the noise floor | [13](#course-physical-engineering-ch13), [14](#course-physical-engineering-ch14), [15](#course-physical-engineering-ch15), [19](#course-physical-engineering-ch19) |
| 3 · Platform | Structure, thermal control and power keep the instrument stable and alive in orbit | [2](#course-physical-engineering-ch2), [4](#course-physical-engineering-ch4), [5](#course-physical-engineering-ch5), [6](#course-physical-engineering-ch6), [7](#course-physical-engineering-ch7), [8](#course-physical-engineering-ch8), [9](#course-physical-engineering-ch9), [12](#course-physical-engineering-ch12), [18](#course-physical-engineering-ch18), [20](#course-physical-engineering-ch20) |
| 4 · Pointing | The line of sight stays on target within the jitter budget | [3](#course-physical-engineering-ch3), [20](#course-physical-engineering-ch20), [21](#course-physical-engineering-ch21), [22](#course-physical-engineering-ch22) |
| 5 · Data | Electrons become bits, and the bits leave the spacecraft within the link budget | [12](#course-physical-engineering-ch12), [16](#course-physical-engineering-ch16), [17](#course-physical-engineering-ch17) |
| 6 · Trust | Calibration, error budgets and verification make the counts mean radiance | [10](#course-physical-engineering-ch10), [22](#course-physical-engineering-ch22), [23](#course-physical-engineering-ch23), [25](#course-physical-engineering-ch25), [26](#course-physical-engineering-ch26), [27](#course-physical-engineering-ch27), [capstone](#course-physical-engineering-capstone) |
:::

Reference instruments: [NASA EMIT](https://earth.jpl.nasa.gov/emit/), [Carbon Mapper Tanager](https://carbonmapper.org/), [EnMAP](https://www.enmap.org/) and [PRISMA](https://www.asi.it/en/earth-science/prisma/); the plumes they see are in [UNEP Eye on Methane (MARS)](https://methanedata.unep.org).

(course-physical-engineering-contents)=
## Twenty-eight chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-physical-engineering-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-physical-engineering-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Requirements first</span><span class="gs-co-lshort">from a science question to a specification</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physical-engineering-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Scaling for design</span><span class="gs-co-lshort">Π groups, similarity and scale models</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physical-engineering-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">One ODE, four disciplines</span><span class="gs-co-lshort">lumped mechanical, electrical, thermal and fluid elements</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physical-engineering-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Linear systems</span><span class="gs-co-lshort">transfer functions, Fourier and Laplace, frequency response</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physical-engineering-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Statics, beams, plates and buckling</span><span class="gs-co-lshort">equilibrium as the a = 0 limit; Euler–Bernoulli; the optical bench</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physical-engineering-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Vibration and modes</span><span class="gs-co-lshort">launch loads, resonance and modal analysis</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physical-engineering-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Fatigue, fracture and factors of safety (elective)</span><span class="gs-co-lshort">what the clean theory misses</span></span><span class="gs-co-lneeds">builds on 4, 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physical-engineering-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Heat and mass transfer</span><span class="gs-co-lshort">conduction, convection and radiation; the Biot number as the lumping switch</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physical-engineering-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Thermal control</span><span class="gs-co-lshort">radiators, detector cooling and the thermal budget</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physical-engineering-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Cycles and fluid systems (elective)</span><span class="gs-co-lshort">cryocoolers, heat pumps and engines; pumps and heat exchangers</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physical-engineering-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Sampling the atmosphere (elective)</span><span class="gs-co-lshort">inlets, flow measurement and eddy covariance</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physical-engineering-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Reaction and transport (pointer) (elective)</span><span class="gs-co-lshort">the reactor view of the atmosphere: residence time and mixing</span></span><span class="gs-co-lneeds">builds on 7</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Circuits and power</span><span class="gs-co-lshort">the quasi-static limit L ≪ λ that gives Kirchhoff's laws; the power budget</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Imaging optics</span><span class="gs-co-lshort">aperture, f-number, PSF, diffraction limit and étendue</span></span><span class="gs-co-lneeds">builds on 0, 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Spectrometers</span><span class="gs-co-lshort">dispersion, resolving power, slit, smile and keystone</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Detectors and noise</span><span class="gs-co-lshort">shot, dark, read and thermal noise; the SNR equation</span></span><span class="gs-co-lneeds">builds on 13, 14</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Sampling and digitisation</span><span class="gs-co-lshort">Nyquist, ADC bits, compression and the data budget</span></span><span class="gs-co-lneeds">builds on 15</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physical-engineering-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">When lumped fails (elective)</span><span class="gs-co-lshort">transmission lines, antennas and the link budget</span></span><span class="gs-co-lneeds">builds on 12, 16</span></a>
<a class="gs-co-layer gs-co-int" href="#course-physical-engineering-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Choosing materials (elective)</span><span class="gs-co-lshort">Ashby charts; stiffness-to-weight and thermal-expansion trades</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-int" href="#course-physical-engineering-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Semiconductors for sensing</span><span class="gs-co-lshort">band gap sets the cutoff wavelength (InGaAs, MCT)</span></span><span class="gs-co-lneeds">builds on 15</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physical-engineering-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Feedback</span><span class="gs-co-lshort">PID control, Bode plots, gain and phase margin</span></span><span class="gs-co-lneeds">builds on 2, 3</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physical-engineering-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Pointing and attitude</span><span class="gs-co-lshort">reaction wheels and the jitter budget</span></span><span class="gs-co-lneeds">builds on 5, 20</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physical-engineering-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">State estimation</span><span class="gs-co-lshort">the Kalman filter, as the bridge to data assimilation</span></span><span class="gs-co-lneeds">builds on 20</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physical-engineering-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Error budgets</span><span class="gs-co-lshort">uncertainty propagation, GUM and Monte Carlo</span></span><span class="gs-co-lneeds">builds on 0, 15</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physical-engineering-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Trade studies</span><span class="gs-co-lshort">Pareto fronts: detection limit against swath against revisit</span></span><span class="gs-co-lneeds">builds on 0, 23</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physical-engineering-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Calibration</span><span class="gs-co-lshort">radiometric and spectral, on board and vicarious</span></span><span class="gs-co-lneeds">builds on 15, 23</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physical-engineering-ch26"><span class="gs-co-n">26</span><span class="gs-co-lt"><span class="gs-co-lname">Reliability (elective)</span><span class="gs-co-lshort">FMEA, redundancy and safe failure</span></span><span class="gs-co-lneeds">builds on 23</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physical-engineering-ch27"><span class="gs-co-n">27</span><span class="gs-co-lt"><span class="gs-co-lname">Verification and validation</span><span class="gs-co-lshort">reduced model against full physics against test: where did layer 2 break?</span></span><span class="gs-co-lneeds">builds on 23, 24</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-physical-engineering-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">The imager's design review</span><span class="gs-co-lshort">requirements traced, budgets closed, tests planned</span></span><span class="gs-co-lneeds">builds on every part</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · From law to design</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Structures and mechanisms</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Thermal and fluid systems</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Optics, detectors and signals</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Materials</span></div>
<div><span class="gs-chip gs-co-sol"></span><span class="gs-who">Part VI · Control and estimation</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VII · Margins, trades and verification</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-physical-engineering-chain)=
## The chain

The course follows the imager from the science requirement to the design review; each box is one part, with the chapters that teach it.

(fig-course-physical-engineering-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`From law to design` {span .gs-lvl}`ch. 0–3` {span .gs-q}`requirement, scaling and the one ODE behind every subsystem`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Structures and mechanisms` {span .gs-lvl}`ch. 4–6` {span .gs-q}`hold its shape through launch and orbit`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Thermal and fluid systems` {span .gs-lvl}`ch. 7–11` {span .gs-q}`keep the detector cold and the optics steady; aim the same tools outward`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Optics, detectors and signals` {span .gs-lvl}`ch. 12–17` {span .gs-q}`photons in, electrons out, bits down`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Materials` {span .gs-lvl}`ch. 18–19` {span .gs-q}`the right stuff: stiffness, expansion and the band gap`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-sol
{span .gs-name}`Control and estimation` {span .gs-lvl}`ch. 20–22` {span .gs-q}`hold the aim, and know where you are`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Margins, trades and verification` {span .gs-lvl}`ch. 23–27` {span .gs-q}`sums shown, operating point chosen, truth checked`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then the instrument's data are retrieved, learned from and served</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then retrieval, learning and serving` {span .gs-lvl}`operators · scientific ML · orchestration` {span .gs-q}`the instrument model as the observation operator; error budgets as likelihoods`
:::
::::

:::{div}
:class: gs-figcap
Each box is one part of the course, coloured as in the contents and labelled with its chapters.
The dashed box is where this course hands over.
:::
:::::

(course-physical-engineering-how-to-read)=
## How to read a chapter

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves; below it, the chapter's cell in the module-by-layer grid, its route, its pass and the traditional course it replaces.

Lead and plain words
: One paragraph on what the chapter is for, and the same idea without equations.

Builds on, and the reduced model it starts from
: The chapters of this course to read first, and the [physics](#course-physics) chapter that supplies its reduced model.

Starting model, validity switch, margin and build
: The reduced model (layer 2) and the switch that says where it holds; the margin it must keep (layer 3); and, where the chapter builds hardware, what is sized (layer 4).

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real instruments and in machine learning.

Toolbox, GeoStack, maths, the other courses and scales
: Folded: the tools, where the topic stands in GeoStack today, the Maths for Earth Scientists modules it pulls in, the chapters of other courses it touches, and how it changes across scales.

Pitfall
: What goes wrong on real hardware.

Build and sketch
: The {term}`build step` that sizes the chapter's part of the imager, and its {term}`sketch`, folded.

(course-physical-engineering-lanes)=
## Routes

:::{table} The two routes through the course.
:label: tbl-course-physical-engineering-routes
| Route | Takes | Leaves as electives |
| --- | --- | --- |
| classic | fatigue and fracture, pipe flow and cycles, RF and transmission lines, materials selection, reliability | thermal control, spectrometers, pointing, calibration as defaults (core still taken) |
| geo | thermal control, spectrometers, semiconductors for sensing, pointing, calibration, flux towers, the reactor view | fatigue, RF, materials selection, reliability |
:::

(course-physical-engineering-trad)=
## From a traditional course to our chapters

:::{table} From a traditional course to our chapters.
:label: tbl-course-physical-engineering-trad
| Traditional course | Here | Free or standard resource |
| --- | --- | --- |
| Systems engineering | [0](#course-physical-engineering-ch0), [27](#course-physical-engineering-ch27) | [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) |
| Dimensional analysis and system dynamics | [1](#course-physical-engineering-ch1), [2](#course-physical-engineering-ch2) | [MIT 2.003 Dynamics and Control I](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/) |
| Signals and systems | [3](#course-physical-engineering-ch3), [16](#course-physical-engineering-ch16) | [MIT 6.003 Signals and Systems](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/) |
| Strength of materials and vibrations | [4](#course-physical-engineering-ch4), [5](#course-physical-engineering-ch5), [6](#course-physical-engineering-ch6) | [MIT 2.001 Mechanics and Materials I](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/) |
| Heat transfer and thermodynamics | [7](#course-physical-engineering-ch7), [8](#course-physical-engineering-ch8), [9](#course-physical-engineering-ch9) | [Lienhard, A Heat Transfer Textbook (free)](https://ahtt.mit.edu/) |
| Micrometeorology | [10](#course-physical-engineering-ch10) | [Foken, Micrometeorology](https://link.springer.com/book/10.1007/978-3-642-25440-6) |
| Circuits and RF | [12](#course-physical-engineering-ch12), [17](#course-physical-engineering-ch17) | [MIT 6.002 Circuits and Electronics](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/) |
| Optical engineering and instrumentation | [13](#course-physical-engineering-ch13), [14](#course-physical-engineering-ch14), [15](#course-physical-engineering-ch15) | [Schott, Remote Sensing: The Image Chain Approach](https://global.oup.com/academic/product/remote-sensing-9780195178173) |
| Materials and semiconductors | [18](#course-physical-engineering-ch18), [19](#course-physical-engineering-ch19) | [MIT 3.091 Introduction to Solid-State Chemistry](https://ocw.mit.edu/courses/3-091-introduction-to-solid-state-chemistry-fall-2018/) |
| Control and estimation | [20](#course-physical-engineering-ch20), [21](#course-physical-engineering-ch21), [22](#course-physical-engineering-ch22) | [Åström and Murray, Feedback Systems (free)](https://fbswiki.org/) |
| Metrology and design | [23](#course-physical-engineering-ch23), [24](#course-physical-engineering-ch24) | [JCGM 100, the GUM](https://www.bipm.org/en/committees/jc/jcgm/publications) |
| Calibration and reliability | [25](#course-physical-engineering-ch25), [26](#course-physical-engineering-ch26) | [CEOS calibration and validation](https://calvalportal.ceos.org/) |
:::

(course-physical-engineering-pillars)=
## The pillars, checked

:::{table} The five engineering sciences, the four classic branches and the methodology, and the chapters that teach them.
:label: tbl-course-physical-engineering-pillars
| Pillar | Chapters | Note |
| --- | --- | --- |
| Solid and structural mechanics | [4](#course-physical-engineering-ch4), [5](#course-physical-engineering-ch5), [6](#course-physical-engineering-ch6) | statics as the $\vect{a} = 0$ limit |
| Thermal and fluid sciences | [7](#course-physical-engineering-ch7)–[10](#course-physical-engineering-ch10) | fluid-mechanics theory from [physics 6–11](#course-physics-ch6) |
| Materials science | [6](#course-physical-engineering-ch6), [18](#course-physical-engineering-ch18), [19](#course-physical-engineering-ch19) | |
| Circuits, signals and devices | [12](#course-physical-engineering-ch12), [15](#course-physical-engineering-ch15), [16](#course-physical-engineering-ch16), [17](#course-physical-engineering-ch17) | digital logic belongs to [Engineering](#course-engineering) |
| Systems, control and computation | [0](#course-physical-engineering-ch0), [2](#course-physical-engineering-ch2), [3](#course-physical-engineering-ch3), [20](#course-physical-engineering-ch20)–[22](#course-physical-engineering-ch22), [24](#course-physical-engineering-ch24), [27](#course-physical-engineering-ch27) | FEM and CFD are [numerical methods](#course-numerical-methods) |
| Civil · mechanical · electrical · chemical | 4–6 · 4–10, 20, 21 · 12–17, 19 · 9, 11 | geotechnics, water networks, separations and process plants are out of scope |
| Conservation + constitutive law + boundary conditions | [2](#course-physical-engineering-ch2), [physics 3](#course-physics-ch3) | |
| Flux = −property × gradient | [7](#course-physical-engineering-ch7) | the gradient-flux row of the [maths spine](#course-physics-spine) |
| Abstraction, trade-offs, margins and V&V | every layer-2 cell; [24](#course-physical-engineering-ch24); [6](#course-physical-engineering-ch6), [20](#course-physical-engineering-ch20), [23](#course-physical-engineering-ch23), [26](#course-physical-engineering-ch26), [27](#course-physical-engineering-ch27) | |
:::

(course-physical-engineering-stack)=
## Where GeoStack meets this course

:::{table} Where GeoStack meets this course.
:label: tbl-course-physical-engineering-stack
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| the instrument as a forward model | **radtrax** | [14](#course-physical-engineering-ch14), [15](#course-physical-engineering-ch15), [25](#course-physical-engineering-ch25) | spectral response, noise and calibration as parts of the model |
| state estimation | **filterax, vardax** | [22](#course-physical-engineering-ch22) | the Kalman filter on hardware, before it is a field |
| error budgets and trades | the knowledge base's error-budget, trade-study, feedback and detector-noise strategies | [15](#course-physical-engineering-ch15), [20](#course-physical-engineering-ch20), [23](#course-physical-engineering-ch23), [24](#course-physical-engineering-ch24) | the budget and the front as reusable steps |
| scoring | **GeoBench** | [27](#course-physical-engineering-ch27) | controlled releases as validation |
| No home yet | **thermal networks, structures, link budgets** | [2](#course-physical-engineering-ch2), [4](#course-physical-engineering-ch4)–[8](#course-physical-engineering-ch8), [17](#course-physical-engineering-ch17) | hardware design the stack does not carry |
:::

(course-physical-engineering-code-conventions)=
## Code conventions

Each card's sketch sizes one part of the imager: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, and the shape it produces. Values are illustrative, of the right size for a small SWIR imager at 500 km; nothing has been run. The imports and constants are those of the [physics course](#course-physics-code-conventions).

(course-physical-engineering-part-1)=
## Part I · From law to design

Design starts from a requirement, not a formula; then come the two great unifiers of engineering, scaling and the lumped ODE that mechanical, electrical, thermal and fluid systems share.

**TL;DR.** Design starts from a requirement, not a formula. Then come the two big unifiers: Π groups, which let you scale and compare designs, and the discovery that mechanical, electrical, thermal and fluid systems all reduce to the same lumped ODE. Learn that ODE once and you can analyse the other three.

**ELI5.** A spring with a weight, an electric circuit and a pot of cooling soup behave the same way: they store something, lose some of it, and wiggle or settle. Understand one and you have understood all of them.

(course-physical-engineering-ch0)=
### 0 · Requirements first

**Core** · from a science question to a specification · stages 1 · Requirement

{span .gs-co-meta}`cell Coupled · L3 · route both · pass 1 · traditionally systems engineering`

A satellite instrument is defined by what it must let a scientist decide: here, which facilities leak more than about 100 kg h⁻¹. That decision becomes a detection limit, which becomes a signal-to-noise ratio, a ground sample distance, a spectral resolution, a swath and a revisit. Writing that flow-down first means every later chapter has a number to meet and a reason for it.

:::{tip} In plain words
Before building anything, write down what it is for and how good it has to be. Then break that into smaller targets for each part, so each part knows what it must do.
:::

Builds on
: nothing: start here

Reduced model from
: Physics for Earth scientists [0 · Question first](#course-physics-ch0)

Starting model (layer 2)
: a requirement tree: mission objective → measurement requirements (detection limit $Q_{min}$, GSD, revisit) → instrument requirements (SNR, spectral resolution, swath) → subsystem budgets

Validity switch
: each requirement is verifiable by test, analysis, inspection or demonstration; a requirement that cannot be verified is a wish

Margin (layer 3)
: each derived requirement carries a margin over what the flow-down needs, typically 20–30 % early in design

Concepts
: mission objectives; measurement and instrument requirements; flow-down and traceability; verifiability; margins and contingency; the requirement-to-test matrix.

Trade-offs
: Tight requirements early fix the design before its physics is understood; loose ones let it drift.

Geoscience
: For methane: a 100 kg h⁻¹ source in a 3 m s⁻¹ wind gives a column enhancement of a few hundred ppm·m over a 30 m pixel; seeing it needs a per-pixel retrieval precision of about 2–5 % of the background column.

ML
: A learned detector's requirement is a false-alarm rate and a detection probability at a given source rate, which is exactly this flow-down written for an algorithm.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A requirements table; a spreadsheet or a Sheets artifact.

In GeoStack
: The methane campaign's phases and the modelling course's question-first chapter.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [0 · Question first](#course-modelling-ch0)

Engineering
: [0 · Why engineering](#course-engineering-ch0)

Across scales
: Mission (years), instrument (a decade of design), subsystem (months), part (weeks).
:::

:::{caution} Pitfall
Writing requirements on the solution (\"a 15 cm telescope\") instead of on the need (\"SNR ≥ 200 at 2.3 µm over 30 m\").
:::

::::{exercise} Build
:label: course-physical-engineering-build-0
:nonumber:
Flow the 100 kg h⁻¹ detection limit down to a column-enhancement threshold and a per-pixel SNR requirement.
::::

::::{solution} course-physical-engineering-build-0
:class: dropdown
Q is the source rate, U the wind speed, w the pixel size; the integrated mass enhancement ΔΩ over one pixel downwind is about Q / (U w); the background column Ω_b of methane is about 1.9 ppm × 8 km.

```python
# Shapes: scalars

# column mass enhancement ΔΩ ≈ Q / (U w)   [kg m⁻²]
q_rate = 100.0 / 3600.0
delta_omega = q_rate / (3.0 * 30.0)
# → ()

# background column Ω_b ≈ 1.9e-6 · (p_s / g) · (M_CH4 / M_air)   [kg m⁻²]
omega_b = 1.9e-6 * (101325.0 / 9.81) * (16.0 / 29.0)
# → ()

# fractional enhancement ΔΩ / Ω_b, and the SNR that sees it at 3σ   [–]
fraction = delta_omega / omega_b
snr_needed = 3.0 / fraction
# → ()
```
::::

(course-physical-engineering-ch1)=
### 1 · Scaling for design

**Core** · Π groups, similarity and scale models · stages 1 · Requirement

{span .gs-co-meta}`cell Coupled · L2 · route both · pass 1 · traditionally dimensional analysis`

Scaling laws let an engineer size a design from one that already works: signal grows with aperture area and pixel area, noise with their square roots, mass with volume. Written as Π groups they say which changes are free and which cost, and how a ground prototype relates to the flight unit.

:::{tip} In plain words
If you know how one camera performs, you can predict a bigger or smaller one by how its sizes scale, without building it. Doubling the lens width collects four times the light.
:::

Builds on
: [0 · Requirements first](#course-physical-engineering-ch0)

Reduced model from
: Physics for Earth scientists [1 · Units, dimensions and Buckingham Π](#course-physics-ch1)

Starting model (layer 2)
: Buckingham Π applied to a design: performance $\Pi_0 = F(\Pi_1, \dots)$ in the groups of size, speed and material

Validity switch
: similarity holds when every group of the prototype matches the full scale; matching all of them is usually impossible, so the dominant groups are matched and the rest corrected

Margin (layer 3)
: a scaling exponent with an uncertainty gives a sized part with an uncertainty; extrapolating far from the reference widens it

Concepts
: power laws and their exponents; signal and noise scaling with aperture and pixel size; similarity; scale models and wind tunnels; the square–cube law for mass and stiffness.

Trade-offs
: Scaling from a reference design is fast and inherits its assumptions; a new regime needs first principles.

Geoscience
: Shrinking the pixel from 60 m to 30 m quarters the light per pixel: to keep the SNR, the aperture area or integration time must grow four times.

ML
: Scaling laws for neural networks (loss against parameters and data) are the same method applied to models instead of hardware.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Log–log fits; a reference-design table.

In GeoStack
: Algorithms chapter 2 on scale and resolution.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [3 · Modeling Earth's Scales](#course-maths-m3)

Mathematical modelling
: [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Algorithms
: [2 · Scale and resolution: multiscale thinking](#course-algorithms-ch2)

Across scales
: A lab breadboard, an engineering model, the flight unit.
:::

:::{caution} Pitfall
Scaling a structure's mass with length cubed while its stiffness scales differently, and missing the resonance that appears at full size.
:::

::::{exercise} Build
:label: course-physical-engineering-build-1
:nonumber:
Scale the imager's aperture from a 60 m reference design to 30 m pixels at the same SNR, holding integration time fixed.
::::

::::{solution} course-physical-engineering-build-1
:class: dropdown
D₀ is the reference aperture at pixel size w₀; for shot-noise-limited signal, SNR ∝ D w √t, so keeping SNR at a new w needs D = D₀ w₀ / w.

```python
# Shapes: scalars

# SNR ∝ D w √t  ⇒  D = D₀ (w₀ / w) at fixed SNR and t   [m]
aperture = d_ref * (60.0 / 30.0)
# → ()

# mass of the telescope scales roughly as D³   [kg]
mass = m_ref * (aperture / d_ref) ** 3
# → ()
```
::::

(course-physical-engineering-ch2)=
### 2 · One ODE, four disciplines

**Core** · lumped mechanical, electrical, thermal and fluid elements · stages 3 · Platform

{span .gs-co-meta}`cell Control · L2 · route both · pass 1 · traditionally system dynamics`

A mass on a spring with a damper, an inductor–capacitor–resistor circuit, a thermal mass with a conductance to a radiator, and a tank with an inflow are all one second- or first-order ODE: a store, a dissipator and a driver. Once a subsystem is lumped, its natural frequency, time constant and damping ratio say everything about how it responds, whatever it is made of.

:::{tip} In plain words
Springs, circuits, heaters and water tanks all fill up, leak and sometimes wobble. They follow the same simple rule, so a trick learned on one works on all.
:::

Builds on
: [1 · Scaling for design](#course-physical-engineering-ch1)

Reduced model from
: Physics for Earth scientists [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4)

Starting model (layer 2)
: $m\ddot{x} + b\dot{x} + kx = F(t)$ is $L\ddot{q} + R\dot{q} + q/C = V(t)$; first order: $C\dot{T} = -G(T - T_0) + P$, time constant $\tau = C/G$

Validity switch
: lumping is valid when the body's internal response is fast compared with its exchange, $Bi = hL/k \ll 1$ for heat, $L \ll \lambda$ for circuits

Margin (layer 3)
: natural frequency $\omega_n = \sqrt{k/m}$ and damping ratio $\zeta = b/(2\sqrt{km})$ set the overshoot and settling; keep $\omega_n$ away from forcing frequencies

Concepts
: effort and flow variables; capacitances, inertances and resistances in four domains; the analogy table; first- and second-order responses; time constants, natural frequency and damping.

Trade-offs
: A lumped model gives closed forms and misses every gradient inside the lump.

Geoscience
: The imager's detector, cold finger and radiator form a first-order thermal network with a time constant of tens of minutes: after an eclipse the detector takes about three time constants to settle.

ML
: Learned dynamics models in many disciplines are the same lumped ODE with a learned right-hand side.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax; the analogy table.

In GeoStack
: The time steppers of numerical-methods chapter 20.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Operators
: [7 · Solution operators and propagators](#course-operators-ch7)

Across scales
: A detector (seconds), a radiator (minutes), the spacecraft (an orbit).
:::

:::{caution} Pitfall
Lumping a body whose Biot number is near one and missing the hot spot inside it.
:::

::::{exercise} Build
:label: course-physical-engineering-build-2
:nonumber:
Model the detector's thermal mass and its link to the radiator as a first-order system and find how long it takes to settle after eclipse.
::::

::::{solution} course-physical-engineering-build-2
:class: dropdown
C is the detector assembly's heat capacity, G its conductance to the radiator, P the heat load and T_r the radiator temperature; τ = C / G.

```python
# Shapes: N_t steps

# time constant τ = C / G   [s]
tau = heat_capacity / conductance
# → ()

# step response T(t) = T_r + P/G + (T₀ − T_r − P/G) e^(−t/τ)   [K]
t_final = t_radiator + power / conductance
temp = t_final + (t_start - t_final) * jnp.exp(-time / tau)
# → (N_t,)

# settled within 0.1 K after   [s]
settle = tau * jnp.log(jnp.abs(t_start - t_final) / 0.1)
# → ()
```
::::

(course-physical-engineering-ch3)=
### 3 · Linear systems

**Core** · transfer functions, Fourier and Laplace, frequency response · stages 4 · Pointing

{span .gs-co-meta}`cell Control · L2 · route both · pass 1 · traditionally signals and systems`

A linear, time-invariant system is completely described by its response to one input: an impulse in time, or a sinusoid at each frequency. The Laplace transform turns its ODE into a ratio of polynomials, the transfer function; poles say how it rings and decays, and a Bode plot says how much of each frequency gets through. Pointing, filtering and detector readout are all designed this way.

:::{tip} In plain words
Shake a system gently at different speeds and see how much it shakes back. That one picture tells you how it will respond to any shake at all.
:::

Builds on
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2)

Reduced model from
: Physics for Earth scientists [10 · Waves](#course-physics-ch10)

Starting model (layer 2)
: for an LTI system $y = h * u$; in Laplace form $Y(s) = H(s)U(s)$ with $H(s) = \omega_n^2/(s^2 + 2\zeta\omega_n s + \omega_n^2)$ for a second-order system

Validity switch
: linear for small signals about an operating point; time-invariant over the timescale of interest; the frequency response $H(i\omega)$ is valid when transients have decayed

Margin (layer 3)
: bandwidth and attenuation at the frequencies of disturbances; poles in the left half-plane for stability

Concepts
: convolution and impulse response; the Laplace transform (maths box); transfer functions; poles and zeros; frequency response and Bode plots; filters.

Trade-offs
: Linear analysis is complete for small signals and silent on saturation, which is where actuators fail.

Geoscience
: Reaction-wheel jitter at 50–200 Hz passes into the line of sight through the structure's transfer function; the imager's pointing budget (chapter 21) is a Bode plot.

ML
: Convolutional layers are learned LTI filters; their frequency response is where to look when they fail on unseen data.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: scipy.signal; jnp.fft.

In GeoStack
: Numerical-methods chapters 5 and 19; operators chapter 4.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [9 · Cyclicity and Climate](#course-maths-m9)

Numerical methods
: [5 · Transforms](#course-numerical-methods-ch5); [19 · Frequency](#course-numerical-methods-ch19)

Operators
: [4 · Change of basis: transforms](#course-operators-ch4)

Across scales
: Detector readout (kHz), jitter (Hz to hundreds of Hz), thermal (mHz).
:::

:::{caution} Pitfall
Designing in the frequency domain for a system that saturates.
:::

::::{exercise} Build
:label: course-physical-engineering-build-3
:nonumber:
Compute the frequency response of a second-order mount and the attenuation it gives a 100 Hz wheel disturbance.
::::

::::{solution} course-physical-engineering-build-3
:class: dropdown
ω_n and ζ are the mount's natural frequency and damping ratio, ω the forcing frequencies; |H(iω)| is the gain.

```python
# Shapes: N_ω frequencies

# H(iω) = ω_n² / (ω_n² − ω² + 2iζω_nω)   [–]
s = 1j * omega_grid
transfer = omega_n**2 / (s**2 + 2.0 * zeta * omega_n * s + omega_n**2)
# → (N_ω,)

# gain in decibels 20 log₁₀|H|   [dB]
gain_db = 20.0 * jnp.log10(jnp.abs(transfer))
# → (N_ω,)

# attenuation at the wheel's 100 Hz   [dB]
at_wheel = jnp.interp(2.0 * jnp.pi * 100.0, omega_grid, gain_db)
# → ()
```
::::

(course-physical-engineering-part-2)=
## Part II · Structures and mechanisms

The instrument has to hold its shape: statics and beams give stiffness and strength, modal analysis keeps launch from hitting a resonance, and fatigue and safety factors cover what the clean theory misses.

**TL;DR.** The instrument has to hold its shape. Statics and beam theory give stiffness and strength. Modal analysis checks that launch vibrations do not hit a resonance. Fatigue and safety factors cover what the clean theory misses.

**ELI5.** Rockets shake hard. If the camera's frame wobbles at the same rhythm as the rocket, it can shake itself apart, like a singer shattering a wine glass. We design it to wobble at a different rhythm.

(course-physical-engineering-ch4)=
### 4 · Statics, beams, plates and buckling

**Core** · equilibrium as the a = 0 limit; Euler–Bernoulli; the optical bench · stages 3 · Platform

{span .gs-co-meta}`cell Mech · L2–L3 · route both · pass 1 · traditionally strength of materials`

Statics balances forces and moments; beam theory turns three-dimensional elasticity into one equation for the deflection of a slender member; buckling is the load at which a compressed member stops being stable. Together they size the optical bench that must hold the telescope's mirrors within micrometres.

:::{tip} In plain words
A shelf sags under books, and a thin pole pushed from its ends suddenly bends sideways. Engineers compute how much and when, so the camera's frame stays straight.
:::

Builds on
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2)

Reduced model from
: Physics for Earth scientists [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4); Physics for Earth scientists [5 · Stress, strain and elasticity](#course-physics-ch5)

Starting model (layer 2)
: Euler–Bernoulli: $EI\frac{d^4w}{dx^4} = q(x)$; cantilever tip deflection $\delta = PL^3/(3EI)$; Euler buckling load $P_{cr} = \pi^2EI/(KL)^2$

Validity switch
: slender ($L/h > 10$) and small deflection ($\delta \ll h$); otherwise plate or 3D elasticity

Margin (layer 3)
: factor of safety on yield and buckling, typically 1.25 on yield and 1.4 on ultimate for flight hardware

Concepts
: free-body diagrams; equilibrium; bending moment and shear; second moment of area; deflection; buckling; plates; stiffness-to-mass.

Trade-offs
: A stiffer bench is heavier; a lighter one bends more under gravity on the ground than in orbit, so it must be aligned for zero gravity.

Geoscience
: Gravity release: an optical bench aligned on the ground springs back by micrometres in orbit; the deflection formula says by how much.

ML
: Surrogate models of finite-element structures are used for fast design sweeps; they must reproduce buckling, a sharp transition.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Closed forms; finite elements for the check.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [15 · Finite elements](#course-numerical-methods-ch15)

Across scales
: A bracket (mm), the bench (m), the spacecraft (several m).
:::

:::{caution} Pitfall
Sizing for strength and forgetting stiffness, so the part survives and the image blurs.
:::

::::{exercise} Build
:label: course-physical-engineering-build-4
:nonumber:
Size the bench's cross-section so that its 1 g sag is below 5 µm, and check its buckling margin under launch load.
::::

::::{solution} course-physical-engineering-build-4
:class: dropdown
The bench is a cantilever of length L, Young's modulus E, second moment I = b h³ / 12 for width b and depth h, carrying the telescope's weight P = m g.

```python
# Shapes: N_h candidate depths

# I = b h³ / 12   [m⁴]
inertia = width * depth**3 / 12.0
# → (N_h,)

# 1 g sag δ = P L³ / (3 E I)   [m]
sag = mass * g * length**3 / (3.0 * youngs * inertia)
# → (N_h,)

# Euler load for a fixed–free column, P_cr = π² E I / (2L)²   [N]
p_critical = jnp.pi**2 * youngs * inertia / (2.0 * length) ** 2
# → (N_h,)

# smallest depth (depths ascending) with δ < 5 µm; NaN if none is stiff enough   [m]
stiff = sag < 5.0e-6
depth_needed = jnp.where(jnp.any(stiff), depth[jnp.argmax(stiff)], jnp.nan)
# → ()
```
::::

(course-physical-engineering-ch5)=
### 5 · Vibration and modes

**Core** · launch loads, resonance and modal analysis · stages 3 · Platform

{span .gs-co-meta}`cell Mech · L3 · route both · pass 2 · traditionally mechanical vibrations`

A structure vibrates in normal modes, each with a natural frequency and a shape; a launch vehicle shakes it across a band of frequencies; if a mode sits in that band with little damping, the response is amplified by the quality factor $Q$. Launch providers therefore set a minimum first natural frequency, and the instrument is designed to sit above it.

:::{tip} In plain words
Every object has notes it likes to ring at. A rocket shakes at certain notes too; if the camera rings at the same note, the shaking builds up. So the camera is made stiff enough to ring higher than the rocket shakes.
:::

Builds on
: [3 · Linear systems](#course-physical-engineering-ch3); [4 · Statics, beams, plates and buckling](#course-physical-engineering-ch4)

Reduced model from
: Physics for Earth scientists [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4); Physics for Earth scientists [10 · Waves](#course-physics-ch10)

Starting model (layer 2)
: $\mat{M}\ddot{\vect{x}} + \mat{K}\vect{x} = 0$ gives modes $\mat{K}\vect{\phi}_i = \omega_i^2\mat{M}\vect{\phi}_i$; a single mode under base excitation has amplification $Q = 1/(2\zeta)$ at resonance

Validity switch
: linear modes for small amplitudes; Miles' equation for random vibration $g_{rms} = \sqrt{\frac{\pi}{2}f_nQ \mathrm{PSD}(f_n)}$

Margin (layer 3)
: first mode above the launcher's requirement (often 100 Hz for a small instrument), with notching and qualification levels above acceptance

Concepts
: mass and stiffness matrices; the generalised eigenvalue problem; mode shapes; damping and $Q$; sine and random vibration; Miles' equation; qualification and acceptance testing.

Trade-offs
: Raising the first mode needs stiffness, which costs mass, which lowers the mode again.

Geoscience
: The imager's spectrometer slit must stay aligned to a fraction of a pixel through a 14 g rms random-vibration test.

ML
: Modal analysis is the eigenvalue problem that also gives Rossby waves and energy levels; learned structural models are tested on their first modes.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: jnp.linalg.eigh for the modes; finite elements.

In GeoStack
: The eigenvalue row of the maths spine.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11)

Numerical methods
: [2 · Linear algebra](#course-numerical-methods-ch2)

Operators
: [1 · Linear structure](#course-operators-ch1)

Across scales
: A bracket mode at kHz; the instrument's first mode near 100 Hz; the spacecraft's near 30 Hz.
:::

:::{caution} Pitfall
Testing to the average random-vibration level and missing a narrow resonance that amplifies it twentyfold.
:::

::::{exercise} Build
:label: course-physical-engineering-build-5
:nonumber:
Find the first two modes of a two-mass model of the instrument on its mount, and the random-vibration load on the first by Miles' equation.
::::

::::{solution} course-physical-engineering-build-5
:class: dropdown
Two masses m₁ (telescope) and m₂ (bench) on springs k₁ (mount) and k₂ (between them); the modes solve K φ = ω² M φ; ζ is the damping ratio and PSD the launcher's input spectrum at f₁.

```python
# Shapes: two degrees of freedom

# M, K   [kg], [N m⁻¹]
mass_matrix = jnp.diag(jnp.array([m1, m2]))
stiffness = jnp.array([[k1 + k2, -k2], [-k2, k2]])
# → (2, 2) each

# K φ = ω² M φ  →  natural frequencies f = ω / 2π   [Hz]
l_inv = jnp.diag(1.0 / jnp.sqrt(jnp.diag(mass_matrix)))
omega_sq = jnp.linalg.eigvalsh(l_inv @ stiffness @ l_inv)
freqs = jnp.sqrt(omega_sq) / (2.0 * jnp.pi)
# → (2,)

# Miles: g_rms = √(π/2 · f₁ · Q · PSD(f₁)),  Q = 1/(2ζ)   [g]
g_rms = jnp.sqrt(jnp.pi / 2.0 * freqs[0] * (1.0 / (2.0 * zeta)) * psd_at_f1)
# → ()
```
::::

(course-physical-engineering-ch6)=
### 6 · Fatigue, fracture and factors of safety

*Elective* · what the clean theory misses · stages 3 · Platform

{span .gs-co-meta}`cell Mech · L3 · route classic · pass 2 · traditionally machine design`

Parts that survive one load can fail after a million smaller ones (fatigue), and a crack grows when the stress at its tip exceeds what the material can take (fracture). Factors of safety, derating and inspection intervals are how engineering keeps margin against both, and against loads and materials known only statistically.

:::{tip} In plain words
Bend a paperclip once and it is fine; bend it a hundred times and it snaps. Engineers plan for the snapping, and build in extra strength for what they do not know.
:::

Builds on
: [4 · Statics, beams, plates and buckling](#course-physical-engineering-ch4); [5 · Vibration and modes](#course-physical-engineering-ch5)

Reduced model from
: Physics for Earth scientists [5 · Stress, strain and elasticity](#course-physics-ch5)

Starting model (layer 2)
: S–N curve $N = C\sigma_a^{-m}$; Miner's rule $\sum n_i/N_i < 1$; fracture when stress intensity $K = Y\sigma\sqrt{\pi a} \geq K_{IC}$

Validity switch
: high-cycle fatigue below yield; linear-elastic fracture mechanics when the plastic zone is small compared with the crack

Margin (layer 3)
: factor of safety $FoS = $ capacity / demand, or a reliability index $\beta$ from the distributions of both

Concepts
: stress amplitude and mean stress; S–N curves; Miner's rule; stress concentrations; fracture toughness; crack growth; deterministic and probabilistic safety factors.

Trade-offs
: A large factor of safety buys robustness with mass; a probabilistic margin buys mass back with data about the loads.

Geoscience
: Thermal cycling every orbit (about 5000 a year) fatigues the solder joints of the focal plane.

ML
: Remaining-life prediction from sensor data is a common ML task; its labels are failures, which are rare.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Material handbooks; Monte Carlo over load and strength.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18)

Algorithms
: [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22)

Across scales
: A solder joint, a bracket, a structure over a mission's life.
:::

:::{caution} Pitfall
Using a factor of safety as a substitute for knowing the load.
:::

::::{exercise} Build
:label: course-physical-engineering-build-6
:nonumber:
Count the thermal cycles of a five-year mission and check a solder joint's fatigue life by Miner's rule.
::::

::::{solution} course-physical-engineering-build-6
:class: dropdown
n_orbits is the number of orbits in five years; C and m are the joint's S–N constants and σ_a its stress amplitude per cycle.

```python
# Shapes: scalars

# cycles in five years at 95 min per orbit   [–]
cycles = 5.0 * 365.25 * 24.0 * 60.0 / 95.0
# → ()

# cycles to failure N = C σ_a^(−m)   [–]
n_fail = c_sn * sigma_a ** (-m_sn)
# → ()

# Miner damage D = n / N, with a factor of four on life   [–]
damage = 4.0 * cycles / n_fail
# → ()
```
::::

(course-physical-engineering-part-3)=
## Part III · Thermal and fluid systems

Detectors need to be cold and optics need a steady temperature; heat-transfer modes and the Biot number decide when a lumped thermal model is enough, and cycles do the cooling. The electives aim the same tools outward, at the atmosphere.

**TL;DR.** Detectors need to be cold and optics need to stay at a steady temperature. Heat-transfer modes and the Biot number decide when a lumped thermal model is good enough. Cycles such as cryocoolers do the cooling. The geo electives aim the same tools outward: measuring fluxes from a tower, and treating the atmosphere as a reactor that slowly destroys methane.

**ELI5.** In space one side of the satellite bakes and the other freezes. The camera has to stay comfortable in between, so we give it radiators to shed heat and a tiny fridge to keep its eyes cold.

(course-physical-engineering-ch7)=
### 7 · Heat and mass transfer

**Core** · conduction, convection and radiation; the Biot number as the lumping switch · stages 3 · Platform

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 1 · traditionally heat transfer`

Heat moves by conduction through solids, by convection in fluids and by radiation across empty space; in orbit there is no convection, so conduction and radiation are all there is. The Biot number says whether a part is one temperature or has gradients; thermal resistances in series and parallel turn a spacecraft into a network.

:::{tip} In plain words
Heat travels three ways: through touching things, carried by moving air or water, and as glow across empty space. In space only two of those work, so engineers plan exactly where every watt goes.
:::

Builds on
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2)

Reduced model from
: Physics for Earth scientists [3 · The conservation template](#course-physics-ch3); Physics for Earth scientists [12 · The laws of thermodynamics](#course-physics-ch12); Physics for Earth scientists [19 · Blackbody radiation](#course-physics-ch19)

Starting model (layer 2)
: Fourier conduction $q = -k\nabla T$; Newton cooling $q = h(T - T_\infty)$; radiation between surfaces $q = \varepsilon\sigma(T_1^4 - T_2^4)$; Fick for mass, $J = -D\nabla C$

Validity switch
: $Bi = hL/k \ll 1$: the body is lumped; linearised radiation $h_r = 4\varepsilon\sigma T^3$ for small $\Delta T$

Margin (layer 3)
: thermal margins between predicted and allowed temperatures, typically ±10 K for qualification, ±5 K for acceptance

Concepts
: conduction, convection and radiation; thermal resistance networks; the Biot number; view factors; linearised radiation; mass transfer by the same laws; the heat-transfer analogy table.

Trade-offs
: A full thermal model resolves every gradient and takes days to run; a node network takes seconds and needs judgement about where the nodes go.

Geoscience
: The imager's radiator rejects the detector's heat to space at about 150–200 K; in sunlight a stray view of the Earth can add tens of watts.

ML
: Thermal surrogate models speed up orbit-by-orbit design sweeps; they must conserve energy across the network.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A node network in JAX; ESATAN-style tools for the full model.

In GeoStack
: The gradient-flux row of the maths spine.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [14 · Heat and Diffusion](#course-maths-m14)

Numerical methods
: [13 · Finite volumes](#course-numerical-methods-ch13)

Earth system chemistry and biology
: [4 · Gases and solutions](#course-chemistry-biology-ch4)

Across scales
: A detector chip, the cold finger, the radiator, the spacecraft.
:::

:::{caution} Pitfall
Treating a long, thin cold finger as lumped when its Biot number along its length is near one.
:::

::::{exercise} Build
:label: course-physical-engineering-build-7
:nonumber:
Build a three-node network (detector, cold finger, radiator) and find the detector's steady temperature.
::::

::::{solution} course-physical-engineering-build-7
:class: dropdown
Three nodes with heat loads P_i and conductances G_ij between them; the radiator (area A, emissivity ε) rejects εσA(T⁴ − T_s⁴) to deep space at T_s = 3 K. That term is linearised about a guess T₀, with its intercept q₀ = εσA(T₀⁴ − T_s⁴) and slope h_r = 4εσA T₀³, and the solve is repeated with T₀ set to the new radiator temperature until it stops changing.

```python
# Shapes: three nodes

# radiator rejection εσA(T⁴ − T_s⁴) ≈ q₀ + h_r (T − T₀)   [W]
def solve(t0):
    # slope h_r = 4 ε σ A T₀³   [W K⁻¹]
    h_rad = 4.0 * 0.9 * sigma_sb * area * t0**3
    # intercept q₀ = ε σ A (T₀⁴ − T_s⁴)   [W]
    q0 = 0.9 * sigma_sb * area * (t0**4 - 3.0**4)
    # conductances, with h_r on the radiator node   [W K⁻¹]
    g_matrix = jnp.array([[g12, -g12, 0.0], [-g12, g12 + g23, -g23], [0.0, -g23, g23 + h_rad]])
    # G T = P, with −q₀ + h_r T₀ moved to the radiator's load   [W]
    loads = jnp.array([p_det, p_finger, p_rad - q0 + h_rad * t0])
    return jnp.linalg.solve(g_matrix, loads)

# iterate the guess to consistency   [K]
temps = jnp.full(3, 150.0)
for _ in range(8):
    temps = solve(temps[2])
# → (3,)
```
::::

(course-physical-engineering-ch8)=
### 8 · Thermal control

**Core** · radiators, detector cooling and the thermal budget · stages 3 · Platform

{span .gs-co-meta}`cell Thermo · L3–L4 · route geo · pass 1 · traditionally spacecraft thermal design`

Thermal control holds every part within its limits through hot and cold cases: the hot case in sunlight with the Earth below, the cold case in eclipse. Radiators are sized for the hot case, heaters for the cold one, and the detector's temperature sets its dark current. The thermal budget is the table that shows each margin.

:::{tip} In plain words
Plan for the hottest moment and the coldest one. Make the radiator big enough for the hottest, add heaters for the coldest, and keep the camera's eye cold all the time.
:::

Builds on
: [7 · Heat and mass transfer](#course-physical-engineering-ch7)

Reduced model from
: Physics for Earth scientists [19 · Blackbody radiation](#course-physics-ch19); Physics for Earth scientists [24 · Electrons in solids](#course-physics-ch24)

Starting model (layer 2)
: radiator balance $\varepsilon\sigma A T_r^4 = Q_{int} + \alpha_s A_s S + \varepsilon A F_E\sigma T_E^4$ in the hot case

Validity switch
: orbit-averaged loads for sizing; transient analysis when the time constant is shorter than an eclipse

Margin (layer 3)
: radiator area with margin for degradation of coatings over the mission ($\alpha_s$ rising, $\varepsilon$ falling)

Concepts
: hot and cold cases; orbital heat loads (solar, albedo, Earth infrared); radiator sizing; coatings, MLI and heaters; detector cooling; the thermal budget table.

Trade-offs
: A bigger radiator gives a colder detector and needs more heater power in eclipse.

Geoscience
: The detector at about 150 K keeps dark current below the photon signal from a dark scene at 2.3 µm (physics chapter 24).

ML
: Anomaly detection on housekeeping temperatures flags failing heaters and degrading coatings before they matter.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The radiator equation; orbit heat-load tables.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [24 · Electrons in solids](#course-physics-ch24)

Across scales
: Orbit average and an eclipse of about 35 minutes.
:::

:::{caution} Pitfall
Sizing radiators with beginning-of-life coating properties, or giving a cold radiator a view of the Sun or the Earth: at 150 K it emits only about 24 W m⁻², so a few percent of sunlight or Earth view leaves nothing to reject.
:::

::::{exercise} Build
:label: course-physical-engineering-build-8
:nonumber:
Size the detector radiator for the hot case at end of life.
::::

::::{solution} course-physical-engineering-build-8
:class: dropdown
Q_int is the internal heat routed to the radiator. The radiator faces deep space: shaded from the Sun except at grazing incidence (cos θ = 0.02) and nearly edge-on to the Earth (view factor F_E = 0.05), because a radiator that sees much Sun or Earth absorbs more than it can emit at 150 K. α_s is its solar absorptance at beginning and end of life; the area at radiator temperature T_r is Q_int over the net rejection, and a case whose net rejection is not positive is infeasible at any area.

```python
# Shapes: scalars; two coating states

# absorbed per area: α_s S cos θ + ε F_E σ T_E⁴   [W m⁻²]
alpha_s = jnp.array([0.10, 0.25])
absorbed = alpha_s * 1361.0 * 0.02 + 0.85 * 0.05 * sigma_sb * 255.0**4
# → (2,)

# emitted per area ε σ T_r⁴   [W m⁻²]
emitted = 0.85 * sigma_sb * t_radiator**4
# → ()

# net rejection per area; it must be positive for any area to work   [W m⁻²]
net = emitted - absorbed
feasible = net > 0.0
# → (2,)

# area A = Q_int / net where feasible   [m²]
area = jnp.where(feasible, q_internal / net, jnp.inf)
# → (2,)
```
::::

(course-physical-engineering-ch9)=
### 9 · Cycles and fluid systems

*Elective* · cryocoolers, heat pumps and engines; pumps and heat exchangers · stages 3 · Platform

{span .gs-co-meta}`cell Thermo · L3–L4 · route both · pass 1 · traditionally engineering thermodynamics`

A refrigerator is a heat engine run backwards; its best possible performance is set by the two temperatures it works between (Carnot), and real cryocoolers reach a fraction of that. Pumps, pipes and heat exchangers move the heat with a pressure drop that costs power. On the classic route this is power plants and HVAC; on the instrument, it is the cryocooler that keeps the detector cold.

:::{tip} In plain words
A fridge pumps heat from a cold place to a warm one, and the colder you want it, the harder it has to work. Pipes and pumps carry heat around, and pushing fluid through them costs energy.
:::

Builds on
: [7 · Heat and mass transfer](#course-physical-engineering-ch7)

Reduced model from
: Physics for Earth scientists [12 · The laws of thermodynamics](#course-physics-ch12); Physics for Earth scientists [6 · Navier–Stokes and its switches](#course-physics-ch6)

Starting model (layer 2)
: Carnot limits: engine $\eta = 1 - T_C/T_H$; refrigerator $COP = T_C/(T_H - T_C)$; pipe pressure drop $\Delta p = f\frac{L}{D}\frac{\rho u^2}{2}$

Validity switch
: real cycles reach a fraction of Carnot (cryocoolers about 10–20 %); the friction factor $f = 64/Re$ in laminar flow, from the Moody chart in turbulent

Margin (layer 3)
: cooler power with margin for degradation; heat-exchanger area against pumping power

Concepts
: heat engines and refrigerators; the Carnot limit; Stirling and pulse-tube cryocoolers; pipe flow and pressure drop; heat exchangers and effectiveness; the area–pressure-drop trade.

Trade-offs
: Colder means less dark current and much more cooler power: from 150 K to 80 K the Carnot COP falls by more than half.

Geoscience
: Many SWIR imagers use a passive radiator; colder detectors for longer wavelengths need an active cryocooler, at tens of watts.

ML
: None directly.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The Carnot formula; manufacturer cooler curves.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [6 · Rates of Change](#course-maths-m6)

Physics for Earth scientists
: [12 · The laws of thermodynamics](#course-physics-ch12)

Across scales
: A cooler's cold tip (W); a power plant (GW): the same limits.
:::

:::{caution} Pitfall
Quoting a cooler's lift at its cold tip without the electrical power it draws.
:::

::::{exercise} Build
:label: course-physical-engineering-build-9
:nonumber:
Compare the electrical power to lift 1 W at 150 K and at 80 K, rejecting at 300 K, with a cooler at 15 % of Carnot.
::::

::::{solution} course-physical-engineering-build-9
:class: dropdown
T_C is the cold-tip temperature, T_H = 300 K the reject temperature, Q_C = 1 W the heat lifted; the cooler reaches 15 % of the Carnot COP.

```python
# Shapes: two cold temperatures

# Carnot COP = T_C / (T_H − T_C)   [–]
t_cold = jnp.array([150.0, 80.0])
cop_carnot = t_cold / (300.0 - t_cold)
# → (2,)

# electrical power W = Q_C / (0.15 COP_Carnot)   [W]
power = 1.0 / (0.15 * cop_carnot)
# → (2,)
```
::::

(course-physical-engineering-ch10)=
### 10 · Sampling the atmosphere

*Elective* · inlets, flow measurement and eddy covariance · stages 6 · Trust

{span .gs-co-meta}`cell Flow · L4 · route geo · pass 2 · traditionally micrometeorology`

Ground stations are instruments too, and they validate the satellite. An eddy-covariance tower measures a flux directly as the covariance of vertical wind and concentration at 10–20 Hz; it needs fast sensors, careful inlets and corrections for everything the reduced turbulence model assumes. Its flux is the ground truth an inversion is checked against.

:::{tip} In plain words
A tower with fast sensors can watch gusts carry gas up and down, and from that count how much is being released below it. That count is used to check what the satellite says.
:::

Builds on
: [7 · Heat and mass transfer](#course-physical-engineering-ch7)

Reduced model from
: Physics for Earth scientists [11 · Turbulence and closures](#course-physics-ch11); Physics for Earth scientists [16 · Fluctuations](#course-physics-ch16)

Starting model (layer 2)
: flux $F = \overline{w'c'}$, the time-averaged covariance of vertical-wind and concentration fluctuations

Validity switch
: stationary, horizontally homogeneous turbulence over the averaging period (30 min); footprint set by height and stability

Margin (layer 3)
: the energy-balance closure gap (typically 10–30 %) as the station's own error budget

Concepts
: Reynolds decomposition at a point; the covariance flux; sonic anemometers and fast analysers; coordinate rotation; spectral corrections; footprints; closure of the energy balance.

Trade-offs
: A tall tower sees a larger footprint and a less homogeneous one.

Geoscience
: Towers near oil and gas facilities and over wetlands give the fluxes that inventories and satellite inversions are compared with.

ML
: Gap-filling flux records with learned models is standard; the gaps are not random (rain, low turbulence at night).

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Covariances on 20 Hz records; footprint models.

In GeoStack
: No home yet; GeoBench could score inversions against tower fluxes.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Algorithms
: [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: 20 Hz samples; 30-minute fluxes; footprints of hundreds of metres.
:::

:::{caution} Pitfall
Reading a nighttime flux under stable, intermittent turbulence as if the theory still held.
:::

::::{exercise} Build
:label: course-physical-engineering-build-10
:nonumber:
Compute a half-hour methane flux from 20 Hz vertical wind and concentration, with the double rotation that zeroes the mean vertical wind.
::::

::::{solution} course-physical-engineering-build-10
:class: dropdown
u, v, w are the 20 Hz wind components and c the methane concentration over 30 minutes; rotate so that mean v and w are zero, then take the covariance.

```python
# Shapes: N samples (36 000 in 30 min at 20 Hz)

# first rotation: align x with the mean wind   [–]
theta = jnp.arctan2(jnp.mean(v), jnp.mean(u))
u1 = u * jnp.cos(theta) + v * jnp.sin(theta)
# → (N,)

# second rotation: zero the mean vertical wind   [–]
phi = jnp.arctan2(jnp.mean(w), jnp.mean(u1))
w2 = -u1 * jnp.sin(phi) + w * jnp.cos(phi)
# → (N,)

# flux F = mean(w′ c′)   [mol m⁻² s⁻¹]
flux = jnp.mean((w2 - jnp.mean(w2)) * (conc - jnp.mean(conc)))
# → ()
```
::::

(course-physical-engineering-ch11)=
### 11 · Reaction and transport (pointer)

*Elective* · the reactor view of the atmosphere: residence time and mixing · stages 1 · Requirement

{span .gs-co-meta}`cell Thermo · L2–L3 · route geo · pass 1 · traditionally chemical reaction engineering`

Chemical engineering sees any well-mixed volume with an inflow and a reaction as a reactor; the atmosphere is one, and methane's lifetime there is its residence time. The full treatment is [Earth system chemistry and biology chapter 11](#course-chemistry-biology-ch11); this card keeps only the reactor view an engineer needs to size an instrument's mission: how long a plume stays visible, and how fast a basin's excess is mixed away.

:::{tip} In plain words
Think of the air over a basin as a big stirred pot with gas poured in and blown out. How long the gas lasts in the pot decides how long you have to see it.
:::

Builds on
: [7 · Heat and mass transfer](#course-physical-engineering-ch7)

Reduced model from
: Earth system chemistry and biology [11 · The reaction term](#course-chemistry-biology-ch11)

Starting model (layer 2)
: stirred reactor: $V\dot{C} = F(C_{in} - C) - kVC + S$; residence time $\tau = V/F$

Validity switch
: well mixed when the mixing time is much shorter than $\tau$; plug flow when it is much longer

Margin (layer 3)
: revisit time shorter than the plume's visible lifetime

Concepts
: continuous stirred and plug-flow reactors; residence time; first-order loss; the Damköhler number; the atmosphere as a reactor.

Trade-offs
: The stirred-pot view gives one number per basin and hides where in the basin the source is.

Geoscience
: A Permian plume is blown out of a 30 km scene in a few hours: an imager has one overpass to catch it, which is why revisit and persistence matter.

ML
: None beyond the chemistry course's.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper.

In GeoStack
: plumax's box and plume models.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Earth system chemistry and biology
: [9 · Fast and slow](#course-chemistry-biology-ch9); [11 · The reaction term](#course-chemistry-biology-ch11)

Across scales
: A plume (hours), a basin (days), the globe (a decade).
:::

:::{caution} Pitfall
Reading methane's decade-long chemical lifetime as the time a plume stays visible.
:::

::::{exercise} Build
:label: course-physical-engineering-build-11
:nonumber:
Compute how long a plume stays inside a 30 km scene at 3 m s⁻¹, and compare it with methane's chemical lifetime.
::::

::::{solution} course-physical-engineering-build-11
:class: dropdown
L is the scene's length and U the wind speed; τ_flush = L / U; methane's chemical lifetime is about nine years.

```python
# Shapes: scalars

# flushing time τ = L / U   [h]
flushing = 30.0e3 / 3.0 / 3600.0
# → ()

# ratio to the chemical lifetime   [–]
ratio = flushing / (9.0 * 365.25 * 24.0)
# → ()
```
::::

(course-physical-engineering-part-4)=
## Part IV · Optics, detectors and signals

Light comes in through optics, is split by a spectrometer, becomes electrons in a detector and bits in an ADC; at every step noise is added and information lost, and the SNR equation ties the chain together.

**TL;DR.** Light comes in through optics, is split by a spectrometer, becomes electrons in a detector and becomes bits in an ADC. At every step noise is added and information is lost. The SNR equation ties the whole chain together, and the L ≪ λ switch says when circuits stop being simple.

**ELI5.** It is a relay race: light hands over to electrons, electrons hand over to numbers. Every handoff drops a little of the baton, and the job is to make sure enough of it reaches the finish to see the plume.

(course-physical-engineering-ch12)=
### 12 · Circuits and power

**Core** · the quasi-static limit L ≪ λ that gives Kirchhoff's laws; the power budget · stages 3 · Platform, 5 · Data

{span .gs-co-meta}`cell E&M · L2 · route both · pass 1 · traditionally circuit analysis`

When a circuit is much smaller than the wavelength of its signals, Maxwell's equations reduce to Kirchhoff's laws and lumped resistors, capacitors and inductors. That is how detector readouts and power systems are designed. The power budget then sums every load against what the solar arrays and batteries supply through sunlight and eclipse.

:::{tip} In plain words
Small circuits follow two simple rules: what flows into a junction flows out, and voltages around a loop add to zero. A satellite also needs enough sunshine-powered electricity, stored in batteries for when it passes into Earth's shadow.
:::

Builds on
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2)

Reduced model from
: Physics for Earth scientists [17 · Maxwell and Lorentz](#course-physics-ch17)

Starting model (layer 2)
: Kirchhoff: $\sum I = 0$ at a node, $\sum V = 0$ round a loop; Ohm $V = IR$; capacitor $I = C\dot{V}$; inductor $V = L\dot{I}$

Validity switch
: $L \ll \lambda$: the circuit is lumped; at $L \sim \lambda$ it becomes a transmission line (chapter 17)

Margin (layer 3)
: power margin of 20–30 % over the orbit-averaged load; battery depth of discharge within cycle-life limits

Concepts
: Kirchhoff's laws; RC and RLC circuits; impedance; the quasi-static limit; solar arrays and their degradation; batteries and depth of discharge; the orbit-average power budget.

Trade-offs
: Bigger arrays mean more drag and mass; deeper battery cycling means a shorter battery life.

Geoscience
: The imager draws most of its power while imaging (a few minutes per orbit) and while its cooler runs (always); the battery carries both through 35 minutes of eclipse.

ML
: None directly; power telemetry feeds anomaly detection.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; SPICE for circuits.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [17 · Maxwell and Lorentz](#course-physics-ch17)

Across scales
: A readout circuit (µW per pixel); the instrument (tens of W); the spacecraft (hundreds of W).
:::

:::{caution} Pitfall
Sizing arrays with beginning-of-life efficiency and summer-solstice sunlight.
:::

::::{exercise} Build
:label: course-physical-engineering-build-12
:nonumber:
Close the imager's orbit-average power budget and size the solar array and battery.
::::

::::{solution} course-physical-engineering-build-12
:class: dropdown
P_load is the orbit-average load, t_sun and t_ecl the sunlit and eclipse times, η the array efficiency at end of life, DoD the allowed depth of discharge.

```python
# Shapes: scalars

# energy per orbit, with 25 % margin   [W h]
energy = 1.25 * p_load * (t_sun + t_ecl) / 3600.0
# → ()

# array power to cover the orbit while sunlit, P_sa = E / t_sun   [W]
p_array = energy * 3600.0 / t_sun
# → ()

# array area A = P_sa / (η S)   [m²]
area = p_array / (0.28 * 1361.0)
# → ()

# battery capacity C = E_ecl / DoD   [W h]
battery = 1.25 * p_load * t_ecl / 3600.0 / 0.3
# → ()
```
::::

(course-physical-engineering-ch13)=
### 13 · Imaging optics

**Core** · aperture, f-number, PSF, diffraction limit and étendue · stages 2 · Light

{span .gs-co-meta}`cell E&M · L2–L3 · route geo · pass 1 · traditionally optical engineering`

A telescope's aperture sets how much light it collects and how sharp it can be; its focal length and the detector's pixel pitch set the ground sample distance; the point-spread function says how much light from one ground pixel spills into its neighbours. Étendue, the product of area and solid angle, is conserved through the optics and sets the radiometric throughput.

:::{tip} In plain words
A wider lens catches more light and sees finer detail. How far the lens sits from the sensor sets how big a patch of ground each pixel covers.
:::

Builds on
: [0 · Requirements first](#course-physical-engineering-ch0); [1 · Scaling for design](#course-physical-engineering-ch1)

Reduced model from
: Physics for Earth scientists [18 · Waves in matter](#course-physics-ch18)

Starting model (layer 2)
: GSD $= pH/f$ for pixel pitch $p$, altitude $H$ and focal length $f$; diffraction-limited spot $\theta = 1.22\lambda/D$; étendue $G = A\Omega$

Validity switch
: geometric optics for $D \gg \lambda$; the system is diffraction-limited when $1.22\lambda H/D$ approaches the GSD

Margin (layer 3)
: the PSF's ensquared energy in one pixel, against the requirement; MTF at Nyquist

Concepts
: aperture and focal length; f-number; ground sample distance; diffraction; PSF and MTF; aberrations; étendue and throughput; stray light.

Trade-offs
: A faster (low f-number) telescope collects more light per pixel and is harder to make sharp.

Geoscience
: At 2.3 µm from 500 km, a 10 cm aperture has a diffraction spot of about 14 m: a 30 m GSD is above the diffraction limit, so the aperture is set by light, not sharpness.

ML
: Super-resolution networks learn to undo a PSF; they invent detail if the PSF they assume is wrong.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; Zemax-style ray tracing for the design.

In GeoStack
: The sensor-geometry chapter of the geospatial course.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [9 · Cyclicity and Climate](#course-maths-m9)

Geospatial foundations
: [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9)

Operators
: [3 · Non-local: integral operators](#course-operators-ch3)

Across scales
: A 30 µm pixel; a 10 cm aperture; a 30 m ground pixel.
:::

:::{caution} Pitfall
Quoting the GSD as the resolution when the PSF spreads each pixel's light over several.
:::

::::{exercise} Build
:label: course-physical-engineering-build-13
:nonumber:
Size the focal length for a 30 m GSD with 30 µm pixels from 500 km, and check the diffraction limit at 2.3 µm.
::::

::::{solution} course-physical-engineering-build-13
:class: dropdown
p is the pixel pitch, H the altitude, GSD the ground sample distance, D the candidate apertures and λ = 2.3 µm.

```python
# Shapes: N_D apertures

# focal length f = p H / GSD   [m]
focal = 30.0e-6 * 500.0e3 / 30.0
# → ()

# diffraction spot on the ground 1.22 λ H / D   [m]
spot = 1.22 * 2.3e-6 * 500.0e3 / apertures
# → (N_D,)

# f-number N = f / D   [–]
f_number = focal / apertures
# → (N_D,)
```
::::

(course-physical-engineering-ch14)=
### 14 · Spectrometers

**Core** · dispersion, resolving power, slit, smile and keystone · stages 2 · Light

{span .gs-co-meta}`cell E&M · L3 · route geo · pass 1 · traditionally optical instrumentation`

An imaging spectrometer spreads each ground pixel's light into a spectrum across the detector; its resolving power must resolve methane's band shape, and its distortions (smile, which shifts wavelengths along the slit, and keystone, which shifts ground pixels across wavelengths) must stay below a small fraction of a pixel or they look like absorption.

:::{tip} In plain words
A prism or grating splits light into a rainbow. A spectrometer does that for every point of the picture at once, finely enough to see the dark lines where methane swallowed light.
:::

Builds on
: [13 · Imaging optics](#course-physical-engineering-ch13)

Reduced model from
: Physics for Earth scientists [23 · Molecular spectroscopy](#course-physics-ch23)

Starting model (layer 2)
: grating equation $m\lambda = d(\sin\theta_i + \sin\theta_m)$; resolving power $R = \lambda/\Delta\lambda = mN$ for $N$ illuminated lines

Validity switch
: a band of $R \approx 200$–$400$ (about 5–10 nm at 2.3 µm) resolves methane's band shape but not single lines; smile and keystone below 10 % of a pixel

Margin (layer 3)
: spectral calibration accuracy against the retrieval's sensitivity to a wavelength shift

Concepts
: dispersion by prisms and gratings; resolving power; slit width and spectral response; spectral sampling; smile and keystone; Offner and Dyson designs.

Trade-offs
: Finer spectral resolution means fewer photons per channel, so a lower SNR per channel.

Geoscience
: Methane retrievals from 10 nm channels fit the integrated depth of the 2.3 µm band; a 0.1 nm smile error produces a false enhancement comparable to a small plume.

ML
: Matched filters and learned detectors both need the spectral response function; using the wrong one biases every pixel.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The grating equation; the spectral response function.

In GeoStack
: radtrax's spectral convolution; algorithms chapter 13.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [9 · Cyclicity and Climate](#course-maths-m9)

Algorithms
: [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13)

Physics for Earth scientists
: [23 · Molecular spectroscopy](#course-physics-ch23)

Across scales
: A line (0.01 nm), a channel (10 nm), a band (100 nm).
:::

:::{caution} Pitfall
Calibrating wavelengths at the slit centre and assuming they hold at its ends.
:::

::::{exercise} Build
:label: course-physical-engineering-build-14
:nonumber:
Compute the resolving power for 8 nm channels at 2.3 µm and the grating lines needed in first order.
::::

::::{solution} course-physical-engineering-build-14
:class: dropdown
λ = 2.3 µm and Δλ = 8 nm; R = λ / Δλ; in first order (m = 1) the number of illuminated lines needed is N = R.

```python
# Shapes: scalars

# resolving power R = λ / Δλ   [–]
resolving = 2.3e-6 / 8.0e-9
# → ()

# lines needed in first order N = R / m   [–]
lines = resolving / 1.0
# → ()
```
::::

(course-physical-engineering-ch15)=
### 15 · Detectors and noise

**Core** · shot, dark, read and thermal noise; the SNR equation · stages 2 · Light

{span .gs-co-meta}`cell E&M · L3 · route both · pass 1 · traditionally electronic instrumentation`

A detector pixel turns photons into electrons with some quantum efficiency; the noise comes from the photons themselves (shot noise), from heat (dark current), and from the readout. The SNR equation adds them in quadrature, and it is the hinge of the whole design: every requirement upstream becomes an SNR, and every subsystem downstream changes one of its terms.

:::{tip} In plain words
Light arrives as separate little bits, so even a perfect camera sees a grainy signal. Heat and electronics add more grain. The design aims to make the signal much bigger than all the grain together.
:::

Builds on
: [13 · Imaging optics](#course-physical-engineering-ch13); [14 · Spectrometers](#course-physical-engineering-ch14)

Reduced model from
: Physics for Earth scientists [14 · Boltzmann and ensembles](#course-physics-ch14); Physics for Earth scientists [24 · Electrons in solids](#course-physics-ch24)

Starting model (layer 2)
: $SNR = \frac{S}{\sqrt{S + D t + \sigma_r^2}}$ with signal electrons $S = \frac{L\lambda}{hc}A_{tel}\Omega_{pix}\Delta\lambda \eta \tau_{opt} t$, dark current $D$ and read noise $\sigma_r$

Validity switch
: shot-noise-limited when $S \gg Dt + \sigma_r^2$, so $SNR \approx \sqrt{S}$; read-noise-limited for dark scenes

Margin (layer 3)
: SNR at the darkest required scene (low albedo, low sun) above the requirement from chapter 0

Concepts
: quantum efficiency; full-well capacity; shot, dark and read noise; the SNR equation; integration time; binning; noise-equivalent radiance.

Trade-offs
: Longer integration raises SNR and smears the image along track, unless the platform slows the ground speed (back-nodding).

Geoscience
: Over a dark Permian shrubland at 2.3 µm the signal per pixel is a few tens of thousands of electrons: shot-noise-limited, with an SNR of a few hundred.

ML
: The noise model is the likelihood of a retrieval; a learned retrieval trained without it overfits bright scenes.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The SNR equation in JAX; the detector's datasheet.

In GeoStack
: The kb's detectors-and-noise strategy; the error-model chapter of the modelling course.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Mathematical modelling
: [6 · Error models](#course-modelling-ch6)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5)

Across scales
: One pixel, one channel, one integration of a few milliseconds.
:::

:::{caution} Pitfall
Quoting SNR at a bright reference radiance that no methane scene reaches.
:::

::::{exercise} Build
:label: course-physical-engineering-build-15
:nonumber:
Compute the per-pixel SNR at 2.3 µm for the imager over a dark scene and over a bright one.
::::

::::{solution} course-physical-engineering-build-15
:class: dropdown
L is the at-sensor spectral radiance for two scenes, A_tel the aperture area, Ω_pix the pixel's solid angle, Δλ the channel width, η the quantum efficiency, τ_opt the optics' transmission, t the integration time, D the dark current and σ_r the read noise.

```python
# Shapes: two scenes

# photon energy E = h c / λ   [J]
photon = h * c / 2.3e-6
# → ()

# signal S = L A Ω Δλ η τ t / E   [e⁻]
signal = radiance * a_tel * omega_pix * 8.0e-9 * 0.8 * 0.5 * t_int / photon
# → (2,)

# SNR = S / √(S + D t + σ_r²)   [–]
snr = signal / jnp.sqrt(signal + dark * t_int + read_noise**2)
# → (2,)
```
::::

(course-physical-engineering-ch16)=
### 16 · Sampling and digitisation

**Core** · Nyquist, ADC bits, compression and the data budget · stages 5 · Data

{span .gs-co-meta}`cell E&M · L3–L4 · route both · pass 1 · traditionally digital signal processing`

A continuous signal sampled too slowly aliases; digitised with too few bits, it is quantised below its noise floor. The ADC's bit depth should put the quantisation step below the noise; the data rate is pixels × channels × bits × frames, and it must fit the downlink with compression.

:::{tip} In plain words
Measure a wave too rarely and you see a slower wave that is not there. Store numbers too roughly and you lose detail. Then everything has to squeeze through the radio link to the ground.
:::

Builds on
: [15 · Detectors and noise](#course-physical-engineering-ch15)

Reduced model from
: Physics for Earth scientists [10 · Waves](#course-physics-ch10)

Starting model (layer 2)
: Nyquist: sample above twice the highest frequency; quantisation noise $\sigma_q = \Delta/\sqrt{12}$ for step $\Delta$; data rate $R = N_{pix}N_{ch}b f_{frame}$

Validity switch
: quantisation is negligible when $\sigma_q \ll$ the noise floor; lossless compression gains about two to three times on natural scenes

Margin (layer 3)
: data volume per orbit against downlink capacity, with margin for missed passes

Concepts
: sampling and aliasing; quantisation; bit depth and dynamic range; data rates; lossless and lossy compression; the data budget.

Trade-offs
: More bits cost data volume; fewer bits lose the dark end of the dynamic range.

Geoscience
: A 1000-pixel by 300-channel imager at 14 bits and 300 frames per second produces about 1.3 Gbit s⁻¹ while imaging.

ML
: Learned compression on board is an active idea; it must not remove the faint absorption a retrieval needs.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; CCSDS compression standards.

In GeoStack
: Data structures chapters on codecs and chunks.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [9 · Cyclicity and Climate](#course-maths-m9)

Numerical methods
: [18 · Sampling, calendars and windows](#course-numerical-methods-ch18); [19 · Frequency](#course-numerical-methods-ch19)

Algorithms
: [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11); [25 · Information theory](#course-algorithms-ch25)

Across scales
: A sample (µs), a frame (ms), an orbit's data (minutes of downlink).
:::

:::{caution} Pitfall
Choosing bit depth from the bright end and quantising dark scenes coarser than their noise.
:::

::::{exercise} Build
:label: course-physical-engineering-build-16
:nonumber:
Size the ADC bit depth so quantisation is below a tenth of the dark-scene noise, and the data rate while imaging.
::::

::::{solution} course-physical-engineering-build-16
:class: dropdown
full_well is the full-well capacity in electrons, sigma_dark the dark-scene noise; Δ = full_well / 2^b; the data rate is pixels × channels × bits × frame rate.

```python
# Shapes: N_b candidate bit depths

# quantisation σ_q = Δ / √12 with Δ = full_well / 2^b   [e⁻]
step = full_well / 2.0**bits
sigma_q = step / jnp.sqrt(12.0)
# → (N_b,)

# smallest b (bits ascending) with σ_q < 0.1 σ_dark; NaN if none on the grid   [bit]
fine = sigma_q < 0.1 * sigma_dark
bits_needed = jnp.where(jnp.any(fine), bits[jnp.argmax(fine)], jnp.nan)
# → ()

# data rate R = N_pix N_ch b f   [Gbit s⁻¹]
rate = 1000 * 300 * bits_needed * 300.0 / 1.0e9
# → ()
```
::::

(course-physical-engineering-ch17)=
### 17 · When lumped fails

*Elective* · transmission lines, antennas and the link budget · stages 5 · Data

{span .gs-co-meta}`cell E&M · L2–L3 · route classic · pass 2 · traditionally RF engineering`

When a wire is comparable to the wavelength, the lumped model fails and the wire becomes a transmission line with a characteristic impedance; mismatches reflect power. Antennas radiate; the link budget follows power from the transmitter across thousands of kilometres to the ground station and asks whether the received signal clears the noise.

:::{tip} In plain words
At very high frequencies, wires stop behaving like simple wires and start behaving like little radio channels. Sending data to the ground is a long-distance shout; the link budget checks you will still be heard.
:::

Builds on
: [12 · Circuits and power](#course-physical-engineering-ch12); [16 · Sampling and digitisation](#course-physical-engineering-ch16)

Reduced model from
: Physics for Earth scientists [17 · Maxwell and Lorentz](#course-physics-ch17)

Starting model (layer 2)
: telegrapher's equations; $Z_0 = \sqrt{L'/C'}$; reflection $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$; Friis $P_r = P_tG_tG_r(\lambda/(4\pi d))^2$

Validity switch
: lumped for $L < \lambda/10$; line theory above; far-field antenna gain beyond $2D^2/\lambda$

Margin (layer 3)
: link margin $E_b/N_0$ above the modulation's threshold, typically 3 dB

Concepts
: transmission lines; characteristic impedance; reflections and matching; antennas and gain; free-space loss; noise temperature; $E_b/N_0$; the link budget.

Trade-offs
: A higher frequency band carries more data and suffers more rain fade.

Geoscience
: X-band and Ka-band downlinks carry hundreds of Mbit s⁻¹ to Gbit s⁻¹; the imager's data volume (chapter 16) sets which.

ML
: None directly.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The Friis equation; link-budget tables.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [5 · Waves and Oscillations](#course-maths-m5)

Physics for Earth scientists
: [17 · Maxwell and Lorentz](#course-physics-ch17)

Algorithms
: [25 · Information theory](#course-algorithms-ch25)

Across scales
: A PCB trace (cm) at GHz; a downlink (thousands of km).
:::

:::{caution} Pitfall
Adding gains in linear units and losses in decibels in the same column.
:::

::::{exercise} Build
:label: course-physical-engineering-build-17
:nonumber:
Close a downlink budget at X-band from 500 km altitude to a station at 10° elevation.
::::

::::{solution} course-physical-engineering-build-17
:class: dropdown
P_t is the transmit power, G_t and G_r the antenna gains in dBi, d the slant range, f = 8.2 GHz, T_sys the system noise temperature and R the data rate from chapter 16, which that sketch gives in Gbit s⁻¹ and this one converts back to bit s⁻¹; work in decibels.

```python
# Shapes: scalars

# free-space loss L_fs = 20 log₁₀(4π d / λ)   [dB]
wavelength = c / 8.2e9
loss = 20.0 * jnp.log10(4.0 * jnp.pi * slant_range / wavelength)
# → ()

# received power P_r = P_t + G_t + G_r − L_fs   [dBW]
p_r = 10.0 * jnp.log10(p_t) + g_t + g_r - loss
# → ()

# R from chapter 16 in Gbit s⁻¹ → bit s⁻¹   [bit s⁻¹]
rate_bps = rate * 1.0e9
# → ()

# E_b/N₀ = P_r − 10 log₁₀(k_B T_sys R)   [dB]
eb_n0 = p_r - 10.0 * jnp.log10(k_b * t_sys * rate_bps)
# → ()
```
::::

(course-physical-engineering-part-5)=
## Part V · Materials

Choosing a material is a trade made visible by Ashby charts; for the instrument the decisive choice is the detector's semiconductor, whose band gap sets which wavelengths it sees.

**TL;DR.** Choosing a material is a trade-off: stiffness against weight, strength against brittleness, thermal expansion against alignment. Ashby charts make those trades visible. For the instrument the key material decision is the detector's semiconductor, whose band gap sets which wavelengths it can see.

**ELI5.** Every material is good at some things and bad at others, like picking a teammate. For the camera's eye, you pick the material that hears exactly the colours methane absorbs.

(course-physical-engineering-ch18)=
### 18 · Choosing materials

*Elective* · Ashby charts; stiffness-to-weight and thermal-expansion trades · stages 3 · Platform

{span .gs-co-meta}`cell Materials · L3 · route classic · pass 1 · traditionally materials selection`

A material is chosen by a performance index that combines the properties a part needs: a light, stiff beam maximises $E^{1/2}/\rho$; a part that must hold alignment through temperature changes minimises $\alpha/k$. Ashby charts plot these indices for every material family at once, so the choice is a line on a chart, not a guess.

:::{tip} In plain words
To pick a material, decide what matters (light, stiff, steady when it warms) and look for the one that does best on that mix. Charts make the comparison quick.
:::

Builds on
: [4 · Statics, beams, plates and buckling](#course-physical-engineering-ch4)

Reduced model from
: Physics for Earth scientists [5 · Stress, strain and elasticity](#course-physics-ch5)

Starting model (layer 2)
: performance index for a light stiff beam $M = E^{1/2}/\rho$; for thermal stability $M = k/\alpha$

Validity switch
: the index is valid for the loading and geometry it was derived for; a plate in bending has $E^{1/3}/\rho$

Margin (layer 3)
: property scatter and its effect on the index

Concepts
: material families; performance indices; Ashby charts; specific stiffness; thermal expansion and conductivity; composites; outgassing for space.

Trade-offs
: Carbon fibre is light and stiff and moisture-sensitive; Invar is stable and heavy; silicon carbide is both and expensive.

Geoscience
: The imager's bench in a composite or SiC holds the slit and detector aligned through orbit thermal swings.

ML
: Materials discovery with ML searches these same indices across hypothetical compounds.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Material property tables.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1)

Physics for Earth scientists
: [5 · Stress, strain and elasticity](#course-physics-ch5)

Across scales
: A coupon in a lab; a bench in orbit.
:::

:::{caution} Pitfall
Choosing by stiffness alone and ignoring expansion, which moves the focus as the bench warms.
:::

::::{exercise} Build
:label: course-physical-engineering-build-18
:nonumber:
Rank four bench materials by specific stiffness and by thermal stability.
::::

::::{solution} course-physical-engineering-build-18
:class: dropdown
E is Young's modulus, ρ density, α the expansion coefficient and k the conductivity for aluminium, titanium, CFRP and SiC.

```python
# Shapes: four materials

# light stiff beam index E^(1/2) / ρ   [Pa^(1/2) m³ kg⁻¹]
stiffness_index = jnp.sqrt(youngs) / density
# → (4,)

# thermal stability index k / α   [W m⁻¹]
stability_index = conductivity / expansion
# → (4,)
```
::::

(course-physical-engineering-ch19)=
### 19 · Semiconductors for sensing

**Core** · band gap sets the cutoff wavelength (InGaAs, MCT) · stages 2 · Light

{span .gs-co-meta}`cell Materials · L2–L3 · route geo · pass 1 · traditionally semiconductor devices`

The detector's material is chosen by its band gap: it must absorb at 2.3 µm, so the gap must be below about 0.54 eV, and the smaller the gap, the more dark current at a given temperature. Extended InGaAs and HgCdTe (MCT) can be tuned by composition; the choice fixes the cooling the thermal chapters must deliver.

:::{tip} In plain words
A detector only sees light with enough energy to knock its electrons loose. Pick a material whose threshold is just right for methane's colour, and keep it cool so heat does not knock electrons loose too.
:::

Builds on
: [15 · Detectors and noise](#course-physical-engineering-ch15)

Reduced model from
: Physics for Earth scientists [24 · Electrons in solids](#course-physics-ch24)

Starting model (layer 2)
: cutoff $\lambda_c = hc/E_g$; dark current $\propto T^3e^{-E_g/(k_BT)}$ for diffusion-limited diodes

Validity switch
: a cutoff 10–20 % beyond the longest band needed keeps quantum efficiency high at the band's edge

Margin (layer 3)
: dark current at end-of-life temperature against the darkest scene's signal

Concepts
: band gaps and composition; cutoff wavelength; quantum efficiency; dark current mechanisms; Rule 07; InGaAs, extended InGaAs and MCT; hybridised focal planes.

Trade-offs
: A longer cutoff covers more bands and needs a colder detector.

Geoscience
: MCT with a 2.5 µm cutoff at about 150 K is a common choice for methane imagers; it is what sets the radiator of chapter 8.

ML
: None directly.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Detector datasheets; the dark-current scaling.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [3 · Modeling Earth's Scales](#course-maths-m3)

Physics for Earth scientists
: [24 · Electrons in solids](#course-physics-ch24)

Across scales
: A pixel's diode; a focal plane of a million.
:::

:::{caution} Pitfall
Choosing the cutoff at exactly the band's edge, where quantum efficiency is already falling.
:::

::::{exercise} Build
:label: course-physical-engineering-build-19
:nonumber:
Choose an MCT composition with a 2.5 µm cutoff and find the temperature at which its dark current is a tenth of the dark-scene signal rate.
::::

::::{solution} course-physical-engineering-build-19
:class: dropdown
E_g follows from the cutoff; the dark current D(T) = D₀ (T/T₀)³ exp(−E_g/k_B (1/T − 1/T₀)) from a reference D₀ at T₀; s_dark is the dark scene's signal rate.

```python
# Shapes: N_T temperatures

# gap from cutoff E_g = h c / λ_c   [J]
e_gap = h * c / 2.5e-6
# → ()

# dark current D(T)   [e⁻ s⁻¹]
dark = d_ref * (temps / t_ref) ** 3 * jnp.exp(-e_gap / k_b * (1.0 / temps - 1.0 / t_ref))
# → (N_T,)

# temperatures that meet the dark-current limit D < 0.1 s_dark   [–]
meets = dark < 0.1 * s_dark
# → (N_T,) bool

# warmest that meets it; NaN if none on the grid does (infeasible)   [K]
t_needed = jnp.where(jnp.any(meets), jnp.max(jnp.where(meets, temps, -jnp.inf)), jnp.nan)
# → ()
```
::::

(course-physical-engineering-part-6)=
## Part VI · Control and estimation

Feedback keeps a system where you want it despite disturbances; margins say how far it is from going unstable; pointing control keeps the image sharp; and the Kalman filter blends a model with noisy measurements, the idea data assimilation scales up to the ocean.

**TL;DR.** Feedback keeps a system where you want it despite disturbances. Gain and phase margin measure how far you are from it going unstable. Pointing control keeps the image sharp. The Kalman filter blends a model with noisy measurements, the same idea that data assimilation scales up to the whole ocean.

**ELI5.** Balancing a broom on your hand works because you keep watching it and nudging it. Controllers do the same, and estimators are how they watch when their eyes are blurry.

(course-physical-engineering-ch20)=
### 20 · Feedback

**Core** · PID control, Bode plots, gain and phase margin · stages 3 · Platform, 4 · Pointing

{span .gs-co-meta}`cell Control · L3 · route both · pass 1 · traditionally control theory`

A controller measures an error and acts to reduce it; proportional, integral and derivative terms trade speed, steady-state error and overshoot. Closing the loop changes the system's poles; the gain and phase margins say how much more gain or delay the loop can take before it oscillates. Detector temperature and pointing are both controlled this way.

:::{tip} In plain words
Look at how far you are from where you want to be, and push back in proportion. Push too hard or too late and you overshoot and wobble; the margins say how much room you have.
:::

Builds on
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2); [3 · Linear systems](#course-physical-engineering-ch3)

Reduced model from
: Physics for Earth scientists [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4)

Starting model (layer 2)
: PID: $u = K_pe + K_i\int e dt + K_d\dot{e}$; closed loop $T(s) = \frac{C(s)P(s)}{1 + C(s)P(s)}$

Validity switch
: linear plant about an operating point; the loop is stable if the open-loop Nyquist plot does not encircle $-1$

Margin (layer 3)
: gain margin above 6 dB and phase margin above 30–45° against unmodelled dynamics and delay

Concepts
: open and closed loops; PID; the closed-loop transfer function; stability; Bode and Nyquist plots; gain and phase margins; Bode's sensitivity integral.

Trade-offs
: More bandwidth rejects more disturbance and amplifies more sensor noise; Bode's integral says suppression at one frequency costs amplification at another.

Geoscience
: The detector's heater loop holds it at 150 ± 0.05 K, so dark current and gain stay constant from orbit to orbit.

ML
: Learned controllers (reinforcement learning) still need margins; a policy without them fails on the first unmodelled delay.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: python-control; scipy.signal.

In GeoStack
: The kb's feedback strategy.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Across scales
: A heater loop (seconds); pointing (milliseconds); an orbit-scale thermal drift.
:::

:::{caution} Pitfall
Tuning a loop on a model without the sensor's delay, then losing all phase margin on the hardware.
:::

::::{exercise} Build
:label: course-physical-engineering-build-20
:nonumber:
Close a PI loop on the detector's thermal model of chapter 2 and find its phase margin.
::::

::::{solution} course-physical-engineering-build-20
:class: dropdown
The plant is P(s) = 1 / (C s + G) from chapter 2; the controller C_PI(s) = K_p + K_i / s; the phase margin is 180° plus the phase where |C P| = 1.

```python
# Shapes: N_ω frequencies

# open loop L(iω) = C_PI(iω) P(iω)   [–]
s = 1j * omega_grid
plant = 1.0 / (heat_capacity * s + conductance)
controller = k_p + k_i / s
open_loop = controller * plant
# → (N_ω,)

# crossover where |L| = 1, and the phase margin there   [°]
cross = jnp.argmin(jnp.abs(jnp.abs(open_loop) - 1.0))
phase_margin = 180.0 + jnp.angle(open_loop[cross], deg=True)
# → ()
```
::::

(course-physical-engineering-ch21)=
### 21 · Pointing and attitude

**Core** · reaction wheels and the jitter budget · stages 4 · Pointing

{span .gs-co-meta}`cell Control · L4 · route geo · pass 2 · traditionally spacecraft dynamics`

The imager must point within a fraction of a pixel during each integration and know where it pointed afterwards. Reaction wheels and star trackers do the control and the knowledge; the jitter budget allocates the allowed blur among wheel imbalance, structural modes and sensor noise, each passed through the transfer functions of chapters 3 and 5.

:::{tip} In plain words
The camera must hold its aim steady while the satellite races along. Spinning wheels inside turn it gently, and a star camera checks where it is pointing. Every source of shake gets a share of the allowed blur.
:::

Builds on
: [5 · Vibration and modes](#course-physical-engineering-ch5); [20 · Feedback](#course-physical-engineering-ch20)

Reduced model from
: Physics for Earth scientists [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4)

Starting model (layer 2)
: rigid-body attitude $\mat{I}\dot{\boldsymbol{\omega}} + \boldsymbol{\omega}\times\mat{I}\boldsymbol{\omega} = \boldsymbol{\tau}$; jitter $\sigma_\theta^2 = \int|G(i\omega)|^2S_\tau(\omega)d\omega$ with the torque-to-angle response $G(s) = 1/(I(s^2 + 2\zeta\omega_ns + \omega_n^2))$

Validity switch
: small angles linearise the attitude dynamics per axis; jitter above the integration frequency blurs, below it shifts

Margin (layer 3)
: jitter below about 10 % of the pixel's angular size during one integration

Concepts
: attitude kinematics and dynamics; reaction wheels and their imbalance; star trackers and gyros; pointing accuracy, knowledge and stability; the jitter budget.

Trade-offs
: Faster wheels store more momentum and shake more.

Geoscience
: A 30 m pixel at 500 km is 60 µrad; the jitter budget during a 3 ms integration is a few µrad.

ML
: Learned image restoration can remove some jitter blur, not the loss of SNR it caused.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: The jitter integral; wheel datasheets.

In GeoStack
: Geospatial chapters 7 and 9 for where the pixels land.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9); [11 · Systems and Vibrations](#course-maths-m11)

Geospatial foundations
: [7 · Local frames: ENU, ECEF and directions](#course-geospatial-ch7); [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9)

Across scales
: µrad in milliseconds; degrees in minutes for slews.
:::

:::{caution} Pitfall
Budgeting pointing accuracy and forgetting stability during the integration.
:::

::::{exercise} Build
:label: course-physical-engineering-build-21
:nonumber:
Compute the pixel's angular size and the jitter from a wheel disturbance through the mount's transfer function.
::::

::::{solution} course-physical-engineering-build-21
:class: dropdown
GSD / H is the pixel's angle; S_τ(ω) is the wheel's one-sided torque PSD [N² m² (rad s⁻¹)⁻¹]; one structural mode about the axis, with inertia I, natural frequency ω_n and damping ratio ζ, turns torque into line-of-sight angle through G(s) = 1 / (I (s² + 2ζω_n s + ω_n²)), the dimensional version of chapter 3's transfer function.

```python
# Shapes: N_ω frequencies

# pixel angle θ_pix = GSD / H   [rad]
theta_pix = 30.0 / 500.0e3
# → ()

# torque-to-angle response G(iω) = 1 / (I (−ω² + 2iζω_nω + ω_n²))   [rad N⁻¹ m⁻¹]
s = 1j * omega_grid
compliance = 1.0 / (inertia * (s**2 + 2.0 * zeta * omega_n * s + omega_n**2))
# → (N_ω,)

# jitter variance σ² = ∫ |G(iω)|² S_τ(ω) dω   [rad²]
variance = jnp.trapezoid(jnp.abs(compliance) ** 2 * s_tau, omega_grid)
# → ()

# jitter as a fraction of a pixel   [–]
fraction = jnp.sqrt(variance) / theta_pix
# → ()
```
::::

(course-physical-engineering-ch22)=
### 22 · State estimation

**Core** · the Kalman filter, as the bridge to data assimilation · stages 4 · Pointing, 6 · Trust

{span .gs-co-meta}`cell Control · L3–L4 · route both · pass 2 · traditionally estimation theory`

An estimator combines a model's prediction with a noisy measurement, weighting each by its uncertainty; for linear Gaussian systems the Kalman filter does this optimally, step after step. Attitude determination fuses gyros with star trackers this way; scaled up to a field, the same update is sequential data assimilation in the ocean and atmosphere.

:::{tip} In plain words
Your guess of where something is, plus a blurry look at it, gives a better guess than either alone. Weigh each by how much you trust it, and repeat at every step.
:::

Builds on
: [20 · Feedback](#course-physical-engineering-ch20)

Reduced model from
: Physics for Earth scientists [16 · Fluctuations](#course-physics-ch16)

Starting model (layer 2)
: predict $\hat{\vect{x}}^- = \mat{F}\hat{\vect{x}}$, $\mat{P}^- = \mat{F}\mat{P}\mat{F}^\top + \mat{Q}$; update $\mat{K} = \mat{P}^-\mat{H}^\top(\mat{H}\mat{P}^-\mat{H}^\top + \mat{R})^{-1}$, $\hat{\vect{x}} = \hat{\vect{x}}^- + \mat{K}(\vect{y} - \mat{H}\hat{\vect{x}}^-)$

Validity switch
: optimal for linear dynamics and Gaussian noise; extended and ensemble filters linearise or sample for the rest

Margin (layer 3)
: filter consistency: normalised innovations near one; an overconfident filter ignores the data

Concepts
: state-space models; process and measurement noise; the Kalman filter; innovations; observability; extended and ensemble Kalman filters; sensor fusion.

Trade-offs
: A filter that trusts its model too much (small $\mat{Q}$) is smooth and wrong after a manoeuvre.

Geoscience
: Attitude knowledge from gyro + star tracker places every pixel on the ground; the same equations, in ensemble form, assimilate Argo profiles into the Mediterranean reanalysis the physics course uses.

ML
: Learned dynamics inside a Kalman filter, and learned filters, are both active; the filter's covariance is what keeps them honest.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: filterax-style filters; JAX for the update.

In GeoStack
: Numerical-methods chapter 28; the kb's state-estimation strategy.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [15 · Randomness, Hazard and Space](#course-maths-m15)

Numerical methods
: [28 · Sequential data assimilation](#course-numerical-methods-ch28)

Scientific ML
: [8 · Estimation: one state per instance](#course-scientific-ml-ch8); [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Operators
: [14 · Inverse operators and regularisation](#course-operators-ch14)

Across scales
: Attitude at 10 Hz; an ocean reanalysis every day.
:::

:::{caution} Pitfall
Tuning $\mat{Q}$ and $\mat{R}$ until the filter looks smooth instead of until its innovations are consistent.
:::

::::{exercise} Build
:label: course-physical-engineering-build-22
:nonumber:
Fuse a drifting gyro with a noisy star tracker in a one-axis Kalman filter, and check the innovations.
::::

::::{solution} course-physical-engineering-build-22
:class: dropdown
The state is (angle θ, gyro bias b); the gyro rate drives the prediction, the star tracker measures θ with variance R; Q holds the gyro's angle-random-walk and bias drift.

```python
# Shapes: state (2,); one measurement per step

# predict: x⁻ = F x + B ω_gyro,  P⁻ = F P Fᵀ + Q   [rad], [rad²]
x_pred = f_mat @ x + b_vec * gyro_rate
p_pred = f_mat @ p @ f_mat.T + q_mat
# → (2,), (2, 2)

# gain K = P⁻ Hᵀ (H P⁻ Hᵀ + R)⁻¹   [–]
s_inn = h_vec @ p_pred @ h_vec + r_star
gain = p_pred @ h_vec / s_inn
# → (2,)

# update x = x⁻ + K (y − H x⁻),  P = (I − K H) P⁻   [rad], [rad²]
innovation = y_star - h_vec @ x_pred
x = x_pred + gain * innovation
p = (jnp.eye(2) - jnp.outer(gain, h_vec)) @ p_pred
# → (2,), (2, 2)

# normalised innovation ν² / S, near one when consistent   [–]
nis = innovation**2 / s_inn
# → ()
```
::::

(course-physical-engineering-part-7)=
## Part VII · Margins, trades and verification

A design is only as good as its error budget and its evidence: propagate uncertainty, choose an operating point on the Pareto front, calibrate against known truth, plan for failure, and test the reduced models against full physics and hardware.

**TL;DR.** A design is only as good as its error budget and its evidence. This part covers propagating uncertainty, choosing an operating point on the Pareto front, calibrating the instrument against known truth, planning for failure, and testing reduced models against full physics and hardware to find where layer 2 broke.

**ELI5.** Before launch you have to convince a sceptical committee that the camera will work and that you will know if it does not. You show your sums, your spare margin, your plan B, and the tests that tried hard to prove you wrong.

(course-physical-engineering-ch23)=
### 23 · Error budgets

**Core** · uncertainty propagation, GUM and Monte Carlo · stages 6 · Trust

{span .gs-co-meta}`cell Coupled · L3 · route both · pass 1 · traditionally metrology`

An error budget lists every source of error in the final quantity, propagates each through the measurement equation, and sums them; independent errors add in quadrature, correlated ones do not. The GUM gives the linear rules; Monte Carlo handles the rest. For the imager, the budget runs from detector noise and calibration through the retrieval to the emission rate.

:::{tip} In plain words
List everything that could make the answer wrong, work out how much each one moves the answer, and add them up properly. Then you know which part is worth improving.
:::

Builds on
: [0 · Requirements first](#course-physical-engineering-ch0); [15 · Detectors and noise](#course-physical-engineering-ch15)

Reduced model from
: Physics for Earth scientists [1 · Units, dimensions and Buckingham Π](#course-physics-ch1)

Starting model (layer 2)
: for $y = f(\vect{x})$, $u_y^2 = \sum_i(\partial f/\partial x_i)^2u_i^2 + 2\sum_{i<j}(\partial f/\partial x_i)(\partial f/\partial x_j)u_{ij}$

Validity switch
: linear propagation holds when $f$ is near-linear over each input's uncertainty; otherwise Monte Carlo

Margin (layer 3)
: the budget's total against the requirement, with the largest term identified

Concepts
: measurement equations; standard and expanded uncertainty; sensitivity coefficients; correlation; the GUM; Monte Carlo propagation; type A and type B evaluations.

Trade-offs
: Monte Carlo is general and needs the input distributions, which are often the least known part.

Geoscience
: For a plume, the emission-rate uncertainty is dominated by the wind speed (often 30–50 %) rather than the instrument, which says where to spend effort.

ML
: Learned retrievals need the same budget: their error is one more term, and its correlation with the others matters.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX autodiff for the sensitivity coefficients; Monte Carlo with jax.random.

In GeoStack
: The kb's error-budget strategy; numerical-methods chapter 29.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Numerical methods
: [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29)

Mathematical modelling
: [6 · Error models](#course-modelling-ch6); [10 · Identifiability and sensitivity](#course-modelling-ch10)

Algorithms
: [22 · Monte Carlo and Markov chain Monte Carlo](#course-algorithms-ch22)

Across scales
: A pixel's radiance; a plume's rate; a basin's annual total.
:::

:::{caution} Pitfall
Adding correlated errors (a calibration bias common to every pixel) in quadrature as if independent.
:::

::::{exercise} Build
:label: course-physical-engineering-build-23
:nonumber:
Propagate wind, enhancement and calibration uncertainties into the emission rate, linearly and by Monte Carlo.
::::

::::{solution} course-physical-engineering-build-23
:class: dropdown
The rate is Q = U · IME / L for wind U, integrated mass enhancement IME and plume length L; u_U, u_IME and u_L are their standard uncertainties.

```python
# Shapes: scalars; N_s Monte Carlo samples

# Q(U, IME, L) = U IME / L   [kg s⁻¹]
def rate(inputs):
    wind, ime, length = inputs
    return wind * ime / length

# linear: u_Q² = Σ (∂Q/∂xᵢ)² uᵢ²   [kg s⁻¹]
sens = jax.grad(rate)(means)
u_linear = jnp.sqrt(jnp.sum((sens * uncert) ** 2))
# → ()

# Monte Carlo: sample inputs, propagate, take the spread   [kg s⁻¹]
draws = means + uncert * jax.random.normal(key, (n_samples, 3))
u_mc = jnp.std(jax.vmap(rate)(draws))
# → ()
```
::::

(course-physical-engineering-ch24)=
### 24 · Trade studies

**Core** · Pareto fronts: detection limit against swath against revisit · stages 1 · Requirement

{span .gs-co-meta}`cell Coupled · L3 · route both · pass 1 · traditionally engineering design`

Most design choices trade one good against another: a finer pixel lowers the detection limit and narrows the swath; a wider swath shortens the revisit and lowers the SNR. A trade study maps the options onto their objectives, keeps the Pareto-optimal ones (none better on every objective) and chooses an operating point with the requirements as constraints.

:::{tip} In plain words
You cannot have everything: sharper pictures mean narrower strips of ground. List the options, throw out any that are beaten on everything, and pick the best of the rest for what you need.
:::

Builds on
: [0 · Requirements first](#course-physical-engineering-ch0); [23 · Error budgets](#course-physical-engineering-ch23)

Reduced model from
: Physics for Earth scientists [1 · Units, dimensions and Buckingham Π](#course-physics-ch1)

Starting model (layer 2)
: minimise $(f_1(\vect{x}), \dots, f_k(\vect{x}))$ subject to $g(\vect{x}) \leq 0$; a point is Pareto-optimal if no other is better on every $f_i$

Validity switch
: weighted sums find convex parts of the front; $\varepsilon$-constraints find all of it; Lagrange multipliers (maths box) give the exchange rate between objectives at the optimum

Margin (layer 3)
: the chosen point's distance from each requirement

Concepts
: design variables and objectives; constraints; Pareto dominance and fronts; weighted sums and ε-constraints; Lagrange multipliers as exchange rates; sensitivity of the choice.

Trade-offs
: A trade study is only as good as the models behind each objective; a cheap wrong model gives a confident wrong front.

Geoscience
: Point-source imagers sit at 20–60 m pixels with swaths of 10–90 km; area-flux mappers like TROPOMI sit at 5–7 km pixels and daily global coverage: two ends of one front.

ML
: Hyperparameter tuning with several objectives (accuracy, latency, size) is the same Pareto problem.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX for the objectives; a non-dominated sort.

In GeoStack
: The kb's trade-study strategy; algorithms chapter 17.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [11 · Systems and Vibrations](#course-maths-m11)

Algorithms
: [17 · Hard problems](#course-algorithms-ch17); [20 · Optimisation algorithms](#course-algorithms-ch20)

Numerical methods
: [25 · Optimisation](#course-numerical-methods-ch25)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Across scales
: One subsystem's trade; the mission's.
:::

:::{caution} Pitfall
Collapsing the objectives into one weighted score before looking at the front.
:::

::::{exercise} Build
:label: course-physical-engineering-build-24
:nonumber:
Sweep pixel size and aperture, compute detection limit and swath for each, and keep the Pareto front.
::::

::::{solution} course-physical-engineering-build-24
:class: dropdown
For each design (GSD w, aperture D): the detection limit falls with aperture (more photons, chapter 15) and rises with pixel size beyond a clutter scale w_c (a point-source plume is diluted into a more varied background, chapter 0); the swath is the detector's 1000 pixels times w. A design dominates another if it is no worse on both and better on one.

```python
# Shapes: N designs

# detection limit Q_min = Q_ref (D_ref / D)(1 + w / w_c)   [kg h⁻¹]
q_min = q_ref * (d_ref / aperture) * (1.0 + gsd / w_clutter)
# → (N,)

# swath = 1000 w   [km]
swath = 1000.0 * gsd / 1.0e3
# → (N,), (N,)

# i is dominated if some j has Q_min,j ≤ Q_min,i and swath_j ≥ swath_i, one strictly
better_q = q_min[None, :] <= q_min[:, None]
better_s = swath[None, :] >= swath[:, None]
strict = (q_min[None, :] < q_min[:, None]) | (swath[None, :] > swath[:, None])
dominated = jnp.any(better_q & better_s & strict, axis=1)
# → (N,) bool

# the Pareto front
front = ~dominated
# → (N,) bool
```
::::

(course-physical-engineering-ch25)=
### 25 · Calibration

**Core** · radiometric and spectral, on board and vicarious · stages 6 · Trust

{span .gs-co-meta}`cell E&M · L4 · route geo · pass 2 · traditionally remote-sensing instrumentation`

Calibration turns counts into radiance at known wavelengths, with a traceable uncertainty. Radiometric calibration fits gain and offset from known sources (a dark shutter, a solar diffuser, a lamp); spectral calibration fixes each channel's centre and width from known lines; vicarious calibration checks both against well-characterised ground sites. Drift between calibrations is tracked and corrected.

:::{tip} In plain words
A camera's numbers mean nothing until you show it things whose brightness and colour you already know. Do that before launch, in orbit, and against special places on the ground, and keep checking it has not drifted.
:::

Builds on
: [15 · Detectors and noise](#course-physical-engineering-ch15); [23 · Error budgets](#course-physical-engineering-ch23)

Reduced model from
: Physics for Earth scientists [19 · Blackbody radiation](#course-physics-ch19); Physics for Earth scientists [23 · Molecular spectroscopy](#course-physics-ch23)

Starting model (layer 2)
: $L = g(DN - DN_{dark})$ with gain $g$ from a source of known radiance; spectral centre $\lambda_c$ from fitting known absorption lines

Validity switch
: linear response between dark and full scale; non-linearity corrected from a ramp of known radiances

Margin (layer 3)
: radiometric uncertainty (typically 2–5 %) and spectral shift (a few percent of a channel) against the retrieval's sensitivity

Concepts
: dark and gain calibration; flat fields; non-linearity; solar diffusers and lamps; spectral calibration from atmospheric lines; vicarious sites; drift; traceability.

Trade-offs
: On-board sources add mass and complexity; vicarious calibration needs clear skies over the right sites.

Geoscience
: Methane retrievals are more sensitive to spectral shifts than to radiometric gain; fitting each scene's wavelength scale from atmospheric lines is standard.

ML
: A learned retrieval trained on one calibration version silently breaks on the next unless the version is part of its input.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Least squares on calibration ramps; line fitting.

In GeoStack
: The calibration application; the modelling course's sensor chapter.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [11 · Systems and Vibrations](#course-maths-m11)

Mathematical modelling
: [5 · The sensor is part of the model](#course-modelling-ch5)

Scientific ML
: [17 · Shift and generalisation](#course-scientific-ml-ch17); [18 · Calibration](#course-scientific-ml-ch18)

Across scales
: Per pixel, per channel, per orbit, per mission.
:::

:::{caution} Pitfall
Correcting radiometric drift and forgetting the spectral shift that comes with a temperature change.
:::

::::{exercise} Build
:label: course-physical-engineering-build-25
:nonumber:
Fit gain and offset per pixel from a dark frame and a diffuser frame, and the spectral shift of one channel from a known water-vapour line.
::::

::::{solution} course-physical-engineering-build-25
:class: dropdown
dn_dark and dn_diff are the counts from the shutter and the solar diffuser, L_diff the diffuser's known radiance; for the spectral fit, the measured spectrum is compared with the reference shifted by δλ and the best δλ is kept.

```python
# Shapes: N_pix pixels; N_δ trial shifts

# gain g = L_diff / (DN_diff − DN_dark)   [W m⁻² sr⁻¹ µm⁻¹ DN⁻¹]
gain = l_diffuser / (dn_diff - dn_dark)
# → (N_pix,)

# radiance L = g (DN − DN_dark)   [W m⁻² sr⁻¹ µm⁻¹]
radiance = gain * (dn_scene - dn_dark)
# → (N_pix,)

# spectral shift: argmin over δλ of Σ (measured − reference(λ + δλ))²   [nm]
shifted = jax.vmap(lambda d: jnp.interp(wl + d, wl, reference))(trial_shifts)
misfit = jnp.sum((shifted - measured) ** 2, axis=1)
shift = trial_shifts[jnp.argmin(misfit)]
# → ()
```
::::

(course-physical-engineering-ch26)=
### 26 · Reliability

*Elective* · FMEA, redundancy and safe failure · stages 6 · Trust

{span .gs-co-meta}`cell Coupled · L3–L4 · route classic · pass 1 · traditionally reliability engineering`

Every part fails eventually; reliability engineering asks how, how often and with what effect. Failure modes and effects analysis lists each failure and its consequence; reliability models turn failure rates into mission success probabilities; redundancy and safe modes make the important failures survivable.

:::{tip} In plain words
Assume things will break. Write down how each part could fail and what would happen, then add spares or fallbacks for the failures that would end the mission.
:::

Builds on
: [23 · Error budgets](#course-physical-engineering-ch23)

Reduced model from
: Physics for Earth scientists [0 · Question first](#course-physics-ch0)

Starting model (layer 2)
: for constant failure rate $\lambda$, $R(t) = e^{-\lambda t}$; series $R = \prod R_i$; parallel $R = 1 - \prod(1 - R_i)$

Validity switch
: constant rates hold in the flat part of the bathtub curve; infant mortality and wear-out need other distributions

Margin (layer 3)
: mission success probability above its requirement, with single-point failures listed and justified

Concepts
: failure modes; FMEA and criticality; reliability block diagrams; series and parallel; redundancy; safe modes; the bathtub curve.

Trade-offs
: Redundancy adds mass and complexity, which adds failure modes.

Geoscience
: A cryocooler is often the instrument's least reliable part; a passive radiator trades a colder detector for a simpler, more reliable one.

ML
: Rare-failure prediction from telemetry fights class imbalance and a shifting fleet.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Block diagrams; failure-rate handbooks.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [15 · Randomness, Hazard and Space](#course-maths-m15)

Engineering
: [18 · Continuous deployment](#course-engineering-ch18); [19 · Security and the supply chain](#course-engineering-ch19)

Across scales
: A part's FIT rate; a subsystem; a five-year mission.
:::

:::{caution} Pitfall
Adding a redundant unit that shares the failure cause (the same power line).
:::

::::{exercise} Build
:label: course-physical-engineering-build-26
:nonumber:
Compare the five-year reliability of the cooling chain with one cryocooler, two in parallel, and a passive radiator.
::::

::::{solution} course-physical-engineering-build-26
:class: dropdown
λ_c and λ_r are the failure rates of a cryocooler and a radiator in failures per hour; t is five years in hours.

```python
# Shapes: scalars

# R = exp(−λ t)   [–]
hours = 5.0 * 365.25 * 24.0
r_cooler = jnp.exp(-lambda_cooler * hours)
r_radiator = jnp.exp(-lambda_radiator * hours)
# → ()

# two coolers in parallel: R = 1 − (1 − R_c)²   [–]
r_pair = 1.0 - (1.0 - r_cooler) ** 2
# → ()
```
::::

(course-physical-engineering-ch27)=
### 27 · Verification and validation

**Core** · reduced model against full physics against test: where did layer 2 break? · stages 6 · Trust

{span .gs-co-meta}`cell Coupled · L4 · route both · pass 2 · traditionally systems engineering`

Verification asks whether the thing was built right (it meets each requirement); validation whether the right thing was built (it answers the science question). Each reduced model used in design is tested three ways: against a full-physics simulation, against hardware tests, and against the real scene once in orbit. When a test fails, the question is which layer-2 switch was wrong, and the loop goes back up.

:::{tip} In plain words
Check that each part does what it was meant to, and that the whole thing answers the real question. When something does not match, find which shortcut you took that was not allowed.
:::

Builds on
: [23 · Error budgets](#course-physical-engineering-ch23); [24 · Trade studies](#course-physical-engineering-ch24)

Reduced model from
: Physics for Earth scientists [9 · Shallow water → QG](#course-physics-ch9); Physics for Earth scientists [20 · Radiative transfer](#course-physics-ch20)

Starting model (layer 2)
: the verification matrix: each requirement × method (test, analysis, inspection, demonstration) × level (part, subsystem, instrument, system)

Validity switch
: a reduced model passes where its residual against the reference is inside the budget of chapter 23; the switch value at which it fails is recorded

Margin (layer 3)
: test levels above flight levels (qualification) and at flight levels (acceptance)

Concepts
: verification and validation; the verification matrix; test, analysis, inspection and demonstration; qualification and acceptance; model correlation; in-orbit validation; going back up the loop.

Trade-offs
: Testing everything at full level is safe and expensive; analysis is cheap and only as good as its model.

Geoscience
: In orbit, controlled releases of known methane rates are the validation of the whole chain: requirement, instrument and retrieval at once.

ML
: A learned component is verified against held-out data and validated against controlled releases; leakage between the two hides failures.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A verification matrix; full-physics simulators for the references.

In GeoStack
: GeoBench cards and the modelling course's twins and oracle.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [11 · Twins](#course-modelling-ch11); [12 · The oracle](#course-modelling-ch12); [13 · Validation designs](#course-modelling-ch13)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16); [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Engineering
: [5 · Testing numerical code](#course-engineering-ch5)

Across scales
: A part on a bench; the instrument in a thermal-vacuum chamber; the system in orbit.
:::

:::{caution} Pitfall
Correlating a thermal model to one test by tuning every parameter, so it agrees and predicts nothing.
:::

::::{exercise} Build
:label: course-physical-engineering-build-27
:nonumber:
Compare the lumped detector model of chapter 2 with a finite-difference model of the cold finger across a range of Biot numbers, and record where the lumped model's error exceeds the budget.
::::

::::{solution} course-physical-engineering-build-27
:class: dropdown
For each Biot number Bi in a sweep, the lumped model gives the detector temperature T_lump and a 1D finite-difference model along the cold finger gives T_full; the budget is 0.1 K.

```python
# Shapes: N_Bi Biot numbers

# residual of the reduced model against the reference   [K]
residual = jnp.abs(t_lumped - t_full)
# → (N_Bi,)

# the first switch value (Bi ascending) where the reduction stops passing; NaN if it never does   [–]
fails = residual > 0.1
breaks_at = jnp.where(jnp.any(fails), biot[jnp.argmax(fails)], jnp.nan)
# → ()
```
::::

(course-physical-engineering-capstone)=
## Capstone · The imager's design review

Present the imager as a design review: the flow-down from a 100 kg h⁻¹ detection limit (chapter 0) to aperture (13), spectrometer (14), detector and SNR (15, 19), thermal (7, 8), structure (4, 5), pointing (21), power and data (12, 16); the error budget of the emission rate (23); the operating point on the Pareto front (24); and the verification matrix (27), with one test for each reduced model that would show where it breaks. Close every budget with margin, and name the single requirement whose margin is smallest.

::::{exercise} Capstone
:label: course-physical-engineering-build-capstone
:nonumber:
Present the imager as a design review: the flow-down from a 100 kg h⁻¹ detection limit (chapter 0) to aperture (13), spectrometer (14), detector and SNR (15, 19), thermal (7, 8), structure (4, 5), pointing (21), power and data (12, 16); the error budget of the emission rate (23); the operating point on the Pareto front (24); and the verification matrix (27), with one test for each reduced model that would show where it breaks.
::::

::::{solution} course-physical-engineering-build-capstone
:class: dropdown
The review's summary table: each subsystem's requirement, its predicted value and its margin, sorted so the smallest margin is first.

```python
# Shapes: N_sub subsystems

# margin = (allowed − predicted) / allowed   [–]
margin = (allowed - predicted) / allowed
# → (N_sub,)

# the tightest requirement first
order = jnp.argsort(margin)
# → (N_sub,)
```
::::

(course-physical-engineering-hands-on)=
## Whom this course hands on to

:::{table} What this course hands on, and to whom.
:label: tbl-course-physical-engineering-hands-on
| To | What |
| --- | --- |
| [Operators](#course-operators) | the instrument model (spectral response, PSF, noise) as the observation operator $\mathcal{H}$ |
| [Scientific ML](#course-scientific-ml) | error budgets as likelihoods and noise models; controlled releases as validation |
| [Numerical methods](#course-numerical-methods) | FEM and CFD as the layer-4 referee of every reduced model |
| [Mathematical modelling](#course-modelling) | the sensor as part of the model; verification as the oracle |
| [Engineering](#course-engineering) | the verification-and-validation habit, carried over to code |
| [Earth system chemistry and biology](#course-chemistry-biology) | the reactor view of the atmosphere (chapter 11), taught in full there |
:::

:::{admonition} Sources and status
:class: dropdown
From the outline drafted on 14 December 2026 (the course TOC in the GeoStack project), written out to the card format of the other courses on the same day.
Chapter numbers are those of the outline, so the knowledge base's seed strategies that point at them still resolve.
No chapter is built yet: every sketch is a sketch, with illustrative values and nothing run.
:::
