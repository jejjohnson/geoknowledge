---
title: "Notation"
subtitle: "Knowledge base · design · step 1 built, conflicts settled · 19 December 2026"
short_title: "Notation"
label: "design-knowledge-base-notation"
description: "The house notation as entries: one symbol entry per symbol of the maths standard, taken out of the GeoStack skills, and the decisions that settled the conflicts between the skills."
date: "2026-12-19"
---

+++ {"part": "abstract"}

The house notation lived in the skills that write maths: `style-math` above all, and `style-python`, `style-code-sketch`, `derivation`, `explainer`, `repo-math-reference`, `repo-tutorials` and `six-step-cycle`, each with a copy of the part it needed.
This page moves it into the knowledge base, as one `symbol` entry per symbol, so that a page can be generated from it and an agent can look a symbol up instead of carrying its own copy.
It also lists the places where two skills disagreed, and how each was settled, so the skills can be brought in line before they are slimmed down to point here.

+++

## Why entries

Think of the CF conventions of a NetCDF file.
One standard table says that `sea_surface_height` is in metres, and every dataset points at the table instead of defining the name again.
The skills were the opposite: `style-math` defines $\gvect{\Sigma}_x$, `style-python` gives it a name in code, `explainer` repeats its role, and a derivation's reference page declares its own letters.
Each copy is right on the day it is written, and they drift apart afterwards; the nineteen conflicts below are what that drift looked like after a month.

The plan has three steps; this page was the first, and the other two are done.

1. Pull every notation rule out of the skills into entries, flag where two skills disagree, and settle each (this page).
2. Generate a Notation page from the entries, to read and refine.
3. Write a lookup index from the entries, and slim the skills down so they point to it.

## What an entry holds

A symbol is an entry of its own part, `symbol`, with an id that starts `sym.`.
It is filed with the other entries of its layer: the maths in `kb/general/symbols/`, one file per topic of `style-math`'s references, the physical symbols in `kb/domain/geoscience/symbols.yaml`, and the methane retrieval's in `kb/domain/geoscience/methane/symbols.yaml`.

```yaml
- id: sym.prior_cov
  layer: general
  part: symbol
  topic: role_families
  object: matrix
  name: covariance of the state (prior, background, forecast)
  macro: '\gmat{\Sigma}_x'
  unicode: Σ_x
  shape: '\mathbb{R}^{D_x \times D_x}'
  meaning: The covariance of x; the subscript names the random variable. ...
  code: {name: prior_covariance, dims: [state, state]}
  classic: ['\mathbf{B} (DA)', '\mathbf{P}^f (DA)', '\mathbf{S}_a (Rodgers)']
  see_also: [sym.prior_precision, sym.cov_y, sym.posterior_cov]
  source: [style-math §4, style-math references/crosswalks.md, style-python §6]
```

:::{table} The fields of a symbol entry.
:label: tbl-notation-fields

| Field | Holds | From |
| --- | --- | --- |
| `topic` | the topic, from a closed list: typography, roles, role families, indices, linear algebra, probability, extremes, stochastic processes, functions, calculus, neural operators, optimisation, kernels, geoscience, methane | the files of `style-math`'s `references/` |
| `group` | for a roles symbol only, its chunk: coordinates, geometries (the general domains), fields (each role on its part of them), vectors (a field sampled on its geometry), stacks, other | N20 |
| `object` | what the symbol is, from a closed list (scalar, vector, matrix, set, function, operator, density, …, and `convention` for a rule rather than a letter) | `style-math` §1, §2 and §6 |
| `name`, `meaning` | the words for it, and what it means, with the reasons the standard gives | the skill's prose |
| `macro` | the LaTeX, written with the site's kind-named macros (`\vect`, `\mat`, `\gvect`, `\gmat`, `\op`) | `style-math` §2 |
| `unicode` | the form for code comments and docstrings | `style-math`'s `references/targets.md` |
| `shape`, `units` | its shape, and its units where it has them | the skill's tables |
| `domain` | for a field, the part of each domain it is known on (`\vect{s} \in \Omega_x, t \in \mathcal{T}_x`), kept out of the symbol itself | N20 |
| `role` | for a variable, its role in a method, from the roles a strategy's symbols already take (input, external, parameter, constant, state, estimated, output) | `style-math` §3, `explainer` §4 |
| `code` | its name in code and the dims of its type, each dim from `kb/core/dims.yaml` | `style-python` §3 and §6 |
| `classic` | the letters papers use for it, to be quoted only when citing | `style-math`'s `references/crosswalks.md` |
| `avoid` | forms never to write, such as `^*` for an optimum | the skill's "never" rules |
| `see_also` | the symbols to read beside it; a physical symbol points to the general symbol its letter collides with | |
| `source` | the skill and the section each fact was taken from | |
| `open` | the conflicts that touch the entry while they are unsettled | this page |
| `decided` | the settled conflicts that changed the entry, which the table of decisions below records | this page |

:::

The validator checks what can be checked: the closed lists, every `see_also` naming an entry in the same layer or a more general one, every `code` dim in the dims vocabulary, every `source` naming a known skill, and the forms `style-math` forbids (`\bm`, `\operatorname`, `^*`, spacing macros in the macro, mathematical bold letters or ᵧ in the Unicode).
What it cannot check is the same as what `style-math`'s checker cannot: whether a page uses a letter for one role only.

## What came out

The 239 entries cover `style-math` whole (its principles, the variable roles and role families, the quick reference, the vocabularies and its ten reference files), the code names and dims of `style-python`, and the symbols the other skills declare that `style-math` does not: the Beer–Lambert symbol table of `derivation`'s reference page, the running example E1 of `explainer`, the approvals for ensemble methods in `targets.md`.
The rules that are not a letter (bold follows the shape, one parameterisation per page, the order of subscripts) are entries too, with `object: convention`, so the generated page can show them beside the symbols they govern.

`style-code-sketch`, `repo-math-reference` and `repo-tutorials` add no symbol of their own: they point at `style-math` and add form (where a shape goes, the columns of a notation page, the `docs/notation.yml` of a tutorial series).
That form is not notation, so it stays in those skills.

## Decisions

Nineteen conflicts came out of step 1, between skills (N1, N3 to N12, N15), inside `style-math` (N2, N13, N14, N16 to N18) and beyond the skills (N19).
They were settled one by one on 19 December 2026 (N20, a set of roles the skills never named, N21, the clash of wavelength and longitude it uncovered, N22, the maps between geometries, and N23, the solvers, were added on 20 December), each against its alternatives; the entries now hold the decided form and carry the number in `decided`.
The last column is what has to change outside this repository to match: the skills in the geostack plugin (`plugins/geostack/skills/`) and in jejagents, and a few docstrings in the libraries.

:::{table} How each conflict was settled.
:label: tbl-notation-decisions

| # | What | Decided | Follows in |
| --- | --- | --- | --- |
| N1 | Longitude and latitude | λ longitude, φ latitude everywhere, as in geophysical fluid dynamics; ϑ is dropped. A spherical-harmonic page that needs the physics angles says so and writes the colatitude π/2 − φ; code may write s_lon and s_lat. | `targets.md` (drop the approval of φ and ϑ), `geoscience.md` |
| N2 | The size of the ensemble | N_ℰ, defined as N_ℰ = \|ℰ\|, like every other count. | `targets.md`; gaussx's ETKF docstrings |
| N3 | ζ | ζ is only the relative vorticity. Inflation is the word-labelled constant c_infl, Σ_x ← c_infl Σ_x, so a QG ensemble page keeps both. | `targets.md` (drop ζ), `geoscience.md`; gaussx's ETKF docstrings (the argument is already `inflation`) |
| N4 | Unicode conditioning and subscripts | ∣ (U+2223) for conditioning everywhere, comments included; every letter subscript is ASCII (Σ_x, Σ_y, Σ_xy), Unicode only for digits, since there is no subscript y. | `targets.md` (the rule and its `Λ_x∣y` example), `style-python` §7 |
| N5 | κ | A bare κ is only the wavenumber. Extinction is β_ext (Petty, Liou), the column factor of `explainer` E1 is c_col, and the condition number is κ(A), always with its argument. | `geoscience.md`, `derivation`'s Beer–Lambert example, `explainer` E1 |
| N6 | ℓ | ℓ is only the lengthscale; the path length is written by its end point, τ = ∫₀^s_end β_ext ds. | `geoscience.md`, `derivation`'s Beer–Lambert example |
| N7 | L | Radiance keeps L; the plume length is L_plume = √A_plume (Varon et al. 2018) unless the page says otherwise, so Q = U_eff IME / L_plume. | `geoscience.md`, `explainer` E1 |
| N8 | The unit absorption spectrum | a = ∂ ln y / ∂α is the spectrum, J_h is the matched filter's Jacobian: J_h = a on a log-radiance cube, J_h = μ_y ⊙ a on a radiance cube. The target signature t of Thompson and Foote is a. | `geoscience.md`, `crosswalks.md`; radtrax's `unit_absorption_target` docstring (t to a) |
| N9 | T | T stays temperature. Transmittance has no letter: it is exp(−τ), and T_tr only where a page tabulates it. | `geoscience.md`, `derivation`'s Beer–Lambert example |
| N10 | The wanted quantity in the six-step cycle | `six-step-cycle` takes the standard: x for a state, θ for a constant, y = h(f(x; θ)) + ε and step 2 is p(x, θ ∣ y). The emulator is f̂(x; θ_emu), since a fitted function is an estimate. | `six-step-cycle`, `style-math`'s decorations row and `functions-and-calculus.md` |
| N11 | Dim names | The maths uses `style-python`'s dims: `explainer` writes `obs`, `channel` and `member` (row, col and band stay inside carrier types); `member` (a run of a model) and `draw` (a sample of a distribution) are split as in `kb/core/dims.yaml`; a GP's `input` has size D_x. | `explainer` §5, `style-python` §3, `repo-tutorials` |
| N12 | Sizes in plain text | N_ then the set's own letter and its subscript, no underscore between them: N_Ωx, N_𝒮y. Declared short forms stay allowed. | `style-code-sketch` (N_Sy to N_𝒮y), `targets.md` |
| N13 | α | α keeps the significance level and the enhancement; a detection page writes its test level as P_FA. Step sizes leave α (N14). | `optimisation.md`, `probability.md` |
| N14 | γ | γ is the step size, the variable in its subscript: γ_θ (learning rate), γ_x (state). A covariance's eigenvalues are variances σ²_d; a general eigenvalue is declared on its page. | `optimisation.md`, `indices.md` |
| N15 | Hyperparameters | Named components of θ, in an explainer's parameter row; a value set by hand is a word-labelled constant. A page with a hierarchy names the level (σ_θ) rather than taking a new letter. | `explainer`'s open questions, `style-math` §3 |
| N16 | B | B stays free. The diffusion covariance B_c is Σ_η,c = L_c Σ_b L_cᵀ, the model-noise covariance in continuous time, and Σ_η = ∫₀^Δt exp(F_c s) Σ_η,c exp(F_cᵀ s) ds ties it to the discrete one. | `probability.md` |
| N17 | u | u is only the exogenous input. The extreme-value threshold is y_thr and its exceedance rate ρ_thr; Coles' u is quoted only when citing. | `probability.md`, `crosswalks.md`; pyrox-xtreme's doctests (`u =` to `threshold =`) |
| N18 | Bold L and bold Q | The SDE's spectral density Q_c becomes Σ_b, the covariance rate of the Brownian motion (E[db dbᵀ] = Σ_b dt), so Q is only the Nyström matrix Q_XX. A bold L always carries a subscript: L_Σ for a Cholesky factor, L_c for the dispersion. | `probability.md`, `kernels.md`, `crosswalks.md` |
| N19 | The mean function of a GP | μ(x), and μ_X = μ(X) at the inputs, so prior and posterior means share one letter; Rasmussen and Williams' m(x) is quoted only when citing. | `crosswalks.md`; pyrox's `docs/notation.yml` |
| N20 | Roles the skills left out | Capitals stack every role (X, Y, U, Z, Θ for draws); the ensemble is X_ℰ with anomalies X̃_ℰ, members as rows; the augmented state is x_aug = [x; θ]; a gridded state stacks its variables, x = [x_v]_v∈𝒱_x, in an order the page states; any role can be a field with its letter, u(s, t) for a forcing field and y(s, t) for the observable; hyperparameters are named components of θ (N15) and constants are word-labelled or physical letters, each now a Roles entry; a prediction is ŷ_* with its posterior predictive. The Roles topic reads in six groups: coordinates; geometries, the general domains Ω, 𝒯, 𝒮 and 𝒫; fields, each declaring the part of them its role is known on (x(s, t) on Ω_x × 𝒯_x, u(s, t) on Ω_u × 𝒯_u, y(s, t, λ) on Ω_y × 𝒯_y × 𝒮_y, z(s) on Ω_z or no geometry); vectors (a field sampled on its geometry, x_t = x(S_x, t)); stacks; and the other roles. Found while viewing the notation on 20 December 2026. | `style-math` §3 and `references/indices.md` |
| N21 | λ, wavelength and longitude | Wavelength keeps λ. A page with a spectrum writes positions s_lon and s_lat, in the maths as in code; pages with no spectrum (geophysical fluid dynamics, spherical harmonics) keep λ and φ for longitude and latitude, as N1 decided. The Coordinates group gains the spectroscopic wavenumber ν̃ (cm⁻¹), the microwave frequency ν_freq, height and depth s_alt and s_depth, and the Fourier coordinates κ and ω. | `style-math` §3, `geoscience.md`, `indices.md` |
| N22 | Maps between geometries | A change of geometry is Π_{y←x}, destination ← source, so chains read right to left; it samples, regrids, averages over a footprint, aggregates in time or integrates over a band, and on vectors is a matrix of weights with adjoint Π_{y←x}ᵀ. An observation operator splits into physics then geometry, h = Π_{y←x} ∘ h_phys, with Jacobian H = Π_{y←x} H_phys. | `style-math` `functions-and-calculus.md` |
| N23 | Solvers as operators | ODESolve(f, x_t0, t_0, t_1; θ), PDESolve(ℱ, x(·, t_0), t_0, t_1; θ) and SDESolve(f, L, x_t0, t_0, t_1; θ): upright names, one argument order (what to integrate, the start, from, to; parameters), the scheme in words or a subscript. ODESolve over one step is f_Δt; PDESolve on a grid is ODESolve (method of lines); SDESolve with L = 0 is ODESolve. The flow map takes no letter. | `style-math` `functions-and-calculus.md` |

:::

### Open conflicts

None.
A conflict found later goes here as a bullet that opens with its number and what it is in bold, then what disagrees and where; the entries it touches carry its number in `open` until it is settled, when it moves to the table above.

### The copies of the skills

The skills live in the geostack plugin (`plugins/geostack/skills/`), and a second copy is synced to claude.ai under older names (`eman-style-math`, `code-sketch`, `python-style`), which point at each other by those names.
Both copies take the decisions above, and point at the lookup below for the letters.

## The page and the lookup

Steps 2 and 3 are the [Notation page](notation.md), written from the entries by `python -m geokb notation`: one table per topic with each symbol's LaTeX, Unicode, shape, units and meaning, the letters papers use, the forms never to write, its name in code and the decisions that changed it.
The same command writes `notation.tsv` beside it, one tab-separated line per symbol, which an agent without Python can fetch and search.
`python -m geokb symbol` looks a symbol up: by a letter as written (`a`, `Σ_x`, `\gmat{\Sigma}_x`, `kappa`, `state_size`), then by a letter papers use (`B` gives $\gmat{\Sigma}_x$, `m(x)` gives $\mu(\vect{x})$), then by words (`condition number`).
The skills keep their prose and point at the lookup for the letters.
