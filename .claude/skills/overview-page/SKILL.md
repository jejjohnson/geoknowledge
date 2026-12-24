---
name: "overview-page"
description: "Write a level 1 page for an algorithm or method: one sentence, its pieces by role, the contract, API usage and the budget. Use for an overview of a method; to open one of its pieces use algorithm-page."
---

# Overview page (level 1)

A level 1 page is the overarching description of one method. The reader should finish knowing what the method does in one sentence, which pieces it is made of, how to call it, what it costs, and which problems are too big or too small for it. They should not need a derivation to get there.

| Level | Answers | Its code | Skill |
|---|---|---|---|
| 1 | What is it, what is it made of, can I afford it? | the algorithm contract and API usage | this one |
| 2 and deeper | What does one piece do, and why is that right? | the same, plus a folded sketch under each step | `algorithm-page` |
| Walkthrough | How does one form of the method go, from start to finish? | the same, folded, plus a full tutorial | `walkthrough-page` |

**Load these skills before writing, not after:** `code-sketch` (and `python-style`, which it builds on) for every code block, `eman-style-math` for symbols, `eman-prose-tech` for prose.

## Start from

```bash
pixi run python docs/templates/method-pages/new_page.py overview page.html   # the blank, complete in one file
pixi run python docs/templates/method-pages/check_page.py page.html        # what is still missing
node docs/templates/method-pages/look.js page.html out                     # the page wide and on a phone
```

The parts are in `docs/templates/method-pages/`. What the three kinds of page share is there once (`page.css`, `figures.css`, `viewer.js`, `figures.py`, `check_page.py`), so a change to the look or to a rule is made in one place. `look.js` needs Node with Playwright.

Make the blank with the command above, fill every `{{blank}}`, and keep the class names and the order. Don't edit the template for one page.

## Sort the pieces first

Write one sentence that says what the method does, then sort its words. This is the role ladder.

| Rung | Word | Test | GP example |
|---|---|---|---|
| 0 structure | noun | it is acted on | the record, the prior over kernels |
| 1 primitive | verb | a pure function with one job | score a kernel, condition on the data |
| 2 strategy | adverb | swapping it leaves the target unchanged | by VI or by NUTS |
| 3 model | noun phrase | it holds state between calls | the conditioned GP |
| 4 algorithm | sentence | it puts the others together | forecast with a committee of kernels |

Setup work (loading, scaling, choosing priors) sits beside the ladder. If swapping an "adverb" changes the quantity being computed, it is a different method, not a strategy.

## Page order

1. **Title**: numbered and short ("Series 0 · Overview"), with the detail in the subtitle.
2. **The sentence**, with its words coloured by role.
3. **Why**, in three sentences without symbols, then one ELI5 with a field picture.
4. **The data**: the readings in an interactive figure, then a table of facts (how many, extent, spacing, range, where we predict, source). The problem only, no result yet.
5. **When to reach for it**: good fit against poor fit.
6. **The pieces**: nouns, verbs, adverbs, noun phrases, in that order, then back to the sentence as three to five moves.
7. **The contract**: a collapsed table of the symbols in the code, the block below, then a table of takes, gives, needs, promises, does not promise, costs.
8. **Calling it**: set up, then the one call, and which argument swaps the adverb. The function body goes in a collapsed dropdown. Then **What it gives**: the solved picture on the same data, where the method did badly, and "What these numbers say about …".
9. **The budget**: see below.
10. **One method, several ways**: a table that links the level 2 pages, with one computed number each.
11. **Every piece in one table**: piece, rung, kind, used by. The Piece column holds only types, classes, methods and functions, never descriptions. The rung is a chip in the same colour as its word in the opening sentence. When a level 2 page opens a piece, its row links there.
12. **Where to go next**, and a footer with the draft number and the package version or commit.

## The contract

One code block, read from top to bottom, with six headings in this order. The shapes are custom jaxtyping types, and every line has its Unicode equation.

```python
# Shapes: N months seen; N_* months to forecast; S committee members

# Types
# y ∈ ℝ^N
RecordValues = Float[Array, "time"]
# t_* ∈ ℝ^(N_*×1)
ForecastTimes = Float[Array, "new 1"]
# μ̄ ∈ ℝ^N_*
ForecastMean = Float[Array, "new"]
# σ̄² ∈ ℝ₊^N_*
ForecastVariance = Float[Array, "new"]


# Input
# y = f(t) + ε,  ε ~ 𝒩(0, σ²_n I)
values: RecordValues
# t_*, on the same scale as t
new_times: ForecastTimes
# today (pyrox-gp)
# f ∣ θ ~ 𝒢𝒫(0, k_θ)
gp_prior: px.GPPrior = px.GPPrior(kernel, times)


# Parameters
# q(log θ) = 𝒩(m_q, Σ_q) with Σ_q diagonal, the adverb
make_guide: type[autoguide.AutoContinuous] = autoguide.AutoNormal


# Output
@dataclass
class Forecast:
    # μ̄ = 1/S ∑_s μ_s  ≈ 𝔼[f(t_*) ∣ y]
    mean: ForecastMean
    # σ̄² = 1/S ∑_s σ²_s + 1/S ∑_s (μ_s - μ̄)²  ≈ 𝕍[f(t_*) ∣ y]
    variance: ForecastVariance


# Function
# user
# p(f_* ∣ y) = ∫ p(f_* ∣ y, θ) p(θ ∣ y) dθ
#            ≈ 1/S ∑_s p(f_* ∣ y, θ_s),  θ_s ~ q(θ) ≈ p(θ ∣ y)
fully_bayesian_forecast: Callable[
    # inputs: gp_prior, values, new_times
    # parameters: make_guide
    [px.GPPrior, RecordValues, ForecastTimes, type[autoguide.AutoContinuous]],
    # output: μ̄, σ̄²
    Forecast,
] = ...


# Use
# user
# (k_θ, t, y, t_*) → (μ̄, σ̄²)
forecast: Forecast = fully_bayesian_forecast(
    gp_prior, values, new_times, make_guide
)
```

- **Types** name each array for what it is (`RecordValues`, not `Array1D`), with its symbol and space above.
- **Input** is the data and what is built from it. **Parameters** are the settings and the adverb, with their defaults.
- **Output** is a dataclass, so every result has a name and its own equation.
- **Function** carries the marker, then the exact quantity and what is computed in its place. It lists the argument names in comments, because a `Callable` holds only types.
- **Use** calls it with the names declared above, and nothing new.

## The data, the figures and the results

These rules hold on every kind of page: Overview, Component and Walkthrough.

- **Data before results.** Show the readings and their facts first, then the model where it is built, and the solved picture only after the maths (on an Overview, after the contract and the call). Never put the solution beside the problem.
- **Figures are interactive.** A reader points at them or taps them to read a value, pinches to zoom and drags to move, and it has to work on a phone. Write `<div class="gb" data-gb="name"></div>` on the page and fill it with `put("page.html", {"name": {...}})` from `figures.py` (run the script with `PYTHONPATH=docs/templates/method-pages`); its docstring lists maps and series. A posterior density or a correlation curve is a series. A still drawing is only for a sketch with no values to read.
- **What the settings mean.** Under "What these numbers say about …", turn every fitted setting back into kilometres, days or °C with its range, hold it against something the reader knows (300 km is the size of a Gulf Stream meander), and link it back to the data. Say which settings the data pin down and which they leave open.
- **Shared data.** If the project keeps shared examples, take the data set and its saved fits from there, and run only what is missing. Without them, any real public data set will do. Never write a storage address, a key or a token into a page, a script or a skill.
- **The method, not a contest.** No hidden stations, cross-validation or score tables on a tutorial page. Compare the answers that the variants give.
- **Plain words for averaging.** Say "draws of the kernel's settings, averaged like an ensemble forecast", not "50 kernels".
- **A simple draft first.** Show the maintainer a first version on small runs before starting long ones.

## Every code block

The contract, "Calling it" and the function body all follow `code-sketch`. These are the rules that were broken in earlier drafts:

- The block opens with `# Shapes:`, and one size keeps one name on the whole page.
- Above each line, in this order: the marker on a call into the stack, the equation on a mathematical line, the shape on an array result (`# (S, N_*) → (N_*,)`).
- Write the real equation, not a gloss: `# log p(y ∣ θ) = -½ yᵀ C_θ⁻¹ y - ½ log det C_θ - N/2 log 2π`, never "the evidence". Where the code approximates, show both sides, joined with ≈.
- Use einx for reductions, products and rearranges of plain arrays: `einx.mean("[member] new", means)`, never `axis=`, `.T`, `reshape`, `@` or `jnp.dot`. A lineax or gaussx operator keeps its own methods and is never made dense to use einx.
- One operation per line, so a sum of two terms gets a name for each term and an equation above each.
- Conditioning is ∣ (U+2223), and letter subscripts are plain (`θ_s`, not a Unicode subscript letter).
- Import modules under their aliases (`import numpyro.infer as infer`), not bare functions.
- Every symbol in a comment is in the collapsed symbols table or the prose above the block.

## The budget

This section turns cost into problem sizes, so the reader can hold it against the machine and the time they have.

1. **Cover every form.** Each form or variant the page names gets its own row and its own line in the chart. If one can't be put on the same basis as the others, keep its row and say why; never leave it out silently.
2. **Choose one unit of work**, the call that dominates (one score with its gradient, one model run, one matched-filter pass). Count how many of them each strategy takes.
3. **Measure it.** Time the unit and record its memory at three or more sizes, on a named machine, with the model the page really uses. Work out the growth from those, and compare it with the theory. If they disagree, find out why before writing.
4. **Give two rows to a form whose cost depends on the problem**: the running example, and the favourable case. Say what separates them (extra dense terms, a basis that has to grow with the domain).
5. **Tabulate** the memory for one unit, the time on the running example, the largest problem in 1 hour and in 12 hours, and the largest that a small and a large machine hold. Mark every extrapolated number with ≈, and say how much memory was left free.
6. **State the ceiling.** Say whether time or memory runs out first, and what doubling each one buys. With N³ time, twice the time buys only 26 % more points. Then say what to change instead of buying a bigger machine.
7. **State the floor.** This is the smallest problem where the data say more than the prior or the default does. Find it with a small simulation whose truth is known. Also give the size past which something simpler does as well.
8. **Place the running example** against both limits, even when it falls outside them.
9. **Say what was not measured** (a GPU, another strategy), and when two timings use different settings. Never fill a gap with a guess.

Keep the measuring scripts to about a minute each, and never run two timings at once.

## Rules

- No derivations, numbered steps or assumptions. They belong on the level 2 pages.
- At most three displayed equations in the prose, and at most 1,800 words (the checker stops there). Equations inside code don't count.
- Every number, picture and snippet marked "today" comes from a script that was run.
- Every piece named in the prose appears in the pieces table or is an argument in the contract.
- Use examples from remote sensing, physical oceanography or scientific machine learning.

## Before delivering

- [ ] `check_page.py` prints `ok`.
- [ ] Every code block was read line by line against the `code-sketch` review checklist. The checker catches only the common faults.
- [ ] The contract, the body and the usage code ran together, and the results match the named types.
- [ ] The budget has a row for every form the page names, measured sizes, a ceiling, a floor, and what was not measured.
- [ ] `look.js` shows the page wide and at phone width, light and dark: every figure answers a pointer and a tap, no maths errors, no sideways scroll.
- [ ] The level 2 links work.
