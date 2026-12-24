---
name: "myst-tutorial"
description: "Write a tutorial as a few short MyST pages that the site builds, with previews on every step, equation and word, live figures and algorithm blocks. Use for a new tutorial on the site, or to turn a long HTML walkthrough into MyST."
---

# MyST tutorial (one form, a few short pages)

The same content as a walkthrough, on several short pages that MyST builds. What would crowd a long page goes behind a link: point at a step, an equation, an assumption or a word, and it opens where you are.

## Which kind of page

| You want… | Kind | Skill |
|---|---|---|
| A tutorial that is part of the site: searchable, cross-linked, easy to edit | MyST, one page per part | this one |
| The same tutorial as one finished HTML file, to send or to open on its own | Walkthrough | `walkthrough-page` |
| What a method is, on one page | Overview | `overview-page` |
| What happens inside one piece | Component | `algorithm-page` |
| A chapter of a course, with a build | Built chapter | `build-course-chapter` |

The maintainer prefers this kind for the tutorials.

**Where it goes:** in the docs of the library it teaches, so the tutorials on Gaussian processes are in pyrox. This repository keeps the template and links to them. One tutorial has one home: once the MyST pages are live, the HTML page they came from goes.

**Load before writing:** `derivation` for assumptions, steps and checks; `eman-style-math` for symbols; `eman-prose-tech` for prose; `code-sketch` for code. The rules of `walkthrough-page` on data, figures and results hold here too.

## Start from

```bash
# from this repository, for a tutorial in pyrox whose labels all start with gp-moment
sed 's/{{prefix}}/gp-moment/g' docs/templates/myst-tutorial/start.md > ../pyrox/docs/gp/gp_moment.md
pixi run python docs/templates/myst-tutorial/check_tutorial.py ../pyrox/docs/gp gp-moment   # what is still missing
```

Then build that library's docs and read the warnings.

- `docs/templates/myst-tutorial/start.md`: the problem, the data, the idea, the model, the map of schemes, which one to use.
- `docs/templates/myst-tutorial/part.md`: one per part. A part has the steps for one case and ends on its solved example.
- `docs/templates/myst-tutorial/reference.md`: words, symbols, broken assumptions, checks, budget, contract, pieces. Nothing here has to be read through.

Filled examples are in [pyrox's `docs/gp/`](https://github.com/jejjohnson/pyrox/tree/main/docs/gp), simplest first: Precision and Spectral (four pages each), then Moment (five, the first one written) and State space (five).

## How to split

- One page per part. Merge a part of one or two steps with its neighbour, under a second `##` heading: Precision and Spectral have "a fixed kernel" and "the settings too" on one page.
- Number steps and assumptions across all the pages, so "Step 9" means one thing.
- The data comes before any result, and a solved picture only after the step that gives it.
- Whatever is looked up and not read goes to the reference page.

## Which MyST feature for what

| For | Use | Rule |
|---|---|---|
| A step, an assumption, an equation mentioned in the text | `[Step 5](#prefix-step-5)`, `[A1](#prefix-a1)`, `[Eq. %s](#prefix-eq-score)` | Every mention is a link, except on its own heading. Label only the equations that something points at. |
| A word the reader may not know | `` {term}`funnel <Funnel>` `` | The first time on each page. One definition per word on the whole site: a word that the Moment glossary has is linked, not defined again. |
| An abbreviation | `abbreviations:` in the frontmatter | Only the ones the page uses. |
| An assumption | `{prf:assumption}` with `:enumerator: A1` | Just before the first step that uses it, with an `{aside}` that says when it breaks. |
| A loop that the code hides | `{prf:algorithm}` | One screen, **Input**, numbered steps, **Output**. The whole method gets one on the start page. |
| Two ways to do one step, of which you pick one | `{tab-set}` | Siblings only. Steps that build on each other stay one below the other. |
| An equation or an assumption from another page that you need in front of you | `{embed}`, in a `{dropdown}` if it is only a reminder | Say which part it comes from: it keeps the number of its own page. Never embed a figure: link it. |
| An algorithm that another form already has | `{embed}` of its label, in a `{dropdown}` | Don't write it twice. |
| Code, long tables | `{dropdown}` | Always folded. |
| A source | `[@key]` | The entry is in the site's `references.bib`. |

No cards, coloured words or badges inside a tutorial.

## Figures

A live figure is `{anywidget}` inside a numbered `{figure}`, with alt text and a caption.

- **From a finished HTML page:** `pixi run python docs/templates/myst-tutorial/pack_figures.py PAGE.html FOLDER` packs all of its figures into one module, which the pages of the tutorial share. Commit the module next to the pages, and delete the HTML page once they are live, so the data is stored once.
- **Otherwise:** an SVG in light and dark, drawn by a `make_svgs.py`, as on the other pages of this site.

## Turning an HTML walkthrough into MyST

1. Move the text over section by section, and keep the code, the equations, the tables and the numbers exactly as they are. Compare them by script afterwards.
2. Leave out what the site does itself: the trail, the "On this page" list, "Where to go next".
3. Reword the sentences that lean on one long page ("this page", "the box below", "the paper").
4. In a table, `|` inside code splits the cell: write the options one by one.
5. An equation that stood next to another one on the HTML page now stands alone, so check every "the second line".

## Before delivering

- [ ] `check_tutorial.py` prints `ok`, and the docs build has no warning from these pages.
- [ ] The maths checker of `eman-style-math` is clean on every page, with `--target myst`.
- [ ] Every page is in the toc of `myst.yml`, and the tutorial is linked from its series page.
- [ ] The site's stylesheet has `.katex { position: relative; }`, or a wide table of formulas makes the whole page scroll on a phone.
- [ ] In a browser, wide and at phone width: the figures draw, no maths errors, nothing scrolls sideways.
- [ ] MyST's previews need a pointer: on a phone a tap follows the link instead. So a sentence has to make sense without its preview.
- [ ] No storage address, key or token is anywhere in the pages.
