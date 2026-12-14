---
title: "Physical systems engineering"
subtitle: "GeoStack · course 15 of 16 · 14 December 2026 · outline"
short_title: "15 · Physical systems engineering"
description: "Given the physics, how do I build something that works, with margin, and prove it? This course takes the reduced models that Physics for Earth scientists ends with. It sizes, controls, budgets and verifies them, using one Earth-observation instrument as the thread. It is about physical hardware and measurement. Software engineering for scientific code stays in the Engineering course."
label: "course-physical-engineering"
date: "2026-12-14"
keywords: ["engineering", "scaling", "lumped models", "optics", "detectors", "noise", "control", "error budgets", "verification"]
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

Given the physics, how do I build something that works, with margin, and prove it? This course takes the reduced models that Physics for Earth scientists ends with. It sizes, controls, budgets and verifies them, using one Earth-observation instrument as the thread. It is about physical hardware and measurement. Software engineering for scientific code stays in the Engineering course.

+++

:::{note}
This page is the course's outline: every chapter has its heading and its one-line gist, and the cards are filled in to the card format at the end of the page as the course is built.
The knowledge base's seed strategies point at these headings.
:::

> **Guiding question.** Given the physics, how do I build something that works, with margin, and prove it?

**TL;DR.** Physics gives you a reduced model and its validity limit. Engineering turns that into a design: size it, budget it, control it, give it margin, then test it to find out which simplification broke. The thread is one satellite instrument, built from a science requirement down to a design review.

**ELI5.** A scientist says methane plumes are there to be seen. The engineer has to build the camera that actually sees them from space, keep it working, and prove it isn't lying.

**Size.** 28 chapters (0–27), 21 core, 7 parts, plus a capstone. Theory layer, beside Mathematical modelling.

**Start here.** Chapter 2, *One ODE, four disciplines*. A mass-spring system, an RLC circuit and a thermal tank are the same equation.

(course-physical-engineering-running-example)=
## Running example: a SWIR point-source imager

An imaging spectrometer that has to see methane plumes down to a target detection limit in kg h⁻¹. It is followed from photon to flagged plume.

| Stage | What happens | Chapters |
|---|---|---|
| **Requirement** | The science question becomes a detection limit, a swath and a revisit time | 0, 24 |
| **Optics** | Aperture, PSF, spectrometer resolution | 13, 14 |
| **Detector** | Photons become electrons; noise sets the floor | 15, 19 |
| **Thermal** | The detector stays cold, the bench stays stable | 7, 8, 9 |
| **Structure** | Survives launch, holds alignment | 4, 5, 18 |
| **Power** | Solar arrays and batteries keep everything running | 12 |
| **Pointing** | Jitter stays inside the pixel budget | 20, 21 |
| **Downlink** | Bits leave the spacecraft | 16, 17 |
| **Calibration** | Counts become radiance you can trust | 22, 25, 27 |

The geo-route electives add a ground station: an eddy-covariance flux tower (ch. 10), and the methane lifetime as a reactor problem (ch. 11).

(course-physical-engineering-the-four-layer)=
## The four-layer loop

The same loop as in Physics for Earth scientists. This course starts at layer 2, with the reduced model and its validity switch, and owns layers 3–4. It also owns the return arrow: every build ends by testing which abstraction failed.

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

(course-physical-engineering-the-maths-spine)=
## The maths spine

This course uses the shared maths spine defined in Physics for Earth scientists: what each layer needs, where Maths for Earth Scientists teaches it, and the "one tool, many domains" table. This course draws mainly on the L2–L4 rows:

| Layer | Maths used most here | Maths boxes in this course |
|---|---|---|
| **L2 Limits** | Scaling, lumped ODEs, linearisation, Fourier and Laplace transforms | Laplace transform (ch. 3) |
| **L3 Margins** | Uncertainty propagation, sensitivity Jacobians, eigenvalue stability, constrained optimisation | Lagrange multipliers and Pareto fronts (ch. 24) |
| **L4 Build** | Discretisation, linear solvers, state estimation | — (handed on to Numerical methods and Operators) |

(course-physical-engineering-the-lane-map)=
## The lane map

Each chapter is one cell of the module × layer grid (mechanics, flow, thermodynamics, electromagnetism and radiation, materials, control, coupled). The physics lane covers rows L1–L2; this course covers rows L2–L4.

(course-physical-engineering-routes)=
## Routes

- **Classic route:** structures, pipe flow and circuits, the way a mechanical or electrical degree teaches them.
- **Geo route:** the instrument, the platform and the field station.

Tags `both`, `classic` and `geo` mean what they mean in the physics course.

(course-physical-engineering-contents)=
## Contents

(course-physical-engineering-part1)=
## Part I · From law to design

**TL;DR.** Design starts from a requirement, not a formula. Then come the two big unifiers: Π groups, which let you scale and compare designs, and the discovery that mechanical, electrical, thermal and fluid systems all reduce to the same lumped ODE. Learn that ODE once and you can analyse the other three.

**ELI5.** A spring with a weight, an electric circuit and a pot of cooling soup behave the same way: they store something, lose some of it, and wiggle or settle. Understand one and you've understood all of them.

(course-physical-engineering-ch0)=
### 0 · Requirements first

**Core** · Coupled · L3 · route both · stages Requirement · traditionally systems engineering

From a science question to a specification.

(course-physical-engineering-ch1)=
### 1 · Scaling for design

**Core** · Coupled · L2 · route both · traditionally dimensional analysis

Π groups, similarity, scale models.

(course-physical-engineering-ch2)=
### 2 · One ODE, four disciplines

**Core** · Control · L2 · route both · stages Thermal · traditionally system dynamics

Lumped mechanical, electrical, thermal and fluid elements.

(course-physical-engineering-ch3)=
### 3 · Linear systems

**Core** · Control · L2 · route both · stages Pointing · traditionally signals and systems

Transfer functions, Fourier and Laplace, frequency response.

(course-physical-engineering-part2)=
## Part II · Structures and mechanisms

**TL;DR.** The instrument has to hold its shape. Statics and beam theory give stiffness and strength. Modal analysis checks that launch vibrations don't hit a resonance. Fatigue and safety factors cover what the clean theory misses.

**ELI5.** Rockets shake hard. If the camera's frame wobbles at the same rhythm as the rocket, it can shake itself apart, like a singer shattering a wine glass. We design it to wobble at a different rhythm.

(course-physical-engineering-ch4)=
### 4 · Statics, beams, plates and buckling

**Core** · Mech · L2–L3 · route both · stages Structure · traditionally strength of materials

Equilibrium as the $\vect{a} = 0$ limit; Euler–Bernoulli; the optical bench.

(course-physical-engineering-ch5)=
### 5 · Vibration and modes

**Core** · Mech · L3 · route both · stages Structure · traditionally mechanical vibrations

Launch loads, resonance, modal analysis.

(course-physical-engineering-ch6)=
### 6 · Fatigue, fracture and factors of safety

**Elective** · Mech · L3 · route classic · stages Structure · traditionally machine design

(course-physical-engineering-part3)=
## Part III · Thermal and fluid systems

**TL;DR.** Detectors need to be cold and optics need to stay at a steady temperature. Heat-transfer modes and the Biot number decide when a lumped thermal model is good enough. Cycles such as cryocoolers do the cooling. The geo electives aim the same tools outward: measuring fluxes from a tower, and treating the atmosphere as a chemical reactor that slowly destroys methane.

**ELI5.** In space one side of the satellite bakes and the other freezes. The camera has to stay comfortable in between, so we give it radiators to shed heat and a tiny fridge to keep its eyes cold.

(course-physical-engineering-ch7)=
### 7 · Heat and mass transfer

**Core** · Thermo · L2 · route both · stages Thermal · traditionally heat transfer

Conduction, convection and radiation; the Biot number (Bi) as the lumping switch.

(course-physical-engineering-ch8)=
### 8 · Thermal control

**Core** · Thermo · L3–L4 · route geo · stages Thermal · traditionally spacecraft thermal design

Radiators, detector cooling, the thermal budget.

(course-physical-engineering-ch9)=
### 9 · Cycles and fluid systems

**Elective** · Thermo · L3–L4 · route both · stages Thermal · traditionally engineering thermodynamics

Cryocoolers, heat pumps and engines; pumps and heat exchangers.

(course-physical-engineering-ch10)=
### 10 · Sampling the atmosphere

**Elective** · Flow · L4 · route geo · traditionally micrometeorology

Inlets, flow measurement, eddy covariance.

(course-physical-engineering-ch11)=
### 11 · Reaction and transport (pointer)

**Elective** · Thermo · L2–L3 · route geo · traditionally chemical reaction engineering

Taught in full in Earth system chemistry and biology ch. 11; here only the reactor view: residence time and mixing.

(course-physical-engineering-part4)=
## Part IV · Optics, detectors and signals

**TL;DR.** Light comes in through optics, is split by a spectrometer, becomes electrons in a detector, and becomes bits in an ADC. At every step noise is added and information is lost. The SNR equation ties the whole chain together, and the $L \ll \lambda$ switch tells you when circuits stop being simple.

**ELI5.** It's a relay race: light hands over to electrons, electrons hand over to numbers. Every handoff drops a little of the baton. The job is to make sure enough of it reaches the finish to see the plume.

(course-physical-engineering-ch12)=
### 12 · Circuits and power

**Core** · E&M · L2 · route both · stages Detector · traditionally circuit analysis

The quasi-static limit $L \ll \lambda$ that gives Kirchhoff's laws; the power budget (solar arrays, batteries, conversion).

(course-physical-engineering-ch13)=
### 13 · Imaging optics

**Core** · E&M · L2–L3 · route geo · stages Optics · traditionally optical engineering

Aperture, f-number, PSF, diffraction limit, étendue.

(course-physical-engineering-ch14)=
### 14 · Spectrometers

**Core** · E&M · L3 · route geo · stages Optics · traditionally optical instrumentation

Dispersion, resolving power, slit, smile and keystone.

(course-physical-engineering-ch15)=
### 15 · Detectors and noise

**Core** · E&M · L3 · route both · stages Detector · traditionally electronic instrumentation

Shot, dark, read and thermal noise; the SNR equation.

(course-physical-engineering-ch16)=
### 16 · Sampling and digitisation

**Core** · E&M · L3–L4 · route both · stages Downlink · traditionally digital signal processing

Nyquist, ADC bits, compression, the data budget.

(course-physical-engineering-ch17)=
### 17 · When lumped fails

**Elective** · E&M · L2–L3 · route classic · stages Downlink · traditionally RF engineering

Transmission lines, antennas, the link budget.

In ch. 12: $L$ is the component size and $\lambda$ the electromagnetic wavelength.

(course-physical-engineering-part5)=
## Part V · Materials

**TL;DR.** Choosing a material is a trade-off: stiffness against weight, strength against brittleness, thermal expansion against alignment. Ashby charts make those trades visible. For the instrument the key material decision is the detector's semiconductor, whose band gap sets which wavelengths it can see.

**ELI5.** Every material is good at some things and bad at others, like picking a teammate. For the camera's eye, you pick the material that 'hears' exactly the colours methane absorbs.

(course-physical-engineering-ch18)=
### 18 · Choosing materials

**Elective** · Materials · L3 · route classic · stages Structure · traditionally materials selection

Ashby charts; stiffness-to-weight and thermal expansion trade-offs.

(course-physical-engineering-ch19)=
### 19 · Semiconductors for sensing

**Core** · Materials · L2–L3 · route geo · stages Detector · traditionally semiconductor devices

Band gap sets the cutoff wavelength (InGaAs, MCT).

(course-physical-engineering-part6)=
## Part VI · Control and estimation

**TL;DR.** Feedback keeps a system where you want it despite disturbances. Gain and phase margin measure how far you are from it going unstable. Pointing control keeps the image sharp. The Kalman filter blends a model with noisy measurements, the same idea that data assimilation scales up to the whole ocean.

**ELI5.** Balancing a broom on your hand works because you keep watching it and nudging it. Controllers do the same, and estimators are how they 'watch' when their eyes are blurry.

(course-physical-engineering-ch20)=
### 20 · Feedback

**Core** · Control · L3 · route both · stages Pointing · traditionally control theory

PID control, Bode plots, gain and phase margin.

(course-physical-engineering-ch21)=
### 21 · Pointing and attitude

**Core** · Control · L4 · route geo · stages Pointing · traditionally spacecraft dynamics

Reaction wheels, the jitter budget.

(course-physical-engineering-ch22)=
### 22 · State estimation

**Core** · Control · L3–L4 · route both · stages Calibration · traditionally estimation theory

The Kalman filter, as the bridge to data assimilation.

(course-physical-engineering-part7)=
## Part VII · Margins, trades and verification

**TL;DR.** A design is only as good as its error budget and its evidence. This part covers propagating uncertainty, choosing an operating point on the Pareto front, calibrating the instrument against known truth, planning for failure, and finally testing reduced models against full physics and hardware to find where layer 2 broke.

**ELI5.** Before launch you have to convince a sceptical committee that the camera will work and that you'll know if it doesn't. You show your sums, your spare margin, your plan B, and the tests that tried hard to prove you wrong.

(course-physical-engineering-ch23)=
### 23 · Error budgets

**Core** · Coupled · L3 · route both · stages Calibration · traditionally metrology

Uncertainty propagation, GUM and Monte Carlo.

(course-physical-engineering-ch24)=
### 24 · Trade studies

**Core** · Coupled · L3 · route both · stages Requirement · traditionally engineering design

Pareto frontiers: detection limit vs swath vs revisit.

(course-physical-engineering-ch25)=
### 25 · Calibration

**Core** · E&M · L4 · route geo · stages Calibration · traditionally remote sensing instrumentation

Radiometric and spectral; on-board and vicarious.

(course-physical-engineering-ch26)=
### 26 · Reliability

**Elective** · Coupled · L3–L4 · route classic · traditionally reliability engineering

FMEA, redundancy, safe failure.

(course-physical-engineering-ch27)=
### 27 · Verification and validation

**Core** · Coupled · L4 · route both · stages Calibration · traditionally systems engineering

Reduced model vs full physics vs test: where did L2 break?.

**Capstone.** A design-review package for the imager. Trace the detection limit back to aperture, detector, thermal and pointing requirements. Close the SNR and error budgets with margin. Then show on a simulation where each reduced model stops being valid.

(course-physical-engineering-pillar-coverage)=
## Pillar coverage

Checked against the five engineering sciences, the four classic branches and the methodology pillar.

| Pillar | Chapters | Notes |
|---|---|---|
| **Solid and structural mechanics** (statics, dynamics, strength, vibration, fracture) | 4, 5, 6 | Statics taught as the $\vect{a} = 0$ limit |
| **Thermal and fluid sciences** (cycles, fluids, heat and mass transfer) | 7, 8, 9, 10 | Fluid-mechanics theory comes from Physics ch. 6–11 |
| **Materials science** | 6, 18, 19 | Corrosion only within fatigue and reliability |
| **Circuits, signals and devices** (circuits, power, electronics, RF, signal processing) | 12, 15, 16, 17 | Digital logic left to Engineering (software) |
| **Systems, control and computation** | 0, 2, 3, 20–22, 24, 27 | FEM and CFD handed on to Numerical methods |
| Civil (classic branch) | 4–6 | Structures only. Geotechnics and water networks are out of scope (candidate electives) |
| Mechanical | 4–10, 20, 21 | |
| Electrical | 12–17, 19 | |
| Chemical | 9, 11 | Kinetics and box models taught in Earth system chemistry and biology. Separations and process plants are out of scope |
| **Conservation + constitutive law + boundary conditions** | 2; Physics ch. 3 | |
| **Flux = −property × gradient** (Newton, Fourier, Fick, Ohm) | 7; Physics ch. 3 and the spine's gradient-flux row | |
| **Principled abstraction** | Every L2 cell; 12 is the textbook case | |
| **Trade-off optimisation** | 24 | |
| **Margins, failure modes, feedback, V&V** | 6, 20, 23, 26, 27 | |

(course-physical-engineering-chapter-card-format)=
## Chapter card format

1. Heading: core or elective · one-line gist · running-example stages
2. Lead paragraph
3. Builds on, including the Physics chapter that supplies the reduced model
4. **Limit (L2):** the model you start from, and its validity switch
5. **Margin (L3):** the trade-off, the budget, the factor of safety
6. **Build (L4):** size it, control it, test it
7. **Maths pulled in:** the spine layer, the Maths for Earth Scientists module, the "one tool, many domains" row, and the pass (1 or 2)
8. Geoscience, GeoStack and related courses (folded)
9. Pitfall
10. Build exercise with a solution sketch

(course-physical-engineering-hands-on-to)=
## Hands on to

| To | What |
|---|---|
| Operators | The instrument model as the observation operator $\mathcal{H}$ |
| Scientific ML | Error budgets as priors and noise models |
| Numerical methods | FEM/CFD as the L4 referee for the reduced models |
| Engineering (software) | The verification and validation habit, carried over to code |
