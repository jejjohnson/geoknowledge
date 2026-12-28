---
title: "Entries"
subtitle: "Knowledge base · design · built · 14 December 2026"
short_title: "Entries"
label: "design-knowledge-base-entries"
description: "How a word is stored: the entry format, notations in TeX, NumPy, JAX and SQL, links to GeoStack code, the rules against bloat, and the pages generated from entries."
date: "2026-12-08"
---

+++ {"part": "abstract"}

Every word of the knowledge base is one YAML entry under `kb/`, stored once, and every page is generated from entries.
This page is the format, the notations a strategy is written in, the links that tie it to code, and the rules that keep the vocabulary small.

+++

## Entry format

Every word is one entry, stored once as YAML under `kb/`, and every page is generated from entries.
One format serves all parts; fields that don't apply are left out.
Eighteen parts exist: verb, question, requirement, criterion, noun, property, connective, principle, strategy, contract, clause, sentence, platform, scenario, implementation, dim, carrier and symbol.
No scenario is stored here: scenarios are entries of the bench (see [Evidence](#design-knowledge-base-evidence)).

:::{note} Built 15 Dec 2026 ([#40](https://github.com/jejjohnson/geoknowledge/issues/40))
A contract two or more strategies share is an entry of its own, part `contract`, and each strategy writes `contract: <id>`: 40 contracts for 92 of the 253 strategies, 39 in `kb/general/contracts.yaml` and one, the plume flux from column and wind, in the methane application (that one went inline again when the mass-enhancement method stopped reading the wind direction, so 39 are named today). The loader gives each strategy the named contract's inputs and outputs and keeps the name as `named_contract`, so every reader sees the same dict. The validator holds the rule both ways: a contract is named only when two strategies name it, and no two strategies write the same contract inline. Every plan is unchanged.
:::

A strategy, as stored (shortened):

```yaml
id: ime_flux
layer: domain                  # core | general | domain | implementation
part: strategy
rung: algorithm                # primitive | algorithm | model
verb: quantify_source          # one verb, core or narrower
aliases: [integrated mass enhancement, IME]
summary: >-
  A name for three steps: add up the plume's mass, measure the plume's length, and turn
  mass per length into a source rate with the wind speed.
hides: >-
  That the last step is an inversion, not an integral ...
math: "IME = A Σ_{n ∈ ℳ} ΔΩₙ;  L = √(N_ℳ A);  Q = U_eff IME / L"
steps: [masked_sum, steady_mass_balance]
connective: then

contract:                      # on arrays; units may hold free symbols
  inputs:                      # each with its symbol and the role it plays
    column_mass: {dims: [cell], units: "kg m-2", carrier: geoarray,
                  symbol: '\Delta\gvect{\Omega}', element: '\Delta\Omega_n', role: input}
    mask:        {dims: [cell], units: "1", dtype: bool, carrier: geoarray,
                  symbol: '\mathcal{M}', role: input}
    wind_speed:  {dims: [], units: "m s-1", symbol: 'U_\text{eff}', role: external}
  outputs:
    flux:        {dims: [], units: "kg s-1", symbol: Q, role: output}
where:                         # the symbols the contract does not hold
  - {symbol: A, means: "the area of one cell, from the grid's affine transform", role: constant}
  - {symbol: '\mathrm{IME}', means: the integrated mass enhancement, role: estimated}
  - {symbol: L, means: "the plume length, the square root of the mask's area", role: estimated}
settings: {length: sqrt_mask_area}

satisfies:                     # moods it can answer, each with what it needs
  - question: point_value
    requirement: best_estimate
  - question: distribution
    requirement: calibrated_interval
    preconditions: {wind_uncertainty_declared: true}

costs:                         # expressions in the sentence's size symbols
  time:     {expr: "4*P", basis: illustrative}
  memory:   {expr: "2*P", basis: illustrative}
  accuracy: {expr: "0.5", basis: code_default}
exercised_in:                  # where the bench ran it; the numbers stay in the file
  - scenario: permian_point_source_v1
    realism: referee
    evidence: geobench/permian_point_source_v1.json
    sentence: estimate_methane_flux
    plan: [matched_filter, scale_by_constant, threshold_mask, ime_flux]

guarantees: {reproducibility: true, differentiability: false, splittability: []}
requires: [sampling_adequacy, error_propagation, units_bookkeeping]   # principles
notations:
  numpy: "wind_speed * (column_mass[mask].sum() * cell_area) / plume_length"
checked:                       # a translation run against another, and how closely
  - notation: numpy
    against: jax
    by: {repo: jejjohnson/geobench, commit: ad58345…, test: "tests/kb/test_methane_geostack.py::…"}
    tolerance: the baseline's relative flux error within 0.10 absolute, on one seed
sources:
  - "Varon et al. (2018), Atmos. Meas. Tech. 11, 5673–5686, doi:10.5194/amt-11-5673-2018"
```

A few fields carry most of what running the sentences taught.

- **`basis` on every cost.** A cost says where its number comes from: `illustrative` (chosen by hand), `code_default` (what the linked code reports), `data_dependent` when no number can be declared and the bench must measure it, `cited` (with its `source`), `derived` (with its `derivation`), `measured`, or `read` (a number a stated rule takes from a bench file, with its `evidence`, `scenario` and `reading`, such as a detector's `sensitivity` read as `smallest_detected: 0.9`; `geokb evidence` recomputes it). Time and memory are expressions such as `4*P`, turned into seconds and bytes with the platform's speed, so they can be compared with "within an hour". A cost expression may use `log2` for methods that halve or recurse.
- **A measured cost is a constant times a cited form.** It carries the `form` (`n*log2(n)`), the `source` that gives the form, the `notation` the bench timed and the `evidence` file, and its `expr` is `c*(form)`. A form may have two terms, `[g, f]`, when the source gives a lower-order term or the calls cost something fixed (the term `1`), and then its `expr` is `c1*(g) + c2*(f)`: the ratio of the two constants is the one under which the form spreads least, and the bench must have timed at least two more sizes than the form has terms, so the spread still tests it. The bench times the notation at sizes that bracket the sizes the clauses ask for, and the knowledge base fits `c`, in operations of the machine that ran it; the sentence's platform turns operations into seconds. `python -m geokb evidence` refits the constants from the file and refuses a constant that is not the fit, or a form whose ratio of cost to form spreads more than twice over the timed sizes; a file timed in rounds (geobench times each batch three times over, minutes apart, with the machine's rate measured beside each size) is judged with every earlier run of it the mirror keeps (`costs/history/`): the constants are fitted to each size's median over all their rounds, and the form must hold there and in most rounds. Time, memory, storage and requests may be measured without review, since they are facts about the code and the machine that ran it; a measured accuracy needs `reviewed`, because only review turns a bench number into a claim about the world ([rule 3](#kb-bench-rules)).
- **`exercised_in` names the plan.** The bench runs a chain, so the pointer says which one, and holds no number.
- **`checked` names the test.** A translation checked against another names both notations (the first one the strategy is written in), the bench's test at a full commit and the tolerance it held; the validator checks the shape, and `tests/test_rosetta.py` checks the test exists at that commit when a geobench checkout is at hand.
- **`sources` are published work by others.** Every strategy and every principle cites the papers, books, standards or documentation it comes from, with a DOI, an arXiv number or an address where there is one, and a short note in brackets when the title does not say what it supports. Our own pages and bench runs are never a source: a number we measured is evidence, and stays in `exercised_in` or in what the entry hides. Where no published source backs a claim, `unsourced:` says why in place of `sources` (`tests/test_completeness.py`).
- **`hides`.** What a reader of the name alone would get wrong.

:::{note} Decided 14 Dec 2026, not built yet
Five accuracy claims that decide between methods were reviewed ([#14](https://github.com/jejjohnson/geoknowledge/issues/14)):

- The two flux methods are **cited**, 0.12 each, the upper end of the relative error @varon2018 report (8–12 % and 5–12 %); the absolute floor and the wind's error go into what each hides.
- The matched filter and iterative least squares are **`data_dependent`**: no source gives either as one relative error, so a plan with either has no known total error.
- The perturbation Jacobian and the backward footprint are **derived**, 0 against the transport model whose Jacobian each computes; the footprint emulator is `data_dependent` until the bench measures it.
- Conjugate gradients and the Cholesky solve are **derived** by one rule, the condition number κ times the relative residual or the unit roundoff (`kappa*0.000001`, `kappa*1.1e-16`); κ joins the sizes as a symbol a clause binds.
:::

The other parts use fewer fields.

| Part | Its own fields |
| --- | --- |
| noun | `kind` or `is`, `dims`, `properties`; a compound has `parts` and `main` |
| clause | `verb`, `input`, `given`, `output`, `preserves`, `question`, `bindings` |
| sentence | `text`, `question`, `declares`, `given`, `residue`, `sizes`, `budgets`, `platform`, `parses`, `alternatives`, `read_more` when a page outside the knowledge base explains the method (its `title` and `url`), `compose` when it overrides a chain rule, and `also_on` when it is asked on other platforms too |
| platform | memory and arithmetic rate per worker, bytes per number, workers, seconds per request to its store, languages |
| scenario | kept with the bench, in geobench |
| implementation | `strategy`, `repo`, `commit`, `symbols` (file, name, line), `status`, `differs` |
| principle | `statement`, and `reveals`: what its absence looks like from outside |
| symbol | `topic`, `object`, `name`, `macro`, `unicode`, `shape`, `units`, `role`, `meaning`, `code`, `classic`, `avoid`, `see_also`, `source`, `open`: one symbol of the house notation ([Notation](#design-knowledge-base-notation)) |

**Links to code.**
An implementation entry ties a strategy to the function that implements it, at a fixed commit, and says how the code differs from the entry.

```yaml
id: plumax.ime_flux
strategy: ime_flux
repo: jejjohnson/plumax
commit: 2a337fc6...
status: run                    # read | run | not_found
symbols:
  - {path: src/plumax/geo/_src/plume.py, name: IMEEstimate, line: 802}
differs: >-
  The plume length is the largest distance between plume pixels ... The mass sum and the
  mass balance are inside one operator; only the length is a function of its own.
```

`read` means the code was checked by eye, `run` that the bench executes it, and `not_found` records a search that found nothing, with what was searched.
The `differs` text is where the knowledge base and the code correct each other: it changed two numbers in the entries, and it produced two design issues in plumax.

**Problem and run.**
A sentence entry mixes the problem (its text and parses) with one run of it (sizes, budgets, platform), though one problem is run many times.
The decided way out is the phrase, a sentence with no run fields ([Syntax](#kb-syntax), [#42](https://github.com/jejjohnson/geoknowledge/issues/42)).

## Languages

Every strategy has one math entry, one contract of dimensions and units, and any number of code entries (notations): NumPy and SciPy, JAX, SQL, Rust, and whatever comes next.
Math says what it is.
The contract says what goes in and comes out.
Each notation is one way to write it, and every notation must honour the same contract.
The mood is not a language: it is an input that picks the strategy.

Worked entry: *map sea level by optimal interpolation* (verb: map, under Estimation).
Symbols, with shapes for $N$ grid cells and $M$ observations: $\boldsymbol{\mu}_x \in \mathbb{R}^{N}$ is the prior mean of the field, $\mathbf{y} \in \mathbb{R}^{M}$ the observations, $\mathbf{H} \in \mathbb{R}^{M \times N}$ the observation operator that samples the grid at the observation points, $\boldsymbol{\Sigma}_x \in \mathbb{R}^{N \times N}$ the prior covariance, $\boldsymbol{\Sigma}_\varepsilon \in \mathbb{R}^{M \times M}$ the observation-error covariance, $\mathbf{G} \in \mathbb{R}^{N \times M}$ the gain and $\boldsymbol{\mu}_{x \mid y} \in \mathbb{R}^{N}$ the posterior mean.

$$
\mathbf{G} = \boldsymbol{\Sigma}_x \mathbf{H}^\top ( \mathbf{H} \boldsymbol{\Sigma}_x \mathbf{H}^\top + \boldsymbol{\Sigma}_\varepsilon )^{-1}
$$

$$
\boldsymbol{\mu}_{x \mid y} = \boldsymbol{\mu}_x + \mathbf{G} ( \mathbf{y} - \mathbf{H} \boldsymbol{\mu}_x )
$$

| Language | Entry |
| --- | --- |
| Math | the two equations above |
| Contract | observation values (obs), observation locations (obs, coord), grid locations (cell, coord) → mean (cell), variance (cell); values in the field's units, variance in those units squared |
| NumPy and SciPy | `K_gX @ solve(K_XX + noise * eye(M), y)` |
| JAX | the same line with a lineax solve, so it traces under `jit` and differentiates |
| SQL | none: dense linear algebra has no natural SQL form |

The contract is written on arrays with free unit symbols, such as `{value}` and `{length}`, so that one strategy serves sea level in metres and any other field.
The clause that uses it fills the symbols in ([Selection](#design-knowledge-base-selection)).

The verb "map" has a math entry too, but only a signature: from observations on a point set to a field on a grid.
The equation belongs to the strategy.

A missing notation is information, not a gap to fill: it says which languages suit which strategies.
The pattern runs the other way too.
"Average sea surface temperature by region" (Accumulation) is natural in SQL (`GROUP BY`), pandas, xarray and Polars, and awkward in raw JAX.

**Notation follows scale.**
In memory is NumPy or JAX; at rest is SQL or DuckDB; served to users is Rust or TypeScript.

**Symbols, roles and code agree.**
A strategy may name, for each argument of its contract, the `symbol` its maths writes it with, the `role` it plays (input, external input, parameter, constant, state, estimated or output, the roles of the background pages), its `dtype` (float unless it says `int`, `bool`, `complex`, `str`, `time` or `any`) and, for a stacked argument, the `element` its equations index ($\mat{Y}$ and $\vect{y}_n$). An element with an `index` stands for a family, as a `where` entry does: the trajectory's $\vect{x}_t$ with `index: [t]` covers $\vect{x}_0$.
Its `where` list names the symbols the contract does not hold, with what each means, its shape and its units (an entry with `index: [k]` stands for a family, so `\mu_k` covers `\mu_1` and `\mu_2`); its `sizes` give a size symbol for each dim the clause binds (`{term}` has $N_\mathcal{Q}$).
The other dims come from a closed vocabulary (`kb/core/dims.yaml`), each with its size symbol. They are the maths' names, where a domain is one flattened index: `obs` for what is observed ($N_{\Omega_y}$, the pixels of an image and scattered points alike), `cell` for the state ($N_{\Omega_x}$), and the rest of python-style's dims. A general method that works on any field takes a placeholder (`{element}`), and the clause fills it from its nouns; a method tied to one domain names it (a retrieval reads `obs`). An argument with `many: true` lets its placeholder stand for several axes, so a cell on a day is one element, and its type is variadic (`Bool[Array, "*element"]`).
Where the data is, the carrier says (`kb/general/carriers.yaml`), in its own axis names: a GeoArray on an affine grid (`y x`), a GeoSwath in sensor geometry (`row col`), a GeoPoints set (`obs`) or a gridax CField on a model grid; each carrier maps the vocabulary's dims to its own. Whether the data is observed or the state is the maths' to say, in its symbols and roles, so no carrier stands for a role. An argument travels as a carrier only when the method reads what the carrier holds beyond the numbers, as the mass enhancement reads the cell area from a GeoArray; a column of a table says which table (`table: rows`), and the columns of one table are typed as one, `Table["element", key: Any, values: Float64]`.
The equations colour every symbol by its role with the site's macros (`\rIn{…}`, `\rOut{…}`, …), and the code is written in JAX and Rust for arrays and in DuckDB and Polars for tables.
A setting is not an input: the JAX form takes it keyword-only after the inputs, and the Rust form after them. A form that does not fit a method is left out with its reason, `absent: {rust: "a trained network: …"}`, rather than written for show. The validator holds the three together (`geokb._src.symbols.check`): every coloured symbol is declared with that role and every declared one is coloured somewhere; the JAX signature takes the inputs in order, typed as the contract types them, and returns the outputs; the Rust signature takes the inputs in order; the DuckDB and Polars forms name every column.
The first six are `budget_residual`, `matched_filter`, `ime_flux`, `group_by_aggregate`, `gev_return_period` and `gpd_poisson_return_period`; their JAX, Rust, DuckDB and Polars forms were each run once against NumPy and SciPy and agreed to rounding (the Rust matched filter with a stand-in for ndarray-linalg's solve). A NumPy line stays wherever the bench times it, since the measured costs name it.
The Lexicon draws such a strategy in three cards: the maths with each symbol in its role's colour and a table of the symbols (role, symbol, name, shape, unit), the contract as the code types it, and the code in tabs (JAX, Rust, DuckDB, Polars, then the stack's own code). A meaning in `where` is written in words, so the table reads without TeX.

**Translations are checked, not trusted.**
Two notations of one strategy must give the same output on the same input, within a tolerance set by the contract.
The bench in geobench checks two today: the methane chain runs its steps through radtrax and plumax, and the sea level bench runs its mapping step through kernellib and gaussx, and tests compare each with the NumPy notation. Each comparison is recorded as `checked` on the strategy it covers (`matched_filter`, `scale_by_constant`, `ime_flux`, `cross_sectional_flux` and `local_optimal_interpolation`), with the tolerance the test holds, and the Rosetta Stone marks it.
Most strategies still have a single NumPy line.

**One meaning, many forms.**
The knowledge base has one language, and it is about meaning; Python, C++, TeX and SQL are notations, and they are about form.
A matched filter is one concept, a whitened projection of each pixel's residual onto a target signature, and it can be written as an equation in TeX, a solve in JAX, a loop in C++ or a paragraph in English.
Linguists draw this line between meaning and form, and machine translation builds on it with an interlingua, one representation of meaning that every language is translated into and out of; the knowledge base plays that role.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="One meaning, four notations" style="max-width: 600px"><div class="gs-step gs-step-data"><span class="gs-name">The language: meaning</span><span class="gs-q">matched filter: a whitened projection of each pixel's residual onto a target; needs independent errors</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">written in</span></div>
<div class="gs-kb-grid"><div class="gs-step gs-step-none"><span class="gs-name">TeX</span><span class="gs-q">scene as Y ∈ ℝᴺˣᶜ</span><span class="gs-libs">ŵ = Σ⁻¹t / tᵀΣ⁻¹t</span></div><div class="gs-step gs-step-none"><span class="gs-name">JAX</span><span class="gs-q">scene as Array[obs, channel]</span><span class="gs-libs">lx.linear_solve(Σ, t)</span></div><div class="gs-step gs-step-none"><span class="gs-name">C++</span><span class="gs-q">scene as a 2-D mdspan</span><span class="gs-libs">cov.llt().solve(t)</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">SQL</span><span class="gs-q">scene as a table of pixel rows</span><span class="gs-libs">no natural form</span></div></div></div>

:::{div}
:class: gs-figcap
The matched filter is one concept, written four ways; each notation needs a binding for the nouns and a spelling for the steps, and SQL has no natural form for it (dashed).
:::
::::

Each notation needs a binding for the nouns (a noun as a type) and a spelling for the steps.
That gives two kinds of rule, and their names are kept apart.
**Grammar** is how concepts combine: a verb takes a noun with certain properties, and a precondition must hold for a strategy to apply; it decides whether a plan means something, and belongs to the language.
**Syntax** is how symbols are arranged: indentation in Python, templates in C++, `\frac` in TeX; it decides whether a text is well formed in its notation, and belongs to each notation.
A program can be well formed and still say something the grammar forbids, such as a matched filter on a scene whose errors are not independent; that is the gap the knowledge base exists to close.

| Piece | Is | Lives in |
| --- | --- | --- |
| The concept | meaning: what a strategy is, its steps, its preconditions | a dictionary entry |
| Its spellings | form: the same concept in TeX, NumPy, JAX, SQL, C++ | the entry's `notations` |
| Bindings | how a noun becomes a type in each notation: a scene as a JAX array or an xarray DataArray, a catalogue as a SQL table, a field as a C++ `mdspan` | a glossary per notation (proposed; see Open questions) |
| Each notation's own syntax and idioms | einx rather than `.T`, a solve rather than an inverse, macros in MyST | the style guides (`style-python`, `style-math`, `style-code-sketch`), not entries |
| Real programs | texts written in a notation | the stack: literature in that notation, linked from the entries |

Translation is not one to one.
Some concepts have no natural form in some notations (a matched filter in SQL), and some features of a notation have no word in the language (C++ templates, Python decorators).
The language needs a notation's feature only when it changes meaning or cost (precision, memory layout, laziness, parallelism), and those sit with the system constraints.
In this design *language* means the knowledge base's own language only; Python, C++, TeX and the rest are *notations* everywhere.

## Rules against bloat

These rules keep the vocabulary small enough to stay coherent.

1. **Closed lists at the top.** The eleven verbs, the question kinds, the noun kinds and the criteria don't grow without review. Everything new is a narrower version of an existing word. One addition has been made, and is marked proposed: `quantity`, a noun with no dimensions, because a flux is none of the other eight kinds.
2. **Second use.** A word enters the vocabulary only when two sentences need it. Until then it lives inside its sentence. A seed from a course is the one exception, and it is marked as such until a clause binds it (see [Seeds from the courses](#design-knowledge-base-seeds)).
3. **One word, many aliases.** regrid, resample and remap are one verb with aliases. An alias never gets its own entry.
4. **A named method is an alias for a phrase.** It gets an entry that lists its steps and what it hides; it is never a basic word.
5. **A step is an entry.** A method may not name a step that the knowledge base cannot describe.
6. **A method's verb is that of the step that produces its answer.** Integrated mass enhancement ends in a mass balance, so it is an inversion.
7. **Scale is an adverb.** The same word at rest or distributed is one entry with a scale adverb.
8. **Properties must bite.** A property is real only if it changes which strategies are allowed.
9. **Domain nouns are compounds.** A plume or a heatwave is a general noun plus properties until proven otherwise.
10. **Pages are generated.** No page restates a word; it links to it.
11. **No entry without an attestation** (proposed). A lexicographer adds a word because it turns up in use, and every entry cites where: a strategy should cite a sentence that selects it or a chapter that teaches it. The 11 strategies no sentence uses today are not wrong but unattested; they would stay on a list of candidates rather than count as coverage. A chapter shows a word is worth knowing; a sentence shows it is needed.

## Pages from entries

Views are the pages a use renders.
Nothing is authored as a page; every page is a query, so changing a word changes every page that uses it.

| View | Rendered for | Query | Status |
| --- | --- | --- | --- |
| Strategy page | document, learn | one strategy: its fields, its steps, what selection decides for it in each sentence, its code links, where the bench exercised it and what it found | built: `python -m geokb render` |
| Course page | learn | all words in one category, ordered by the principles they require, with sentences as exercises | not built |
| Campaign page | learn, decipher | a set of sentences about one application, parsed and selected | not built |
| Decision record | decipher | one sentence selected under a client's constraints, with every rejection and its reason | the `select` command prints it; no page |
| Gap report | improve | clauses with no allowed strategy, recurring residue, links not found | not built |
| Library docs, agent skills | document | the words one repo implements, with their rung | not built |

The strategy pages are in `pages/strategies/`, and a test fails when they are older than the entries.
A page is also a check on its entry: an entry with no contract, or a step with no entry, shows on the page as a hole.

The GeoStack courses and the three campaigns are still the larger test: if the knowledge base is right, they come out as queries instead of being hand-kept.
That claim is the least supported one here, because entries hold little prose.
