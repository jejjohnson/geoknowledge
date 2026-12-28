---
name: "course-page"
description: "Write a page of a course chapter, on the site in MyST: a lesson (teaches one idea to someone new to it, from an everyday example to real data), a method's overview page (what each choice does, what it costs) or a component page (one piece, opened). Use for \"course page\", or for a lesson, an overview or a component page of a course chapter."
---

# Course page (lesson, overview or component)

A course teaches, so a chapter starts from `lesson.md`, written for someone who meets the idea for the first time. The overview and component pages are the reference beside it, for someone who knows the idea and wants to use the method. A method's reference is one overview page and, under it, one component page for each piece that deserves opening. They are the pages of `overview-page` and `algorithm-page`, written in MyST for the site and shaped for a course: they start from the course's running example, show one choice at a time, and end with exercises.

| You want… | Use |
|---|---|
| A chapter that teaches an idea (maths, physics, the science courses) | this skill, `lesson.md` |
| The first page of a chapter about a method | this skill, `overview.md` |
| One piece of that method, opened | this skill, `component.md` |
| A chapter about a system or a practice (tables, versioning, retries), with a build | `build-course-chapter` |
| A method page as one HTML file, outside a course | `overview-page`, `algorithm-page` |
| A long tutorial in a library's docs | `myst-tutorial` |

**Load before writing:** `overview-page` or `algorithm-page` for the rules on data, results, code and budget, which hold here except where this file differs; `eman-style-math`, `code-sketch`, `eman-prose-tech` (notes register).

## Start from

```bash
# a lesson: chapter 3 of the physics course
sed 's/{{prefix}}/course-physics-ch3-built/g' docs/templates/course-pages/lesson.md > docs/courses/course_physics_ch3.md
# an overview: chapter 3 of the scientific-ML course
sed 's/{{prefix}}/course-scientific-ml-ch3-built/g' docs/templates/course-pages/overview.md > docs/courses/course_scientific_ml_ch3.md
# one of its components
sed 's/{{prefix}}/course-scientific-ml-ch3-built/g' docs/templates/course-pages/component.md > docs/courses/course_scientific_ml_ch3_<piece>.md
```

The filled examples are `docs/courses/course_physics_ch3.md` (a lesson, run by `notebooks/courses/physics_ch03_conservation.py`) and `docs/courses/course_scientific_ml_ch3.md` (an overview, run by `notebooks/courses/scientific_ml_ch03_optimal_interpolation.py`).

## The order of the work

1. **Read** the chapter's card, the course's running example and its code conventions.
2. **Run first.** One script in `notebooks/courses/` computes every number and writes `runs.json`, `figures.mjs` and `figures.css` into `docs/images/<page>/`. Use real data where a public source has it. Say on the page what is real and what is simulated.
3. **Write the sentence,** and sort its words: noun, noun phrase, verb, adverb. For a lesson, also write the list of steps, one new idea in each, and check that no step needs a later one.
4. **Fill the blank** from top to bottom, and keep its order.
5. **Wire it in:** a child of its course in `myst.yml`, a `seealso` on the card, a row in `docs/design/course_built_chapters.md`.

## What makes a lesson work

Eman's review of the first physics page was that it worked as a refresher but not for someone learning. It stated the law and then showed that it holds. A lesson goes the other way:

- **Ask, then tell.** Every step opens with something the reader can try with what they have so far. The answer is folded under it.
- **Everyday, then the field, then letters.** A bucket before heat, and a table of numbers before a limit. The name and the symbol come after the thing.
- **One new idea per step,** and every symbol said in words, with its unit, before it is used.
- **Show the moves.** One move per equation, and a sentence between two equations. No "it follows that".
- **Let the first try fail.** On the real data, predict with the simplest version, see that it is wrong, and ask what is missing.
- **Something to move.** Two or three small things to try, with the guess asked first. They are hand-written in `docs/images/<page>/tries.mjs`, and the run writes the numbers they use.
- **Practice that fades:** one solved, one half done, then alone.
- **The sentence comes last,** as what the reader has earned. On an overview page it comes first.
- **Read it as a beginner:** at each line, has every word and letter been explained? If not, move it or explain it.

## What makes the reference pages work

- **One axis at a time.** Every setting that the reader must choose gets its own figure before any equation joins them: too little, fitted, too much. The combination comes last.
- **Data before results.** The solved picture comes only after the pieces.
- **Numbers go back to the field.** 135 km is an eddy, 5.6 days is less than the satellite's repeat.
- **Say where the method fails on this run,** with the number. An error bar is checked and not only shown.
- **Figures are live** (`{anywidget}` in a numbered `{figure}`), so they can be tapped on a phone. A sketch with no values is an SVG or the `gs-` kit.
- **Folded:** the function's body, the contract and the solutions. **Open:** the one call.
- **A component repeats its context** in two sentences, because readers arrive there from a search.
- **Length:** about 2,000 words for an overview, 3,000 for a component and 4,000 for a lesson.

## Before delivering

- [ ] No blank is left: `grep -n '{{\|<!--' <page>` prints nothing.
- [ ] Every number is in `runs.json` or follows from it.
- [ ] `check_math.py --target myst` is clean, and `pixi run docs` has no warning from the page.
- [ ] Seen wide and at 390 px, light and dark: the figures draw and answer a tap, and nothing scrolls sideways.
- [ ] The maintainer has read a rendered page before it is merged.
