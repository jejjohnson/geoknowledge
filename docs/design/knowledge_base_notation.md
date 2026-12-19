---
title: "Notation"
subtitle: "Knowledge base · design · step 1 built · 19 December 2026"
short_title: "Notation"
label: "design-knowledge-base-notation"
description: "The house notation as entries: one symbol entry per symbol of the maths standard, taken out of the GeoStack skills, and the conflicts between the skills still to settle."
date: "2026-12-19"
---

+++ {"part": "abstract"}

The house notation lived in the skills that write maths: `style-math` above all, and `style-python`, `style-code-sketch`, `derivation`, `explainer`, `repo-math-reference`, `repo-tutorials` and `six-step-cycle`, each with a copy of the part it needed.
This page moves it into the knowledge base, as one `symbol` entry per symbol, so that a page can be generated from it and an agent can look a symbol up instead of carrying its own copy.
It also lists the places where two skills disagree, which have to be settled before the skills are slimmed down to point here.

+++

## Why entries

Think of the CF conventions of a NetCDF file.
One standard table says that `sea_surface_height` is in metres, and every dataset points at the table instead of defining the name again.
The skills were the opposite: `style-math` defines $\gvect{\Sigma}_x$, `style-python` gives it a name in code, `explainer` repeats its role, and a derivation's reference page declares its own letters.
Each copy is right on the day it is written, and they drift apart afterwards; the list of conflicts below is what that drift looks like after a month.

The plan has three steps, and this page is the first.

1. Pull every notation rule out of the skills into entries, and flag where two skills disagree (this page).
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
| `object` | what the symbol is, from a closed list (scalar, vector, matrix, set, function, operator, density, …, and `convention` for a rule rather than a letter) | `style-math` §1, §2 and §6 |
| `name`, `meaning` | the words for it, and what it means, with the reasons the standard gives | the skill's prose |
| `macro` | the LaTeX, written with the site's kind-named macros (`\vect`, `\mat`, `\gvect`, `\gmat`, `\op`) | `style-math` §2 |
| `unicode` | the form for code comments and docstrings | `style-math`'s `references/targets.md` |
| `shape`, `units` | its shape, and its units where it has them | the skill's tables |
| `role` | for a variable, its role in a method, from the roles a strategy's symbols already take (input, external, parameter, constant, state, estimated, output) | `style-math` §3, `explainer` §4 |
| `code` | its name in code and the dims of its type, each dim from `kb/core/dims.yaml` | `style-python` §3 and §6 |
| `classic` | the letters papers use for it, to be quoted only when citing | `style-math`'s `references/crosswalks.md` |
| `avoid` | forms never to write, such as `^*` for an optimum | the skill's "never" rules |
| `see_also` | the symbols to read beside it; a physical symbol points to the general symbol its letter collides with | |
| `source` | the skill and the section each fact was taken from | |
| `open` | the conflicts below that touch the entry, until they are settled | this page |

:::

The validator checks what can be checked: the closed lists, every `see_also` naming an entry in the same layer or a more general one, every `code` dim in the dims vocabulary, every `source` naming a known skill, and the forms `style-math` forbids (`\bm`, `\operatorname`, `^*`, spacing macros in the macro, mathematical bold letters or ᵧ in the Unicode).
What it cannot check is the same as what `style-math`'s checker cannot: whether a page uses a letter for one role only.

## What came out

The 239 entries cover `style-math` whole (its principles, the variable roles and role families, the quick reference, the vocabularies and its ten reference files), the code names and dims of `style-python`, and the symbols the other skills declare that `style-math` does not: the Beer–Lambert symbol table of `derivation`'s reference page, the running example E1 of `explainer`, the approvals for ensemble methods in `targets.md`.
The rules that are not a letter (bold follows the shape, one parameterisation per page, the order of subscripts) are entries too, with `object: convention`, so the generated page can show them beside the symbols they govern.

`style-code-sketch`, `repo-math-reference` and `repo-tutorials` add no symbol of their own: they point at `style-math` and add form (where a shape goes, the columns of a notation page, the `docs/notation.yml` of a tutorial series).
That form is not notation, so it stays in those skills.

## Conflicts to settle

Each conflict below names what disagrees, where, and the change I would make.
The entries carry the conflict's number in `open` until it is settled.

### Between skills

:::{table} Conflicts between two or more skills.
:label: tbl-notation-conflicts-skills

| # | What | Where each says it | Suggested |
| --- | --- | --- | --- |
| N1 | Longitude and latitude | `style-math` `geoscience.md` and the conforming sketch of `style-code-sketch`: λ longitude, φ latitude. `style-math` `targets.md`, approved for gaussx's ensemble methods: φ latitude and ϑ longitude. | λ and φ everywhere, as the textbooks write them; drop ϑ from the approval. |
| N3 | ζ | `geoscience.md`: ζ is relative vorticity, and inference objects never take physics letters. `targets.md`: ζ is the multiplicative inflation of an ensemble. | Keep ζ for inflation as a recorded exception, since gaussx's code uses it and an ensemble page rarely has vorticity; say so in `geoscience.md`. |
| N4 | Unicode spelling of conditioning and subscripts | `targets.md`: conditioning is ∣ (U+2223), never ASCII `\|`, and Unicode subscripts for letters that exist (ₓ). Its own example and `style-python` §7 write `Λ_x\|y` and `μ_x`. | ∣ for conditioning everywhere, and ASCII `_x` for every letter subscript (Unicode only for digits), which is what every example already does. |
| N5 | κ | `style-math` `indices.md`: wavenumber, "so that k stays a time index and a kernel". `derivation`'s Beer–Lambert page: extinction coefficient, m⁻¹. `explainer` E1: the factor from ppm·m to kg m⁻². This knowledge base's entries page: condition number. | κ stays the wavenumber; extinction becomes β_ext, the E1 factor a word-labelled constant, and the condition number κ(A) with its argument. |
| N6 | ℓ | `style-math` `kernels.md`: "ℓ is only ever a lengthscale". `derivation`'s Beer–Lambert page: the path length, τ = ∫₀^ℓ κ ds. | Write the path by its end point, s_end, so ℓ stays the lengthscale. |
| N7 | L | `style-math` `geoscience.md` gives L to radiance and to plume length in one table; `explainer` E1 uses both on one page. | Radiance keeps L; plume length becomes L_plume. |
| N8 | Unit absorption spectrum | `geoscience.md`: the one-column Jacobian J_h of the matched filter. `derivation`'s Beer–Lambert page: a(λ). | J_h, its role in the matched filter; a page that derives it may write J_h = a(λ) once. |
| N9 | T | `style-math`: temperature (`geoscience.md`), the number of steps (`indices.md`), T_period (`kernels.md`). `derivation`: transmittance T(λ), which no table lists. | Add transmittance to `geoscience.md`'s table under the one-meaning-per-page rule; nothing else changes. |
| N10 | The wanted quantity in the six-step cycle | `six-step-cycle`: θ is "the quantity we want (an emission rate, a model state)", y = h(f(θ)) + ε, and the emulator is f̂(·; θ_emu). `style-math`: θ is constant parameters, the state is x, position decides the letter, a hat is an estimate from data, and an emulator keeps its role letter (ℱ[x; θ]). | Rewrite `six-step-cycle` in the standard: x for a state and θ for a constant (an emission rate is either, and the page says which), the emulator as ℱ[x; θ_emu]. |
| N11 | Dim names | `style-python` §3: `channel`, `cell`, `obs`, `member`, `sample`. `explainer` §5: `time, row, col, band, member, sim`. `repo-tutorials`: adds `input` of size D (not D_x) and `train` beside `sample`. This knowledge base's `dims.yaml`: splits `member` (a run of a model) from `draw` (a sample of a distribution), and names `test` as an alias of `query`. | The maths uses `style-python`'s dims, so `explainer` writes `channel`, `obs` and `member` (carriers keep `band`, `row`, `col` inside their types); `style-python` takes the `member` and `draw` split from the knowledge base; `input` has size D_x. |
| N12 | Sizes in a shapes header | `style-code-sketch`: `N_Ωx`, `N_Sy`. `explainer` E1: `N_𝒮y`. `style-math`: N with the set as subscript, N_{𝒮_y}. | `N_Ωx` and `N_𝒮y`: the set's own letter, no underscore between it and its subscript. |
| N15 | Hyperparameters | `explainer`'s open questions: "style-math has no hyperparameter letter". `style-math` `kernels.md`: hyperparameters are named components of θ. | Close the question in `explainer`: named components of θ. |

:::

### Inside `style-math`

These are one skill disagreeing with itself, where two of its own files give a letter two roles that can meet on one page.

:::{table} Conflicts inside style-math.
:label: tbl-notation-conflicts-style-math

| # | What | Where | Suggested |
| --- | --- | --- | --- |
| N2 | The size of the ensemble | `indices.md`: N_ℰ. `targets.md`, approved for ensemble methods: \|ℰ\|. | N_ℰ, with N_ℰ = \|ℰ\| as its definition, as for every other count. |
| N13 | α | `optimisation.md`: step size on the state. `probability.md`: significance level. `geoscience.md`: the matched-filter enhancement. | α keeps the significance level and, as a physical letter, the enhancement; step sizes become one letter with a subscript, γ_θ and γ_x, as principle 3 asks. |
| N14 | γ | `optimisation.md`: step size on the parameters. `indices.md`: general eigenvalues γ_d. | Follows N13: γ is the step size; eigenvalues of a covariance stay variances σ², and a general eigenvalue is declared on its page. |
| N16 | B | `crosswalks.md`: B is left free so a DA reader never mistakes it for the background covariance. `probability.md`: B_c is the diffusion covariance of a linear SDE. | B_c becomes Σ_η,c, which is what it is: the model-noise covariance in continuous time. |
| N17 | u | §3: u is the exogenous input. `probability.md`: u is the threshold of a peaks-over-threshold model, and ρ_u its exceedance rate. | The threshold takes a word label, y_thr and ρ_thr, as `explainer` already writes α_thr. |
| N18 | Bold L and bold Q | `kernels.md`: L_A is a Cholesky factor, Q_XX the Nyström matrix. `probability.md`: L is the dispersion of an SDE, Q_c its white-noise spectral density. | Keep both with their subscripts as a recorded exception (the Cholesky factor always names its matrix), or rename the Nyström matrix; your call. |

:::

### Beyond the skills

Two drifts are not between skills, but feed the ones above.

- **N19, the mean function of a GP.** `style-math` writes f ~ 𝒢𝒫(μ, k); pyrox's `docs/notation.yml` writes m(x). The tutorial notation files of pyrox and gauss_flows are per-library copies of the same kind, and step 3 is where they start reading from here.
- **The copies of the skills.** The skills live in the geostack plugin (`plugins/geostack/skills/`), and a second copy is synced to claude.ai under older names (`eman-style-math`, `code-sketch`, `python-style`), which point at each other by those names. The content is the same today; the names are not.

## What comes next

Step 2 generates the Notation page from these entries, grouped by topic, with each conflict shown on the entries it touches until it is settled.
Step 3 writes a lookup index (by id, by LaTeX, by Unicode and by code name) so a skill can ask for $\gvect{\Sigma}_x$ or `prior_covariance` and get the entry back, and then the skills drop their copies.
