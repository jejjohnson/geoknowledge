---
title: "Physics for Earth scientists"
subtitle: "GeoStack · course 14 of 16 · 14 December 2026 · outline"
short_title: "14 · Physics for Earth scientists"
description: "Which law holds exactly here, and which terms am I allowed to drop? This course teaches physics the way a geoscientist uses it. Each chapter starts from an exact conservation, symmetry or field law (L1). It then derives the dimensionless number that lets you throw most of that law away (L2). The engineering lane picks up where this course stops, at L2, and carries the reduced model on to margins and hardware."
label: "course-physics"
date: "2026-12-14"
keywords: ["physics", "conservation laws", "scaling", "geophysical fluid dynamics", "thermodynamics", "radiation", "spectroscopy"]
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

Which law holds exactly here, and which terms am I allowed to drop? This course teaches physics the way a geoscientist uses it. Each chapter starts from an exact conservation, symmetry or field law (L1). It then derives the dimensionless number that lets you throw most of that law away (L2). The engineering lane picks up where this course stops, at L2, and carries the reduced model on to margins and hardware.

+++

:::{note}
This page is the course's outline: every chapter has its heading and its one-line gist, and the cards are filled in to the card format at the end of the page as the course is built.
The knowledge base's seed strategies point at these headings.
:::

> **Guiding question.** Which law holds exactly here, and which terms am I allowed to drop?

**TL;DR.** Nature obeys a few exact laws: conservation, symmetry, fields. They are almost never solvable as written. This course teaches each law, and then the dimensionless number that tells you which parts of it you can throw away for the problem in front of you.

**ELI5.** The full rulebook of the universe is far too long to read every time. A good physicist knows which page applies to this situation. They also know when they've wandered off that page and need the full book again.

**Size.** 30 chapters (0–29), 22 core, 7 parts, plus a capstone. Foundations layer, beside Maths for Earth Scientists and Geospatial foundations.

**Start here.** Chapter 3, *The conservation template*. Every later chapter is a special case of it.

(course-physics-running-example)=
## Running example: a Mediterranean marine heatwave

One summer heatwave in the western Mediterranean, followed from sunlight to satellite. This example is shared with the ocean-surface campaign.

| Stage | What happens | Chapters |
|---|---|---|
| **Sun** | Shortwave radiation enters the water column | 19, 20, 28 |
| **Surface** | Air–sea heat, moisture and momentum fluxes | 3, 12, 13, 15, 29 |
| **Mixed layer** | Stratification traps the heat; wind mixing works against it | 8, 11, 16 |
| **Current** | Rotation organises the flow into eddies and fronts | 6, 7, 9, 10 |
| **Signal** | Infrared and microwave radiance reach the satellite | 17, 18, 21, 23 |
| **Budget** | The heat budget closes, or fails to | 1, 3, 28, 29 |

The geo-route electives also reuse the Permian methane plume for spectroscopy (ch. 23) and transport (ch. 3).

(course-physics-the-four-layer)=
## The four-layer loop

Every module in both lanes runs the same loop, from the exact law down to the hardware and back. This course teaches layers 1–2. The engineering lane teaches layers 2–4 and closes the loop by testing which abstraction failed.

```{mermaid}
flowchart TB
  L1["1 · First-principles law: an exact conservation, symmetry or field law"]
  L2["2 · Principled abstraction: scaling and dimensionless regime filters, which collapse 3D PDEs into 1D ODEs or lumped models"]
  L3["3 · Trade-offs and margins: real-world limits and Pareto frontiers"]
  L4["4 · Applied synthesis: size, control, build and verify"]
  L1 --> L2 --> L3 --> L4
  L4 -->|"check where 2 broke"| L2
  L4 -->|"or go back to the law"| L1
```

Layer 2 is the reason both lanes exist. Physics courses usually stop at layer 1. Engineering courses usually start at layer 4 with a formula that has already been simplified. Teaching the regime switch shows when a shortcut is valid and where you must go back to the full law.

(course-physics-the-maths-spine)=
## The maths spine

This section is shared with Physical systems engineering. That course links here instead of repeating it.

Maths is not a wall of prerequisites in front of the course. It runs as a horizontal spine across all the modules: each layer needs one family of tools, and the same tool comes back in every module. Each chapter pulls in a tool just in time, and links to the Maths for Earth Scientists module that teaches it. A short maths box inside the chapter covers anything that course doesn't teach.

### What each layer needs, and where it is taught

| Layer | Maths | Maths for Earth Scientists | Not yet taught there |
|---|---|---|---|
| **L1 Laws** | Balance laws $\partial_t q + \nabla\cdot\vect{F}(q) = S$; the operators $\nabla$, $\nabla\cdot$, $\nabla\times$, $\nabla^2$; action principles $\delta\int \mathcal{L} dt = 0$ | M10 Forces and fields; M14 Heat and diffusion; M6 Rates of change | Calculus of variations: maths box in ch. 2 |
| **L2 Limits** | Buckingham Π; control-volume integration; Taylor linearisation about an equilibrium; Fourier and Laplace transforms; small-$\varepsilon$ expansions | M1 Planetary conditions; M7 Accumulation; M6 Rates of change; M9 Cyclicity; M5 Waves | **Asymptotics and perturbation methods.** This is the engine of L2, so it should become a Maths module rather than a box. Laplace transforms: maths box in Eng ch. 3 |
| **L3 Margins** | Uncertainty propagation; Bayes; sensitivity Jacobians $\partial y/\partial\theta$; eigenvalue stability $\mathrm{Re}(\lambda) < 0$; constrained optimisation $\nabla f = \mu\nabla g$ | M8 Measurement and error; M15 Randomness; M11 Systems and vibrations; M6 Rates of change | Lagrange multipliers and Pareto fronts: maths box in Eng ch. 24 |
| **L4 Build** | $\mathcal{L}u = f$ becomes $\mat{A}\vect{u} = \vect{b}$; time steppers and CFL limits; meshes; estimation $\hat{\vect{x}} = \vect{x} + \mat{K}(\vect{y} - \mat{H}\vect{x})$ | M13 Dynamic processes; M14 Heat and diffusion; M11 Systems; M12 Networks, grids and meshes | Handed on to Numerical methods (FVM/FEM) and Operators (inverse problems) |

Symbols: $q$ is a conserved quantity, $\vect{F}$ its flux, $S$ a source, $\mathcal{L}$ a Lagrangian, $\varepsilon$ a small parameter, $y$ an output, $\theta$ a parameter, $\lambda$ an eigenvalue, $f$ an objective, $g$ a constraint, $\mu$ its multiplier. In L4, $\mathcal{L}$ is a differential operator, $\vect{x}$ the state, $\vect{y}$ the observation, $\mat{H}$ the observation operator and $\mat{K}$ the gain.

Linear algebra sits in L1 (operators, modes) and L4 (solvers), not L2. L2 is mostly scaling and asymptotics.

### One tool, many domains

Each row is one maths object turning up in several physical domains. Chapters point to the relevant row, so learners see one structure rather than six unrelated tricks.

| Tool | Mechanics | Fluids | Thermo | E&M / radiation | Quantum | Control |
|---|---|---|---|---|---|---|
| **Divergence theorem** $\int_V \nabla\cdot\vect{F} dV = \oint_S \vect{F}\cdot\vect{n} dS$ | Stress equilibrium | Mixed-layer heat budget | Control-volume energy balance | Gauss's law; radiative heating as flux divergence | Probability current | Conservation in state flows |
| **Eigenvalues** $\mat{A}\vect{v} = \lambda\vect{v}$ | Modes and buckling | Rossby-wave dispersion; instability growth rates | Relaxation timescales | Cavity and waveguide modes | Energy levels $\hat{H}\psi = E\psi$ | Poles and stability margins |
| **Fourier transform** | Modal vibration | Eddy kinetic-energy spectra | Diffusion of a single Fourier mode | Frequency response $H(\omega)$; spectrometer resolution | Line shape ↔ correlation time | Bode plots, filtering |
| **Gradient flux** $\vect{J} = -K\nabla\phi$ | Viscous stress (Newton) | Tracer diffusion (Fick) | Heat conduction (Fourier) | Current density (Ohm, $\vect{J} = \sigma\vect{E}$) | — | The resistor in the lumped ODE |
| **Bayes / optimisation** | Topology optimisation | Parameter fits to drifters | Closure calibration | Matched filter and SNR | Line-parameter retrieval | Kalman filter, LQR |

In this table, $K$ is a transport coefficient, $\phi$ the transported quantity, $\sigma$ electrical conductivity and $\vect{E}$ the electric field; $V$ is a volume with boundary $S$ and outward normal $\vect{n}$; $\vect{v}$ is an eigenvector; $\hat{H}$ is the Hamiltonian, $\psi$ the wavefunction and $E$ the energy; $\omega$ is angular frequency.

### Two passes

| Pass | Maths level | What changes in the physics |
|---|---|---|
| **Pass 1: 1D and scaling** | Maths modules M0–M9 and M13: 1D calculus, ODEs, dimensional analysis, basic linear algebra | Every law written in 1D or as a box model; derive each L2 switch; build a lumped model; measure where it breaks |
| **Pass 2: continuum and uncertainty** | M10–M12, M14–M15, plus asymptotics | The same chapters in 3D fields, with PDE solvers and probabilistic inference |

Core chapters can be taught in either pass. Each chapter card says which pass it starts in.

(course-physics-the-lane-map)=
## The lane map

Each chapter is one cell of the module × layer grid (mechanics, flow, thermodynamics, electromagnetism and radiation, quantum, coupled). This course covers rows L1–L2. The engineering lane covers rows L2–L4, so the L2 cells are where the two courses hand off.

(course-physics-routes)=
## Routes

- **Classic route:** the canonical order of a physics degree (mechanics, then fields, then thermo, then quantum), with geo examples.
- **Geo route:** swaps rigid bodies and elasticity for rotating, stratified fluids and radiation. Both routes share every core chapter. They differ only in which electives are taken and in the order of Parts II–IV.

| Tag | Meaning |
|---|---|
| `both` | Core on both routes |
| `classic` | Default on the classic route, elective on the geo route |
| `geo` | Default on the geo route, elective on the classic route |

(course-physics-contents)=
## Contents

(course-physics-part1)=
## Part I · Laws and what they conserve

**TL;DR.** Before any specific physics, learn the shared skeleton. Every law says that something is conserved, and every conservation law comes from a symmetry. They all fit one template: change in storage = what flows in − what flows out + what is made inside. Dimensional analysis then tells you which numbers decide the behaviour.

**ELI5.** Think of a bank account. The balance changes only through deposits, withdrawals and interest. Heat in the sea, salt, momentum and methane in the air all keep their books the same way. Physics is mostly bookkeeping done carefully.

(course-physics-ch0)=
### 0 · Question first

**Core** · Coupled · L1 · route both · stages Budget

Which law, at which scale, to what accuracy; the Bronstein cube ($\hbar$, $1/c$, $G$) as the map of theories.

(course-physics-ch1)=
### 1 · Units, dimensions and Buckingham Π

**Core** · Coupled · L2 · route both · stages Budget · traditionally physical modelling

Counting the numbers that matter.

(course-physics-ch2)=
### 2 · Symmetry → conservation

**Core** · Mech · L1 · route both · traditionally classical mechanics

Lagrangians and Noether's theorem.

(course-physics-ch3)=
### 3 · The conservation template

**Core** · Flow · L1 · route both · stages Surface, Budget · traditionally continuum mechanics

$\partial_t \phi + \nabla\cdot\vect{J} = s$, with flux $\vect{J} = \vect{u}\phi - K\nabla\phi$.

In ch. 0: $\hbar$ is the reduced Planck constant, $c$ the speed of light and $G$ the gravitational constant. In ch. 3: $\phi$ is the conserved density, $\vect{J}$ its flux, $s$ the source, $\vect{u}$ the velocity and $K$ the diffusivity.

(course-physics-part2)=
## Part II · Mechanics and fluids

**TL;DR.** Start from Newton's laws and Lagrange's reformulation, then move to continua: solids that deform and fluids that flow. On the geo route the point is rotation and stratification. The Rossby and Froude numbers let you reduce Navier–Stokes to shallow water and then QG, which is the model behind most of the ocean and atmosphere.

**ELI5.** The Earth spins and the sea is layered like a cake, warm on top and cold below. Those two facts make the ocean move in big lazy swirls rather than the way water sloshes in a bathtub. Once you know which fact dominates, the swirls become predictable.

(course-physics-ch4)=
### 4 · Rigid bodies, oscillators, Lagrange and Hamilton

**Core** · Mech · L1 · route both · stages Current · traditionally classical mechanics

Statics as the $\vect{a} = 0$ limit; inertial oscillations as the first geo oscillator.

(course-physics-ch5)=
### 5 · Stress, strain and elasticity

**Elective** · Mech · L1–L2 · route classic · traditionally continuum mechanics

$\nabla\cdot\gmat{\sigma} + \vect{f} = \rho\vect{a}$; seismic waves and ice.

(course-physics-ch6)=
### 6 · Navier–Stokes and its switches

**Core** · Flow · L1–L2 · route both · stages Current · traditionally fluid mechanics

Reynolds (Re), Mach (Ma) and Péclet (Pe) numbers.

(course-physics-ch7)=
### 7 · Rotation

**Core** · Flow · L2 · route geo · stages Current · traditionally geophysical fluid dynamics

Coriolis force, Rossby number $\mathrm{Ro} = U/(fL)$, geostrophic balance.

(course-physics-ch8)=
### 8 · Stratification

**Core** · Flow · L2 · route geo · stages Mixed layer · traditionally geophysical fluid dynamics

Buoyancy frequency $N$, Froude number, the hydrostatic limit.

(course-physics-ch9)=
### 9 · Shallow water → QG

**Core** · Flow · L2 · route geo · stages Current · traditionally geophysical fluid dynamics

Deriving the reduced model by asymptotics in small Ro.

(course-physics-ch10)=
### 10 · Waves

**Core** · Flow · L1–L2 · route both · stages Current · traditionally waves and oscillations

Gravity, inertia-gravity, Rossby and Kelvin waves.

(course-physics-ch11)=
### 11 · Turbulence and closures

**Elective** · Flow · L2 · route geo · stages Mixed layer · traditionally turbulence

Mixing written as a constitutive law.

In ch. 7: $U$ is the velocity scale, $L$ the length scale and $f$ the Coriolis parameter.

(course-physics-part3)=
## Part III · Thermodynamics and statistical mechanics

**TL;DR.** Thermodynamics gives the energy and entropy rules for anything with a temperature. Statistical mechanics explains where they come from: averages over enormous numbers of molecules. The material constants used everywhere else (viscosity, conductivity, diffusivity) come out of this part instead of being looked up in a table.

**ELI5.** You can't follow every air molecule, but you don't need to. A billion billion of them bouncing around behave so predictably on average that a few numbers, like temperature and pressure, tell you nearly everything.

(course-physics-ch12)=
### 12 · The laws of thermodynamics

**Core** · Thermo · L1 · route both · stages Surface · traditionally thermodynamics

The ideal-gas atmosphere, potential temperature.

(course-physics-ch13)=
### 13 · Moist thermodynamics

**Core** · Thermo · L2 · route geo · stages Surface · traditionally atmospheric physics

Lapse rates, Clausius–Clapeyron.

(course-physics-ch14)=
### 14 · Boltzmann and ensembles

**Core** · Thermo · L1 · route both · traditionally statistical mechanics

Partition functions, equipartition.

(course-physics-ch15)=
### 15 · Transport from kinetics

**Elective** · Thermo · L2 · route classic · stages Surface · traditionally kinetic theory

Deriving viscosity, conductivity and diffusivity.

(course-physics-ch16)=
### 16 · Fluctuations

**Elective** · Thermo · L2 · route both · stages Mixed layer · traditionally stochastic processes

Langevin and Fokker–Planck equations: noise as physics.

(course-physics-part4)=
## Part IV · Electromagnetism and radiation

**TL;DR.** Maxwell's equations describe light. For geoscience, the core outputs are the Planck curve, which says how much a body glows at each wavelength, and the radiative transfer equation, which says how that light is absorbed and scattered on its way to a satellite. Each remote-sensing band is a different window onto the same physics.

**ELI5.** Everything glows, even the sea at night; you just need the right eyes. Satellites are those eyes. To read what they see, you have to know how the glow was made and what the air did to it on the way up.

(course-physics-ch17)=
### 17 · Maxwell and Lorentz

**Core** · E&M · L1 · route both · stages Signal · traditionally electromagnetism

Fields, potentials, energy flux.

(course-physics-ch18)=
### 18 · Waves in matter

**Core** · E&M · L2 · route both · stages Signal · traditionally optics

Refraction, absorption; scattering regimes set by the size parameter $x = 2\pi r/\lambda$.

(course-physics-ch19)=
### 19 · Blackbody radiation

**Core** · E&M · L1 · route both · stages Sun, Signal · traditionally thermal physics

Planck, Wien, Stefan–Boltzmann, brightness temperature.

(course-physics-ch20)=
### 20 · Radiative transfer

**Core** · E&M · L2 · route geo · stages Sun, Signal · traditionally atmospheric radiation

Beer–Lambert, the Schwarzschild equation, optical depth as a switch.

(course-physics-ch21)=
### 21 · What each band sees

**Core** · E&M · L2 · route geo · stages Signal · traditionally remote sensing physics

Visible, SWIR, thermal IR, microwave, radar.

In ch. 18: $r$ is the particle radius and $\lambda$ the wavelength.

(course-physics-part5)=
## Part V · Quantum physics and matter

**TL;DR.** Molecules can only absorb light at specific energies, set by quantum mechanics. Those absorption lines are fingerprints: methane's SWIR lines are how a satellite tells methane from everything else. The same band-gap physics explains how the detector that sees them works.

**ELI5.** Each gas has its own barcode of colours it swallows. Read which colours are missing from sunlight and you know which gas was in the way, and how much.

(course-physics-ch22)=
### 22 · Quantum basics

**Core** · Quantum · L1 · route both · traditionally quantum mechanics

States, operators, energy levels.

(course-physics-ch23)=
### 23 · Molecular spectroscopy

**Core** · Quantum · L2 · route geo · stages Signal · traditionally molecular physics

Rotation–vibration lines; Doppler, Lorentz and Voigt line shapes; methane's SWIR bands.

(course-physics-ch24)=
### 24 · Electrons in solids

**Elective** · Quantum · L2 · route classic · stages Signal · traditionally solid-state physics

Fermi–Dirac statistics, band gaps, how a detector converts photons.

(course-physics-part6)=
## Part VI · Relativity, gravity and the nucleus

**TL;DR.** These are the edges of the course, each kept for a concrete geo payoff. Relativity keeps GNSS positioning accurate to metres. Gravity measured from orbit weighs ice sheets and groundwater. Nuclear decay dates rocks and heats the Earth from inside.

**ELI5.** Your phone's map works only because its clocks are corrected for Einstein. The planet's insides stay warm partly because rocks are very slowly falling apart. These are strange ideas with very practical uses.

(course-physics-ch25)=
### 25 · Relativity in orbit

**Elective** · Mech · L2 · route both · traditionally relativity

Special- and general-relativistic clock corrections in GNSS.

(course-physics-ch26)=
### 26 · Gravity and the geoid

**Elective** · Mech · L1–L2 · route geo · traditionally geodesy

Gravimetry from GRACE.

(course-physics-ch27)=
### 27 · The nucleus

**Elective** · Quantum · L1–L2 · route both · traditionally nuclear physics

Strong and weak forces; radioactive decay, radiometric dating, radiogenic heat, radon.

(course-physics-part7)=
## Part VII · Coupled systems

**TL;DR.** Real problems sit where the abstractions meet: radiation heats the surface, the fluid carries the heat away, thermodynamics sets how much moisture is involved. This part assembles the earlier parts into energy budgets, and shows that failures usually happen at the seams between them.

**ELI5.** Each part so far taught one instrument. This part is the orchestra. Most wrong notes come from two instruments that weren't listening to each other.

(course-physics-ch28)=
### 28 · Earth's energy balance

**Core** · Coupled · L1–L2 · route both · stages Sun, Budget · traditionally climate physics

Radiative–convective equilibrium.

(course-physics-ch29)=
### 29 · Air–sea coupling

**Core** · Coupled · L2 · route geo · stages Surface, Budget · traditionally physical oceanography

Where the fluid, thermodynamic and radiation abstractions collide.

**Capstone.** Close the heat budget of the Mediterranean marine heatwave from reanalysis and satellite SST. Then state which L2 switch (Ro, Bi, optical depth or Pe) broke first, and where.

(course-physics-pillar-coverage)=
## Pillar coverage

Checked against the five physics frameworks and the four fundamental interactions.

| Pillar | Chapters | Notes |
|---|---|---|
| **Classical mechanics** (statics, dynamics, rigid bodies, fluids, Lagrangian/Hamiltonian) | 2, 4, 5, 6–11 | Statics taught as the $\vect{a} = 0$ limit in ch. 4 |
| **Electromagnetism** | 17–21 | Circuits and optics hardware are in Physical systems engineering ch. 12–14 |
| **Thermodynamics and statistical mechanics** | 12–16, 24 | Taught as the fourth axis of the Bronstein cube (ch. 0) |
| **Relativity** (special and general) | 25, 26 | General relativity only in its weak-field form (clocks, gravity). Curved spacetime is out of scope |
| **Quantum mechanics and QFT** | 22–24, 27 | QFT out of scope: what geoscience needs from it arrives through line strengths and decay rates |
| Gravity (force) | 7–9, 25, 26 | |
| Electromagnetic force | 17–21 | |
| Strong nuclear force | 27 | |
| Weak nuclear force | 27 | |
| Bronstein cube | 0 | Used as the course map |

(course-physics-chapter-card-format)=
## Chapter card format

The same fields as the other courses, so the build-out can follow the same template:

1. Heading: core or elective · one-line gist · running-example stages
2. Lead paragraph
3. Builds on
4. **Law (L1):** the exact equation
5. **Limit (L2):** the dimensionless switch and the reduced model it gives
6. **Maths pulled in:** the spine layer, the Maths for Earth Scientists module, the "one tool, many domains" row, and the pass (1 or 2)
7. Geoscience, ML, GeoStack and related courses (folded)
8. Pitfall: using the reduced model outside its regime
9. Build exercise: reduce the law, then measure where the reduction fails

(course-physics-hands-on-to)=
## Hands on to

| To | What |
|---|---|
| Physical systems engineering | Every L2 cell: the reduced models arrive with their validity limits |
| Mathematical modelling | Conservation laws as the first model |
| Numerical methods | Shallow water and QG as the test systems |
| Operators | The radiative transfer equation as the forward operator |
| Earth system chemistry and biology | The transport terms of $\partial_t C + \vect{u}\cdot\nabla C = D\nabla^2 C + R(C)$; that course supplies $R$ |
