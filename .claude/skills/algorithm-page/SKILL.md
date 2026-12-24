---
name: "algorithm-page"
description: "Open one component of a method in full (level 2 and deeper): what it does, then why, with steps, code, checks and a budget. Use for \"level 2\", \"level 3\", \"algorithm page\" or \"open this piece\"."
---

# Component page (level 2 and deeper)

A level 1 page says what a method does and names its pieces. A level 2 page takes one of those pieces and opens it. The top half has the same shape as level 1: a sentence, a picture, the pieces, the contract, the call. The bottom half, "The inside", is what level 1 leaves out: assumptions, numbered steps, code and checks.

| Level | Answers | Its code | Skill |
|---|---|---|---|
| 1 | What is this method, what is it made of, can I afford it? | the contract and API usage | `overview-page` |
| 2 and deeper | What does this piece do, and why is that right? | the same, plus a folded sketch under each step | this one |
| Walkthrough | How does one form of the method go, from start to finish? | the same, folded, plus a full tutorial | `walkthrough-page` |

**Load these skills before writing, not after:** `code-sketch` and `python-style` for every code block, `derivation` for assumptions, steps and checks, `derivation-artifact` for the class names (which must not change), `eman-style-math` for symbols, `eman-prose-tech` for prose. The contract layout, the code rules, the budget rules and the rules on data, figures and results are in `overview-page`; they hold here unchanged.

## Start from

```bash
pixi run python docs/templates/method-pages/new_page.py component page.html   # the blank, complete in one file
pixi run python docs/templates/method-pages/check_page.py page.html        # what is still missing
node docs/templates/method-pages/look.js page.html out                     # the page wide and on a phone
```

The parts are in `docs/templates/method-pages/`, described in `overview-page`. For a page on a whole form of a method, with many variants, use `walkthrough-page` instead.

Fill every `{{blank}}`, and keep the class names and the order. Never edit the template itself for a new page, and do not invent a new look.

## What changes when you open a piece

- **The rung shifts.** A verb on the parent page is a whole sentence on its own page. `GPPrior.log_marginal` is a primitive on the overview, and the algorithm on 0.1 · Score. Colour the words by their role on this page.
- **The number follows the parent**: 0 opens into 0.1, and 0.1 into 0.1.1. The trail at the top links every page above this one.
- **Stop at the floor.** A piece that is one library call (a Cholesky, an addition, an array type) gets no page. The last column of the pieces table says `floor` or `opens` for every row, and the rows that open are the next pages.
- **A rung can be empty.** A small function may have no noun phrase, or only one way to run. Drop that rung and say so in one line.
- **A class is not a function.** If the piece is a structure, a strategy or a model, its contract lists its methods, one `Callable` each, and the steps explain the one that does the work.
- **Going deeper can overturn a number on the parent page.** Then correct the parent too, if you made it or the maintainer said yes, and tell them what changed.
- **An adverb that opens** gets a page when its own steps matter to the choice (an iterative solver does, a dense one does not).

## Before writing

1. **Fix the scope.** Name the row being opened, the law the inside starts from, and the library call it has to reproduce.
2. **List the adverbs.** Each needs a step and a budget row. If the variants cross two choices, add a table that maps them before the inside, or a drawn SVG when the point is how forms connect. Never ASCII art on a page.
3. **Use the parent page's running example**, so that numbers can be compared up and down.
4. **Write the steps as runnable code first**, and check that they reproduce the library's number before writing prose. If they don't, find out why. Note the package commit.

## Page order

1. **Trail, title, subtitle**: "0.1 · Score", then the code name of the piece in the subtitle. Titles are short; detail goes in the subtitle.
2. **The sentence**, coloured by role, and three sentences on why it is worth opening.
3. **Where it sits**: the parent's flow again, with this move marked, how often it runs and what the caller does with it. Then one ELI5 with a field picture.
4. **The data**: the parent page's readings in an interactive figure, with a table of facts. No result yet.
5. **The pieces**: nouns, verbs, adverbs, noun phrases, then back to the sentence as moves. No equations beyond a definition.
6. **The contract** and **Calling it**, as on level 1. The symbols table covers the whole page, and starts collapsed. A single number or array needs no dataclass.
7. **The inside**
   - TL;DR: the key result as an equation, the assumptions as 1) 2) 3), and what it means in words. The computed numbers wait until after the steps.
   - What we give the component: the settings that are held fixed, and where they come from.
   - Two to four parts, each with one purpose. Usual order: what is assumed, how it is computed, its slope, the cheaper adverb.
   - Each step: words, equations, folded code, then what the step costs or hides.
   - A boxed result at the end of the parts that have one.
   - **What it gives**, after the last part: the computed picture on the same readings, then "What these numbers say about …". A component that fits nothing drops that list and says "this piece fits no settings".
8. **Check**: units, numbers, two limits. One numbers row compares the page's own steps with the library's call.
9. **The budget**, in the parent page's unit, with a row for every adverb by its code name. When the choice is a setting (a rank, a number of samples) and not a size, put the settings in the rows, an easy and a hard case in the columns, and the error beside each time. The alternatives to the whole component need a row too.
10. **Which one to use**, and **When the assumptions break**.
11. **Every piece in one table**: piece, rung, kind, used by, open it? The last row is this component.
12. **Where to go next**: up, sideways, down. Then a footer with draft, commit, machine and source.

## Rules

- One component per page. Several components are several pages, linked, on the same running example.
- Look inside the library call. Say what it really does (one factorisation or two, an extra jitter, a fixed seed), and check it in the code or the compiled program.
- Steps and assumptions are numbered across parts. Each assumption sits just before the first step that uses it, says why it is fair here, and says when it breaks. The step is tagged "uses A3".
- Each step reads without its code. The sentence before the equations says what the move is; the paragraph after says why it is allowed, what it costs and what it gives on the example.
- All code in the inside is folded under its own step, with a label that says what it computes. No dropdown starts open. A step that only rearranges has no code.
- The Piece column holds only types, classes, methods and functions, never descriptions. Every row has a rung chip in the page's word colours.
- Report what lost. If an adverb is slower or wrong on the example, the step, the budget and "Which one to use" all say so, with the number.
- Test an approximate adverb on an easy case and on a hard one. One easy case hides where it fails.
- Never run two timings at once, or anything else beside one. A timing names its machine.
- Every number, picture and `today` snippet comes from a script that was run. A number that was not computed is left out or marked as an estimate. Expensive reference methods (NUTS on a large problem) run on a toy only; say so.
- At most 3,000 words of prose.

## Before delivering

- [ ] `check_page.py` prints `ok`.
- [ ] Every code block was run as written, and read line by line against the `code-sketch` checklist. The checker catches only the common faults.
- [ ] The steps agree with the library's own call, and the page says how closely.
- [ ] Every adverb is in the budget, measured at three or more sizes.
- [ ] Every row of the pieces table says `floor` or `opens`.
- [ ] `look.js` shows the page wide and at phone width, light and dark: every figure answers a pointer and a tap, no maths errors, no sideways scroll. Every dropdown was opened too.
- [ ] The parent page's row links down to this page, if you made the parent or the maintainer said yes.
- [ ] The page and the scripts that made its numbers are saved together.
- [ ] The maintainer gets the link, one line on what the numbers show, and any `[CHECK: …]` facts.
