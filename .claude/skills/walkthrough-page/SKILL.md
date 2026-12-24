---
name: "walkthrough-page"
description: "Write a full tutorial page on one form of a method, start to finish: data, model, every way of doing the inference, solved examples, checks and budget. Use for a \"walkthrough\" or a long tutorial that isn't split."
---

# Walkthrough page (one form, start to finish)

A walkthrough takes one form of a method (a GP stored as a covariance, as a precision, as waves, as a short state) and goes through all of it in one page. The top and the bottom have the same shape as an Overview or a Component page. Between them is the whole tutorial, in one piece.

| Page | Number | Answers | Length | Skill |
|---|---|---|---|---|
| Overview | 0 | What is the method, what is it made of, can I afford it? | 1,800 words | `overview-page` |
| Walkthrough | 1, 2, 3, … | How does this form go, start to finish, with every way of doing it? | no limit | this one |
| Component | 0.1, 0.1.1 | What happens inside this one piece? | 3,000 words | `algorithm-page` |

Use a Component page when there is one call to open. Use a walkthrough when there are many variants that share one model.

**On the site, prefer `myst-tutorial`:** the same content on a few short MyST pages, with previews and links. Use this skill when the tutorial has to be one finished HTML file.

**Load these skills before writing, not after:** `overview-page` for the contract layout, the code rules, the budget rules and the rules on data, figures and results, which all hold here unchanged; `code-sketch` and `python-style` for code; `derivation` for assumptions, steps and checks; `derivation-artifact` for the class names; `eman-style-math` for symbols; `eman-prose-tech` for prose.

## Start from

```bash
pixi run python docs/templates/method-pages/new_page.py walkthrough page.html   # the blank, complete in one file
pixi run python docs/templates/method-pages/check_page.py page.html        # what is still missing
node docs/templates/method-pages/look.js page.html out                     # the page wide and on a phone
```

The parts are in `docs/templates/method-pages/`, described in `overview-page`. A filled example is [Fully Bayesian GPs 1 · Moment](https://github.com/jejjohnson/geoknowledge/blob/c4fa5d0e185b16f97ae9c0e06b7788947e575d43/docs/courses/pages/gp/moment.html), and [Precision](https://github.com/jejjohnson/geoknowledge/blob/c4fa5d0e185b16f97ae9c0e06b7788947e575d43/docs/courses/pages/gp/precision.html), [Spectral](https://github.com/jejjohnson/geoknowledge/blob/c4fa5d0e185b16f97ae9c0e06b7788947e575d43/docs/courses/pages/gp/spectral.html) and [State space](https://github.com/jejjohnson/geoknowledge/blob/c4fa5d0e185b16f97ae9c0e06b7788947e575d43/docs/courses/pages/gp/state-space.html) show how a form with maps, waves or a time series is told. They are kept in this repository's history only: download one to open it. Their content is now in [pyrox's docs](https://jejjohnson.github.io/pyrox/gp-moment/), as MyST tutorials.

Fill every `{{blank}}`, and keep the class names and the order. Never edit the template itself for a new page.

## Before writing

1. **Fix the form.** What it stores, what it assumes, and which library objects do the work. Write the one sentence, coloured by role.
2. **Draw the map of variants.** Usually two choices cross: how the hidden signal is handled, and how the settings are handled. Each cell is a library object, and each cell that is filled needs a step.
3. **Pick one real data set per likelihood.** Best is one place measured several ways, so that whatever changes comes from the likelihood. If one place cannot give them all, each likelihood brings its own data, with its own figure and facts where it first appears. If the project keeps shared examples, use those and their saved fits, and run only what is missing.
4. **Send a simple draft first.** Small runs and a plain page, so that the maintainer can react before the long runs start.

## Page order

1. **Trail, title, subtitle**: "1 · Moment form". The walkthroughs stand beside each other in the trail, under the overview.
2. **The sentence**, then a short lede, then the "On this page" list.
3. **Where it sits**: this form beside the others, and what each one stores.
4. **The pieces**: nouns, verbs, adverbs, noun phrases, then back to the sentence as moves that link to the steps.
5. **The contract** and how to call it, both folded, with the takes and gives table visible.
6. **The tutorial**
   - TL;DR, with the key result as an equation and the assumptions as 1) 2) 3). No numbers from the example yet. Then one ELI5.
   - **The map** of variants.
   - **The data**: the problem in words, the readings in an interactive figure, one table of what is measured with which likelihood, one table of facts. Then the symbols, folded.
   - **Part 1, the model**: each level with its equation and its library object, then the model we give the data, with its priors. Still no result.
   - **Part 2, Gaussian noise**: what becomes exact, then one step for each way of handling the settings, then the predictive.
   - **The solved example**, only now: the picture, one posterior per method, the table of settings per method, and "What these numbers say about …".
   - **Part 3 and on, other likelihoods**: one step per way of handling them, each part ending with its own solved example.
7. **Check**: units, numbers, cost, two limits.
8. **The budget**: one table per choice, in the same unit, and the total is their product. Then the ceiling and the floor.
9. **Which one to use**, and **When the assumptions break**.
10. **Every piece in one table**, folded, with the step that uses each piece and whether it opens. The rows that open become Component pages.
11. **Where to go next**: up, down, sideways. Then the footer.

## Rules

- **Don't split it and don't cut it.** There is no word limit. A long page stays readable because the code and the symbols are folded, the titles are short and numbered, and the list at the top links to every part.
- Steps and assumptions are numbered across all parts. Each assumption sits just before the first step that uses it, and says when it breaks. The step is tagged "uses A3".
- Each step has a sentence before its equations, its code folded under them, and a paragraph on why the move is allowed, what it hides and what it costs.
- One model written once. The variants are a one-line swap, and the page says which line.
- Show the method by comparing the posteriors that the variants give. No hidden data, cross-validation or score tables.
- Say when the variants barely change the picture. That is a result too.
- A way of doing it that was not timed is named beside the budget, with the reason. The checker prints a note for each one.
- Every number, picture and `today` snippet comes from a script that was run, and the footer names the package commit. Expensive reference methods run on a small case only.

## Before delivering

- [ ] `check_page.py` prints `ok`, and each `note:` line was dealt with or is explained on the page.
- [ ] `look.js` shows the page wide and at phone width, light and dark: every figure answers a pointer and a tap, no maths errors, no sideways scroll.
- [ ] No solved picture or fitted number appears before the step that gives it.
- [ ] Every fitted setting is back in kilometres, days or °C, with its range.
- [ ] Every code block was run as written, and read line by line against the `code-sketch` checklist.
- [ ] No storage address, key or token is anywhere in the page.
- [ ] The page and the scripts that made its numbers are saved together.
- [ ] The maintainer gets the link, one line on what the numbers show, and any `[CHECK: …]` facts.
