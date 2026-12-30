<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
    <img alt="GeoKnowledge" src="docs/assets/logo-light.svg" width="420">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/jejjohnson/geoknowledge/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/jejjohnson/geoknowledge/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://jejjohnson.github.io/geoknowledge"><img alt="Docs" src="https://github.com/jejjohnson/geoknowledge/actions/workflows/pages.yml/badge.svg"></a>
  <img alt="Python 3.12+" src="https://img.shields.io/badge/python-3.12%2B-blue">
  <a href="https://pixi.sh"><img alt="Pixi" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/prefix-dev/pixi/main/assets/badge/v0.json"></a>
  <a href="https://opensource.org/licenses/MIT"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-yellow.svg"></a>
</p>

<p align="center">
  <a href="https://jejjohnson.github.io/geoknowledge/"><b>Docs</b></a> ·
  <a href="https://jejjohnson.github.io/geostack/system-map"><b>System map</b></a> ·
  <a href="docs/lenses/five_lenses.md"><b>Lenses</b></a> ·
  <a href="docs/courses/course_hub.md"><b>Courses</b></a> ·
  <a href="docs/design/knowledge_base_hub.md"><b>Knowledge base</b></a> ·
  <a href="https://github.com/jejjohnson/geostack"><b>GeoStack</b></a>
</p>

**What the GeoStack teaches and what it knows.**

[GeoStack](https://github.com/jejjohnson/geostack) is a set of JAX libraries for geophysical modelling, inference and data assimilation.
Here we keep everything about it that is not library code: how to look at a geoscience problem, how to learn the tools, and a knowledge base that takes a problem written as a sentence and says which methods answer it, why the others don't, and where in the libraries each method lives.
The site is at [jejjohnson.github.io/geoknowledge](https://jejjohnson.github.io/geoknowledge/).
How this repository, [GeoBench](https://github.com/jejjohnson/geobench), the libraries and [geoapps](https://github.com/jejjohnson/geoapps) fit together is on the [system map](https://jejjohnson.github.io/geostack/system-map), the entry page the four repositories share.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/geoknowledge_overview/geoknowledge_overview-dark.png">
    <img alt="One problem through the knowledge base: the sentence 'Estimate the methane flux of a point source from one hyperspectral scene, given the wind' with what it declares; its parse into four clauses (retrieve the column, convert its units, mask the plume, quantify the flux), each with every rival method and geokb's verdict on it, the chosen one lit; the first parse, which skipped the unit conversion, rejected; and the plan that comes out, its GeoBench error of -18 % to -6 % and the radtrax and plumax code behind it" src="docs/images/readme/geoknowledge_overview/geoknowledge_overview-light.png" width="100%">
  </picture>
</p>

## What is here

| Part | What it is | Start at |
| --- | --- | --- |
| Lenses | Five ways of looking at a geoscience problem (data levels, numerical methods, mathematical modelling, scientific ML, data engineering), each with background pages | [five lenses](docs/lenses/five_lenses.md) |
| Courses | Sixteen courses, from the maths and physics foundations to databases, orchestration and geo apps (three of them still outlines). Every chapter of the first thirteen has a card; 33 chapters are built as full pages whose code runs | [course hub](docs/courses/course_hub.md) |
| Applications | Methane, the ocean surface and land extremes, with their campaigns. They give the courses and the knowledge base their running examples | [application stack](docs/applications/application_stack.md) |
| Knowledge base | YAML entries in `kb/` and the `geokb` tool that checks them, selects methods and writes the strategy pages | [knowledge base](docs/design/knowledge_base_hub.md) |

## The knowledge base on one example

Take a question asked of every new methane detection:

> Estimate the methane flux of a point source from one hyperspectral scene, given the wind.

The knowledge base stores it as a sentence ([`estimate_methane_flux.yaml`](kb/domain/earth/methane/sentences/estimate_methane_flux.yaml)) that says what is known (Gaussian noise, a wind estimate with 10 % uncertainty, a forward model), what is asked (a flux with a calibrated interval) and what the answer may cost (an hour on a 16 GB workstation, 25 % error).
The sentence is parsed into a chain of four clauses, and every clause has a few rival methods, called strategies.
Running `pixi run python -m geokb select estimate_methane_flux` checks each rival against what the sentence declares:

| Clause | Chosen | Ruled out, and why |
| --- | --- | --- |
| Retrieve the column enhancement | matched filter | iterative least squares takes 4,810 s, over the hour; a band ratio gives a relative index, not ppm m |
| Convert ppm m to kg m⁻² | scale by a constant | three conversions that produce something else (heights, dimensionless groups, time scales) |
| Mask the plume | threshold | a learned segmentation needs a trained model, which the sentence does not declare; mixtures give probabilities, not one label per pixel |
| Quantify the flux | cross-sectional flux | the integrated mass enhancement declares an error of 0.52, over the 0.25 allowed |

The parse is checked as well as the methods.
The first parse we wrote skipped the unit conversion, and the knowledge base rejects it, because the retrieval gives ppm m while the mask expects kg m⁻².

Each chosen strategy points at the code that implements it, at a fixed commit: the matched filter is `ColumnEnhancement` in [radtrax](https://github.com/jejjohnson/radtrax) and the cross-sectional flux is `CrossSectionalFlux` in [plumax](https://github.com/jejjohnson/plumax).
Where [GeoBench](https://github.com/jejjohnson/geobench) has run the plan, selection prints the result beside it: over eight seeds of a synthetic Permian point source, the chain as the knowledge base states it (NumPy) came within −18 % to −6 % of the true rate, and the same chain through radtrax and plumax within −22 % to −9 % (geobench `74b102b`, [`evidence/geobench/`](evidence/geobench/) and its `geostack/` copy).

There are 212 sentences like this one across sixteen applications (methane, ocean, extremes, floods, the solid Earth, the ice, the climate, the water in the ground, the data catalogue and geo apps, an epidemic, the first that is not about the Earth, a drug in the blood, a person in training, a satellite watching the sea, cooking a joint of meat, and prices and jobs in one economy), 2,708 entries in all, and one generated page per strategy (306 of them) under [`pages/strategies/`](pages/strategies/).
The design is [knowledge_base.md](docs/design/knowledge_base.md), every sentence is drawn from the entries in [knowledge_base_sentences.md](docs/design/knowledge_base_sentences.md) and its pages, and seven are worked in full in [knowledge_base_worked.md](docs/design/knowledge_base_worked.md).

## Layout

```text
kb/
  core/               closed lists: verbs, question kinds, noun kinds, properties, criteria, connectives
  general/            nouns, strategies and principles any scientific computing uses,
                      and the shapes that come back in more than one system
                      (physics/, chemistry/, biology/, behaviour/ and made/ hold what only some systems
                      obey, evidence/ what a result lets us conclude)
  domain/earth/       a system: the rules it obeys, what its applications share, then one folder per application
  domain/population/  a second system, with one application so far, the epidemic
  domain/body/        a third system, one person's body, with a drug in the blood and a person in training
  domain/observing/   a fourth system, the one we build rather than find, with a satellite watching the sea
  domain/kitchen/     a fifth system, a kitchen, with a joint of meat in the oven
  domain/economy/     a sixth system, one country's economy, with its prices and jobs
  links/              how two systems meet: what observes, exchanges with or acts on what
  platforms/          where a sentence runs: memory, speed, languages
  implementation/     where GeoStack implements each strategy, by repository, commit, file and line
evidence/geobench/    GeoBench metrics files, copied with the commit they came from
pages/strategies/     one page per strategy, generated from the entries
src/geokb/            the tool: validate, select, render, lexicon, figures, reuse, fragment, evidence
tests/                the sentences end to end, and the tool
docs/                 the site: lenses, courses, applications, the knowledge base's design
notebooks/            the builds behind the background pages and course chapters
```

Its problems are written on four levels: the grammar (`core/`), what is universal (`general/`), a system (`domain/earth/`) and an application (`domain/earth/ocean/`).
An entry builds on its own level or one below it, never on another system or another application, and an application is offered only the kinds of rule it obeys; the validator enforces both ([the four levels](docs/design/knowledge_base_grammar.md#the-four-levels)).

## Running it

```bash
pixi install
pixi run kb-validate          # every reference resolves and every parse joins
pixi run kb-select            # the verdicts and plans for every sentence
pixi run kb-render            # regenerate pages/strategies/
pixi run test                 # the suite, with doctests
pixi run kb-lexicon && pixi run docs                 # the site, into _build/html
```

The notebooks import GeoStack libraries, so they run in GeoStack's environments from a checkout next to this one: `pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/<name>.py`.

## Limits

- Most costs are declared by hand, not measured. GeoBench has measured two flux methods and two detection tests, each on one synthetic scenario; selection shows those results but still ranks on the declared costs.
- Most sentences are checked and selected but never executed; the code they point at runs only where GeoBench has a scenario for it.
- Selection compares time, memory and error. Latency and human effort are recorded and not yet compared.

## Working on it

The rules for every agent and contributor are in [AGENTS.md](AGENTS.md): the layout, the checks to run before a pull request, and which file in `.claude/rules/` holds the contracts for the entries, the package and the pages.
