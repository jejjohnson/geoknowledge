---
name: "course-page"
description: "Write a page of a course chapter that teaches a method, on the site in MyST: an overview page (what it is, what each choice does, what it costs) or a component page (one piece, opened). Use for \"course page\", or for an overview or component page of a course chapter."
---

# Course page (overview or component)

A chapter that teaches a method is one overview page and, under it, one component page for each piece that deserves opening. They are the pages of `overview-page` and `algorithm-page`, written in MyST for the site and shaped for a course: they start from the course's running example, show one choice at a time, and end with exercises.

| You want… | Use |
|---|---|
| The first page of a chapter about a method | this skill, `overview.md` |
| One piece of that method, opened | this skill, `component.md` |
| A chapter about a system or a practice (tables, versioning, retries), with a build | `build-course-chapter` |
| A method page as one HTML file, outside a course | `overview-page`, `algorithm-page` |
| A long tutorial in a library's docs | `myst-tutorial` |

**Load before writing:** `overview-page` or `algorithm-page` for the rules on data, results, code and budget, which hold here except where this file differs; `eman-style-math`, `code-sketch`, `eman-prose-tech` (notes register).

## Start from

```bash
# an overview: chapter 3 of the scientific-ML course
sed 's/{{prefix}}/course-scientific-ml-ch3-built/g' docs/templates/course-pages/overview.md > docs/courses/course_scientific_ml_ch3.md
# one of its components
sed 's/{{prefix}}/course-scientific-ml-ch3-built/g' docs/templates/course-pages/component.md > docs/courses/course_scientific_ml_ch3_<piece>.md
```

The filled example is `docs/courses/course_scientific_ml_ch3.md`, and `notebooks/courses/scientific_ml_ch03_optimal_interpolation.py` is its run.

## The order of the work

1. **Read** the chapter's card, the course's running example and its code conventions.
2. **Run first.** One script in `notebooks/courses/` computes every number and writes `runs.json`, `figures.mjs` and `figures.css` into `docs/images/<page>/`. Use real data where a public source has it. Say on the page what is real and what is simulated.
3. **Write the sentence,** and sort its words: noun, noun phrase, verb, adverb.
4. **Fill the blank** from top to bottom, and keep its order.
5. **Wire it in:** a child of its course in `myst.yml`, a `seealso` on the card, a row in `docs/design/course_built_chapters.md`.

## What makes these pages work

- **One axis at a time.** Every setting that the reader must choose gets its own figure before any equation joins them: too little, fitted, too much. The combination comes last.
- **Data before results.** The solved picture comes only after the pieces.
- **Numbers go back to the field.** 135 km is an eddy, 5.6 days is less than the satellite's repeat.
- **Say where the method fails on this run,** with the number. An error bar is checked and not only shown.
- **Figures are live** (`{anywidget}` in a numbered `{figure}`), so they can be tapped on a phone. A sketch with no values is an SVG or the `gs-` kit.
- **Folded:** the function's body, the contract and the solutions. **Open:** the one call.
- **A component repeats its context** in two sentences, because readers arrive there from a search.
- **Length:** about 2,000 words for an overview and 3,000 for a component.

## Before delivering

- [ ] No blank is left: `grep -n '{{\|<!--' <page>` prints nothing.
- [ ] Every number is in `runs.json` or follows from it.
- [ ] `check_math.py --target myst` is clean, and `pixi run docs` has no warning from the page.
- [ ] Seen wide and at 390 px, light and dark: the figures draw and answer a tap, and nothing scrolls sideways.
- [ ] The maintainer has read a rendered page before it is merged.
