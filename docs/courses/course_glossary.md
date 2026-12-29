---
title: "Course glossary"
subtitle: "GeoStack · courses · the words the courses share, defined once"
short_title: "Glossary"
description: "The vocabulary of the GeoStack courses, defined once: how a course is built (running example, stage, chapter, build step, sketch, capstone, campaign, phase) and the terms several courses lean on. Every course page links its first use of a term here."
label: "course-glossary"
date: "2026-12-07"
keywords: ["glossary", "courses", "vocabulary"]
---

+++ {"part": "abstract"}

The vocabulary of the GeoStack courses, defined once.
The first group is how a course is built, the second is the geoscience every course leans on, and the third is the words for rock, water and heat that the practice problems use.
A course page links its first use of a term here, so a reader can check a word without leaving the page.

+++

(course-glossary-courses)=
## How a course is built

:::{glossary}
Running example
: The one problem a course follows from its first chapter to its capstone, drawn as a scene at the top of the course with numbered stages. Each course has its own, taken from one of the GeoStack applications.

Stage
: One step of a course's running example, numbered on its scene. A chapter names the stages it serves.

Core chapter
: A chapter that belongs to the standard course in its subject; the core chapters, read in order, make up the course for anyone who handles geoscience data.

Elective chapter
: A chapter that serves geoscience data, modelling or a platform beyond the standard course.

Build step
: The task at the end of a chapter that adds the chapter's piece to the running example.

Sketch
: A build step written as code: a sentence defining the symbols, a shapes header, then above each line its equation in Unicode with its units, then its shape. The sketches are not run.

Capstone
: A course's final project: its row in a campaign, one piece per phase.

Campaign
: One GeoStack application worked through six phases, each with its own data, model, pipeline and app; every course has a row in it.

Phase
: One of a campaign's six steps: explore, reference, learn, monitor, attribute, analyse.

Capstone bank
: The entry point to the campaigns, listing every course's project in each application: [the capstone bank](#course-capstone-bank).
:::

(course-glossary-geoscience)=
## Geoscience the courses share

:::{glossary}
Ellipsoid
: The smooth surface of revolution, set by a semi-major axis and a flattening, that positions and ellipsoidal heights are measured on; WGS84 and GRS80 are two.

Geoid
: The surface of equal gravity potential that mean sea level would follow without currents or tides; its height above the ellipsoid is the geoid undulation $N$.

Reference frame
: A realisation of a reference system by coordinates of real stations at an epoch, such as ITRF2020; the ground moves within it by centimetres a year.

Datum
: The agreed tie between coordinates and the Earth: an ellipsoid and how it is placed. A plate-fixed datum such as NAD83 moves with its continent.

Coordinate reference system
: A datum, a coordinate system and, if the coordinates are flat, a projection, usually named by an EPSG code. Its axis order is part of its definition.

Swath
: The strip of ground an instrument images as it moves, sampled in the instrument's own rows and columns rather than on a map grid.

Time scale
: A way of counting time: UTC with its leap seconds, TAI without them, GPS time offset from TAI by a fixed 19 s.

Data level
: How far a dataset has come from the instrument, from L0 telemetry to L5 derived products; see the [data levels lens](#lens-data-levels).
:::

(course-glossary-rocks)=
## Rock, water and heat

These are the words of the [Problem Bank](#course-problem-bank) that come back in many problems about the solid Earth and the water in it.

### Water in the ground

:::{glossary}
Porosity
: The share of a rock or soil that is gaps, between 0 and 1. Sand is about 0.3 to 0.4; fresh sea mud can pass 0.6.

Void ratio
: The volume of the gaps divided by the volume of the solid grains, $e = \phi/(1 - \phi)$ for a porosity $\phi$. Engineers prefer it because the grains do not change when the ground is squeezed.

Permeability
: How easily a rock lets any fluid through, in m², set by the size of its gaps and how they join. Sand is near $10^{-10}$ m² and shale below $10^{-18}$ m².

Hydraulic conductivity
: How easily a rock lets one fluid, usually water, through, in m/s: the permeability times $\rho g/\mu$. The same rock has a different one for oil.

Hydraulic head
: The height plus the pressure of groundwater, written as one height in metres, $h = z + p/(\rho g)$. It is the level the water would stand at in a well, and water flows from high head to low.

Water table
: The level below which every gap in the ground is full of water.

Infiltration
: Rain soaking into the soil. It is fast in dry soil and slows as the soil fills; what cannot soak in runs off.

Recession
: The slow fall of a river's flow in a dry spell, while it lives on water stored in the ground.
:::

### Rock under load

:::{glossary}
Stress
: The force on a surface divided by its area, in Pa. It has a part that presses on the surface and a part, the shear stress, that pushes along it.

Strain
: How much something has changed shape, as a share of its size, so it has no units.

Pore pressure
: The pressure of the water in the gaps of a rock or soil. If it carries more than a column of standing water would, it is called overpressure.

Effective stress
: The part of the load that the grains carry: the total stress less the pore pressure. It, not the total, decides whether ground slides or settles.

Compaction
: The loss of gaps as sediment is buried and squeezed. In a layer of clay under a building the same thing is called consolidation, and it lasts as long as the water takes to get out.

Diagenesis
: The changes that turn loose sediment into rock at modest heat and pressure: squeezing, cementing, and one mineral turning into another.

Poisson's ratio
: How much a block bulges sideways for each unit it is squeezed lengthways, about 0.25 for most rocks and close to 0.5 for something that cannot change its volume.

Viscosity
: How strongly a fluid resists being made to flow, in Pa s: about $10^{-3}$ for water, $10^{2}$ for runny lava and $10^{21}$ for the mantle.

Creep
: The slow flow of a solid under a steady load, as glaciers and the mantle do.

Isostasy
: The balance of a crust that floats on denser mantle: a high mountain stands on a deep root, as an iceberg stands on the ice below the waterline.

Flexural rigidity
: How strongly a plate resists bending, in N m. It grows as the cube of the plate's thickness, so a plate twice as thick is eight times as stiff.
:::

### Magma, waves and echoes

:::{glossary}
Dyke
: A sheet of magma that has frozen in a crack cutting across the layers of rock around it. One that follows the layers is a sill.

Diapir
: A blob of light rock, such as salt or hot mantle, that rises slowly through denser rock above it.

Epicentre
: The point on the ground straight above the hypocentre, the place underground where an earthquake began.

Moveout
: How much later an echo from a buried layer arrives at a microphone farther from the source. Its size gives the speed of sound in the rock above the layer.
:::

### Air, heat and gravity

:::{glossary}
Scale height
: The height over which the air's pressure falls to about a third (a factor $e$), roughly 7 to 8 km near the ground.

Relaxation time
: The time a system takes to lose about two thirds (a factor $e$) of a disturbance: days for the sea surface's temperature after wind, thousands of years for land after its ice melts.

Geothermal gradient
: How fast the ground warms with depth, about 25 to 30 K per km in ordinary crust.

Rayleigh number
: The push of a warm fluid's lift compared with what holds it back, its viscosity and its leaking of heat. Above a threshold near 1,000 the layer starts to churn.

Free-air correction
: The change in gravity from height alone, about 0.31 mGal less for each metre up.

Bouguer anomaly
: What is left of measured gravity after taking out the height of the station and the pull of the rock between it and sea level. It shows dense or light rock below.
:::
