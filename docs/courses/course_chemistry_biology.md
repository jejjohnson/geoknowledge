---
title: "Earth system chemistry and biology"
subtitle: "GeoStack · course 16 of 16 · 14 December 2026 · outline"
short_title: "16 · Earth system chemistry and biology"
description: "What reacts, how fast, and who is doing it? Physics for Earth scientists teaches transport: how stuff moves. This course teaches the reaction term: how stuff is made, transformed and destroyed, by molecules and by living things. The thread is the methane budget, from the microbes and rocks that make it to the OH radical that destroys it."
label: "course-chemistry-biology"
date: "2026-12-14"
keywords: ["biogeochemistry", "atmospheric chemistry", "kinetics", "redox", "microbial methane", "ecosystems", "isotopes", "methane budget"]
numbering:
  figure: true
  table: true
---

+++ {"part": "abstract"}

What reacts, how fast, and who is doing it? Physics for Earth scientists teaches transport: how stuff moves. This course teaches the reaction term: how stuff is made, transformed and destroyed, by molecules and by living things. The thread is the methane budget, from the microbes and rocks that make it to the OH radical that destroys it.

+++

:::{note}
This page is the course's outline: every chapter has its heading and its one-line gist, and the cards are filled in to the card format at the end of the page as the course is built.
The knowledge base's seed strategies point at these headings.
:::

> **Guiding question.** What reacts, how fast, and who is doing it?

**TL;DR.** Every Earth-system tracer obeys the same equation, $\partial_t C + \vect{u}\cdot\nabla C = D\nabla^2 C + R(C)$. Here $C$ is a concentration, $\vect{u}$ the flow velocity, $D$ the diffusivity and $R(C)$ the net rate at which chemistry and biology make or destroy it. The physics course teaches every term except $R$. This course teaches $R$: first as chemistry (equilibrium, kinetics, photochemistry), then as biology (metabolism, populations), then both together as global cycles you can measure from space.

**ELI5.** Physics tells you where the river carries the dye. This course tells you why the dye fades, who's eating it, and who keeps pouring more in.

**Size.** 27 chapters (0–26), 22 core, 7 parts, plus a capstone. Foundations layer, after Physics for Earth scientists.

**Start here.** Chapter 11, *The reaction term*. It shows where everything in this course plugs into the transport equation you already know.

(course-chemistry-biology-running-example)=
## Running example: the methane budget, from source to sink

One molecule of methane, followed from birth to death, then multiplied by a planet.

| Stage | What happens | Chapters |
|---|---|---|
| **Source** | Microbes in a wetland, or heat and pressure in rock, make methane | 6, 15, 16, 17 |
| **Release** | Bubbles, diffusion and leaks carry it out of soil, water or a pipe | 4, 11 |
| **Air** | Wind mixes it; chemistry starts working on it | 11, 12 |
| **Sink** | OH radicals destroy most of it within about a decade | 8, 9, 12, 13 |
| **Fingerprint** | Isotopes and ethane say which kind of source it came from | 25 |
| **Budget** | Bottom-up inventories meet top-down atmospheric inversions | 10, 24, 26 |

**Ocean route thread.** The Mediterranean marine heatwave from the physics course comes back: carbon chemistry, gas exchange and the plankton bloom that the heat starts and then kills (ch. 4, 5, 20–22).

(course-chemistry-biology-the-emergence-ladder)=
## The emergence ladder

Chemistry and biology are not "complicated physics". Each rung keeps the physics below it, but swaps intractable microscopic detail for new state variables, and brings new ways to fail.

```{mermaid}
flowchart TB
  P["Physics: conservation and symmetry; fields, particles, continua"]
  C["Chemistry: bonding, free energy, reaction networks; state: concentrations, rates"]
  B["Biology: information, homeostasis, evolution; state: biomass, populations"]
  E["Earth system: biogeochemical cycles; state: reservoirs, fluxes, lifetimes, isotope ratios"]
  P -->|"+ many electrons + statistical ensembles"| C
  C -->|"+ heritable code + fuel burning + selection"| B
  B -->|"+ planetary transport"| E
```

(course-chemistry-biology-the-four-layer)=
## The four-layer loop here

Same loop as Physics for Earth scientists (see there; not repeated). In this course it looks like this:

| Layer | In chemistry | In biology |
|---|---|---|
| **L1 Laws** | Free energy and chemical potential; transition-state theory | Far-from-equilibrium thermodynamics; information flow; selection |
| **L2 Limits** | Born–Oppenheimer ($m_e \ll m_N$); mass action ($N \to \infty$); QSSA; Damköhler number | Michaelis–Menten and Monod; Hill functions; compartment and population models |
| **L3 Margins** | Thermodynamics vs kinetics; lifetimes and feedbacks; runaway | Growth vs robustness; thermal tolerance; when $N$ is too small for ODEs |
| **L4 Build** | Handed on: top-down inversion (ch. 26) is the only L4 chapter | Handed on to Mathematical modelling and Operators |

Symbols: $m_e$ is the electron mass, $m_N$ a nuclear mass and $N$ the number of molecules or organisms. QSSA is the quasi-steady-state approximation.

(course-chemistry-biology-routes)=
## Routes

- **Atmosphere route:** methane end to end (source, sink, fingerprint, budget).
- **Ocean route:** carbon, gas exchange and plankton in the marine heatwave.

| Tag | Meaning |
|---|---|
| `both` | Core on both routes |
| `atm` | Default on the atmosphere route, elective on the ocean route |
| `ocean` | Default on the ocean route, elective on the atmosphere route |

(course-chemistry-biology-the-maths-spine)=
## The maths spine, extended

Uses the shared spine defined in Physics for Earth scientists. Chemistry and biology bring four tools to the centre:

| Tool | In chemistry | In biology | Maths for Earth Scientists | Maths box |
|---|---|---|---|---|
| **Nullspaces** $\gvect{\ell}^\top \mat{S} = 0$ and $\mat{S}\vect{v} = 0$ | Conserved quantities of a reaction network ($\gvect{\ell}^\top \mat{S} = 0$) | Steady-state metabolism, flux balance ($\mat{S}\vect{v} = 0$) | M11 Systems and vibrations | Linear programming (ch. 10) |
| **Dynamical systems and bifurcations** | Autocatalysis, oscillating reactions, runaway | Blooms, crashes, tipping points | M13 Dynamic processes | Bifurcations (ch. 20) |
| **Stochastic processes** | Rare barrier crossings | Small populations, extinction | M15 Randomness, hazard and space | Master equation and Gillespie (ch. 23) |
| **Graphs and networks** | Reaction mechanisms | Food webs, metabolic networks | M12 Networks, grids and meshes | — |

Here $\mat{S}$ is the stoichiometry matrix (species × reactions), $\vect{v}$ the vector of reaction rates and $\gvect{\ell}$ a vector of weights on the species: a combination $\gvect{\ell}^\top \vect{c}$ of the concentrations is conserved whatever the rates when $\gvect{\ell}^\top \mat{S} = 0$, while $\mat{S}\vect{v} = 0$ says the rates hold the network in a steady state. Information theory and evolutionary game theory appear only in elective ch. 19, as maths boxes.

(course-chemistry-biology-contents)=
## Contents

(course-chemistry-biology-part1)=
## Part I · What's new beyond physics

**TL;DR.** Why chemistry and biology need their own state variables. The question comes first, then the emergence ladder, then the one quantum result chemistry stands on: nuclei are so much heavier than electrons that molecules have definite shapes and energy landscapes.

**ELI5.** Atoms are Lego bricks with sticky studs. Physics explains the stickiness. Chemistry is what you can build with it, and biology is the bricks building copies of themselves.

(course-chemistry-biology-ch0)=
### 0 · Question first

**Core** · Coupled · L1 · route both · stages Budget

What reacts, how fast, who does it, and how sure do we need to be.

(course-chemistry-biology-ch1)=
### 1 · The emergence ladder

**Core** · Coupled · L1–L2 · route both · traditionally philosophy of science

New state variables at each rung, and what each one hides.

(course-chemistry-biology-ch2)=
### 2 · Bonds in one chapter

**Core** · Quantum · L2 · route both · stages Fingerprint · traditionally physical chemistry

Born–Oppenheimer, potential energy surfaces, why molecules have shapes and absorb light.

(course-chemistry-biology-part2)=
## Part II · Equilibrium: where things want to go

**TL;DR.** Free energy decides which way a reaction would go if given forever. This part covers gas–liquid partitioning (how methane and CO₂ move between air and water), the carbonate system that sets ocean pH, and the redox ladder. The ladder explains why microbes only make methane once every better electron acceptor is used up.

**ELI5.** Every reaction is a ball on a hillside, and equilibrium is the bottom of the valley. Microbes are hungry and always pick the steepest slope first. Methane is what they make when only the gentlest slope is left.

(course-chemistry-biology-ch3)=
### 3 · Free energy and chemical potential

**Core** · Thermo · L1 · route both · traditionally chemical thermodynamics

$\Delta G = \Delta H - T\Delta S$, equilibrium constants.

(course-chemistry-biology-ch4)=
### 4 · Gases and solutions

**Core** · Thermo · L2 · route both · stages Release · traditionally physical chemistry

Henry's law, solubility, air–sea and soil–air exchange.

(course-chemistry-biology-ch5)=
### 5 · The carbonate system

**Core** · Thermo · L2 · route ocean · traditionally aquatic chemistry

pH, alkalinity, ocean acidification.

(course-chemistry-biology-ch6)=
### 6 · The redox ladder

**Core** · Thermo · L2 · route both · stages Source · traditionally geochemistry

O₂ → NO₃⁻ → SO₄²⁻ → CO₂: why methane is made last.

In ch. 3: $\Delta G$ is the Gibbs free-energy change, $\Delta H$ the enthalpy change, $T$ the temperature and $\Delta S$ the entropy change.

(course-chemistry-biology-part3)=
## Part III · Kinetics: how fast it gets there

**TL;DR.** Equilibrium says where, kinetics says when. This part covers rate laws from counting collisions, the Arrhenius barrier that keeps favourable reactions frozen, and timescale separation (QSSA, stiffness). It builds reaction networks as matrices and ends by putting $R(C)$ into the transport equation. There, the Damköhler number (reaction speed vs transport speed) decides which one wins.

**ELI5.** A ball can sit behind a little bump for ages even though the valley is right there. Kinetics is the study of bumps. Catalysts are tunnels through them.

(course-chemistry-biology-ch7)=
### 7 · Mass action and rate laws

**Core** · Thermo · L2 · route both · traditionally chemical kinetics

Collisions become ODEs in the limit $N \to \infty$.

(course-chemistry-biology-ch8)=
### 8 · Barriers

**Core** · Thermo · L1–L3 · route both · stages Sink · traditionally chemical kinetics

Arrhenius, transition-state theory, catalysts; thermodynamics vs kinetics.

(course-chemistry-biology-ch9)=
### 9 · Fast and slow

**Core** · Thermo · L2 · route both · stages Sink · traditionally chemical kinetics

QSSA, chemical families, stiffness.

(course-chemistry-biology-ch10)=
### 10 · Reaction networks

**Core** · Coupled · L2 · route both · stages Budget · traditionally systems chemistry

Stoichiometry matrices; conserved quantities, $\gvect{\ell}^\top \mat{S} = 0$, and steady states, $\mat{S}\vect{v} = 0$.

(course-chemistry-biology-ch11)=
### 11 · The reaction term

**Core** · Flow · L2 · route both · stages Release, Air · traditionally chemical reaction engineering

The advection–diffusion–reaction equation, the Damköhler number, box models.

In ch. 8, the Arrhenius rate is $k = A e^{-E_a/(k_B T)}$, where $k$ is the rate constant, $A$ a prefactor, $E_a$ the activation energy and $k_B$ Boltzmann's constant.

(course-chemistry-biology-part4)=
## Part IV · Atmospheric chemistry

**TL;DR.** Sunlight splits molecules and creates OH, the atmosphere's detergent. OH destroys most methane, so methane's lifetime is set by OH. There is a feedback: more methane uses up OH, which lengthens methane's own lifetime. So the time a pulse of methane takes to decay is not the same as methane's average lifetime.

**ELI5.** The sky has a cleaning crew (OH) made fresh every day by sunlight. Methane is one of the messes it cleans. Make more mess and the crew is spread thinner, so every mess sticks around longer.

(course-chemistry-biology-ch12)=
### 12 · Photochemistry

**Core** · E&M · L2 · route atm · stages Air, Sink · traditionally atmospheric chemistry

Photolysis, actinic flux, the ozone–OH engine.

(course-chemistry-biology-ch13)=
### 13 · Methane's lifetime

**Core** · Thermo · L2–L3 · route atm · stages Sink · traditionally atmospheric chemistry

The OH sink, the methane–OH feedback, lifetime vs perturbation time.

(course-chemistry-biology-ch14)=
### 14 · Aerosols and surfaces

**Elective** · Thermo · L2 · route atm · traditionally aerosol science

Heterogeneous chemistry, particles as reactors.

(course-chemistry-biology-part5)=
## Part V · Life as chemistry

**TL;DR.** Living things are chemical engines held far from equilibrium by burning fuel. This part treats metabolism as redox, then follows the microbes that make methane (methanogens) and eat it (methanotrophs). It derives Michaelis–Menten uptake from QSSA, so biology arrives as a reduced model rather than a new set of facts. The electives cover the pillars specific to biology: switches, information and evolution.

**ELI5.** A living cell is a tiny factory that has to keep the lights on. Some of the Earth's tiniest factories run on leftovers and breathe out methane. Others eat it. The balance between them decides how much reaches the sky.

(course-chemistry-biology-ch15)=
### 15 · Metabolism as redox

**Core** · Thermo · L1 · route both · stages Source · traditionally biochemistry

ATP, life as a dissipative engine.

(course-chemistry-biology-ch16)=
### 16 · Microbial methane

**Core** · Thermo · L2–L3 · route atm · stages Source · traditionally microbial ecology

Methanogens, methanotrophs, temperature sensitivity ($Q_{10}$).

(course-chemistry-biology-ch17)=
### 17 · Uptake kinetics

**Core** · Thermo · L2 · route both · stages Source · traditionally enzyme kinetics

Michaelis–Menten and Monod, derived from QSSA.

(course-chemistry-biology-ch18)=
### 18 · Binding and switches

**Elective** · Control · L2 · route both · traditionally systems biology

$K_d$, Hill functions, feedback motifs.

(course-chemistry-biology-ch19)=
### 19 · Information and evolution

**Elective** · Coupled · L1 · route both · traditionally evolutionary biology

Sequence → structure → function; the replicator equation.

In ch. 16: $Q_{10}$ is the factor by which a rate rises for a 10 °C warming. In ch. 18: $K_d$ is the dissociation constant.

(course-chemistry-biology-part6)=
## Part VI · Populations and ecosystems

**TL;DR.** Scale from cells to populations, and the ODEs start to show bifurcations: blooms, crashes and tipping points. NPZ models (nutrient–phytoplankton–zooplankton) are the ocean's minimal ecosystem. The marine heatwave shows how physics (stratification) switches biology on and off. When populations get small, the ODEs fail and you need stochastic models.

**ELI5.** Plankton are the ocean's grass and zooplankton its sheep. Warm, still water is like a sunny field with too little rain: the grass booms, uses up the nutrients, and then everything crashes.

(course-chemistry-biology-ch20)=
### 20 · Population dynamics

**Core** · Control · L2 · route both · traditionally mathematical biology

Logistic growth, predator–prey, bifurcations.

(course-chemistry-biology-ch21)=
### 21 · NPZ models

**Core** · Flow · L2 · route ocean · traditionally biological oceanography

Blooms, light and nutrient limitation.

(course-chemistry-biology-ch22)=
### 22 · Heat and ecosystems

**Elective** · Coupled · L3 · route ocean · traditionally marine ecology

Thermal tolerance, bloom collapse, mass mortality.

(course-chemistry-biology-ch23)=
### 23 · Small numbers

**Elective** · Thermo · L2–L3 · route both · traditionally stochastic processes

Master equations, Gillespie, extinction risk.

(course-chemistry-biology-part7)=
## Part VII · Cycles and fingerprints

**TL;DR.** Zoom out to the planet: reservoirs, fluxes, residence times. Isotopes are the fingerprint: microbial, fossil and fire methane carry different δ¹³C, so mixing lines can attribute an atmospheric signal to its sources. The course ends where your monitoring work lives: reconciling bottom-up inventories with top-down inversions from satellites.

**ELI5.** Count the money in each bank, how fast it moves between banks, and stamp each coin with where it was minted. Then check whether the bank statements agree with what you see in the street.

(course-chemistry-biology-ch24)=
### 24 · Global cycles

**Core** · Coupled · L2 · route both · stages Budget · traditionally biogeochemistry

Carbon, nitrogen and methane as box models; residence time.

(course-chemistry-biology-ch25)=
### 25 · Isotopes

**Core** · Quantum · L2–L3 · route atm · stages Fingerprint · traditionally isotope geochemistry

Fractionation, δ notation, Keeling plots, source attribution.

(course-chemistry-biology-ch26)=
### 26 · Top-down meets bottom-up

**Core** · Coupled · L3–L4 · route atm · stages Budget · traditionally inverse modelling

Inverting the methane budget.

In ch. 25: δ¹³C is the per-mil departure of a sample's ¹³C/¹²C ratio from a reference standard.

**Capstone.** Close a regional methane budget, for example the Permian Basin. Combine a bottom-up estimate (oil-and-gas inventory plus wetland model) with a top-down estimate (satellite column plus box or transport model). Use isotopes to check the source split, then say which L2 reduction (QSSA, Monod, box mixing) is most likely to be breaking.

(course-chemistry-biology-pillar-coverage)=
## Pillar coverage

| Pillar | Chapters | Notes |
|---|---|---|
| **Bonding and molecular structure** | 2 | One chapter; orbitals and functional groups only as far as spectroscopy needs |
| **Free energy, chemical potential** | 3–6 | |
| **Transition-state theory, catalysis** | 8 | |
| **Born–Oppenheimer** | 2 | |
| **Mass action, QSSA** | 7, 9, 17 | QSSA reused to derive Michaelis–Menten |
| **Reaction networks** | 10 | |
| **Thermodynamics vs kinetics** | 8, 13 | |
| **Yield vs selectivity, runaway** | 8 | Runaway as the margin; yield and selectivity only briefly, since there are no plants to design |
| **Far-from-equilibrium life** | 15 | |
| **Information flow** | 19 | Elective |
| **Evolutionary dynamics** | 19 | Elective |
| **Binding, cooperativity, motifs** | 18 | Elective |
| **Compartment and population models** | 20–22, 24 | NPZ and box models instead of Hodgkin–Huxley and SIR |
| **Small-$N$ breakdown** | 23 | Elective: at geo scales $N$ is usually huge |
| **Speed vs accuracy, growth vs robustness** | 16, 22 | Thermal tolerance as the geo version |
| **Advection–diffusion–reaction operator** | 11 | The hinge of the course |

**Out of scope:** pharmaceutical synthesis, battery chemistry, synthetic gene circuits, neuroscience, PK/PD, and industrial separations. None of them touches a GeoStack application.

(course-chemistry-biology-chapter-card-format)=
## Chapter card format

1. Heading: core or elective · one-line gist · running-example stages
2. Lead paragraph, with a TL;DR and an ELI5
3. Builds on, including the Physics chapters it needs
4. **Law (L1)**, **Limit (L2)**, **Margin (L3)**: whichever apply
5. **Maths pulled in:** spine layer, Maths for Earth Scientists module, maths box, pass (1 or 2)
6. Geoscience, ML, GeoStack and related courses (folded)
7. Pitfall
8. Build exercise with a solution sketch

(course-chemistry-biology-hands-on-to)=
## Hands on to

| To | What |
|---|---|
| Mathematical modelling | Box models and NPZ as first models |
| Numerical methods | Stiff chemistry solvers; operator splitting of transport and reaction |
| Operators | Top-down inversion of the methane budget |
| Scientific ML | Learned closures for $R(C)$; emulators of chemistry |
| Physical systems engineering | Ch. 11 is where its reactor view of the atmosphere points |
