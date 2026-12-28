---
title: "Physics for Earth scientists: which law holds, and what you may drop"
subtitle: "GeoStack · course 3 of 18 · 14 December 2026"
short_title: "3 · Physics"
description: "Physics the way a geoscientist uses it. Every chapter starts from an exact conservation, symmetry or field law, then derives the dimensionless number that says which terms of it can be dropped for the problem in front of you, and ends by measuring where that reduction breaks. Thirty chapters in seven parts: laws and what they conserve, mechanics and fluids (with rotation and stratification on the geo route), thermodynamics and statistical mechanics, electromagnetism and radiation, quantum physics and matter, relativity, gravity and the nucleus, and coupled systems. The running example is a marine heatwave in the western Mediterranean, followed from sunlight to satellite."
label: "course-physics"
date: "2026-12-14"
keywords: ["physics", "conservation laws", "scaling", "geophysical fluid dynamics", "thermodynamics", "radiation", "spectroscopy"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Physics the way a geoscientist uses it. Every chapter starts from an exact conservation, symmetry or field law, then derives the dimensionless number that says which terms of it can be dropped for the problem in front of you, and ends by measuring where that reduction breaks. Thirty chapters in seven parts: laws and what they conserve, mechanics and fluids (with rotation and stratification on the geo route), thermodynamics and statistical mechanics, electromagnetism and radiation, quantum physics and matter, relativity, gravity and the nucleus, and coupled systems. The running example is a marine heatwave in the western Mediterranean, followed from sunlight to satellite.

+++

(course-physics-why)=
## Why this course

Physics courses usually stop at the exact law, and engineering courses usually start from a formula that has already been simplified. What a geoscientist needs is the step in between: given Navier–Stokes, the radiative transfer equation or the first law of thermodynamics, which terms matter for this problem, and how do you know? That step has a name, scaling, and a tool, the dimensionless number. A Rossby number of 0.1 says rotation wins and the flow is nearly geostrophic; an optical depth of 0.01 says the atmosphere is nearly transparent and Beer–Lambert is enough; a Biot number of 0.05 says a body heats up as one lump. Each chapter teaches one law and one such switch, and then asks where the switch fails.

The course is the physics lane of a pair. It covers the first two layers of the four-layer loop below, the law and its reduction; [Physical systems engineering](#course-physical-engineering) starts at the reduction and carries it on to margins and hardware; [Earth system chemistry and biology](#course-chemistry-biology) supplies the reaction term that this course leaves out of every transport equation.

(course-physics-how)=
## How the course works

Every chapter has the same shape
: A law (layer 1), the dimensionless switch that reduces it (layer 2), a build step on the running example that applies the reduced model, and a pitfall that says where it breaks. The cards are listed under [How to read a chapter](#course-physics-how-to-read).

Two routes, one set of core chapters
: The **classic route** follows a physics degree (mechanics, fields, thermodynamics, quantum), with geo examples. The **geo route** swaps rigid bodies and elasticity for rotating, stratified fluids and radiation. Both share every core chapter; they differ in which electives they take and in the order of Parts II to IV. Each card names its route: `both`, `classic` or `geo`.

Two passes
: Pass 1 writes every law in one dimension or as a box model and needs only Maths Modules 0 to 9 and 13. Pass 2 revisits the same chapters with three-dimensional fields, PDE solvers and probabilistic inference (Modules 10 to 15, plus asymptotics). Every card says which pass it starts in.

Computation from the first chapter
: Every build step is a few lines of JAX on the running example, written as a {term}`sketch`: symbols first, then the equation and its units above each line, then the shape it produces.

How it is assessed
: Each part ends in a one-page memo on the marine heatwave: which law, which switch, which number, and where the reduction broke. The capstone is the heat budget of the event.

(course-physics-loop)=
## The four-layer loop

Every module of both lanes runs the same loop, from the exact law down to the hardware and back. This course teaches layers 1 and 2; the engineering lane teaches 2 to 4 and owns the return arrow.

(fig-course-physics-loop)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`1 · First-principles law` {span .gs-lvl}`this course` {span .gs-q}`an exact conservation, symmetry or field law: ∇·σ + f = ρa, Maxwell, Navier–Stokes`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`2 · Principled abstraction` {span .gs-lvl}`this course and the engineering lane` {span .gs-q}`a dimensionless switch (Ro ≪ 1, Bi ≪ 1, τ ≪ 1, L ≪ λ) collapses a 3D PDE into a 1D ODE or a lumped model`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`3 · Trade-offs and margins` {span .gs-lvl}`engineering lane` {span .gs-q}`noise floors, factors of safety, thermal and stability margins, Pareto fronts`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`4 · Applied synthesis` {span .gs-lvl}`engineering lane` {span .gs-q}`size, control, build and verify on a simulation or a prototype`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">then check where layer 2 broke, and go back to it, or to the law</div>
::::

:::{div}
:class: gs-figcap
The four layers of the loop, top to bottom. This course owns the first two; Physical systems engineering owns the last two and the check that sends a failed reduction back up.
:::
:::::

Layer 2 is the reason the two lanes exist. Teaching the switch explicitly says when a shortcut is valid, and the exact boundary where you must drop back to the full law.

(course-physics-spine)=
## The maths spine

Maths is not a wall of prerequisites in front of the course: it runs across every module, and each layer needs one family of tools. Each chapter pulls a tool in when it needs it and links to the [Maths for Earth Scientists](#course-maths) module that teaches it; a short maths box inside the chapter covers what that course does not. The spine is shared with [Physical systems engineering](#course-physical-engineering-spine) and [Earth system chemistry and biology](#course-chemistry-biology-spine), which link here rather than repeat it.

:::{table} What each layer needs, and where Maths for Earth Scientists teaches it.
:label: tbl-course-physics-spine
| Layer | Maths | Maths for Earth Scientists | Not taught there yet |
| --- | --- | --- | --- |
| 1 · Laws | balance laws $\partial_t q + \nabla\cdot\vect{F} = S$; the operators $\nabla$, $\nabla\cdot$, $\nabla\times$, $\nabla^2$; action principles $\delta\int L dt = 0$ | [10](#course-maths-m10), [14](#course-maths-m14), [6](#course-maths-m6) | calculus of variations: a maths box in [chapter 2](#course-physics-ch2) |
| 2 · Limits | Buckingham Π; control-volume integrals; linearisation about an equilibrium; Fourier and Laplace transforms; expansions in a small $\varepsilon$ | [1](#course-maths-m1), [7](#course-maths-m7), [6](#course-maths-m6), [9](#course-maths-m9), [5](#course-maths-m5) | asymptotics and perturbation methods, the engine of layer 2: a [maths box in chapter 9](#course-physics-maths-asymptotics), until the maths course gains a module for them |
| 3 · Margins | uncertainty propagation; Bayes; sensitivities $\partial y/\partial\theta$; eigenvalue stability, $\mathrm{Re}(\lambda) < 0$; constrained optimisation, $\nabla f = \mu\nabla g$ | [8](#course-maths-m8), [15](#course-maths-m15), [11](#course-maths-m11), [6](#course-maths-m6) | Lagrange multipliers and Pareto fronts: a maths box in [engineering chapter 24](#course-physical-engineering-ch24) |
| 4 · Build | $\mathcal{A}u = f$ becomes $\mat{A}\vect{u} = \vect{b}$; time steppers and CFL limits; meshes; the gain update $\hat{\vect{x}} = \vect{x} + \mat{K}(\vect{y} - \mat{H}\vect{x})$ | [13](#course-maths-m13), [14](#course-maths-m14), [11](#course-maths-m11), [12](#course-maths-m12) | handed on to [numerical methods](#course-numerical-methods) and [operators](#course-operators) |
:::

In the table, $q$ is a conserved density, $\vect{F}$ its flux and $S$ its source; $L$ is a Lagrangian; $\varepsilon$ is a small parameter; $y$ is an output and $\theta$ a parameter; $\lambda$ is an eigenvalue; $f$ is an objective, $g$ a constraint and $\mu$ its multiplier; $\mathcal{A}$ is a differential operator, $\vect{x}$ a state, $\vect{y}$ an observation, $\mat{H}$ the observation operator and $\mat{K}$ the gain. Linear algebra sits in layer 1 (operators and their modes) and layer 4 (solvers); layer 2 is mostly scaling and asymptotics.

:::{table} One maths object, met in every physical domain.
:label: tbl-course-physics-tools
| Tool | Mechanics | Fluids | Thermodynamics | Radiation | Quantum | Control |
| --- | --- | --- | --- | --- | --- | --- |
| divergence theorem $\int_V \nabla\cdot\vect{F} dV = \oint_S \vect{F}\cdot\vect{n} dS$ | stress equilibrium | the mixed-layer heat budget | a control-volume energy balance | Gauss's law; heating as flux divergence | the probability current | conservation in state flows |
| eigenvalues $\mat{A}\vect{v} = \lambda\vect{v}$ | normal modes, buckling | Rossby-wave dispersion, instability growth | relaxation times | cavity and waveguide modes | energy levels $\hat{H}\psi = E\psi$ | poles and stability margins |
| Fourier transform | modal vibration | eddy kinetic-energy spectra | one diffusing mode | frequency response; spectral resolution | line shape and correlation time | Bode plots and filters |
| gradient flux $\vect{J} = -K\nabla\phi$ | viscous stress (Newton) | tracer diffusion (Fick) | heat conduction (Fourier) | current density (Ohm) | — | the resistor of a lumped model |
| Bayes and optimisation | topology optimisation | fits to drifters | calibrating a closure | the matched filter | line-parameter retrieval | the Kalman filter |
:::

Here $V$ is a volume with boundary $S$ and outward normal $\vect{n}$, $\vect{v}$ an eigenvector, $\hat{H}$ the Hamiltonian, $\psi$ a wavefunction and $E$ its energy, $K$ a transport coefficient and $\phi$ the transported quantity.

(course-physics-running-example)=
## The running example: a Mediterranean marine heatwave

In the summer of 2022 the western Mediterranean ran several degrees above its usual temperature for weeks. The sea took in sunlight faster than it could lose heat; the warm water stayed in a thin layer near the surface because warm water floats; the wind, which would normally mix it down, stayed weak; and rotation bent the currents into eddies that held the heat in place. Satellites saw it as infrared and microwave radiance from the sea surface. Every part of that story is one law with one switch: absorption with an optical depth, buoyancy with a Richardson number, rotation with a Rossby number, emission with an emissivity. By the end of the course you can write the heat budget of the event and say which term failed to close.

The example is shared with the [ocean-surface campaign](#campaign-ocean-surface), whose Mediterranean region breaks the assumption that eddies are larger than the gaps between altimeter tracks; this course supplies the physics that campaign's maps assume.

:::{figure} ../images/course_physics/scene.svg
:label: fig-course-physics-scene
:alt: Cross-section of the running example: the sun over the western Mediterranean, the warm mixed layer over the thermocline, an eddy, air–sea fluxes and a satellite measuring infrared and microwave radiance
:width: 100%

Cross-section of the running example, from sunlight to satellite.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The stages of the running example, and the chapters that serve each.
:label: tbl-course-physics-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Sun | Shortwave radiation enters the water column and is absorbed in the top tens of metres | [19](#course-physics-ch19), [20](#course-physics-ch20), [28](#course-physics-ch28) |
| 2 · Surface | Air–sea fluxes of heat, moisture and momentum set how fast the surface warms | [3](#course-physics-ch3), [12](#course-physics-ch12), [13](#course-physics-ch13), [15](#course-physics-ch15), [29](#course-physics-ch29) |
| 3 · Mixed layer | Stratification traps the heat near the surface; wind mixing works against it | [8](#course-physics-ch8), [11](#course-physics-ch11), [16](#course-physics-ch16) |
| 4 · Current | Rotation organises the flow into eddies and fronts that carry heat sideways | [4](#course-physics-ch4), [6](#course-physics-ch6), [7](#course-physics-ch7), [9](#course-physics-ch9), [10](#course-physics-ch10) |
| 5 · Signal | Infrared and microwave radiance leave the surface and reach the satellite | [17](#course-physics-ch17), [18](#course-physics-ch18), [19](#course-physics-ch19), [20](#course-physics-ch20), [21](#course-physics-ch21), [23](#course-physics-ch23), [24](#course-physics-ch24) |
| 6 · Budget | The heat budget of the event closes, or fails to, term by term | [0](#course-physics-ch0), [1](#course-physics-ch1), [3](#course-physics-ch3), [28](#course-physics-ch28), [29](#course-physics-ch29), [capstone](#course-physics-capstone) |
:::

Running-example data: [Copernicus Marine](https://marine.copernicus.eu/) Mediterranean SST (L4) and reanalysis; [ERA5](https://cds.climate.copernicus.eu/) air–sea fluxes; [Argo](https://argo.ucsd.edu/) profiles for the mixed layer; [GHRSST](https://www.ghrsst.org/) infrared and microwave SST.

(course-physics-contents)=
## Thirty chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-physics-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-physics-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Question first</span><span class="gs-co-lshort">which law, at which scale, to what accuracy</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physics-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Units, dimensions and Buckingham Π</span><span class="gs-co-lshort">counting the numbers that matter</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physics-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Symmetry → conservation</span><span class="gs-co-lshort">Lagrangians and Noether's theorem</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-physics-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">The conservation template</span><span class="gs-co-lshort">∂ₜφ + ∇·J = s, the law every transport obeys</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Rigid bodies, oscillators, Lagrange and Hamilton</span><span class="gs-co-lshort">statics as the a = 0 limit; the inertial oscillation</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Stress, strain and elasticity (elective)</span><span class="gs-co-lshort">∇·σ + f = ρa; seismic waves and ice</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Navier–Stokes and its switches</span><span class="gs-co-lshort">Reynolds, Mach and Péclet numbers decide which terms stay</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Rotation</span><span class="gs-co-lshort">the Coriolis force, the Rossby number and geostrophic balance</span></span><span class="gs-co-lneeds">builds on 4, 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Stratification</span><span class="gs-co-lshort">buoyancy frequency N, the Richardson number, the hydrostatic limit</span></span><span class="gs-co-lneeds">builds on 6, 7</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Shallow water → QG</span><span class="gs-co-lshort">deriving the reduced model by asymptotics in small Ro</span></span><span class="gs-co-lneeds">builds on 7, 8</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Waves</span><span class="gs-co-lshort">gravity, inertia-gravity, Rossby and Kelvin waves</span></span><span class="gs-co-lneeds">builds on 4, 7, 9</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-physics-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Turbulence and closures (elective)</span><span class="gs-co-lshort">mixing written as a constitutive law</span></span><span class="gs-co-lneeds">builds on 3, 6, 8</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physics-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">The laws of thermodynamics</span><span class="gs-co-lshort">the ideal-gas atmosphere and potential temperature</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physics-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Moist thermodynamics</span><span class="gs-co-lshort">lapse rates and Clausius–Clapeyron</span></span><span class="gs-co-lneeds">builds on 12</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physics-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Boltzmann and ensembles</span><span class="gs-co-lshort">partition functions and equipartition</span></span><span class="gs-co-lneeds">builds on 12</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physics-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Transport from kinetics (elective)</span><span class="gs-co-lshort">deriving viscosity, conductivity and diffusivity</span></span><span class="gs-co-lneeds">builds on 3, 14</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-physics-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Fluctuations (elective)</span><span class="gs-co-lshort">Langevin and Fokker–Planck: noise as physics</span></span><span class="gs-co-lneeds">builds on 13, 14</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physics-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Maxwell and Lorentz</span><span class="gs-co-lshort">fields, potentials and the flux of energy</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physics-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Waves in matter</span><span class="gs-co-lshort">refraction, absorption and the scattering regimes</span></span><span class="gs-co-lneeds">builds on 17</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physics-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Blackbody radiation</span><span class="gs-co-lshort">Planck, Wien, Stefan–Boltzmann and brightness temperature</span></span><span class="gs-co-lneeds">builds on 14, 17</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physics-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Radiative transfer</span><span class="gs-co-lshort">Beer–Lambert, the Schwarzschild equation, optical depth as a switch</span></span><span class="gs-co-lneeds">builds on 18, 19</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-physics-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">What each band sees</span><span class="gs-co-lshort">visible, SWIR, thermal infrared, microwave and radar</span></span><span class="gs-co-lneeds">builds on 18, 19, 20</span></a>
<a class="gs-co-layer gs-co-int" href="#course-physics-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Quantum basics</span><span class="gs-co-lshort">states, operators and energy levels</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-int" href="#course-physics-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Molecular spectroscopy</span><span class="gs-co-lshort">vibration–rotation lines, line shapes and methane's SWIR bands</span></span><span class="gs-co-lneeds">builds on 14, 20, 22</span></a>
<a class="gs-co-layer gs-co-int" href="#course-physics-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Electrons in solids (elective)</span><span class="gs-co-lshort">Fermi–Dirac statistics, band gaps and how a detector converts photons</span></span><span class="gs-co-lneeds">builds on 14, 22</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physics-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Relativity in orbit (elective)</span><span class="gs-co-lshort">special and general relativistic clock corrections in GNSS</span></span><span class="gs-co-lneeds">builds on 0, 4</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physics-ch26"><span class="gs-co-n">26</span><span class="gs-co-lt"><span class="gs-co-lname">Gravity and the geoid (elective)</span><span class="gs-co-lshort">gravimetry from GRACE</span></span><span class="gs-co-lneeds">builds on 3, 25</span></a>
<a class="gs-co-layer gs-co-sol" href="#course-physics-ch27"><span class="gs-co-n">27</span><span class="gs-co-lt"><span class="gs-co-lname">The nucleus (elective)</span><span class="gs-co-lshort">strong and weak forces; decay, dating, radiogenic heat and radon</span></span><span class="gs-co-lneeds">builds on 22</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physics-ch28"><span class="gs-co-n">28</span><span class="gs-co-lt"><span class="gs-co-lname">Earth's energy balance</span><span class="gs-co-lshort">radiative–convective equilibrium</span></span><span class="gs-co-lneeds">builds on 13, 19, 20</span></a>
<a class="gs-co-layer gs-co-par" href="#course-physics-ch29"><span class="gs-co-n">29</span><span class="gs-co-lt"><span class="gs-co-lname">Air–sea coupling</span><span class="gs-co-lshort">where the fluid, thermodynamic and radiation abstractions collide</span></span><span class="gs-co-lneeds">builds on 8, 11, 13, 20</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-physics-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">Close the heat budget of the marine heatwave</span><span class="gs-co-lshort">every law, one event</span></span><span class="gs-co-lneeds">builds on every part</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Laws and what they conserve</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Mechanics and fluids</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Thermodynamics and statistical mechanics</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Electromagnetism and radiation</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Quantum physics and matter</span></div>
<div><span class="gs-chip gs-co-sol"></span><span class="gs-who">Part VI · Relativity, gravity and the nucleus</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VII · Coupled systems</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-physics-chain)=
## The chain

The course follows the heat of the marine heatwave from the laws that govern it to the budget that closes it; each box is one part, with the chapters that teach it.

(fig-course-physics-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Laws and what they conserve` {span .gs-lvl}`ch. 0–3` {span .gs-q}`what is conserved, and which numbers decide`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Mechanics and fluids` {span .gs-lvl}`ch. 4–11` {span .gs-q}`rotation and layering reduce Navier–Stokes to QG`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Thermodynamics and statistical mechanics` {span .gs-lvl}`ch. 12–16` {span .gs-q}`energy, moisture and the constants of transport`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Electromagnetism and radiation` {span .gs-lvl}`ch. 17–21` {span .gs-q}`how the sea glows, and what the air does to it`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Quantum physics and matter` {span .gs-lvl}`ch. 22–24` {span .gs-q}`the lines that fingerprint a gas, and the detector`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-sol
{span .gs-name}`Relativity, gravity and the nucleus` {span .gs-lvl}`ch. 25–27` {span .gs-q}`clocks, gravity and decay`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Coupled systems` {span .gs-lvl}`ch. 28–29` {span .gs-q}`the heat budget, closed or not`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then the reduced models are sized, built and tested</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then margins and hardware` {span .gs-lvl}`physical systems engineering · chemistry and biology` {span .gs-q}`engineering chapters 2, 7, 12 and 27; the reaction term in chemistry and biology chapter 11`
:::
::::

:::{div}
:class: gs-figcap
Each box is one part of the course, coloured as in the contents and labelled with its chapters.
The dashed box is where this course hands over.
:::
:::::

(course-physics-how-to-read)=
## How to read a chapter

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves; below it, the chapter's cell in the module-by-layer grid, its route, its pass and the traditional course it replaces.

Lead and plain words
: One paragraph on what the chapter is for, and the same idea without equations.

Law and limit
: The exact equation (layer 1) and the dimensionless switch that reduces it (layer 2), with the reduced model the switch gives.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each reduction costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, maths, the other courses and scales
: Folded: the libraries to use, where the topic stands in GeoStack today, the Maths for Earth Scientists modules it pulls in, the chapters of other courses it touches, and how it changes across scales.

Pitfall
: Where the reduced model is used outside its regime.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the marine heatwave, and its {term}`sketch`, folded: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with units in brackets, then its shape.

(course-physics-lanes)=
## Lanes and routes

The three science courses share one grid: seven modules (mechanics, flow, thermodynamics, electromagnetism and radiation, quantum, control, coupled) by four layers (law, limit, margin, build). Each chapter is one cell or a short run of cells. This course sits in rows 1 and 2; [Physical systems engineering](#course-physical-engineering) in rows 2 to 4; [Earth system chemistry and biology](#course-chemistry-biology) adds the reaction term in rows 1 to 3. The row-2 cells are where the lanes hand over, so the engineering course's cards name the physics chapter that supplies their reduced model.

:::{table} The two routes through the course.
:label: tbl-course-physics-routes
| Route | Order | Takes | Leaves out |
| --- | --- | --- | --- |
| classic | Parts I, II (4, 5, 6, 10), III, IV, V, VI | elasticity, kinetic theory, electrons in solids | rotation, stratification and QG as defaults (still core) |
| geo | Parts I, II (6–11), IV, III, V, VII | rotation, stratification, QG, turbulence closures, radiative transfer, gravity | elasticity, kinetic theory |
:::

(course-physics-trad)=
## From a traditional course to our chapters

Where each course of a physics degree, and of a geophysical-fluids programme, lands here, with a free or standard resource to read alongside.

:::{table} From a traditional course to our chapters.
:label: tbl-course-physics-trad
| Traditional course | Here | Free or standard resource |
| --- | --- | --- |
| Classical mechanics | [2](#course-physics-ch2), [4](#course-physics-ch4) | [Tong, Lectures on Classical Dynamics](https://www.damtp.cam.ac.uk/user/tong/dynamics.html) |
| Continuum mechanics and elasticity | [3](#course-physics-ch3), [5](#course-physics-ch5) | [Tong, Lectures on Fluid Mechanics](https://www.damtp.cam.ac.uk/user/tong/fluids.html) |
| Fluid mechanics | [6](#course-physics-ch6), [10](#course-physics-ch10), [11](#course-physics-ch11) | [MIT 2.06 Fluid Dynamics](https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/) |
| Geophysical fluid dynamics | [7](#course-physics-ch7), [8](#course-physics-ch8), [9](#course-physics-ch9) | [Vallis, Atmospheric and Oceanic Fluid Dynamics](https://www.cambridge.org/core/books/atmospheric-and-oceanic-fluid-dynamics/41379BDDC4257CBE11143C466F6428A4) |
| Thermodynamics | [12](#course-physics-ch12), [13](#course-physics-ch13) | [MIT 8.044 Statistical Physics I](https://ocw.mit.edu/courses/8-044-statistical-physics-i-spring-2013/) |
| Statistical mechanics | [14](#course-physics-ch14), [15](#course-physics-ch15), [16](#course-physics-ch16) | [Tong, Lectures on Statistical Physics](https://www.damtp.cam.ac.uk/user/tong/statphys.html) |
| Electromagnetism | [17](#course-physics-ch17), [18](#course-physics-ch18) | [MIT 8.02 Electricity and Magnetism](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/) |
| Atmospheric radiation | [19](#course-physics-ch19), [20](#course-physics-ch20), [21](#course-physics-ch21) | [Petty, A First Course in Atmospheric Radiation](https://www.sundogpublishing.com/shop/a-first-course-in-atmospheric-radiation-2nd-ed/) |
| Quantum mechanics | [22](#course-physics-ch22), [23](#course-physics-ch23) | [MIT 8.04 Quantum Physics I](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/) |
| Solid-state physics | [24](#course-physics-ch24) | [MIT 3.091 Introduction to Solid-State Chemistry](https://ocw.mit.edu/courses/3-091-introduction-to-solid-state-chemistry-fall-2018/) |
| Relativity and geodesy | [25](#course-physics-ch25), [26](#course-physics-ch26) | [Tong, Lectures on Dynamics and Relativity](https://www.damtp.cam.ac.uk/user/tong/relativity.html) |
| Nuclear physics | [27](#course-physics-ch27) | [MIT 22.02 Introduction to Applied Nuclear Physics](https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/) |
| Climate physics and physical oceanography | [28](#course-physics-ch28), [29](#course-physics-ch29) | [Pierrehumbert, Principles of Planetary Climate](https://geosci.uchicago.edu/~rtp1/PrinciplesPlanetaryClimate/) |
:::

Not covered on purpose: quantum field theory and curved spacetime. What geoscience needs from them arrives through line strengths, decay rates and clock corrections, which chapters 23, 25 and 27 take as given.

(course-physics-pillars)=
## The pillars, checked

:::{table} The five frameworks and four interactions of physics, and the chapters that teach them.
:label: tbl-course-physics-pillars
| Pillar | Chapters | Note |
| --- | --- | --- |
| Classical mechanics | [2](#course-physics-ch2), [4](#course-physics-ch4), [5](#course-physics-ch5), [6](#course-physics-ch6)–[11](#course-physics-ch11) | statics as the $\vect{a} = 0$ limit, in chapter 4 |
| Electromagnetism | [17](#course-physics-ch17)–[21](#course-physics-ch21) | circuits and optics as hardware are in [Physical systems engineering](#course-physical-engineering) |
| Thermodynamics and statistical mechanics | [12](#course-physics-ch12)–[16](#course-physics-ch16), [24](#course-physics-ch24) | the fourth axis of the Bronstein cube in chapter 0 |
| Relativity | [25](#course-physics-ch25), [26](#course-physics-ch26) | general relativity in its weak-field form only |
| Quantum mechanics | [22](#course-physics-ch22)–[24](#course-physics-ch24), [27](#course-physics-ch27) | no field theory |
| Gravity | [7](#course-physics-ch7)–[9](#course-physics-ch9), [25](#course-physics-ch25), [26](#course-physics-ch26) | |
| Electromagnetic interaction | [17](#course-physics-ch17)–[21](#course-physics-ch21) | |
| Strong and weak interactions | [27](#course-physics-ch27) | through decay, dating and radiogenic heat |
:::

(course-physics-stack)=
## Where GeoStack meets this course

:::{table} Where GeoStack meets this course.
:label: tbl-course-physics-stack
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| rotating, stratified flow | **somax** (shallow water, QG) | [7](#course-physics-ch7), [9](#course-physics-ch9), [10](#course-physics-ch10) | the scalings that say when each model holds |
| discretised transport | **finitevolX** | [3](#course-physics-ch3), [6](#course-physics-ch6) | the conservation template the schemes discretise |
| radiation and spectroscopy | **radtrax** | [19](#course-physics-ch19), [20](#course-physics-ch20), [23](#course-physics-ch23) | Planck, Beer–Lambert, line shapes from first principles |
| plumes | **plumax** | [3](#course-physics-ch3), [11](#course-physics-ch11) | the advection–diffusion law under the Gaussian plume |
| diagnostics | the knowledge base's stratification and mixed-layer strategies | [8](#course-physics-ch8) | $N^2$ and the mixed layer from a profile |
| No home yet | **thermodynamics, air–sea fluxes, energy-balance models** | [12](#course-physics-ch12), [13](#course-physics-ch13), [28](#course-physics-ch28), [29](#course-physics-ch29) | laws the stack uses and does not carry as code |
:::

(course-physics-code-conventions)=
## Code conventions

Each card's sketch is its build step on the marine heatwave: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# N² = −(g/ρ₀) ∂ρ/∂z [s⁻²]`, and the shape it produces. Values are illustrative, chosen to be of the right size for the western Mediterranean in summer; nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports and constants every sketch assumes.
import einx
import jax
import jax.numpy as jnp

# physical constants   [SI]
g = 9.81             # gravity [m s⁻²]
omega = 7.292e-5     # Earth's rotation rate [s⁻¹]
sigma_sb = 5.670e-8  # Stefan–Boltzmann constant [W m⁻² K⁻⁴]
k_b = 1.381e-23      # Boltzmann constant [J K⁻¹]
h = 6.626e-34        # Planck constant [J s]
c = 2.998e8          # speed of light [m s⁻¹]
rho_0 = 1025.0       # reference seawater density [kg m⁻³]
c_p = 3990.0         # specific heat of seawater [J kg⁻¹ K⁻¹]
```

(course-physics-part-1)=
## Part I · Laws and what they conserve

The skeleton every later chapter hangs on: what a law is for, how units count the numbers that matter, where conservation comes from, and the one template all transport obeys.

**TL;DR.** Before any particular physics, learn the shared skeleton. Every law says that something is conserved, every conservation law comes from a symmetry, and they all fit one template: the change in storage is what flows in, minus what flows out, plus what is made inside. Dimensional analysis then says which numbers decide the behaviour.

**ELI5.** Think of a bank account. The balance changes only through deposits, withdrawals and interest. Heat in the sea, salt, momentum and methane in the air keep their books the same way: physics is mostly careful bookkeeping.

(course-physics-ch0)=
### 0 · Question first

**Core** · which law, at which scale, to what accuracy · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L1 · route both · pass 1`

A heat budget to within 10 W m⁻² and a heat budget to within 100 W m⁻² need different physics. Before choosing a law, say what the answer is for, at what scale and how good it must be; the Bronstein cube then shows which theory sits at which corner, and why classical, non-relativistic, non-gravitating physics covers almost everything this course needs.

:::{tip} In plain words
Physics has many rulebooks. Which one you open depends on how small, how fast and how heavy your problem is. For the sea, the answer is nearly always the plain everyday one, with a few pages from the others.
:::

Builds on
: nothing: start here

Law (layer 1)
: the Bronstein cube: three constants, $\hbar$, $1/c$ and $G$, switched on or off, give the eight corners from Newtonian mechanics ($\hbar = 1/c = G = 0$) to quantum gravity

Limit (layer 2)
: each constant is switched off when its ratio is small: $v/c \ll 1$, action $\gg \hbar$, $GM/(rc^2) \ll 1$; statistical mechanics is a fourth axis, $N \to \infty$

Concepts
: the question as the specification; scale, speed and size as the three axes of theory choice; tolerance set by the decision; statistical mechanics as the many-particle axis; the chapters of this course placed on the cube.

Trade-offs
: A tighter tolerance needs more terms, and every extra term needs a parameter you may not know.

Geoscience
: The heatwave asks three questions with three tolerances: how much heat did the sea take in (a budget to ±20 W m⁻²), why did it stay near the surface (a regime: stratified or mixed), and could a satellite see it (a radiance difference of tenths of a kelvin).

ML
: A learned model inherits the tolerance of its question: an emulator of SST needs to be good to tenths of a kelvin, not to a percent of the absolute temperature.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; a one-page specification of the question.

In GeoStack
: The modelling course opens the same way; the lenses place every product on its data level.

Maths for Earth Scientists
: [0 · Your Computational Lab](#course-maths-m0); [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [0 · Question first](#course-modelling-ch0); [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Operators
: [0 · Operator properties](#course-operators-ch0)

Across scales
: From a molecule (quantum, chapter 23) to the basin (classical, chapters 7 to 9): the corner changes with the question.
:::

:::{caution} Pitfall
Reaching for the most complete theory because it is more correct, then having no data to set its extra parameters.
:::

::::{exercise} Build
:label: course-physics-build-0
:nonumber:
For the heatwave, write the three questions with their quantity, scale, tolerance and the corner of the cube each needs, and the one chapter of this course that answers each.
::::

::::{solution} course-physics-build-0
:class: dropdown
Three questions as a table: the quantity, its scale, its tolerance and the theory corner that is enough.

```python
# Shapes: three questions; one row each

# a question is fixed by its quantity, scale, tolerance and theory corner
spec = {
    "question": ["heat taken in", "why it stayed shallow", "could a satellite see it"],
    "quantity": ["Q_net [W m⁻²]", "regime: Ri [–]", "ΔT_b [K]"],
    "scale": ["basin, one month", "the mixed layer, one day", "one pixel, one overpass"],
    "tolerance": ["±20 W m⁻²", "Ri above or below 0.25", "±0.2 K"],
    "corner": ["classical, N → ∞", "classical", "classical field + quantum lines"],
}
# → 3 rows, 5 columns
```
::::

(course-physics-ch1)=
### 1 · Units, dimensions and Buckingham Π

**Core** · counting the numbers that matter · stages 6 · Budget

{span .gs-co-meta}`cell Coupled · L2 · route both · pass 1 · traditionally physical modelling`

A law with $n$ quantities in $k$ base units has $n - k$ independent dimensionless groups, and only those groups can control the answer. Counting them first tells you how many experiments you need, which numbers to compare across regions, and which terms a regime lets you drop.

:::{tip} In plain words
Units are a free check and a free hint. If you can only build one number without units from your ingredients, the answer has to depend on that number alone.
:::

Builds on
: [0 · Question first](#course-physics-ch0)

Law (layer 1)
: dimensional homogeneity: every term of a law has the same units; with $n$ quantities and $k$ base units there are $n - k$ groups $\Pi_i$ and $\Pi_1 = F(\Pi_2, \dots, \Pi_{n-k})$

Limit (layer 2)
: a group much smaller than one ($\Pi \ll 1$) lets the term it multiplies be dropped; a group near one means both effects matter and nothing can be dropped

Concepts
: base units and derived units; the Buckingham Π theorem; scaling each term by its typical size; Reynolds, Rossby, Richardson, Péclet, Biot and Damköhler numbers as ratios of terms; similarity between a lab tank and the sea.

Trade-offs
: Nondimensionalising with the wrong scales gives groups that are formally small and physically large; choosing scales is the real modelling decision.

Geoscience
: For the heatwave's mixed layer: depth $h \approx 15$ m, wind speed $U \approx 3$ m s⁻¹, heat flux $Q \approx 200$ W m⁻², rotation $f \approx 10^{-4}$ s⁻¹. Three groups follow, and they say whether wind, buoyancy or rotation sets the depth.

ML
: Dimensionless inputs are the features that transfer between regions: a model trained on $Ro$ and $Ri$ generalises where one trained on raw speeds does not.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pint for units; a table of scales per term.

In GeoStack
: Units travel with the carriers as CF metadata; the geospatial course's chapter on metadata conventions says how.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1)

Mathematical modelling
: [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Geospatial foundations
: [14 · Metadata conventions: CF, units and fill values](#course-geospatial-ch14)

Across scales
: The same group takes different values at different scales: $Ro$ is large for a 1 km filament and small for a 100 km eddy.
:::

:::{caution} Pitfall
Comparing dimensional numbers across regions (a wind speed in the Mediterranean and in the Southern Ocean) instead of the groups that control the response.
:::

::::{exercise} Build
:label: course-physics-build-1
:nonumber:
Count the groups for the mixed-layer depth of the heatwave from its seven quantities, then evaluate the three that matter.
::::

::::{solution} course-physics-build-1
:class: dropdown
h is the mixed-layer depth, U the wind speed, u_* the friction velocity, B the surface buoyancy flux, f the Coriolis parameter, and L_MO the Monin–Obukhov length; seven quantities in two base units (m, s) give five groups, of which three matter here.

```python
# Shapes: scalars

# friction velocity u_* = √(τ/ρ₀) with τ = ρ_a C_D U²   [m s⁻¹]
u_star = jnp.sqrt(1.2 * 1.3e-3 * U**2 / rho_0)
# → ()

# buoyancy flux B = g α Q / (ρ₀ c_p)   [m² s⁻³]
B = g * 2.5e-4 * Q / (rho_0 * c_p)
# → ()

# Monin–Obukhov length |L_MO| = u_*³ / (κ B), κ = 0.4   [m]
L_mo = u_star**3 / (0.4 * B)
# → ()

# groups: h / L_MO, h f / u_*, Ro = U / (f L)   [–]
groups = jnp.array([h / L_mo, h * f / u_star, U / (f * 1.0e4)])
# → (3,)
```
::::

(course-physics-ch2)=
### 2 · Symmetry → conservation

**Core** · Lagrangians and Noether's theorem

{span .gs-co-meta}`cell Mech · L1 · route both · pass 2 · traditionally classical mechanics`

Energy is conserved because the laws do not change with time; momentum because they do not change with place; angular momentum because they do not change with direction. Noether's theorem makes this exact, and it is why every later chapter can start from a balance: the symmetry tells you which quantity to keep the books on.

:::{tip} In plain words
If a game's rules are the same tomorrow as today, something is kept constant: energy. If they are the same here as over there, momentum. Rules that never change give you things that never change.
:::

Builds on
: [0 · Question first](#course-physics-ch0)

Law (layer 1)
: the action $S = \int L(q, \dot{q}, t) dt$ is stationary, $\delta S = 0$, which gives the Euler–Lagrange equation $\frac{d}{dt}\frac{\partial L}{\partial \dot{q}} - \frac{\partial L}{\partial q} = 0$; a continuous symmetry of $L$ gives a conserved current

Limit (layer 2)
: a symmetry that holds only approximately (a slowly varying Coriolis parameter, a gently sloping bottom) gives an approximately conserved quantity, potential vorticity being the one geoscience uses most

Concepts
: generalised coordinates; the action and its stationarity; the Euler–Lagrange equation; cyclic coordinates; Noether's theorem; time, space and rotation symmetry; potential vorticity as the conserved quantity of a relabelling symmetry.

Trade-offs
: The Lagrangian route gives the right equations with the right conserved quantities, but dissipation does not fit in it without extra machinery.

Geoscience
: The ocean conserves potential vorticity along a parcel's path when friction and heating are small: the symmetry behind it is that relabelling fluid parcels changes nothing, and it is why eddies keep their identity for months.

ML
: Networks with a symmetry built in (Hamiltonian and Lagrangian networks, equivariant layers) conserve the matching quantity by construction.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX autodiff to form $\partial L/\partial q$ and $\partial L/\partial \dot{q}$ from code.

In GeoStack
: somax's QG model steps potential vorticity, the quantity this chapter derives.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [26 · Adjoints and calculus of variations](#course-numerical-methods-ch26)

Scientific ML
: [14 · Differentiable physics](#course-scientific-ml-ch14)

Across scales
: Exact for a pendulum; approximate, and broken by friction near boundaries, for an eddy.
:::

:::{caution} Pitfall
Expecting a conserved quantity after the symmetry has been broken, for example energy in a model with numerical diffusion.
:::

::::{exercise} Build
:label: course-physics-build-2
:nonumber:
Derive the equation of motion of a parcel in a rotating frame from its Lagrangian with JAX, and check the energy it conserves.
::::

::::{solution} course-physics-build-2
:class: dropdown
A parcel of unit mass at position (x, y) with velocity (u, v) in a frame rotating at f/2; L = ½(u² + v²) + (f/2)(x v − y u). Autodiff gives the Euler–Lagrange equations.

```python
# Shapes: state q = (x, y), q̇ = (u, v); scalars

# L(q, q̇) = ½ |q̇|² + (f/2)(x v − y u)   [m² s⁻²]
def lagrangian(q, q_dot):
    return 0.5 * jnp.sum(q_dot**2) + 0.5 * f * (q[0] * q_dot[1] - q[1] * q_dot[0])

# ∂L/∂q   [m s⁻²]
dl_dq = jax.grad(lagrangian, argnums=0)(q, q_dot)
# → (2,)

# ∂L/∂q̇   [m s⁻¹]
dl_dqdot = jax.grad(lagrangian, argnums=1)(q, q_dot)
# → (2,)

# energy E = ½ |q̇|², conserved because L has no explicit t   [m² s⁻²]
energy = 0.5 * jnp.sum(q_dot**2)
# → ()
```
::::

(course-physics-ch3)=
### 3 · The conservation template

**Core** · ∂ₜφ + ∇·J = s, the law every transport obeys · stages 2 · Surface, 6 · Budget

{span .gs-co-meta}`cell Flow · L1 · route both · pass 1 · traditionally continuum mechanics`

Heat, salt, momentum, methane and water vapour all obey one equation: the rate of change of a density is minus the divergence of its flux, plus a source. What differs is the flux, which is advection plus a gradient law, and the source. Learn the template once and every transport chapter is a choice of flux and source.

:::{tip} In plain words
Draw a box. Whatever is inside can change only because something crossed the walls or was made inside. That is the whole law; the rest is saying how things cross the walls.
:::

:::{seealso}
This chapter has a page of its own, in draft: [the heat budget of a marine heatwave](#course-physics-ch3-built) opens the walls of the box one at a time on real data from summer 2022, writes the law for a box and for a point, checks the Péclet number against the maps, and shows where the budget fails, with exercises.
:::

Builds on
: [1 · Units, dimensions and Buckingham Π](#course-physics-ch1)

Law (layer 1)
: $\partial_t \phi + \nabla\cdot\vect{J} = s$ with $\vect{J} = \vect{u}\phi - K\nabla\phi$, where $\phi$ is a density, $\vect{J}$ its flux, $\vect{u}$ the velocity, $K$ a diffusivity and $s$ a source

Limit (layer 2)
: the Péclet number $Pe = UL/K$: for $Pe \gg 1$ diffusion along the flow can be dropped; integrated over a box, the template becomes a budget ODE

Concepts
: densities and fluxes; the divergence theorem; advective and diffusive fluxes; Fick, Fourier and Newton as one gradient law; control volumes; budgets as the integral form; the Péclet number.

Trade-offs
: The integral form (a box) is robust and needs only boundary fluxes; the differential form gives the field but needs every flux everywhere.

Geoscience
: For the heatwave, $\phi = \rho_0 c_p T$: the mixed layer is the box, the surface heat flux and entrainment are its walls, and lateral advection by eddies is the flux through its sides. The Permian plume obeys the same equation with $\phi$ the methane concentration.

ML
: A network that predicts fluxes and lets a divergence form the tendency conserves the quantity exactly; one that predicts tendencies directly does not.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: einx for divergences on grids; finite volumes for the integral form.

In GeoStack
: finitevolX discretises exactly this template; plumax solves it for a steady plume.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [10 · Forces and Fields](#course-maths-m10); [14 · Heat and Diffusion](#course-maths-m14)

Numerical methods
: [13 · Finite volumes](#course-numerical-methods-ch13)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Earth system chemistry and biology
: [11 · The reaction term](#course-chemistry-biology-ch11)

Across scales
: A box the size of the basin over a month, or a cell the size of a pixel over a minute: the same law, with different fluxes resolved.
:::

:::{caution} Pitfall
Closing a budget with a flux that is not conservative across a wall (two boxes that disagree about what crossed between them).
:::

::::{exercise} Build
:label: course-physics-build-3
:nonumber:
Write the mixed-layer heat content of the heatwave as a box and compute its daily change from the surface flux alone.
::::

::::{solution} course-physics-build-3
:class: dropdown
T is the mixed-layer temperature, h its depth, Q_net the net surface heat flux, and Δt one day; the box keeps the books on heat content H = ρ₀ c_p h T.

```python
# Shapes: N_t days

# heat content H = ρ₀ c_p h T   [J m⁻²]
heat_content = rho_0 * c_p * h * t_mixed
# → (N_t,)

# box budget: dH/dt = Q_net  ⇒  ΔH = Q_net Δt   [J m⁻²]
delta_h_forced = q_net * 86400.0
# → (N_t,)

# warming the surface flux alone would give: ΔT = Q_net Δt / (ρ₀ c_p h)   [K]
delta_t_forced = delta_h_forced / (rho_0 * c_p * h)
# → (N_t,)
```
::::

(course-physics-part-2)=
## Part II · Mechanics and fluids

From Newton's laws to continua: solids that deform and fluids that flow, then the two facts that make the ocean and atmosphere what they are, rotation and stratification, and the reduced models they allow.

**TL;DR.** Start from Newton's laws and Lagrange's reformulation, then move to continua. On the geo route the point is rotation and stratification: the Rossby and Froude numbers reduce Navier–Stokes to shallow water and then to quasi-geostrophic flow, the model behind most of the ocean and atmosphere.

**ELI5.** The Earth spins and the sea is layered like a cake, warm on top and cold below. Those two facts make the ocean move in big lazy swirls rather than the way water sloshes in a bath. Once you know which fact wins, the swirls become predictable.

(course-physics-ch4)=
### 4 · Rigid bodies, oscillators, Lagrange and Hamilton

**Core** · statics as the a = 0 limit; the inertial oscillation · stages 4 · Current

{span .gs-co-meta}`cell Mech · L1 · route both · pass 1 · traditionally classical mechanics`

Newton's second law covers a stone, a buoy and a satellite; statics is its limit with no acceleration; an oscillator is its simplest dynamic case. The ocean's first oscillator is the inertial oscillation: water set moving by a wind gust and then left alone turns in circles at the Coriolis frequency.

:::{tip} In plain words
Push something and it accelerates; balance the pushes and it stays put. Give the sea a shove and let go, and on a spinning Earth it loops round in circles about once a day.
:::

Builds on
: [2 · Symmetry → conservation](#course-physics-ch2)

Law (layer 1)
: $m\ddot{\vect{x}} = \sum \vect{F}$; with $\vect{a} = 0$, $\sum\vect{F} = 0$ and $\sum\boldsymbol{\tau} = 0$ (statics); Hamilton's equations $\dot{q} = \partial H/\partial p$, $\dot{p} = -\partial H/\partial q$

Limit (layer 2)
: small displacements linearise any potential into a harmonic oscillator, $\ddot{x} + \omega_0^2 x = 0$; for a free parcel on the rotating Earth, $\omega_0 = f$

Concepts
: forces and torques; equilibrium; rigid-body rotation; the harmonic oscillator and its damping; phase space and Hamiltonians; symplectic structure; the inertial oscillation.

Trade-offs
: Linearising gives closed forms and normal modes, and loses everything large-amplitude (breaking, capsizing, chaos).

Geoscience
: After a mistral gust, drifters in the western Mediterranean trace loops with a period of about 17 hours, $2\pi/f$ at 42°N: the inertial oscillation, and the first thing the heatwave's currents do when the wind drops.

ML
: Symplectic integrators and Hamiltonian networks keep energy bounded over long rollouts, where generic integrators and networks drift.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax for the ODEs; symplectic Euler for the Hamiltonian form.

In GeoStack
: The time steppers of somax; the numerical-methods course compares their energy behaviour.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [11 · Systems and Vibrations](#course-maths-m11); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [20 · Steppers and stability](#course-numerical-methods-ch20)

Physical systems engineering
: [2 · One ODE, four disciplines](#course-physical-engineering-ch2)

Across scales
: A buoy in seconds; the mixed layer's inertial loop in hours; the Earth–Moon system in years.
:::

:::{caution} Pitfall
Stepping an oscillator with forward Euler and reading the energy growth it adds as physics.
:::

::::{exercise} Build
:label: course-physics-build-4
:nonumber:
Integrate an inertial oscillation for the heatwave's latitude and check its period against $2\pi/f$.
::::

::::{solution} course-physics-build-4
:class: dropdown
u and v are the current components after the wind stops; f = 2Ω sin φ at latitude φ = 42°N; no forcing, no friction.

```python
# Shapes: N_t steps; state (u, v)

# Coriolis parameter f = 2 Ω sin φ   [s⁻¹]
f = 2.0 * omega * jnp.sin(jnp.deg2rad(42.0))
# → ()

# du/dt = f v, dv/dt = −f u: rotation of the velocity vector   [m s⁻²]
def step(state, dt):
    u, v = state
    u_new = u + dt * f * v
    v_new = v - dt * f * u_new
    return (u_new, v_new), (u_new, v_new)
# symplectic Euler keeps |u| bounded

# inertial period T = 2π / f   [h]
period_hours = 2.0 * jnp.pi / f / 3600.0
# → ()
```
::::

(course-physics-ch5)=
### 5 · Stress, strain and elasticity

*Elective* · ∇·σ + f = ρa; seismic waves and ice

{span .gs-co-meta}`cell Mech · L1–L2 · route classic · pass 2 · traditionally continuum mechanics`

A solid carries forces through stress and answers with strain; a linear elastic solid relates the two through two constants. The law gives seismic waves, the bending of ice shelves and the loading of the crust, and its reductions (beams, plates, thin shells) are where the engineering course begins.

:::{tip} In plain words
Squeeze rubber and it squashes; let go and it springs back. Rock and ice do the same, just much more stiffly, and the squeezes travel through them as earthquake waves.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3); [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4)

Law (layer 1)
: $\nabla\cdot\boldsymbol{\sigma} + \vect{f} = \rho\vect{a}$ with Hooke's law $\boldsymbol{\sigma} = \lambda \mathrm{tr}(\boldsymbol{\varepsilon})\mat{I} + 2\mu\boldsymbol{\varepsilon}$, where $\boldsymbol{\sigma}$ is stress, $\boldsymbol{\varepsilon}$ strain and $\lambda$, $\mu$ the Lamé constants

Limit (layer 2)
: small strain ($\varepsilon \ll 1$) gives linear elasticity; slender geometry ($h \ll L$) gives beams and plates, $D\nabla^4 w = q$

Concepts
: the stress tensor; strain; Hooke's law; P and S waves and their speeds; plates and flexure; viscoelasticity for ice and the mantle; the limits that give beams.

Trade-offs
: Linear elasticity is exact enough for seismic waves and wrong for fracture, creep and anything that flows over years.

Geoscience
: An ice shelf flexes with the tide; the crust under a sediment load bends down; P waves cross the Earth at about 6 to 13 km s⁻¹ depending on depth.

ML
: Learned constitutive laws replace Hooke's law where the material is not linear: snow, sea ice, soils.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Finite elements for the field; closed forms for beams and plates.

In GeoStack
: No home yet: the stack carries fluids, not solids.

Maths for Earth Scientists
: [10 · Forces and Fields](#course-maths-m10); [11 · Systems and Vibrations](#course-maths-m11); [14 · Heat and Diffusion](#course-maths-m14)

Numerical methods
: [15 · Finite elements](#course-numerical-methods-ch15)

Physical systems engineering
: [4 · Statics, beams, plates and buckling](#course-physical-engineering-ch4)

Across scales
: Seismic waves over seconds; flexure of the lithosphere over millennia.
:::

:::{caution} Pitfall
Using elastic constants for a material that creeps on the timescale of the question (ice over decades).
:::

::::{exercise} Build
:label: course-physics-build-5
:nonumber:
Compute P and S wave speeds of the upper crust from its Lamé constants and density.
::::

::::{solution} course-physics-build-5
:class: dropdown
λ and μ are the Lamé constants of granite, ρ its density; P and S speeds follow from the wave equation the law gives.

```python
# Shapes: scalars

# P-wave speed v_p = √((λ + 2μ)/ρ)   [m s⁻¹]
v_p = jnp.sqrt((lam + 2.0 * mu) / rho)
# → ()

# S-wave speed v_s = √(μ/ρ)   [m s⁻¹]
v_s = jnp.sqrt(mu / rho)
# → ()
```
::::

(course-physics-ch6)=
### 6 · Navier–Stokes and its switches

**Core** · Reynolds, Mach and Péclet numbers decide which terms stay · stages 4 · Current

{span .gs-co-meta}`cell Flow · L1–L2 · route both · pass 2 · traditionally fluid mechanics`

Navier–Stokes is the conservation template for momentum with a Newtonian stress. Almost nobody solves it whole: the Mach number says whether density can be held fixed, the Reynolds number whether viscosity matters, and the boundary-layer thickness where it does. Each switch gives a cheaper model with a known region of validity.

:::{tip} In plain words
Water and air follow the same rules. Whether stickiness, speed or squeezing matters depends on a few ratios; check them, and you can throw away most of the rulebook.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3)

Law (layer 1)
: $\rho(\partial_t\vect{u} + \vect{u}\cdot\nabla\vect{u}) = -\nabla p + \mu\nabla^2\vect{u} + \rho\vect{g}$ with $\partial_t\rho + \nabla\cdot(\rho\vect{u}) = 0$

Limit (layer 2)
: $Ma = U/c_s < 0.3$: incompressible, $\nabla\cdot\vect{u} = 0$; $Re = UL/\nu \gg 1$: inviscid outside thin boundary layers of thickness $\delta \sim L Re^{-1/2}$; $Re \ll 1$: Stokes flow

Concepts
: the momentum balance; pressure as a constraint in incompressible flow; viscosity and the Reynolds number; boundary layers; the Boussinesq approximation; Stokes flow; vorticity.

Trade-offs
: Each switch saves orders of magnitude of compute and removes a physical effect for good; the boundary layer is where the removed effect returns.

Geoscience
: For a Mediterranean eddy, $U \approx 0.3$ m s⁻¹ and $L \approx 20$ km give $Re \approx 6\times 10^9$ with molecular viscosity: viscosity matters only in thin layers, and turbulence (chapter 11) takes its place in the bulk.

ML
: Emulators of Navier–Stokes are usually trained in one regime and tested in another: the Reynolds number of the test set decides whether they generalise.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JAX-CFD-style spectral solvers; finite volumes for the Boussinesq equations.

In GeoStack
: somax and finitevolX carry the incompressible and shallow forms.

Maths for Earth Scientists
: [10 · Forces and Fields](#course-maths-m10); [14 · Heat and Diffusion](#course-maths-m14)

Numerical methods
: [8 · Equations and terms](#course-numerical-methods-ch8); [9 · Variables, scales and constraints](#course-numerical-methods-ch9)

Operators
: [2 · Local: differential operators](#course-operators-ch2); [7 · Solution operators and propagators](#course-operators-ch7)

Across scales
: Stokes flow around a sinking particle; boundary layers at the sea floor; inviscid flow across the basin.
:::

:::{caution} Pitfall
Using a molecular viscosity in a model whose grid cannot resolve the boundary layer it implies.
:::

::::{exercise} Build
:label: course-physics-build-6
:nonumber:
Evaluate the Mach, Reynolds and Péclet numbers for three flows of the heatwave and say which terms each lets you drop.
::::

::::{solution} course-physics-build-6
:class: dropdown
Three flows: wind over the sea, a surface eddy and a sinking plankton particle; U and L are their speed and size, ν and κ the molecular viscosity and heat diffusivity, c_s the speed of sound.

```python
# Shapes: three flows

# speeds and sizes   [m s⁻¹], [m]
speed = jnp.array([5.0, 0.3, 1.0e-4])
size = jnp.array([1.0e5, 2.0e4, 1.0e-4])

# Mach number Ma = U / c_s   [–]
mach = speed / jnp.array([340.0, 1500.0, 1500.0])
# → (3,)

# Reynolds number Re = U L / ν   [–]
reynolds = speed * size / jnp.array([1.5e-5, 1.0e-6, 1.0e-6])
# → (3,)

# Péclet number Pe = U L / κ   [–]
peclet = speed * size / jnp.array([2.1e-5, 1.4e-7, 1.4e-7])
# → (3,)
```
::::

(course-physics-ch7)=
### 7 · Rotation

**Core** · the Coriolis force, the Rossby number and geostrophic balance · stages 4 · Current

{span .gs-co-meta}`cell Flow · L2 · route geo · pass 1 · traditionally geophysical fluid dynamics`

On a rotating planet, a flow that lasts longer than a day feels the Coriolis force. The Rossby number compares inertia with rotation; when it is small, the pressure gradient and the Coriolis force balance, and the current flows along lines of constant sea level rather than down them. That balance is how altimetry maps currents from sea-surface height.

:::{tip} In plain words
On a merry-go-round, a ball you roll curves sideways. The Earth is a slow merry-go-round, so big, slow ocean currents curve until they run round the high and low spots of the sea surface instead of downhill.
:::

Builds on
: [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4); [6 · Navier–Stokes and its switches](#course-physics-ch6)

Law (layer 1)
: in a rotating frame, $D_t\vect{u} + 2\boldsymbol{\Omega}\times\vect{u} = -\rho^{-1}\nabla p + \vect{g} + \vect{F}$; with $f = 2\Omega\sin\varphi$

Limit (layer 2)
: $Ro = U/(fL) \ll 1$ gives geostrophic balance, $f\hat{\vect{z}}\times\vect{u} = -g\nabla\eta$, so $\vect{u}_g = (g/f)\hat{\vect{z}}\times\nabla\eta$; the Ekman number $E = \nu/(fH^2)$ sets the frictional layer

Concepts
: the rotating frame; Coriolis and centrifugal terms; the Rossby number; geostrophy; Ekman layers and transport; Taylor columns; the β-plane.

Trade-offs
: Geostrophy gives the current from one snapshot of sea level, and says nothing about how the current changes; for that you need the next order in $Ro$ (chapter 9).

Geoscience
: Altimetry measures sea-surface height $\eta$; geostrophy turns its gradient into the surface current of the heatwave's eddies. At $Ro \approx 0.1$ for a 30 km eddy, it is right to about 10 %.

ML
: Physics-informed loss terms that penalise departure from geostrophy help learned SSH maps produce currents that make sense.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Finite differences on the SSH grid; f and β from latitude.

In GeoStack
: somax's shallow-water and QG models; the ocean-surface campaign's currents come from geostrophy.

Maths for Earth Scientists
: [10 · Forces and Fields](#course-maths-m10); [6 · Rates of Change](#course-maths-m6)

Numerical methods
: [9 · Variables, scales and constraints](#course-numerical-methods-ch9)

Mathematical modelling
: [2 · Dimensional analysis and scaling](#course-modelling-ch2)

Geospatial foundations
: [7 · Local frames: ENU, ECEF and directions](#course-geospatial-ch7)

Across scales
: Submesoscale fronts ($Ro \sim 1$) break geostrophy; mesoscale eddies ($Ro \sim 0.1$) obey it.
:::

:::{caution} Pitfall
Applying geostrophy near the equator, where $f \to 0$ and the Rossby number blows up.
:::

::::{exercise} Build
:label: course-physics-build-7
:nonumber:
Compute the Rossby number of the heatwave's eddies from altimetry, then the geostrophic current where it is small.
::::

::::{solution} course-physics-build-7
:class: dropdown
η is the sea-surface height on a grid of spacing Δx, Δy; f the Coriolis parameter at each latitude; U and L the eddy's speed and radius.

```python
# Shapes: N_y × N_x grid

# geostrophic velocity u_g = −(g/f) ∂η/∂y, v_g = (g/f) ∂η/∂x   [m s⁻¹]
deta_dy, deta_dx = jnp.gradient(eta, dy, dx)
u_g = -(g / f) * deta_dy
v_g = (g / f) * deta_dx
# → (N_y, N_x) each

# Rossby number Ro = U / (f L)   [–]
speed = jnp.hypot(u_g, v_g)
rossby = speed / (jnp.abs(f) * eddy_radius)
# → (N_y, N_x)

# where geostrophy holds to 10 %
geostrophic = rossby < 0.1
# → (N_y, N_x) bool
```
::::

(course-physics-ch8)=
### 8 · Stratification

**Core** · buoyancy frequency N, the Richardson number, the hydrostatic limit · stages 3 · Mixed layer

{span .gs-co-meta}`cell Flow · L2 · route geo · pass 1 · traditionally geophysical fluid dynamics`

Warm water floats on cold, so a heated sea becomes layered, and layers resist being mixed. The buoyancy frequency measures how strongly; the Richardson number compares that resistance with the shear that tries to mix; and because the ocean is thousands of times wider than it is deep, vertical pressure is just the weight of the water above (the hydrostatic limit).

:::{tip} In plain words
Oil sits on water and stays there. A warm sea surface does the same on a smaller scale: the warmer it gets, the harder the wind has to work to stir the heat down.
:::

Builds on
: [6 · Navier–Stokes and its switches](#course-physics-ch6); [7 · Rotation](#course-physics-ch7)

Law (layer 1)
: buoyancy $b = -g(\rho - \rho_0)/\rho_0$; $N^2 = -(g/\rho_0)\partial_z\rho$; vertical momentum $D_t w = -\rho_0^{-1}\partial_z p' + b$

Limit (layer 2)
: aspect ratio $H/L \ll 1$ gives hydrostatic balance, $\partial_z p = -\rho g$; the gradient Richardson number $Ri = N^2/(\partial_z U)^2 > 1/4$ means shear cannot overturn the layers

Concepts
: buoyancy; the buoyancy frequency; static stability; the hydrostatic approximation; the Richardson number and shear instability; mixed-layer depth by density and by temperature criteria.

Trade-offs
: The hydrostatic model removes vertical acceleration and with it convection and steep internal waves, which must then be parametrised.

Geoscience
: During the heatwave the summer thermocline sharpened to $N \approx 0.02$ s⁻¹; with weak winds $Ri$ stayed above 1/4, the mixed layer stayed near 10–15 m and the heat stayed at the surface.

ML
: The mixed-layer depth is a standard target for learned retrievals from surface data; its definition (density or temperature threshold) changes the label.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: gsw (TEOS-10) for density; Argo profiles.

In GeoStack
: The knowledge base's strategies for $N^2$ and the mixed-layer depth by density and by temperature.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [9 · Variables, scales and constraints](#course-numerical-methods-ch9)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: A 1 m diurnal warm layer in the afternoon; the seasonal thermocline at 30 m; the deep stratification at 1000 m.
:::

:::{caution} Pitfall
Computing a mixed-layer depth with a temperature threshold where salinity sets the density.
:::

::::{exercise} Build
:label: course-physics-build-8
:nonumber:
From an Argo profile in the heatwave, compute $N^2$ and the mixed-layer depth, then the Richardson number at its base.
::::

::::{solution} course-physics-build-8
:class: dropdown
ρ(z) is the profile's density at depths z (positive down), U(z) the current from a nearby mooring; the mixed layer ends where ρ exceeds its 10 m value by 0.03 kg m⁻³.

```python
# Shapes: N_z levels

# buoyancy frequency N² = (g/ρ₀) ∂ρ/∂z  (z positive down)   [s⁻²]
n_squared = (g / rho_0) * jnp.gradient(rho, z)
# → (N_z,)

# mixed-layer depth: first z where ρ − ρ(10 m) > 0.03; NaN if the profile never crosses it   [m]
below = rho - jnp.interp(10.0, z, rho) > 0.03
mld = jnp.where(jnp.any(below), z[jnp.argmax(below)], jnp.nan)
# → ()

# gradient Richardson number Ri = N² / (∂U/∂z)²   [–]
shear = jnp.gradient(current, z)
richardson = n_squared / jnp.maximum(shear**2, 1.0e-12)
# → (N_z,)
```
::::

(course-physics-ch9)=
### 9 · Shallow water → QG

**Core** · deriving the reduced model by asymptotics in small Ro · stages 4 · Current

{span .gs-co-meta}`cell Flow · L2 · route geo · pass 2 · traditionally geophysical fluid dynamics`

The shallow-water equations are Navier–Stokes for a thin layer under rotation; expanding them in a small Rossby number and keeping the first two orders gives the quasi-geostrophic equation, one scalar equation for potential vorticity that carries the whole mesoscale. This chapter is the course's model of how layer 2 works: an expansion, an ordering, and a reduced model with a known error.

:::{tip} In plain words
Start with a big, complicated set of rules for a thin layer of spinning water. Notice that the spinning wins by a factor of ten, keep only what matters at that ratio, and you get one simple rule that still makes eddies drift and merge.
:::

Builds on
: [7 · Rotation](#course-physics-ch7); [8 · Stratification](#course-physics-ch8)

Law (layer 1)
: shallow water: $D_t\vect{u} + f\hat{\vect{z}}\times\vect{u} = -g\nabla\eta$, $\partial_t h + \nabla\cdot(h\vect{u}) = 0$; potential vorticity $q = (\zeta + f)/h$ is conserved along paths

Limit (layer 2)
: with $Ro = \varepsilon \ll 1$ and $\vect{u} = \vect{u}_0 + \varepsilon\vect{u}_1$: $\partial_t q + J(\psi, q) = 0$ with $q = \nabla^2\psi - \psi/L_d^2 + \beta y$ and the deformation radius $L_d = \sqrt{gH}/f$

Concepts
: the shallow-water equations; potential vorticity; the deformation radius; asymptotic expansion in $Ro$; the QG equation and its streamfunction; what QG cannot do (fronts, $Ro \sim 1$).

(course-physics-maths-asymptotics)=
:::{note} Maths box: asymptotics and perturbation methods
:class: dropdown
Layer 2 of every chapter is an expansion in a small parameter, and this chapter is the first where it is done in full. The Maths for Earth Scientists course does not teach it yet, so the essentials are here.

1. **Make it dimensionless and find $\varepsilon$.** Scale every variable by its typical size (chapter 1); the small parameter is the ratio of two terms, here $\varepsilon = Ro = U/(fL)$, the inertial against the Coriolis term.
2. **Expand.** Write each unknown as a series, $\vect{u} = \vect{u}_0 + \varepsilon\vect{u}_1 + \varepsilon^2\vect{u}_2 + \dots$, substitute, and collect powers of $\varepsilon$: each order is a simpler problem than the whole.
3. **Solve order by order.** At $\mathcal{O}(1)$ shallow water gives geostrophic balance, $f\hat{\vect{z}}\times\vect{u}_0 = -g\nabla\eta_0$, which fixes the flow but not how it evolves; the evolution appears only at $\mathcal{O}(\varepsilon)$, where requiring the next-order problem to have a solution (a solvability condition) gives the QG equation.
4. **Know when it fails.** A regular expansion fails where a small parameter multiplies the highest derivative: thin boundary layers appear, and matched asymptotic expansions join an inner and an outer solution. Slow drift on top of fast oscillation needs multiple scales, with a fast and a slow time treated as separate variables. Both reappear in the Ekman layer and in wave–mean flow interaction (chapters 7 and 10).

A one-line check of the idea: the positive root of $x^2 + \varepsilon x - 1 = 0$ is $x = 1 - \varepsilon/2 + \varepsilon^2/8 + \mathcal{O}(\varepsilon^4)$, and at $\varepsilon = 0.1$ the first three terms give $0.95125$ against the exact $0.95125$ to five figures. Bender and Orszag's *Advanced Mathematical Methods for Scientists and Engineers* is the standard text; Vallis's *Atmospheric and Oceanic Fluid Dynamics* derives QG this way.
:::

Trade-offs
: QG is one scalar equation and runs a thousand times faster than shallow water; it has no gravity waves and no fronts, both of which matter near coasts and at the submesoscale.

Geoscience
: The Mediterranean's deformation radius is about 10 km, small for the ocean: eddies there are smaller than altimeter track gaps, which is why the ocean-surface campaign finds Mediterranean maps too smooth.

ML
: QG is the standard minimum test case for learned ocean emulators and data assimilation in GeoStack, in place of Lorenz models that are too simple.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Spectral solvers on a doubly periodic domain; somax.

In GeoStack
: somax carries both shallow water and QG; the numerical-methods course uses QG as its running example.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [14 · Heat and Diffusion](#course-maths-m14)

Numerical methods
: [14 · Spectral methods](#course-numerical-methods-ch14); [20 · Steppers and stability](#course-numerical-methods-ch20)

Operators
: [7 · Solution operators and propagators](#course-operators-ch7); [11 · Reduced-order operators](#course-operators-ch11)

Scientific ML
: [15 · Hybrid models](#course-scientific-ml-ch15)

Across scales
: QG for mesoscale eddies (10–100 km); shallow water for basin-scale waves; neither for 1 km fronts.
:::

:::{caution} Pitfall
Running QG where the Rossby number is near one and trusting its fronts.
:::

::::{exercise} Build
:label: course-physics-build-9
:nonumber:
Compute the deformation radius across the heatwave region from stratification, and step a QG eddy one day with somax-style spectral inversion.
::::

::::{solution} course-physics-build-9
:class: dropdown
ψ is the streamfunction on an N × N periodic grid with wavenumbers k, l; q′ = q − βy is the potential-vorticity anomaly, periodic, so the planetary part βy enters the tendency as −β ∂ψ/∂x rather than through the inversion; L_d is the deformation radius from the first baroclinic gravity-wave speed c₁ and J the Jacobian.

```python
# Shapes: N × N grid

# deformation radius L_d = c₁ / f   [m]
deformation_radius = c1 / f
# → ()

# invert the anomaly q′ = ∇²ψ − ψ / L_d²  in Fourier space   [m² s⁻¹]
k_sq = kx**2 + ky**2
psi_hat = -jnp.fft.fft2(q_anom) / (k_sq + 1.0 / deformation_radius**2)
psi = jnp.real(jnp.fft.ifft2(psi_hat))
# → (N, N)

# ∂q′/∂t = −J(ψ, q′) − β ∂ψ/∂x, with J(ψ, q′) = ∂ψ/∂x ∂q′/∂y − ∂ψ/∂y ∂q′/∂x   [s⁻²]
dpsi_dy, dpsi_dx = jnp.gradient(psi, dx)
dq_dy, dq_dx = jnp.gradient(q_anom, dx)
jacobian = dpsi_dx * dq_dy - dpsi_dy * dq_dx
tendency = -jacobian - beta * dpsi_dx
# → (N, N)
```
::::

(course-physics-ch10)=
### 10 · Waves

**Core** · gravity, inertia-gravity, Rossby and Kelvin waves · stages 4 · Current

{span .gs-co-meta}`cell Flow · L1–L2 · route both · pass 2 · traditionally waves and oscillations`

Linearise any of the earlier equations about rest and they support waves; the dispersion relation, frequency as a function of wavenumber, says how each kind travels and how fast it carries energy. Surface gravity waves, internal waves, inertia-gravity waves, Rossby waves and Kelvin waves are all one method applied to different restoring forces.

:::{tip} In plain words
Poke a still pond and ripples spread out. The sea has several kinds of ripple, each pushed back by a different force (gravity, layering, spin), and each travels at its own speed.
:::

Builds on
: [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4); [7 · Rotation](#course-physics-ch7); [9 · Shallow water → QG](#course-physics-ch9)

Law (layer 1)
: for small amplitudes, solutions $\propto e^{i(kx + ly - \omega t)}$ satisfy a dispersion relation $\omega(k, l)$: inertia-gravity $\omega^2 = f^2 + gH(k^2 + l^2)$; Rossby $\omega = -\beta k/(k^2 + l^2 + L_d^{-2})$

Limit (layer 2)
: the group velocity $\vect{c}_g = \nabla_{\vect{k}}\omega$ carries energy; for $kL_d \ll 1$ Rossby waves are non-dispersive and travel west at $\beta L_d^2$

Concepts
: linearisation; plane waves; dispersion relations; phase and group velocity; gravity, internal, inertia-gravity, Rossby and Kelvin waves; wave energy and its flux.

Trade-offs
: Linear waves are exact for small amplitudes and miss breaking, steepening and wave–wave interaction.

Geoscience
: Long Rossby waves cross ocean basins westwards in years; Kelvin waves run along the Mediterranean's coasts; internal waves at the base of the heatwave's mixed layer drive some of the mixing that ended it.

ML
: Spectral losses that compare wavenumber spectra catch emulators that get the waves' speeds wrong even when pointwise errors look small.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: FFTs; eigenvalue solvers for vertical modes.

In GeoStack
: somax's linearised operators; the spectral-algorithms chapter of the algorithms course.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [9 · Cyclicity and Climate](#course-maths-m9); [11 · Systems and Vibrations](#course-maths-m11)

Operators
: [4 · Change of basis: transforms](#course-operators-ch4)

Numerical methods
: [19 · Frequency](#course-numerical-methods-ch19)

Algorithms
: [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13)

Across scales
: Surface gravity waves (seconds); internal waves (minutes to hours); Rossby waves (weeks to years).
:::

:::{caution} Pitfall
Reading the phase speed as the speed at which a signal or energy arrives.
:::

::::{exercise} Build
:label: course-physics-build-10
:nonumber:
Plot the dispersion relations of inertia-gravity and Rossby waves for the Mediterranean and find the westward drift of an eddy.
::::

::::{solution} course-physics-build-10
:class: dropdown
k is the zonal wavenumber, H the equivalent depth of the first baroclinic mode, β the northward gradient of f, L_d the deformation radius.

```python
# Shapes: N_k wavenumbers

# inertia-gravity ω = √(f² + g H k²)   [s⁻¹]
omega_ig = jnp.sqrt(f**2 + g * h_equiv * k**2)
# → (N_k,)

# Rossby ω = −β k / (k² + L_d⁻²)   [s⁻¹]
omega_r = -beta * k / (k**2 + 1.0 / deformation_radius**2)
# → (N_k,)

# long-wave westward drift c = −β L_d²   [m s⁻¹]
drift = -beta * deformation_radius**2
# → ()
```
::::

(course-physics-ch11)=
### 11 · Turbulence and closures

*Elective* · mixing written as a constitutive law · stages 3 · Mixed layer

{span .gs-co-meta}`cell Flow · L2 · route geo · pass 2 · traditionally turbulence`

At high Reynolds number the flow is turbulent, and averaging it leaves a flux of the averaged quantity carried by eddies too small to resolve. A closure writes that flux in terms of what is resolved, most often as an eddy diffusivity; the K-profile and mixed-layer schemes that decide when a heatwave ends are closures of this kind.

:::{tip} In plain words
Stirring a cup spreads milk far faster than it would spread by itself. Models cannot follow every swirl, so they pretend the stirring is a much stronger version of the slow spreading, and choose how strong from what they can see.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3); [6 · Navier–Stokes and its switches](#course-physics-ch6); [8 · Stratification](#course-physics-ch8)

Law (layer 1)
: Reynolds averaging $\vect{u} = \bar{\vect{u}} + \vect{u}'$ leaves the turbulent flux $\overline{\vect{u}'\phi'}$ in the mean equation

Limit (layer 2)
: down-gradient closure $\overline{w'\phi'} = -K\partial_z\bar{\phi}$ with $K$ from a mixing length or from the surface fluxes (K-profile); valid when eddies are small compared with the gradient's scale

Concepts
: Reynolds averaging; the closure problem; eddy viscosity and diffusivity; mixing length; the energy cascade and the Kolmogorov spectrum; K-profile parametrisation; entrainment at the base of the mixed layer.

Trade-offs
: A diffusivity is easy to calibrate and wrong wherever transport is counter-gradient or non-local, as in convection.

Geoscience
: The heatwave ended when a mistral event deepened the mixed layer: the entrainment flux at its base, a closure term, carried heat down faster than the surface lost it.

ML
: Learned closures for the subgrid flux are among the most active uses of ML in ocean models; they must respect the template of chapter 3 to conserve.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Single-column models; the GOTM-style K-profile scheme.

In GeoStack
: Closures are operators chapter 10; somax carries simple eddy viscosities.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9); [14 · Heat and Diffusion](#course-maths-m14)

Operators
: [10 · Coarse-graining and closures](#course-operators-ch10)

Scientific ML
: [15 · Hybrid models](#course-scientific-ml-ch15)

Numerical methods
: [9 · Variables, scales and constraints](#course-numerical-methods-ch9)

Across scales
: Centimetre turbulence parametrised in metre-scale columns; 10 km eddies parametrised in 100 km climate models.
:::

:::{caution} Pitfall
Tuning a diffusivity to one season and using it in another with different stratification.
:::

::::{exercise} Build
:label: course-physics-build-11
:nonumber:
Step a single-column temperature profile through a mistral event with a K-profile diffusivity and watch the mixed layer deepen.
::::

::::{solution} course-physics-build-11
:class: dropdown
T(z) is the temperature profile on N_z levels of spacing Δz, with z positive downward; F is the downward turbulent heat flux in kinematic units; K(z) the eddy diffusivity from the friction velocity u_* and the mixed-layer depth h; Q the net surface heat flux, positive into the sea.

```python
# Shapes: N_z levels

# K-profile K(z) = κ u_* z (1 − z/h)²  inside the layer   [m² s⁻¹]
shape = jnp.where(z < h, z * (1.0 - z / h)**2, 0.0)
diffusivity = 0.4 * u_star * shape + 1.0e-5
# → (N_z,)

# downward flux F = −K ∂T/∂z   [K m s⁻¹]
flux = -diffusivity * jnp.gradient(temp, dz)
# → (N_z,)

# ∂T/∂t = −∂F/∂z, with the surface heating Q / (ρ₀ c_p) entering at the top   [K s⁻¹]
flux = flux.at[0].set(q_surface / (rho_0 * c_p))
tendency = -jnp.gradient(flux, dz)
# → (N_z,)
```
::::

(course-physics-part-3)=
## Part III · Thermodynamics and statistical mechanics

The energy and entropy rules for anything with a temperature, and where they come from: averages over enormous numbers of molecules. The material constants every other chapter uses come out of this part.

**TL;DR.** Thermodynamics gives the energy and entropy rules for anything with a temperature. Statistical mechanics explains where they come from: averages over enormous numbers of molecules. Viscosity, conductivity and diffusivity, used everywhere else, come out of this part instead of a table.

**ELI5.** You cannot follow every air molecule, and you do not need to. A billion billion of them bouncing about behave so predictably on average that a few numbers, like temperature and pressure, tell you nearly everything.

(course-physics-ch12)=
### 12 · The laws of thermodynamics

**Core** · the ideal-gas atmosphere and potential temperature · stages 2 · Surface

{span .gs-co-meta}`cell Thermo · L1 · route both · pass 1 · traditionally thermodynamics`

The first law is the conservation template for energy, with heat and work as the two ways in; the second says entropy does not decrease, which decides which way processes run. For the atmosphere and ocean the useful forms are the ideal-gas law, the dry adiabatic lapse rate and potential temperature: the temperature a parcel would have if brought to a reference pressure without exchanging heat.

:::{tip} In plain words
Energy is never made or lost, only moved or changed in form. Heat runs from hot to cold on its own and never the other way. Air rising and expanding cools down, even if nothing takes heat out of it.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3)

Law (layer 1)
: $dU = \delta Q - \delta W$; $dS \geq \delta Q/T$; for an ideal gas $p = \rho R_d T$ and potential temperature $\theta = T(p_0/p)^{R_d/c_p}$

Limit (layer 2)
: adiabatic and hydrostatic motion gives the dry lapse rate $\Gamma_d = g/c_p \approx 9.8$ K km⁻¹; a parcel conserves $\theta$ when $\delta Q = 0$

Concepts
: state variables; work and heat; enthalpy; entropy; the ideal gas; adiabatic processes; potential temperature; heat capacities of air and seawater; the bulk formulae for sensible heat flux.

Trade-offs
: Equilibrium thermodynamics describes states, not rates: how fast heat crosses the air–sea interface needs a transport law (chapter 15, 29).

Geoscience
: Over the heatwave, hot dry air from Africa sat over a warm sea: the sensible heat flux $Q_{sh} = \rho_a c_{pa} C_H U (T_s - T_a)$ became small or reversed because the air was nearly as warm as the water.

ML
: Learned models of the atmosphere that predict $\theta$ rather than $T$ learn a quantity that is conserved along paths, which makes their errors smaller and their rollouts steadier.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: metpy for thermodynamic functions; gsw for seawater.

In GeoStack
: No home yet: the stack uses thermodynamic functions without carrying them.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [6 · Rates of Change](#course-maths-m6)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Earth system chemistry and biology
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3)

Across scales
: A parcel rising a kilometre in minutes; the seasonal heating of the sea over months.
:::

:::{caution} Pitfall
Comparing temperatures at different pressures instead of potential temperatures.
:::

::::{exercise} Build
:label: course-physics-build-12
:nonumber:
Compute the sensible heat flux over the heatwave from ERA5 air and sea temperatures, and the potential temperature of the overlying air.
::::

::::{solution} course-physics-build-12
:class: dropdown
T_s is the sea-surface temperature, T_a the air temperature at 2 m, p the pressure, U the wind speed; C_H the transfer coefficient, ρ_a and c_pa the air's density and heat capacity.

```python
# Shapes: N_t hours

# potential temperature θ = T (p₀ / p)^(R_d/c_p)   [K]
theta = t_air * (1.0e5 / pressure) ** (287.0 / 1004.0)
# → (N_t,)

# sensible heat flux Q_sh = ρ_a c_pa C_H U (T_s − T_a)   [W m⁻²]
q_sh = 1.2 * 1004.0 * 1.2e-3 * wind * (t_sea - t_air)
# → (N_t,)
```
::::

(course-physics-ch13)=
### 13 · Moist thermodynamics

**Core** · lapse rates and Clausius–Clapeyron · stages 2 · Surface

{span .gs-co-meta}`cell Thermo · L2 · route geo · pass 1 · traditionally atmospheric physics`

Water vapour changes everything: its saturation pressure rises by about 7 % per kelvin (Clausius–Clapeyron), it carries latent heat that is released when it condenses, and the latent heat flux is usually the largest way the sea loses heat. The moist lapse rate and the bulk formula for evaporation follow.

:::{tip} In plain words
Warm air can hold much more water than cold air. When sea water evaporates, it takes heat with it; that is how the sea cools itself, and why a humid, still day lets it heat up.
:::

Builds on
: [12 · The laws of thermodynamics](#course-physics-ch12)

Law (layer 1)
: Clausius–Clapeyron: $d\ln e_s/dT = L_v/(R_v T^2)$; latent heat flux $Q_{lh} = \rho_a L_v C_E U (q_s - q_a)$

Limit (layer 2)
: near 300 K, $d\ln e_s/dT \approx 0.06$ K⁻¹: about 6–7 % per kelvin; the moist adiabat $\Gamma_m < \Gamma_d$ when condensation releases heat

Concepts
: vapour pressure and saturation; Clausius–Clapeyron; specific and relative humidity; latent heat; moist adiabats; convective available potential energy; the bulk formula for evaporation.

Trade-offs
: Bulk formulae with fixed coefficients are fast and wrong in very weak winds, which is exactly the heatwave's regime.

Geoscience
: During the heatwave, humid air and weak wind cut the latent heat flux from a typical 100 W m⁻² to a few tens: the sea's main way of cooling itself nearly stopped.

ML
: Emulators of convection trained in today's climate must respect Clausius–Clapeyron to extrapolate to a warmer one.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: metpy; the COARE bulk algorithm.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [6 · Rates of Change](#course-maths-m6)

Earth system chemistry and biology
: [4 · Gases and solutions](#course-chemistry-biology-ch4)

Across scales
: A cumulus cloud in an hour; the evaporation of the basin over a season.
:::

:::{caution} Pitfall
Holding relative humidity and bulk coefficients fixed in light winds, where the flux depends on stability.
:::

::::{exercise} Build
:label: course-physics-build-13
:nonumber:
Compute the latent heat flux of the heatwave from Clausius–Clapeyron and the bulk formula, and its fall as the wind dropped.
::::

::::{solution} course-physics-build-13
:class: dropdown
e_s is the saturation vapour pressure at the sea surface (temperature T_s), q_s and q_a the saturation and air specific humidities, L_v the latent heat, C_E the transfer coefficient.

```python
# Shapes: N_t hours

# e_s(T) = 611 exp((L_v / R_v)(1/273.15 − 1/T))   [Pa]
e_s = 611.0 * jnp.exp((2.5e6 / 461.5) * (1.0 / 273.15 - 1.0 / t_sea))
# → (N_t,)

# q_s = 0.98 · 0.622 e_s / p  (0.98 for salinity)   [kg kg⁻¹]
q_s = 0.98 * 0.622 * e_s / pressure
# → (N_t,)

# Q_lh = ρ_a L_v C_E U (q_s − q_a)   [W m⁻²]
q_lh = 1.2 * 2.5e6 * 1.2e-3 * wind * (q_s - q_air)
# → (N_t,)
```
::::

(course-physics-ch14)=
### 14 · Boltzmann and ensembles

**Core** · partition functions and equipartition

{span .gs-co-meta}`cell Thermo · L1 · route both · pass 2 · traditionally statistical mechanics`

Temperature is a statement about how energy is shared among many states: the probability of a state of energy $E$ is proportional to $e^{-E/k_BT}$. From that one rule come the ideal-gas law, heat capacities, the populations of molecular energy levels that set absorption-line strengths, and the Planck spectrum.

:::{tip} In plain words
Hot things have more energy to share. Most molecules sit in low-energy states and fewer in high ones, in a pattern fixed by the temperature. Knowing the pattern tells you how gases push, store heat and absorb light.
:::

Builds on
: [12 · The laws of thermodynamics](#course-physics-ch12)

Law (layer 1)
: Boltzmann distribution $p_i = e^{-E_i/k_BT}/Z$ with partition function $Z = \sum_i e^{-E_i/k_BT}$; free energy $F = -k_BT\ln Z$

Limit (layer 2)
: for $N \to \infty$ fluctuations shrink like $N^{-1/2}$ and averages become thermodynamic variables; equipartition gives $\frac{1}{2}k_BT$ per quadratic degree of freedom when $k_BT$ exceeds the level spacing

Concepts
: microstates and macrostates; entropy as $k_B\ln\Omega$; the Boltzmann distribution; the partition function; equipartition and where it fails; level populations.

Trade-offs
: The canonical ensemble assumes equilibrium; the upper atmosphere and lasers are where it fails.

Geoscience
: The strength of each methane absorption line at 2.3 µm depends on the population of its lower level, a Boltzmann factor: hot and cold scenes give different line strengths, which a retrieval must account for.

ML
: Energy-based models and the softmax are the Boltzmann distribution with a learned energy.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy for sums over levels; HITRAN partition-function tables.

In GeoStack
: radtrax uses temperature-dependent line strengths through partition functions.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [1 · Probability as a modelling language](#course-scientific-ml-ch1); [6 · Beyond the Gaussian](#course-scientific-ml-ch6)

Earth system chemistry and biology
: [3 · Free energy and chemical potential](#course-chemistry-biology-ch3)

Across scales
: A few molecular levels; $10^{23}$ molecules in a litre of air.
:::

:::{caution} Pitfall
Using a line strength tabulated at 296 K for a scene at 250 K without the Boltzmann correction.
:::

::::{exercise} Build
:label: course-physics-build-14
:nonumber:
Compute the fraction of methane molecules in a rotational level at the temperatures of a cold and a hot scene, and the ratio of the line's strength between them.
::::

::::{solution} course-physics-build-14
:class: dropdown
E_J are the rotational energies of levels J with degeneracies g_J; Z the partition function; T_cold and T_hot two scene temperatures.

```python
# Shapes: N_J levels; two temperatures

# Boltzmann weights g_J exp(−E_J / k_B T)   [–]
temps = jnp.array([250.0, 310.0])
weights = einx.multiply("j, j t -> j t", g_j, jnp.exp(-einx.divide("j, t -> j t", e_j, k_b * temps)))
# → (N_J, 2)

# populations p_J = weights / Z   [–]
populations = weights / jnp.sum(weights, axis=0)
# → (N_J, 2)

# ratio of the line strength at the two temperatures   [–]
ratio = populations[line_level, 1] / populations[line_level, 0]
# → ()
```
::::

(course-physics-ch15)=
### 15 · Transport from kinetics

*Elective* · deriving viscosity, conductivity and diffusivity · stages 2 · Surface

{span .gs-co-meta}`cell Thermo · L2 · route classic · pass 2 · traditionally kinetic theory`

Viscosity, heat conductivity and diffusivity are not three unrelated constants: kinetic theory derives all three from molecules carrying momentum, energy and identity across a gradient over one mean free path. The gradient laws of chapter 3 become consequences, with their coefficients and their ratios (the Prandtl and Schmidt numbers).

:::{tip} In plain words
Molecules zip about and bump into each other. As they wander from a fast or hot region into a slow or cold one, they carry a bit of speed or heat with them. That slow leak is what we call stickiness, conduction and diffusion.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3); [14 · Boltzmann and ensembles](#course-physics-ch14)

Law (layer 1)
: for a dilute gas, $\nu \approx \frac{1}{3}\bar{c}\lambda$, $\kappa \approx \frac{1}{3}\bar{c}\lambda$ and $D \approx \frac{1}{3}\bar{c}\lambda$, with mean speed $\bar{c} = \sqrt{8k_BT/(\pi m)}$ and mean free path $\lambda = k_BT/(\sqrt{2}\pi d^2 p)$

Limit (layer 2)
: the gradient law holds when the Knudsen number $Kn = \lambda/L \ll 1$; the Prandtl number $Pr = \nu/\kappa$ and Schmidt number $Sc = \nu/D$ are near one for gases

Concepts
: mean free path; molecular flux across a gradient; the three gradient laws derived; Prandtl and Schmidt numbers; the Knudsen number and where continuum fails.

Trade-offs
: Dilute-gas theory is good to tens of percent for air and poor for liquids, where a table is better.

Geoscience
: Molecular diffusion controls only the thin skin of the sea surface, a millimetre thick, which is why the skin temperature a radiometer sees differs from the bulk temperature below by a few tenths of a kelvin.

ML
: Learned transport coefficients should keep $Pr$ and $Sc$ in their physical ranges.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; tables for liquids.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [7 · Accumulation and Subsurface](#course-maths-m7)

Earth system chemistry and biology
: [4 · Gases and solutions](#course-chemistry-biology-ch4); [7 · Mass action and rate laws](#course-chemistry-biology-ch7)

Across scales
: Molecular (nm) to the skin layer (mm); above that, turbulence (chapter 11) takes over.
:::

:::{caution} Pitfall
Using molecular diffusivity at scales where turbulent mixing is millions of times larger.
:::

::::{exercise} Build
:label: course-physics-build-15
:nonumber:
Estimate the mean free path and diffusivity of air at sea level, and the thickness of the sea's skin layer.
::::

::::{solution} course-physics-build-15
:class: dropdown
T and p are the air's temperature and pressure, m and d the mass and diameter of an air molecule; the skin-layer thickness is δ = κ / u_* for the water's heat diffusivity κ and friction velocity u_*.

```python
# Shapes: scalars

# mean speed c̄ = √(8 k_B T / (π m))   [m s⁻¹]
mean_speed = jnp.sqrt(8.0 * k_b * temp / (jnp.pi * mass))
# → ()

# mean free path λ = k_B T / (√2 π d² p)   [m]
free_path = k_b * temp / (jnp.sqrt(2.0) * jnp.pi * diameter**2 * pressure)
# → ()

# diffusivity D ≈ c̄ λ / 3   [m² s⁻¹]
diffusivity = mean_speed * free_path / 3.0
# → ()
```
::::

(course-physics-ch16)=
### 16 · Fluctuations

*Elective* · Langevin and Fokker–Planck: noise as physics · stages 3 · Mixed layer

{span .gs-co-meta}`cell Thermo · L2 · route both · pass 2 · traditionally stochastic processes`

Small systems and resolved averages both fluctuate. The Langevin equation adds a random force to a deterministic one; the Fokker–Planck equation follows the probability density instead of one path. The fluctuation–dissipation relation ties the size of the noise to the friction, and it is the physical basis of stochastic parametrisations and of the red spectra of sea-surface temperature.

:::{tip} In plain words
Even calm water jiggles a little, because it is made of molecules. Big systems jiggle too, because of everything too small to see. Adding the right amount of random kicks to a model makes it behave more like the real thing.
:::

Builds on
: [13 · Moist thermodynamics](#course-physics-ch13); [14 · Boltzmann and ensembles](#course-physics-ch14)

Law (layer 1)
: Langevin: $dx = -\gamma x dt + \sigma dW$; Fokker–Planck: $\partial_t p = \partial_x(\gamma x p) + \frac{1}{2}\sigma^2\partial_x^2 p$; stationary variance $\sigma^2/(2\gamma)$

Limit (layer 2)
: when forcing is fast compared with the response time $1/\gamma$, a slowly responding ocean integrates white weather noise into a red spectrum $S(\omega) \propto 1/(\gamma^2 + \omega^2)$

Concepts
: Brownian motion; the Langevin equation; Ornstein–Uhlenbeck processes; the Fokker–Planck equation; fluctuation–dissipation; Hasselmann's stochastic climate model; red noise.

Trade-offs
: Additive noise is easy to calibrate and misses state-dependent variability; multiplicative noise needs care with the stochastic calculus.

Geoscience
: Hasselmann's model treats the mixed layer as an integrator of weather: with a damping time of a few months, it turns daily flux noise into SST anomalies that last a season, the background against which a heatwave is an extreme.

ML
: Diffusion models and score-based generative models are Langevin dynamics run backwards with a learned drift.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: diffrax's SDE solvers.

In GeoStack
: Stochastic stepping is numerical-methods chapter 22.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [15 · Randomness, Hazard and Space](#course-maths-m15)

Numerical methods
: [22 · Stochastic stepping](#course-numerical-methods-ch22)

Scientific ML
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Earth system chemistry and biology
: [23 · Small numbers](#course-chemistry-biology-ch23)

Across scales
: Molecular Brownian motion in microseconds; SST anomalies over seasons.
:::

:::{caution} Pitfall
Calling an anomaly extreme against white-noise statistics when the process is red and persistent.
:::

::::{exercise} Build
:label: course-physics-build-16
:nonumber:
Fit the damping time of an Ornstein–Uhlenbeck model to Mediterranean SST anomalies and ask how unusual the heatwave was under it.
::::

::::{solution} course-physics-build-16
:class: dropdown
x is the daily SST anomaly; γ the damping rate from the lag-one autocorrelation r₁; σ the noise amplitude; the heatwave anomaly is x_hw.

```python
# Shapes: N_t days

# lag-one autocorrelation r₁ = corr(x_t, x_{t+1})   [–]
r1 = jnp.corrcoef(anomaly[:-1], anomaly[1:])[0, 1]
# → ()

# damping γ = −ln r₁ / Δt   [day⁻¹]
gamma = -jnp.log(r1) / 1.0
# → ()

# stationary standard deviation and the heatwave's z-score   [K], [–]
std = jnp.std(anomaly)
z_score = x_heatwave / std
# → ()
```
::::

(course-physics-part-4)=
## Part IV · Electromagnetism and radiation

Maxwell's equations describe light; for geoscience the outputs that matter are the Planck curve, how matter absorbs and scatters light on its way to a satellite, and which window onto the Earth each band opens.

**TL;DR.** Maxwell's equations describe light. The core outputs here are the Planck curve, which says how much a body glows at each wavelength, and the radiative transfer equation, which says how light is absorbed and scattered on its way to a satellite. Each remote-sensing band is a different window onto the same physics.

**ELI5.** Everything glows, even the sea at night; you just need the right eyes. Satellites are those eyes. To read what they see, you have to know how the glow was made and what the air did to it on the way up.

(course-physics-ch17)=
### 17 · Maxwell and Lorentz

**Core** · fields, potentials and the flux of energy · stages 5 · Signal

{span .gs-co-meta}`cell E&M · L1 · route both · pass 2 · traditionally electromagnetism`

Four equations tie electric and magnetic fields to charges and currents, and predict that changing fields travel as waves at the speed of light. The Poynting vector is the energy flux those waves carry: every radiance a satellite measures is a Poynting flux per unit solid angle and wavelength.

:::{tip} In plain words
Electric charges make electric fields; moving charges make magnetic ones; and a wobbling field of either kind makes the other, so the wobble travels off as light.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3)

Law (layer 1)
: $\nabla\cdot\vect{E} = \rho_q/\varepsilon_0$, $\nabla\cdot\vect{B} = 0$, $\nabla\times\vect{E} = -\partial_t\vect{B}$, $\nabla\times\vect{B} = \mu_0\vect{J} + \mu_0\varepsilon_0\partial_t\vect{E}$; force $\vect{F} = q(\vect{E} + \vect{v}\times\vect{B})$

Limit (layer 2)
: in vacuum the fields obey the wave equation with $c = 1/\sqrt{\mu_0\varepsilon_0}$; the Poynting vector $\vect{S} = \vect{E}\times\vect{B}/\mu_0$ is the energy flux; in the quasi-static limit $L \ll \lambda$ circuits replace fields (engineering chapter 12)

Concepts
: the four equations in differential and integral form; charge conservation as their consequence; potentials; the wave equation; polarisation; the Poynting vector and radiance.

Trade-offs
: Full-wave solutions are exact and expensive; for scales much larger than the wavelength, ray optics and radiative transfer replace them (chapter 18, 20).

Geoscience
: Microwave radiometers measure SST through clouds; their polarised channels separate the sea surface's emission from the atmosphere's, because the sea emits differently in its two polarisations.

ML
: Networks that learn from radar must see polarisation and phase, not only intensity, to use what the fields carry.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; FDTD solvers for full-wave problems.

In GeoStack
: No home yet for fields; radiance is radtrax's quantity.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [10 · Forces and Fields](#course-maths-m10)

Physical systems engineering
: [12 · Circuits and power](#course-physical-engineering-ch12); [17 · When lumped fails](#course-physical-engineering-ch17)

Operators
: [2 · Local: differential operators](#course-operators-ch2)

Across scales
: Radio wavelengths of metres to visible light at half a micrometre: one set of equations.
:::

:::{caution} Pitfall
Treating a sensor footprint smaller than a few wavelengths with ray optics.
:::

::::{exercise} Build
:label: course-physics-build-17
:nonumber:
From Maxwell's equations, compute the speed of light and the energy flux of sunlight at the sea surface from its electric-field amplitude.
::::

::::{solution} course-physics-build-17
:class: dropdown
ε₀ and μ₀ are the vacuum permittivity and permeability; E₀ the amplitude of the electric field of sunlight; the mean Poynting flux of a plane wave is ½ c ε₀ E₀².

```python
# Shapes: scalars

# c = 1 / √(μ₀ ε₀)   [m s⁻¹]
speed_of_light = 1.0 / jnp.sqrt(4.0e-7 * jnp.pi * 8.854e-12)
# → ()

# mean Poynting flux ⟨S⟩ = ½ c ε₀ E₀²   [W m⁻²]
flux = 0.5 * speed_of_light * 8.854e-12 * e_amplitude**2
# → ()
```
::::

(course-physics-ch18)=
### 18 · Waves in matter

**Core** · refraction, absorption and the scattering regimes · stages 5 · Signal

{span .gs-co-meta}`cell E&M · L2 · route both · pass 1 · traditionally optics`

In matter, light slows (refraction), is absorbed and is scattered, and a complex refractive index carries all three. How a particle scatters depends on one number, its size relative to the wavelength: much smaller gives Rayleigh scattering and a blue sky, comparable gives Mie scattering and white clouds, much larger gives geometric optics and rainbows.

:::{tip} In plain words
Light bends when it enters water, fades as it goes deeper, and bounces off bits in the way. How it bounces depends on whether the bits are much smaller than the light's wavelength, about the same size, or much bigger.
:::

Builds on
: [17 · Maxwell and Lorentz](#course-physics-ch17)

Law (layer 1)
: complex refractive index $m = n + i\kappa$; Snell $n_1\sin\theta_1 = n_2\sin\theta_2$; absorption coefficient $\beta_a = 4\pi\kappa/\lambda$; Fresnel reflectance at an interface

Limit (layer 2)
: size parameter $x = 2\pi r/\lambda$: $x \ll 1$ Rayleigh, $\sigma_s \propto \lambda^{-4}$; $x \sim 1$ Mie; $x \gg 1$ geometric optics

Concepts
: the complex refractive index; Snell's law and Fresnel equations; absorption length; Rayleigh, Mie and geometric scattering; phase functions; emissivity as one minus reflectance.

Trade-offs
: Mie theory is exact for spheres only; real dust, ice and phytoplankton need approximations or tables.

Geoscience
: Sunlight in the heatwave was absorbed within the top few metres (red light in less than a metre, blue in tens of metres); the sea's infrared emissivity, about 0.99, comes from its Fresnel reflectance.

ML
: Learned retrievals of aerosol and ocean colour must be told the scattering regime, or they confuse size with concentration.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: miepython for Mie scattering; Fresnel formulae.

In GeoStack
: radtrax's optical properties; the sensor-geometry chapter of the geospatial course.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [5 · Waves and Oscillations](#course-maths-m5)

Geospatial foundations
: [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9)

Physical systems engineering
: [13 · Imaging optics](#course-physical-engineering-ch13)

Across scales
: Molecules ($x \ll 1$), aerosols and cloud drops ($x \sim 1$), raindrops and ice crystals ($x \gg 1$).
:::

:::{caution} Pitfall
Applying Rayleigh's $\lambda^{-4}$ law to aerosols comparable in size to the wavelength.
:::

::::{exercise} Build
:label: course-physics-build-18
:nonumber:
Compute the e-folding depth of sunlight in seawater at three wavelengths, and the size parameters of three particles in the Mediterranean air.
::::

::::{solution} course-physics-build-18
:class: dropdown
κ(λ) is the imaginary part of water's refractive index at wavelengths λ; r the radii of a molecule, a dust grain and a cloud drop at λ = 0.55 µm.

```python
# Shapes: three wavelengths; three particles

# absorption coefficient β_a = 4π κ / λ   [m⁻¹]
beta_a = 4.0 * jnp.pi * kappa / wavelength
# → (3,)

# e-folding depth 1 / β_a   [m]
depth = 1.0 / beta_a
# → (3,)

# size parameter x = 2π r / λ   [–]
size_parameter = 2.0 * jnp.pi * radius / 0.55e-6
# → (3,)
```
::::

(course-physics-ch19)=
### 19 · Blackbody radiation

**Core** · Planck, Wien, Stefan–Boltzmann and brightness temperature · stages 1 · Sun, 5 · Signal

{span .gs-co-meta}`cell E&M · L1 · route both · pass 1 · traditionally thermal physics`

A body in equilibrium emits a spectrum fixed by its temperature alone: Planck's law. Its peak moves with temperature (Wien), its integral grows as the fourth power (Stefan–Boltzmann), and inverting it at one wavelength turns a measured radiance into a brightness temperature, which is how every infrared SST product starts.

:::{tip} In plain words
Hot things glow, and the hotter they are, the more they glow and the bluer the glow. The Sun glows white-yellow; the sea glows in infrared, too red to see. Measure the glow and you can read the temperature.
:::

Builds on
: [14 · Boltzmann and ensembles](#course-physics-ch14); [17 · Maxwell and Lorentz](#course-physics-ch17)

Law (layer 1)
: Planck: $B_\lambda(T) = \frac{2hc^2}{\lambda^5}\frac{1}{e^{hc/(\lambda k_BT)} - 1}$; Wien $\lambda_{max}T \approx 2898$ µm K; Stefan–Boltzmann $\int\pi B_\lambda d\lambda = \sigma T^4$

Limit (layer 2)
: for $hc/(\lambda k_BT) \ll 1$ (microwaves), Rayleigh–Jeans $B_\lambda \approx 2ck_BT/\lambda^4$: radiance is linear in temperature; brightness temperature $T_b = B_\lambda^{-1}(L)$

Concepts
: blackbody emission; Planck's law; Wien's law; Stefan–Boltzmann; Rayleigh–Jeans; emissivity and grey bodies; brightness temperature; the solar and terrestrial spectra.

Trade-offs
: A blackbody is an idealisation; real surfaces need an emissivity, and an emissivity error of 0.01 is a temperature error of about 0.6 K at 11 µm.

Geoscience
: The sea at 300 K peaks near 10 µm, where the atmosphere is most transparent; a 1 K warming in the heatwave raised the 11 µm radiance by about 1.5 %.

ML
: Learned SST retrievals that predict brightness temperature first, then invert Planck, keep the physics exact where a network would only approximate it.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A Planck function and its inverse in JAX; differentiable for retrievals.

In GeoStack
: radtrax evaluates Planck as part of its forward model; this is the kb's blackbody-radiation strategy.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [7 · Accumulation and Subsurface](#course-maths-m7)

Operators
: [6 · Nonlinear operators and linearisation](#course-operators-ch6)

Mathematical modelling
: [5 · The sensor is part of the model](#course-modelling-ch5)

Across scales
: The Sun at 5800 K; the sea at 300 K; the cosmic background at 2.7 K.
:::

:::{caution} Pitfall
Reading brightness temperature as the physical temperature of a surface that is not black.
:::

::::{exercise} Build
:label: course-physics-build-19
:nonumber:
Evaluate Planck at 11 µm for the sea before and during the heatwave, invert it back to brightness temperature, and find the radiance change per kelvin.
::::

::::{solution} course-physics-build-19
:class: dropdown
λ = 11 µm; T₀ and T₁ the sea temperature before and during the heatwave; L the radiance; the inverse Planck function returns T_b.

```python
# Shapes: two temperatures

# B_λ(T) = 2 h c² / λ⁵ / (exp(h c / (λ k_B T)) − 1)   [W m⁻² sr⁻¹ m⁻¹]
def planck(temp, wavelength):
    x = h * c / (wavelength * k_b * temp)
    return 2.0 * h * c**2 / wavelength**5 / jnp.expm1(x)

radiance = planck(jnp.array([297.0, 300.0]), 11.0e-6)
# → (2,)

# T_b = (h c / (λ k_B)) / ln(1 + 2 h c² / (λ⁵ L))   [K]
t_b = (h * c / (11.0e-6 * k_b)) / jnp.log1p(2.0 * h * c**2 / (11.0e-6**5 * radiance))
# → (2,)

# sensitivity ∂B/∂T at 300 K, by autodiff   [W m⁻² sr⁻¹ m⁻¹ K⁻¹]
sensitivity = jax.grad(planck)(300.0, 11.0e-6)
# → ()
```
::::

(course-physics-ch20)=
### 20 · Radiative transfer

**Core** · Beer–Lambert, the Schwarzschild equation, optical depth as a switch · stages 1 · Sun, 5 · Signal

{span .gs-co-meta}`cell E&M · L2 · route geo · pass 2 · traditionally atmospheric radiation`

Along a ray, radiance loses to absorption and scattering and gains from emission and scattering into the ray. The radiative transfer equation keeps these books; the optical depth along the path decides which terms matter. Thin paths need only Beer–Lambert; thick ones need emission; scattering media need the full equation.

:::{tip} In plain words
Light travelling through air is like a crowd walking through a market: some people get stopped, some new ones join from the side. Count who leaves and who joins along the way and you know what arrives at the far end.
:::

Builds on
: [18 · Waves in matter](#course-physics-ch18); [19 · Blackbody radiation](#course-physics-ch19)

Law (layer 1)
: $\frac{dL}{ds} = -\beta_e L + \beta_a B(T) + \frac{\beta_s}{4\pi}\int P(\Omega',\Omega)L(\Omega')d\Omega'$, with extinction $\beta_e = \beta_a + \beta_s$

Limit (layer 2)
: optical depth $\tau = \int\beta_e ds$: $\tau \ll 1$ and no emission gives Beer–Lambert $L = L_0 e^{-\tau}$; no scattering gives Schwarzschild $L = L_0e^{-\tau} + \int B e^{-(\tau - \tau')}d\tau'$

Concepts
: radiance and its invariance; extinction, absorption and scattering coefficients; optical depth; Beer–Lambert; Schwarzschild's equation; single and multiple scattering; weighting functions.

Trade-offs
: Each term kept costs: Beer–Lambert is a product, Schwarzschild an integral, multiple scattering a solve over directions.

Geoscience
: At 11 µm the clear Mediterranean atmosphere has $\tau \approx 0.3$, mostly water vapour: the satellite sees the sea's emission dimmed by about a quarter, plus the atmosphere's own emission. Split-window SST algorithms correct for exactly this. The Permian methane plume is a Beer–Lambert problem at 2.3 µm.

ML
: Learned emulators of radiative transfer are among the most used ML components of weather and climate models; they must respect energy conservation in each band.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: radtrax; LibRadtran for reference.

In GeoStack
: radtrax carries Beer–Lambert and Schwarzschild for SWIR and thermal infrared; this is the kb's radiative-transfer strategy.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [7 · Accumulation and Subsurface](#course-maths-m7); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [3 · Non-local: integral operators](#course-operators-ch3); [7 · Solution operators and propagators](#course-operators-ch7)

Mathematical modelling
: [5 · The sensor is part of the model](#course-modelling-ch5)

Earth system chemistry and biology
: [12 · Photochemistry](#course-chemistry-biology-ch12)

Across scales
: A single plume pixel; the whole atmospheric column; the planet's energy balance (chapter 28).
:::

:::{caution} Pitfall
Using Beer–Lambert in a band where the atmosphere emits as much as it absorbs.
:::

::::{exercise} Build
:label: course-physics-build-20
:nonumber:
Compute the radiance a satellite sees at 11 µm over the heatwave through a water-vapour layer, and how much of it came from the sea.
::::

::::{solution} course-physics-build-20
:class: dropdown
T_s is the SST and T_a the atmosphere's effective temperature, τ its optical depth at 11 µm, ε_s the sea's emissivity; planck as in chapter 19.

```python
# Shapes: N_t overpasses

# transmittance t = e^(−τ)   [–]
transmittance = jnp.exp(-tau)
# → (N_t,)

# surface term ε_s B(T_s) t   [W m⁻² sr⁻¹ m⁻¹]
surface = 0.99 * planck(t_sea, 11.0e-6) * transmittance
# → (N_t,)

# atmospheric emission B(T_a)(1 − t), one isothermal layer   [W m⁻² sr⁻¹ m⁻¹]
atmosphere = planck(t_atm, 11.0e-6) * (1.0 - transmittance)
# → (N_t,)

# what reaches the satellite, and the sea's share   [W m⁻² sr⁻¹ m⁻¹], [–]
toa = surface + atmosphere
share = surface / toa
# → (N_t,)
```
::::

(course-physics-ch21)=
### 21 · What each band sees

**Core** · visible, SWIR, thermal infrared, microwave and radar · stages 5 · Signal

{span .gs-co-meta}`cell E&M · L2 · route geo · pass 1 · traditionally remote-sensing physics`

Each band is a window chosen for what the atmosphere lets through and what the surface does there: visible light shows reflectance and ocean colour, SWIR shows absorption by methane and water, thermal infrared shows skin temperature in clear skies, microwaves show temperature and salinity through clouds, and radar shows roughness and height. Choosing the band is choosing the physics.

:::{tip} In plain words
Different satellite cameras see different colours of light, and each colour tells you something else: what colour the sea is, how warm it is, whether gas is in the air, or how rough the waves are.
:::

Builds on
: [18 · Waves in matter](#course-physics-ch18); [19 · Blackbody radiation](#course-physics-ch19); [20 · Radiative transfer](#course-physics-ch20)

Law (layer 1)
: the observed radiance in a band is the radiative transfer equation weighted by the sensor's spectral response $\int R(\lambda)L(\lambda)d\lambda$

Limit (layer 2)
: a band is a window where $\tau \ll 1$ for the atmosphere and the surface signal is large; microwave $T_b = \varepsilon T_s$ (Rayleigh–Jeans); infrared needs an atmospheric correction; radar measures a backscatter coefficient $\sigma^0$

Concepts
: atmospheric windows; reflectance and emission bands; skin and bulk SST; microwave emissivity and salinity; radar backscatter and altimetry; spectral response functions; what clouds hide in each band.

Trade-offs
: Infrared SST is sharp (1 km) and blind under clouds; microwave sees through clouds at 25–50 km; altimetry sees height but only along tracks.

Geoscience
: The heatwave was mapped by blending infrared SST (sharp, gappy under clouds), microwave SST (coarse, complete) and altimetry (currents along tracks): the blend is the L4 product the ocean-surface campaign builds.

ML
: Multi-sensor fusion networks must be told which band saw what; a missing infrared pixel under cloud is not a cold pixel.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Spectral response functions from the sensor's documentation; GHRSST products.

In GeoStack
: The ocean-surface campaign's sensors; the data-levels lens for the L1 to L4 path.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [9 · Cyclicity and Climate](#course-maths-m9)

Geospatial foundations
: [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9)

Algorithms
: [14 · Collocation and resampling across geometries](#course-algorithms-ch14)

Across scales
: Radar at 10 m; infrared at 1 km; microwave at 25–50 km; altimetry along tracks 100 km apart.
:::

:::{caution} Pitfall
Comparing skin SST from infrared with bulk SST from buoys without the skin correction.
:::

::::{exercise} Build
:label: course-physics-build-21
:nonumber:
Tabulate, for each band, what it measures of the heatwave, its resolution and what blocks it, then pick the bands for a daily cloud-free map.
::::

::::{solution} course-physics-build-21
:class: dropdown
A table of bands with their centre wavelength, measured quantity, resolution and blocker; the choice is the set of bands that together cover every day.

```python
# Shapes: five bands

# what each band sees of the heatwave
bands = {
    "band": ["visible", "SWIR", "thermal IR", "microwave", "radar altimeter"],
    "centre": ["0.55 µm", "2.3 µm", "11 µm", "6.9 GHz", "13.6 GHz"],
    "measures": ["ocean colour", "methane, water", "skin SST", "bulk SST", "sea level η"],
    "resolution [km]": [0.3, 0.06, 1.0, 50.0, 7.0],
    "blocked by": ["clouds", "clouds", "clouds", "rain", "nothing, but tracks"],
}
# → 5 rows
```
::::

(course-physics-part-5)=
## Part V · Quantum physics and matter

Molecules absorb only at energies quantum mechanics allows. Those lines are fingerprints, and the same physics of energy bands explains how the detector that sees them works.

**TL;DR.** Molecules can only absorb light at specific energies, set by quantum mechanics. Those absorption lines are fingerprints: methane's SWIR lines are how a satellite tells methane from everything else. The same band-gap physics explains how the detector that sees them works.

**ELI5.** Each gas has its own barcode of colours it swallows. Read which colours are missing from sunlight and you know which gas was in the way, and how much.

(course-physics-ch22)=
### 22 · Quantum basics

**Core** · states, operators and energy levels

{span .gs-co-meta}`cell Quantum · L1 · route both · pass 2 · traditionally quantum mechanics`

At molecular scales, a system has only certain allowed energies: the eigenvalues of its Hamiltonian. Light is absorbed only when a photon's energy matches the gap between two of them. The harmonic oscillator and the rigid rotor, two textbook systems, are already enough to explain the vibration–rotation bands of greenhouse gases.

:::{tip} In plain words
Tiny things can only have certain amounts of energy, like the rungs of a ladder. They can jump between rungs only by taking in or giving out exactly the right-sized bit of light.
:::

Builds on
: [14 · Boltzmann and ensembles](#course-physics-ch14)

Law (layer 1)
: $i\hbar\partial_t\psi = \hat{H}\psi$; stationary states $\hat{H}\psi_n = E_n\psi_n$; a photon of frequency $\nu$ is absorbed if $h\nu = E_m - E_n$

Limit (layer 2)
: harmonic oscillator $E_v = h\nu_0(v + \frac{1}{2})$; rigid rotor $E_J = hcB J(J+1)$; selection rules $\Delta v = \pm 1$, $\Delta J = \pm 1$ give the band structure

Concepts
: wavefunctions and states; operators and observables; the Schrödinger equation; eigenvalue problems; the harmonic oscillator; the rigid rotor; selection rules; transition dipoles.

Trade-offs
: Exact quantum chemistry is possible only for small molecules; anything larger relies on measured line lists (chapter 23).

Geoscience
: Methane's 2.3 µm band is a combination of vibrations; its rotational fine structure (lines about 10 cm⁻¹ apart) is what a hyperspectral imager resolves.

ML
: The eigenvalue problem $\hat{H}\psi = E\psi$ is the same object as the modes in chapters 4 and 10 and the poles in the engineering course; learned operators inherit it.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Eigen-solvers on a grid for the 1D Schrödinger equation.

In GeoStack
: No home yet: line lists enter through radtrax.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [11 · Systems and Vibrations](#course-maths-m11)

Operators
: [1 · Linear structure](#course-operators-ch1)

Scientific ML
: [5 · One Gaussian, four forms](#course-scientific-ml-ch5)

Across scales
: Electronic transitions (UV), vibrations (infrared), rotations (microwave).
:::

:::{caution} Pitfall
Expecting a line where the selection rules forbid it, or missing a weak overtone that a long path makes visible.
:::

::::{exercise} Build
:label: course-physics-build-22
:nonumber:
Solve the 1D Schrödinger equation for a vibrating bond on a grid and read off its first transition wavelength.
::::

::::{solution} course-physics-build-22
:class: dropdown
A bond of reduced mass m and force constant k on N grid points of spacing Δx; the Hamiltonian is kinetic plus potential, discretised by finite differences; eigenvalues are the energy levels.

```python
# Shapes: N grid points

# Ĥ = −(ħ²/2m) ∂²/∂x² + ½ k x²   [J]
hbar = h / (2.0 * jnp.pi)
laplacian = (jnp.diag(jnp.ones(n - 1), 1) - 2.0 * jnp.eye(n) + jnp.diag(jnp.ones(n - 1), -1)) / dx**2
hamiltonian = -(hbar**2 / (2.0 * mass)) * laplacian + jnp.diag(0.5 * k * x**2)
# → (N, N)

# energy levels E_n   [J]
energies = jnp.linalg.eigvalsh(hamiltonian)
# → (N,)

# first transition wavelength λ = h c / (E₁ − E₀)   [m]
wavelength = h * c / (energies[1] - energies[0])
# → ()
```
::::

(course-physics-ch23)=
### 23 · Molecular spectroscopy

**Core** · vibration–rotation lines, line shapes and methane's SWIR bands · stages 5 · Signal

{span .gs-co-meta}`cell Quantum · L2 · route geo · pass 2 · traditionally molecular physics`

A line list (position, strength, lower-state energy, width) and a line shape are all a radiative transfer model needs from quantum mechanics. Lines are broadened by motion (Doppler) and by collisions (pressure), and the Voigt profile combines the two; at the surface, pressure wins, high in the atmosphere, Doppler does. This is the methane fingerprint the Permian plume casts.

:::{tip} In plain words
Each gas swallows light at its own exact colours. In real air those colours are smeared a little, by the molecules' jiggling and by their bumping into each other, and how much they are smeared depends on the pressure and temperature.
:::

Builds on
: [14 · Boltzmann and ensembles](#course-physics-ch14); [20 · Radiative transfer](#course-physics-ch20); [22 · Quantum basics](#course-physics-ch22)

Law (layer 1)
: absorption cross-section $\sigma(\nu) = \sum_i S_i(T) f(\nu - \nu_i; \gamma_D, \gamma_L)$, with line strength $S_i(T)$ from Boltzmann populations (chapter 14)

Limit (layer 2)
: Doppler width $\gamma_D = (\nu_i/c)\sqrt{2k_BT\ln 2/m}$; Lorentz width $\gamma_L = \gamma_0(p/p_0)(T_0/T)^n$; for $\gamma_L \gg \gamma_D$ (lower atmosphere) the Lorentz profile is enough

Concepts
: line positions and strengths; HITRAN; temperature dependence of strengths; Doppler, Lorentz and Voigt profiles; band structure; absorption cross-sections; the 2.3 µm methane band.

Trade-offs
: Line-by-line is exact and slow; band models and cross-section tables are fast and lose accuracy at band edges.

Geoscience
: Methane's 2.3 µm lines in the Permian plume are pressure-broadened to about 0.07 cm⁻¹ at the surface; an imager with 10 nm bands sees the band's integrated depth, not single lines.

ML
: Learned retrievals of methane must see the band's shape, not one channel, to tell methane from albedo changes.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: HITRAN via hapi; radtrax's cross-sections.

In GeoStack
: radtrax carries line-by-line and cross-section methane absorption; this is the kb's molecular-spectroscopy strategy.

Maths for Earth Scientists
: [5 · Waves and Oscillations](#course-maths-m5); [7 · Accumulation and Subsurface](#course-maths-m7)

Operators
: [3 · Non-local: integral operators](#course-operators-ch3)

Algorithms
: [13 · Spectral algorithms: matching, unmixing and continuum removal](#course-algorithms-ch13)

Mathematical modelling
: [5 · The sensor is part of the model](#course-modelling-ch5)

Across scales
: A single line (10⁻² cm⁻¹); a band (100 cm⁻¹); a sensor channel (10 nm).
:::

:::{caution} Pitfall
Using a cross-section computed at surface pressure for the upper atmosphere.
:::

::::{exercise} Build
:label: course-physics-build-23
:nonumber:
Compute the Doppler and Lorentz widths of a methane line at the surface and at 10 km, and the Lorentz profile at the surface.
::::

::::{solution} course-physics-build-23
:class: dropdown
ν_i is the line centre in wavenumber, m the methane molecule's mass, γ₀ the reference Lorentz half-width at p₀ = 1 atm, n its temperature exponent; two levels (surface, 10 km).

```python
# Shapes: two levels; N_ν wavenumbers

# Doppler half-width γ_D = (ν_i / c) √(2 k_B T ln 2 / m)   [cm⁻¹]
gamma_d = (nu_i / c) * jnp.sqrt(2.0 * k_b * temp * jnp.log(2.0) / m_ch4)
# → (2,)

# Lorentz half-width γ_L = γ₀ (p/p₀)(296/T)ⁿ   [cm⁻¹]
gamma_l = gamma_0 * (pressure / 101325.0) * (296.0 / temp) ** n_exp
# → (2,)

# Lorentz profile at the surface f(ν) = (γ_L/π) / ((ν − ν_i)² + γ_L²)   [cm]
profile = (gamma_l[0] / jnp.pi) / ((nu - nu_i) ** 2 + gamma_l[0] ** 2)
# → (N_ν,)
```
::::

(course-physics-ch24)=
### 24 · Electrons in solids

*Elective* · Fermi–Dirac statistics, band gaps and how a detector converts photons · stages 5 · Signal

{span .gs-co-meta}`cell Quantum · L2 · route classic · pass 2 · traditionally solid-state physics`

In a crystal, electron energies form bands separated by gaps; a photon with more energy than the gap lifts an electron into the conduction band, and that is what a detector counts. The gap sets the longest wavelength a material can see; temperature, through Fermi–Dirac statistics, sets the dark current that the detector must be cooled to suppress.

:::{tip} In plain words
In a solid, electrons sit on shelves with gaps between them. Light with enough energy can knock an electron up to the next shelf, and a camera counts those knocks. Heat can knock them up too, which is why infrared cameras are kept cold.
:::

Builds on
: [14 · Boltzmann and ensembles](#course-physics-ch14); [22 · Quantum basics](#course-physics-ch22)

Law (layer 1)
: Fermi–Dirac occupancy $f(E) = 1/(e^{(E - \mu)/k_BT} + 1)$; a photon is absorbed if $h\nu > E_g$

Limit (layer 2)
: cutoff wavelength $\lambda_c = hc/E_g$; thermally excited carriers $\propto e^{-E_g/(2k_BT)}$, so cooling reduces dark current exponentially

Concepts
: bands and gaps; Fermi–Dirac statistics; intrinsic carriers; photodiodes; cutoff wavelength; dark current and its temperature dependence; InGaAs and HgCdTe.

Trade-offs
: A smaller gap sees longer wavelengths and has more dark current; every infrared detector is a trade between the two, which engineering chapters 15 and 19 size.

Geoscience
: Seeing methane at 2.3 µm needs a gap below 0.54 eV: extended InGaAs or HgCdTe, cooled to keep thermal electrons below the signal.

ML
: Detector noise models (shot, dark, read) belong in the likelihood of any learned retrieval.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; manufacturers' detector data.

In GeoStack
: No home yet: detectors enter as noise models.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physical systems engineering
: [15 · Detectors and noise](#course-physical-engineering-ch15); [19 · Semiconductors for sensing](#course-physical-engineering-ch19)

Across scales
: An electron in a crystal; a pixel of 30 µm; a focal plane of a million pixels.
:::

:::{caution} Pitfall
Choosing a detector by cutoff alone and ignoring the cooling it needs.
:::

::::{exercise} Build
:label: course-physics-build-24
:nonumber:
Find the cutoff wavelength of two detector materials and how much cooling from 300 K to 200 K cuts the dark current of the one that sees 2.3 µm.
::::

::::{solution} course-physics-build-24
:class: dropdown
E_g are the band gaps of InGaAs (standard) and extended InGaAs in eV; the dark current scales as exp(−E_g / (2 k_B T)).

```python
# Shapes: two materials; two temperatures

# cutoff λ_c = h c / E_g   [µm]
e_gap = jnp.array([0.75, 0.50]) * 1.602e-19
cutoff = h * c / e_gap * 1.0e6
# → (2,)

# dark-current ratio exp(−E_g/2k_B (1/T₁ − 1/T₀))   [–]
ratio = jnp.exp(-e_gap[1] / (2.0 * k_b) * (1.0 / 200.0 - 1.0 / 300.0))
# → ()
```
::::

(course-physics-part-6)=
## Part VI · Relativity, gravity and the nucleus

The edges of the course, each kept for a concrete geoscience payoff: clocks in orbit, the shape of gravity, and the slow decay that dates rocks and heats the Earth.

**TL;DR.** These are the edges of the course, each kept for a concrete geo payoff. Relativity keeps GNSS positioning accurate to metres. Gravity measured from orbit weighs ice sheets and groundwater. Nuclear decay dates rocks and heats the Earth from inside.

**ELI5.** Your phone's map works only because its clocks are corrected for Einstein. The planet's insides stay warm partly because rocks are very slowly falling apart. These are strange ideas with very practical uses.

(course-physics-ch25)=
### 25 · Relativity in orbit

*Elective* · special and general relativistic clock corrections in GNSS

{span .gs-co-meta}`cell Mech · L2 · route both · pass 1 · traditionally relativity`

A GNSS satellite's clock runs slow because it moves (special relativity) and fast because it sits higher in the Earth's gravity (general relativity); the net is about 38 microseconds a day fast, which uncorrected would move a position by kilometres within a day. Both effects are first-order expansions in small numbers, the course's layer 2 applied to spacetime.

:::{tip} In plain words
Clocks that move fast tick slowly, and clocks high above the Earth tick quickly. Satellite navigation needs clocks good to billionths of a second, so both effects must be fixed or your map drifts by kilometres a day.
:::

Builds on
: [0 · Question first](#course-physics-ch0); [4 · Rigid bodies, oscillators, Lagrange and Hamilton](#course-physics-ch4)

Law (layer 1)
: special relativity: proper time $d\tau = dt\sqrt{1 - v^2/c^2}$; weak-field general relativity: $d\tau = dt(1 + \Phi/c^2)$ for gravitational potential $\Phi$

Limit (layer 2)
: for $v/c \ll 1$ and $|\Phi|/c^2 \ll 1$, the rate offset is $\delta\tau/\tau \approx -v^2/(2c^2) + (\Phi_{sat} - \Phi_{ground})/c^2$

Concepts
: time dilation; the weak-field limit of general relativity; gravitational redshift; the GNSS clock correction; the Sagnac effect.

Trade-offs
: First-order corrections are enough for metres; centimetre geodesy needs the next order and the Earth's oblateness.

Geoscience
: Every Argo float's position, every drifter track of the heatwave and every altimeter orbit relies on these corrections.

ML
: None directly; position errors enter learned models as label noise.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper.

In GeoStack
: Time scales are geospatial chapter 12.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [6 · Rates of Change](#course-maths-m6)

Geospatial foundations
: [12 · Time scales: UTC, TAI, GPS time and leap seconds](#course-geospatial-ch12); [16 · Accuracy and uncertainty of position](#course-geospatial-ch16)

Across scales
: Nanoseconds per orbit; kilometres per day uncorrected.
:::

:::{caution} Pitfall
Correcting only the velocity term and getting the sign of the net offset wrong.
:::

::::{exercise} Build
:label: course-physics-build-25
:nonumber:
Compute the daily clock offset of a GPS satellite from its speed and altitude, and the position error it would cause.
::::

::::{solution} course-physics-build-25
:class: dropdown
r_sat is the satellite's orbital radius, R_E the Earth's radius, GM the Earth's gravitational parameter; v = √(GM / r_sat).

```python
# Shapes: scalars

# orbital speed v = √(GM / r)   [m s⁻¹]
gm = 3.986e14
speed = jnp.sqrt(gm / r_sat)
# → ()

# rate offset δ = −v²/(2c²) + (GM/R_E − GM/r_sat)/c²   [–]
offset = -speed**2 / (2.0 * c**2) + (gm / 6.371e6 - gm / r_sat) / c**2
# → ()

# per day, and as a ranging error   [µs], [km]
per_day = offset * 86400.0 * 1.0e6
range_error = offset * 86400.0 * c / 1.0e3
# → ()
```
::::

(course-physics-ch26)=
### 26 · Gravity and the geoid

*Elective* · gravimetry from GRACE

{span .gs-co-meta}`cell Mech · L1–L2 · route geo · pass 2 · traditionally geodesy`

Gravity is not uniform: the geoid, the surface of constant potential the sea would follow at rest, departs from the ellipsoid by up to a hundred metres. Changes in gravity over time weigh moving water, ice and rock; GRACE measured them by tracking the distance between two satellites to micrometres. Sea level as altimetry sees it is the sea surface above this geoid.

:::{tip} In plain words
Gravity is a bit stronger where there is more mass under you. Measure it carefully from space, month after month, and you can weigh how much ice melted or how much water an aquifer lost.
:::

Builds on
: [3 · The conservation template](#course-physics-ch3); [25 · Relativity in orbit](#course-physics-ch25)

Law (layer 1)
: $\nabla^2\Phi = 4\pi G\rho$ (Poisson); outside the Earth $\Phi$ expands in spherical harmonics $\Phi = \frac{GM}{r}\sum_{l,m}(R/r)^l(C_{lm}\cos m\lambda + S_{lm}\sin m\lambda)P_{lm}(\sin\varphi)$

Limit (layer 2)
: a thin layer of changing mass gives a surface density $\Delta\sigma$ from the change in coefficients; resolution is limited to degree $l_{max}$, a half-wavelength of $\pi R/l_{max}$

Concepts
: the gravitational potential; Poisson's equation; the geoid and the ellipsoid; spherical harmonics; time-variable gravity; equivalent water height; dynamic topography.

Trade-offs
: Satellite gravity sees mass everywhere, including under ice and clouds, at a few hundred kilometres' resolution.

Geoscience
: Altimetry measures sea level above the ellipsoid; subtracting the geoid gives the dynamic topography that geostrophy (chapter 7) turns into currents.

ML
: Downscaling GRACE to river basins with learned models is common, and must conserve the total mass GRACE sees.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pyshtools for spherical harmonics.

In GeoStack
: The geoid is geospatial chapters 1 and 2.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [9 · Cyclicity and Climate](#course-maths-m9); [14 · Heat and Diffusion](#course-maths-m14)

Geospatial foundations
: [1 · The Earth's shape: sphere, ellipsoid, geoid](#course-geospatial-ch1); [2 · Heights: ellipsoidal, orthometric and DEMs](#course-geospatial-ch2)

Numerical methods
: [14 · Spectral methods](#course-numerical-methods-ch14)

Across scales
: Degree 60 (about 300 km) for GRACE; the geoid's long wavelengths dominate.
:::

:::{caution} Pitfall
Subtracting a geoid with a different tide system or reference ellipsoid from the altimetry.
:::

::::{exercise} Build
:label: course-physics-build-26
:nonumber:
Compute the dynamic topography of the western Mediterranean from altimetry and a geoid, and its geostrophic current.
::::

::::{solution} course-physics-build-26
:class: dropdown
h_alt is the sea-surface height above the ellipsoid from altimetry and N the geoid height on the same grid; the dynamic topography is η = h_alt − N.

```python
# Shapes: N_y × N_x grid

# dynamic topography η = h_alt − N   [m]
eta = h_alt - geoid
# → (N_y, N_x)

# geostrophic speed |u_g| = (g/f) |∇η|   [m s⁻¹]
deta_dy, deta_dx = jnp.gradient(eta, dy, dx)
speed = (g / jnp.abs(f)) * jnp.hypot(deta_dx, deta_dy)
# → (N_y, N_x)
```
::::

(course-physics-ch27)=
### 27 · The nucleus

*Elective* · strong and weak forces; decay, dating, radiogenic heat and radon

{span .gs-co-meta}`cell Quantum · L1–L2 · route both · pass 1 · traditionally nuclear physics`

The strong force holds nuclei together and the weak force lets some of them change, at a rate fixed for each isotope. Exponential decay gives clocks (radiocarbon, uranium–lead), heat (the radiogenic part of the Earth's heat flow) and tracers (radon in air, tritium and caesium in the ocean).

:::{tip} In plain words
Some atoms are slowly falling apart at a steady rate, like a very regular hourglass. Count how much is left and you know how old something is; the falling apart also gives off heat that keeps the Earth warm inside.
:::

Builds on
: [22 · Quantum basics](#course-physics-ch22)

Law (layer 1)
: decay $dN/dt = -\lambda N$, so $N = N_0e^{-\lambda t}$ with half-life $t_{1/2} = \ln 2/\lambda$; radiogenic heat $H = \sum_i \rho c_i h_i$

Limit (layer 2)
: for $t \ll t_{1/2}$ an isotope is a constant source; for $t \gg t_{1/2}$ it is gone; the useful clock for an age $t$ is an isotope with $t_{1/2}$ within a factor of ten of it

Concepts
: nuclear binding; the strong and weak interactions in one paragraph each; alpha, beta and gamma decay; exponential decay; decay chains and secular equilibrium; radiometric dating; radiogenic heat; tracers.

Trade-offs
: A short half-life gives precise young ages and nothing old; a long one dates old rocks and blurs recent events.

Geoscience
: Radon emanating from soil is a tracer of vertical mixing in the boundary layer; bomb tritium and caesium traced the ventilation of Mediterranean deep water.

ML
: Age models from radiometric dates are uncertain inputs to learned palaeoclimate reconstructions.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; decay constants from nuclear data tables.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [3 · Modeling Earth's Scales](#course-maths-m3); [13 · Dynamic Processes](#course-maths-m13)

Earth system chemistry and biology
: [25 · Isotopes](#course-chemistry-biology-ch25)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: Radon (days); radiocarbon (millennia); uranium (billions of years).
:::

:::{caution} Pitfall
Using an isotope outside the range its half-life can resolve.
:::

::::{exercise} Build
:label: course-physics-build-27
:nonumber:
Date a sample from its remaining radiocarbon fraction, and find the radiogenic heat of a granite.
::::

::::{solution} course-physics-build-27
:class: dropdown
F is the fraction of ¹⁴C remaining, t_half = 5730 years; c_U, c_Th and c_K are the granite's uranium, thorium and potassium concentrations and h_i their heat per kilogram.

```python
# Shapes: scalars; three isotopes

# age t = −(t½ / ln 2) ln F   [yr]
age = -(5730.0 / jnp.log(2.0)) * jnp.log(fraction)
# → ()

# radiogenic heat H = ρ Σ cᵢ hᵢ   [W m⁻³]
heat = 2700.0 * jnp.sum(concentrations * heat_per_kg)
# → ()
```
::::

(course-physics-part-7)=
## Part VII · Coupled systems

Where the abstractions meet: radiation heats the surface, the fluid carries the heat away, thermodynamics sets how much moisture is involved. Failures happen at the seams.

**TL;DR.** Real problems sit where the abstractions meet: radiation heats the surface, the fluid carries the heat away, thermodynamics sets how much moisture is involved. This part assembles the earlier parts into energy budgets, and shows that failures usually happen at the seams between them.

**ELI5.** Each part so far taught one instrument. This part is the orchestra, and most wrong notes come from two instruments that were not listening to each other.

(course-physics-ch28)=
### 28 · Earth's energy balance

**Core** · radiative–convective equilibrium · stages 1 · Sun, 6 · Budget

{span .gs-co-meta}`cell Coupled · L1–L2 · route both · pass 1 · traditionally climate physics`

The planet absorbs sunlight and emits infrared; its temperature is whatever makes the two balance. One layer of atmosphere that absorbs infrared explains the greenhouse effect; letting convection set the lapse rate where radiation alone would make it unstable gives radiative–convective equilibrium, the simplest climate model that gets the surface temperature roughly right.

:::{tip} In plain words
The Earth warms until it glows away as much energy as it takes in from the Sun. A blanket of air that traps some of the glow means it has to be warmer to get rid of the same amount.
:::

Builds on
: [13 · Moist thermodynamics](#course-physics-ch13); [19 · Blackbody radiation](#course-physics-ch19); [20 · Radiative transfer](#course-physics-ch20)

Law (layer 1)
: global balance $(1 - \alpha)S_0/4 = \varepsilon\sigma T_e^4$; one absorbing layer gives $T_s = 2^{1/4}T_e$; convection limits the lapse rate to $\Gamma_m$

Limit (layer 2)
: a small forcing $\Delta F$ gives $\Delta T = \Delta F/\lambda_f$ with feedback parameter $\lambda_f$ (W m⁻² K⁻¹); the Planck response alone is $4\sigma T_e^3 \approx 3.8$ W m⁻² K⁻¹

Concepts
: the solar constant and albedo; effective temperature; the one-layer greenhouse; radiative–convective equilibrium; forcing and feedback; the Planck response; energy-balance models.

Trade-offs
: A one-number model is transparent and says nothing about where on Earth the heat goes.

Geoscience
: The heatwave sat in a warming Mediterranean: the basin's long-term warming is the background against which the event's 3–5 K anomaly was measured.

ML
: Learned climate emulators are checked first against energy balance: a model that does not close the top-of-atmosphere budget drifts.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A few lines of JAX; CERES fluxes.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [1 · The Physics of Planetary Conditions](#course-maths-m1); [13 · Dynamic Processes](#course-maths-m13)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Earth system chemistry and biology
: [24 · Global cycles](#course-chemistry-biology-ch24)

Across scales
: The global mean; a latitude band; one basin.
:::

:::{caution} Pitfall
Using the effective radiating temperature as the surface temperature.
:::

::::{exercise} Build
:label: course-physics-build-28
:nonumber:
Compute Earth's effective and one-layer surface temperatures, then the effective and surface warming from a 4 W m⁻² forcing with Planck feedback only.
::::

::::{solution} course-physics-build-28
:class: dropdown
S₀ is the solar constant, α the planetary albedo, ΔF a forcing; T_e the effective temperature and λ_P the Planck feedback. The forcing changes T_e; in the one-layer model the surface follows as T_s = 2^(1/4) T_e, so its change carries the same factor.

```python
# Shapes: scalars

# effective temperature T_e = ((1 − α) S₀ / (4σ))^(1/4)   [K]
t_e = ((1.0 - 0.3) * 1361.0 / (4.0 * sigma_sb)) ** 0.25
# → ()

# one-layer greenhouse T_s = 2^(1/4) T_e   [K]
t_s = 2.0**0.25 * t_e
# → ()

# Planck response λ_P = 4σT_e³; effective-temperature change ΔT_e = ΔF / λ_P   [W m⁻² K⁻¹], [K]
planck_feedback = 4.0 * sigma_sb * t_e**3
warming_effective = 4.0 / planck_feedback
# → ()

# surface change in the one-layer model, ΔT_s = 2^(1/4) ΔT_e   [K]
warming_surface = 2.0**0.25 * warming_effective
# → ()
```
::::

(course-physics-ch29)=
### 29 · Air–sea coupling

**Core** · where the fluid, thermodynamic and radiation abstractions collide · stages 2 · Surface, 6 · Budget

{span .gs-co-meta}`cell Coupled · L2 · route geo · pass 2 · traditionally physical oceanography`

The sea surface is where wind, heat, moisture and radiation are exchanged, and every flux depends on both sides: the wind stress on the sea state, the heat flux on the stability of the air, the evaporation on the sea's temperature. The heatwave persisted because these couplings reinforced each other: weak wind, little evaporation, a shallow layer, more warming.

:::{tip} In plain words
The sea and the air push on each other all the time. When the wind is calm and the air is warm and damp, the sea cannot cool itself, gets warmer, and the warmer surface makes the air above it calmer still.
:::

Builds on
: [8 · Stratification](#course-physics-ch8); [11 · Turbulence and closures](#course-physics-ch11); [13 · Moist thermodynamics](#course-physics-ch13); [20 · Radiative transfer](#course-physics-ch20)

Law (layer 1)
: surface fluxes: stress $\tau = \rho_aC_DU^2$, $Q_{sh}$ and $Q_{lh}$ from chapters 12 and 13, net longwave $Q_{lw} = \varepsilon\sigma T_s^4 - Q_{lw}^{\downarrow}$; with $C_D$, $C_H$, $C_E$ from Monin–Obukhov similarity

Limit (layer 2)
: stability $z/L_{MO}$ sets the transfer coefficients; for $z/L_{MO} > 0$ (stable, warm air over cooler sea) fluxes are suppressed, for $z/L_{MO} < 0$ enhanced

Concepts
: bulk formulae; Monin–Obukhov similarity; stability corrections; the skin effect; feedbacks between SST, wind and the mixed layer; coupled modes.

Trade-offs
: Coupling two models doubles the ways to be wrong; fluxes computed from each side rarely agree without tuning.

Geoscience
: Over the heatwave, a positive feedback: warm SST under warm air, weak wind, suppressed latent and sensible fluxes, a thin mixed layer, faster warming; it broke when a mistral event reversed every term at once.

ML
: Coupled emulators of ocean and atmosphere often learn each side well and their coupling badly; flux consistency at the interface is the test.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: COARE bulk algorithm; ERA5 fluxes for reference.

In GeoStack
: No home yet: a candidate component for the ocean-surface campaign.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Operators
: [9 · Composition, splitting and coupling](#course-operators-ch9)

Numerical methods
: [21 · Splitting, multirate and semi-Lagrangian](#course-numerical-methods-ch21)

Mathematical modelling
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9)

Across scales
: Turbulent fluxes at metres; mesoscale coupling at 10–100 km; basin feedbacks over weeks.
:::

:::{caution} Pitfall
Driving an ocean model with fluxes computed from an SST that the ocean model itself would change.
:::

::::{exercise} Build
:label: course-physics-build-29
:nonumber:
Compute the four surface heat fluxes of the heatwave day by day, find the day the net flux changed sign, and match it to the mistral.
::::

::::{solution} course-physics-build-29
:class: dropdown
Daily T_s, T_a, q_a, U and downwelling longwave Q_lw↓ from ERA5; the fluxes from chapters 12 and 13; Q_sw absorbed shortwave.

```python
# Shapes: N_t days

# net longwave Q_lw = ε σ T_s⁴ − Q_lw↓   [W m⁻²]
q_lw = 0.99 * sigma_sb * t_sea**4 - q_lw_down
# → (N_t,)

# net flux into the sea Q_net = Q_sw − Q_lw − Q_sh − Q_lh   [W m⁻²]
q_net = q_sw - q_lw - q_sh - q_lh
# → (N_t,)

# the first day the sea lost heat; −1 if it never did
losing = q_net < 0.0
turn = jnp.where(jnp.any(losing), jnp.argmax(losing), -1)
# → ()
```
::::

(course-physics-capstone)=
## Capstone · Close the heat budget of the marine heatwave

Write the heat budget of the western-Mediterranean mixed layer over the event, term by term: absorbed shortwave (chapters 19, 20), net longwave (19), sensible and latent heat (12, 13, 29), entrainment at the base of the mixed layer (8, 11) and lateral advection by eddies (7, 9). Take each term from reanalysis or from a reduced model you derived, and compare their sum with the warming that satellite SST shows. Then say which reduction broke first, and where: the Richardson number at the base of the layer, the Rossby number of the eddies, or the emissivity of the surface.

::::{exercise} Capstone
:label: course-physics-build-capstone
:nonumber:
Write the heat budget of the western-Mediterranean mixed layer over the event, term by term: absorbed shortwave (chapters 19, 20), net longwave (19), sensible and latent heat (12, 13, 29), entrainment at the base of the mixed layer (8, 11) and lateral advection by eddies (7, 9).
::::

::::{solution} course-physics-build-capstone
:class: dropdown
The budget per unit area: h is the mixed-layer depth, T its temperature, Q_sw, Q_lw, Q_sh and Q_lh the four surface fluxes, w_e the entrainment velocity, ΔT the jump at the base of the layer and u·∇T the lateral advection.

```python
# Shapes: N_t days; scalars per day

# storage: ρ₀ c_p h ∂T/∂t   [W m⁻²]
storage = rho_0 * c_p * h * jnp.gradient(t_mixed, 86400.0)
# → (N_t,)

# surface forcing: Q_net = Q_sw − Q_lw − Q_sh − Q_lh   [W m⁻²]
q_net = q_sw - q_lw - q_sh - q_lh
# → (N_t,)

# entrainment: −ρ₀ c_p w_e ΔT   [W m⁻²]
entrain = -rho_0 * c_p * w_e * delta_t
# → (N_t,)

# lateral advection: −ρ₀ c_p h u·∇T   [W m⁻²]
advect = -rho_0 * c_p * h * u_grad_t
# → (N_t,)

# residual: what no term explains   [W m⁻²]
residual = storage - (q_net + entrain + advect)
# → (N_t,)
```
::::

(course-physics-hands-on)=
## Whom this course hands on to

:::{table} What this course hands on, and to whom.
:label: tbl-course-physics-hands-on
| To | What |
| --- | --- |
| [Physical systems engineering](#course-physical-engineering) | every layer-2 cell: the reduced models arrive with their validity limits |
| [Earth system chemistry and biology](#course-chemistry-biology) | the transport terms of $\partial_t C + \vect{u}\cdot\nabla C = D\nabla^2 C + R(C)$; that course supplies $R$ |
| [Mathematical modelling](#course-modelling) | conservation laws and scaling as the first model |
| [Numerical methods](#course-numerical-methods) | shallow water and QG as the test systems; the conservation template as what finite volumes discretise |
| [Operators](#course-operators) | the radiative transfer equation and Planck as forward operators |
| [Scientific ML](#course-scientific-ml) | symmetries, conservation and closures as what physics-aware models must respect |
:::

:::{admonition} Sources and status
:class: dropdown
From the outline drafted on 14 December 2026 (the course TOC in the GeoStack project), written out to the card format of the other courses on the same day.
Chapter numbers are those of the outline, so the knowledge base's seed strategies that point at them still resolve.
No chapter is built yet: every sketch is a sketch, with illustrative values and nothing run.
:::
