---
paths:
  - "docs/**"
  - "notebooks/**"
  - "myst.yml"
  - "references.bib"
  - "README.md"
---

# Docs, courses and notebooks

## Where things are

| Path | Owns |
|---|---|
| `docs/lenses/`, `docs/background/` | The five lenses and the background pages under them |
| `docs/courses/` | The course hub, one page per course (a card per chapter), the built chapters (`course_<course>_ch<N>.md`), the glossary and the problem banks; `shared/kb/` holds the knowledge-base fragments some chapters include |
| `docs/method_loop/` | The method loop: how a method travels through GeoKnowledge, GeoBench and GeoStack (a draft: each rule on it says whether it holds today, was decided, or is suggested) |
| `docs/applications/` | The application stack, the applications and their campaigns, and GeoBench (`docs/lenses/geobench.md`) |
| `docs/courses/pages/gp/` | The four worked Gaussian-process pages, finished HTML that MyST does not touch: `pixi run docs` copies them to `tutorials/gp/` in the site, and the cards on `docs/courses/tutorials_gaussian_processes.md` link them there. Edit the HTML itself; after a change to a figure of `moment.html`, run `docs/images/gp_moment/make_widget.py`, which packs the figures for the MyST pages `docs/courses/gp_moment*.md` |
| `docs/design/` | The knowledge base's design, hub, Lexicon, planning and sentences, and the courses' design (`courses_migration.md`, `course_built_chapters.md`) |
| `docs/templates/built-chapter.md` | The template every built chapter starts from |
| `docs/templates/method-pages/` | The blanks of the three kinds of method page (overview, component, walkthrough), the style and figures they share, and the script that checks a filled page; the skills `overview-page`, `algorithm-page` and `walkthrough-page` say how to fill them |
| `docs/templates/myst-tutorial/` | The blanks of a tutorial split over a few MyST pages (start, part, reference), the script that checks a filled one and the one that packs live figures for it. The skill `myst-tutorial` says how to fill them; the tutorial itself goes in the docs of the library it teaches |
| `docs/images/<page>/` | Each page's figures, with the `make_svgs.py` that draws them in light and dark |
| `notebooks/background/`, `notebooks/courses/` | Jupytext notebooks that compute the numbers and draw the figures of the background pages (into `docs/images/background_<name>/`) and of the operators course's chapters; `notebooks/geomodels/synthetic_ch4.py` is the synthetic spectrum the operators notebooks share with geostack's radtrax notebooks. They import GeoStack libraries, so they run in geostack's pixi environments, from this repository's root: `pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/<name>.py`, or `-e geomodels` for the course notebooks. Two need no library and run here: `pixi run python notebooks/background/method_loop.py`, and `pixi run -e coordax python notebooks/background/self_improving_filter.py` for JAX |
| `docs/assets/` | The site's stylesheet (`geostack.css`, the colour tokens and the `gs-` figure kit) and logos |
| `myst.yml`, `references.bib` | The site: toc, maths macros, bibliography, and `references` to the GeoStack site |

## The contract for a page

- Every page is in the `myst.yml` toc and builds with no warnings (`pixi run docs`).
- Links into GeoStack are cross-site references (Boundaries); a link to a page that moved here is a local label.
- Figures are HTML from the `gs-` kit or SVG drawn by a `make_svgs.py` beside them, in light and dark, never Unicode or ASCII art.

## The contract for a built chapter

- A built chapter follows `docs/templates/built-chapter.md` and the `build-course-chapter` skill: a concrete problem on the course's running example, a build that ran (illustrative data, said to be illustrative), every number from that build, prose in the maintainer's voice, exercises with worked solutions.
- Its card on the course page carries a `:::{seealso}` note pointing at it, and its row in `docs/design/course_built_chapters.md` says where it stands.

## Reuse before you write

| You are about to write… | Use instead |
|---|---|
| A copy of a GeoStack page | a cross-site link, `xref:geostack#label` |
| A figure another page already draws, copied or `{embed}`ded | a cross-reference to its label, `[text](#fig-…)` |
| The contents of a new tutorial series from scratch | the order and chapter format of the `docs/courses/tutorials_*.md` pages, and the full pages they link in each library |
| An ASCII or Unicode diagram | an HTML figure from the `gs-` kit in `docs/assets/geostack.css`, or an SVG drawn by the page's `make_svgs.py` |
| A number in a built chapter from memory | a build that runs (the `build-course-chapter` skill) |
| A reference typed into a page | an entry in `references.bib`, cited with `[@key]` |

## Building the site

MyST Markdown built by the `mystmd` CLI from `myst.yml` at the repo root (book theme); `pages.yml` writes the Lexicon, builds the site (`pixi run docs`, with `BASE_URL` set to the repository name) and deploys `_build/html` to GitHub Pages on every push to `main`. No workflow builds the docs on a pull request, so run the build yourself.

- **Pages** live under `docs/` and are listed in the `toc` of `myst.yml`; a page that is not in the toc is not built into the site. URLs are flat (a page's URL is its file name, `_` turned into `-`), so keep file names unique.
- **Cross-site references**: `references.geostack` in `myst.yml` points at the GeoStack site; a link `[text](xref:geostack#label)` resolves against its `myst.xref.json` and fails the build if the label is gone.
- **Citations**: add the BibTeX entry to `references.bib` and cite it with `[@key]`.
- **Figures** live in `docs/images/<page>/` with the `make_svgs.py` that draws them; the page shows the light and dark files with two `{image}` directives classed `gs-only-light` and `gs-only-dark`.
- **API pages**: `docs/api/capabilities.md` is generated (`pixi run capabilities`); `docs/api/reference.md` is the command line, by hand.

## Prose and diagrams

- Markdown prose is never hard-wrapped: one line per paragraph or list item in docs, skills and agent instructions; issue bodies follow `report` (one sentence per line); PR text, one line per paragraph. Don't rewrap untouched text in a file you edit.
- Write-ups (methods, results, notes, the README) are in the maintainer's voice: `eman-prose-tech`, the academic register for methods and results pages. Plain words, "we", parentheses rather than em dashes; never invent a result, a citation or a number.
- A derivation in the docs follows `derivation` with its `derivation-myst` target (TL;DR, numbered assumptions, prose before and after each step, units and numbers checks).
- Pseudocode in design notes, issues and the README follows `code-sketch`: a shapes header, the equation above each line, an aligned shape column and a status marker (`today (geokb)`, `proposed (X)`, `user`) on every call into the stack.
- Never draw ASCII or Unicode box-and-arrow diagrams: a figure is HTML from the `gs-` kit or an SVG ("The contract for a page" above). Directory trees stay plain text.

## Maths notation

Maths follows `eman-style-math` in every format: the letter says what kind of object a symbol is, the subscript says which variable it belongs to, and every symbol is defined, with its shape, before it is used.

- **Code, comments and docstrings:** Unicode only (x̄, σ², Σ⁻¹, ∑, 𝔼, ⊙), never `$…$`; identifiers stay ASCII.
- **MyST pages and notebook markdown:** `$…$` and `$$…$$` with the kind-named macros (`\vect{x}`, `\gvect{\mu}`, `\mat{K}`, `\gmat{\Sigma}`), installed in the `math:` block of `myst.yml`; regenerate it with the skill's `scripts/emit_macros.py myst` when the macros change.
- **GitHub issues and PRs:** expand the macros first (`scripts/expand_macros.py`), display maths in a `math` fence.
- **Everywhere:** each `$…$` expression on one source line; no spacing or sizing macros (`\,`, `\;`, `\quad`, `\qquad`, `\big`, `\tfrac`, `\boxed`, `\cdots`, `\operatorname`). Check a page with `pixi exec --spec python --spec cyclopts --spec loguru --spec pyyaml python ~/.claude/skills/eman-style-math/scripts/check_math.py <file> --target myst` (the skill's scripts need those three packages, which the project environments do not install).
