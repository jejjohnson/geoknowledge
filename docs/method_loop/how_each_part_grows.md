---
title: "How each part grows"
subtitle: "GeoKnowledge · the method loop"
short_title: "How each part grows"
label: "method-loop-growth"
description: "What a new dataset, bench problem, method, category or piece of software must show before it enters GeoKnowledge, GeoBench or GeoStack, how big it may be, and which of those rules are already written in a repository."
date: "2026-12-22"
keywords: [protocol, datasets, benchmarks, categories, testing]
---

[The method loop](#method-loop) follows one method around GeoKnowledge, GeoBench and GeoStack. This page is about the parts it passes through: what a new dataset, bench problem, method, category or piece of software must show before it comes in, and who says yes.

:::{note} Where each rule stands
Each rule below carries one of two tags. **(rule today)** is already written in a repository and followed. **(agreed)** was agreed on 25 December 2026, but is not yet written into the repository it concerns, so nothing checks it there. What nobody has settled is under [Open question](#method-loop-growth-open). Counts were read on 22 December 2026.
:::

(method-loop-growth-routes)=
## What arrived?

There are five parts. GeoKnowledge holds the **categories** (the words everything is filed under) and the **methods**, with the questions they answer. GeoBench holds the **data** and the **benches**. GeoStack holds the **software**. What arrives decides which parts it touches, and in what order.

::::{figure}
:label: fig-method-loop-growth-routes
:no-subfigures:

```{image} ../images/method_loop/routes-light.svg
:class: gs-only-light
:alt: Five arrivals and the parts they touch. A paper with a new method: methods, benches, software. A dataset: data, benches. A question we can't answer: methods, data, benches. A word that is missing: categories, methods. A gap in a library: software, benches.
```

```{image} ../images/method_loop/routes-dark.svg
:class: gs-only-dark
:alt: Five arrivals and the parts they touch. A paper with a new method: methods, benches, software. A dataset: data, benches. A question we can't answer: methods, data, benches. A word that is missing: categories, methods. A gap in a library: software, benches.
```

What each kind of arrival touches, in order.
::::

- **A paper with a new method.** File the method with its question and its rivals, and test it on small real data. Only if it wins, or gives the same answer in less time, does the missing piece go into a library.
- **A dataset.** Check what can play the truth, and pin it. Then write a test card for each question it can examine. Old methods sit the new exam.
- **A question we can't answer.** Write the question first, and see if a method we have already answers it. If so, find data to test that. If not, the question becomes something to search for.
- **A word that is missing.** Look for the nearest word we have. If two questions really need a new one, the maintainer decides, and then the entries that need it can be written.
- **A gap in a library.** Search the four lists of public functions, add only what is missing, with its tests, then rerun the bench problems that use it. The scores must match.

:::{table} The whole protocol in one table. It mixes rules that hold today with rules that are agreed but not yet written into a repository; the sections below say which is which.
:label: tbl-method-loop-growth-protocol
| Part | It comes in when | Start no bigger than | The maintainer says yes to |
| --- | --- | --- | --- |
| **Data** | something in it can play the truth | 50 MB, no paid access | anything bigger, or behind a login |
| **Benches** | it tests one claim against one simple rival | 1 minute on a laptop | anything that won't fit |
| **Methods** | a source uses it, and it isn't here under another name | one entry, its rival and one question | what the weekly search brings |
| **Categories** | two questions need it, and no existing word will do | one word | every one |
| **Software** | it beat today's method somewhere, or gave the same answer in less time | the missing piece only | a new library |
:::

(method-loop-growth-data)=
## Data

A dataset belongs in GeoBench only if some of it can be hidden from the method and used to mark the answer. Otherwise it is an input, not an exam. There are four ways to get that truth, strongest first:

:::{table} What can play the truth.
:label: tbl-method-loop-growth-truth
| What plays the truth | Example | What to watch for |
| --- | --- | --- |
| **Someone set it** | Methane released through a meter | Few cases, in easy places such as flat desert |
| **Another instrument saw it** | Drifters against currents from a sea level map | It has errors of its own |
| **We held some back** | Whole 200 km squares of Spanish weather stations | The same kind of instrument, so shared errors stay hidden |
| **We made it up** | A simulated plume with a known rate | The simulation can be kinder than the world |
:::

- **Real, small and open (rule today).** Under 50 MB, downloaded once, with no account or a free one.
- **A product is not a truth (rule today).** ERA5, or a gridded sea level map, was itself made by fitting. It can be a rival or an input, but it can't mark the answer.
- **Pin it (rule today).** The record keeps the address, a fingerprint of each file, the licence and the citation.
- **Look before you trust (rule today).** In the Spanish network, six stations on the coast had the wrong sign on their longitude, which put them in the sea.
- **Say what it can examine (agreed).** Two new fields on each record: what plays the truth, and which questions it suits. Then a new method can find its exam, and a new dataset can find the old methods due a fresh one.
- **Fill an empty shape before adding to a full one (agreed).** The table shows where that leads.

:::{table} The shapes of small real data, and what has run.
:label: tbl-method-loop-growth-shapes
| Shape of the data | Run so far | Ready to go |
| --- | --- | --- |
| **One place, many days** | Florida Current, Madrid | Climate indices |
| **Many places, one moment** | Spanish stations | none listed |
| **Events** | Madrid hot spells | Methane plumes seen from aircraft over the Permian |
| **A map for every day** | Gulf Stream temperature | Sea level and temperature together, with drifters |
| **A profile with depth** | One Argo float | none listed |
:::

The Argo float was the last empty shape when we drafted this page, and it has since run, so every shape now holds something. The next dataset is open again. GeoBench keeps a [list of eight small candidates](https://github.com/jejjohnson/geobench/blob/main/docs/toy/candidates.md), and the three in the right-hand column are still waiting.

(method-loop-growth-benches)=
## Benches

This is the part with the most written down. GeoBench's [toy test protocol](https://github.com/jejjohnson/geobench/blob/main/docs/toy/protocol.md), merged on 22 December 2026, already covers it.

- **One claim, one dataset, one rival, one score (rule today).** Two of any of these is two tests. The "one score" part was relaxed on 23 December 2026: one still decides, and others may [explain it](#method-loop-better).
- **Under a minute on a laptop (rule today),** with no graphics card. A test that won't fit is made smaller. If it still won't, the maintainer decides before anything is built.
- **The prediction comes first (rule today).** A ten-line card says the claim, the rival, the pass mark and what we expect. Wrong predictions stay on the record.
- **Something must fail (rule today).** At least one case breaks an assumption on purpose. If nothing fails, a pass means little.
- **Hide what the method will really miss (rule today).** A cloud hides a whole patch of sea, so hiding scattered pixels is too easy.
- **Save the cost with the score (rule today).** Each problem's time, memory and machine are kept next to its metrics. All 28 take about 21 minutes together on the machine that timed them, and the slowest just over 5. The 13 on real data each take under a minute.

### How hard is it?

A test can be complex, expensive or difficult, and those are different things. GeoBench's [scale](https://github.com/jejjohnson/geobench/blob/main/docs/toy/complexity.md) covers all three with five reasons, each rated 1 to 4:

:::{table} Five reasons a test is hard. The first column is our reading of the scale, not part of it.
:label: tbl-method-loop-growth-hard
| In plain words | Reason | 1 is… | 4 is… | Allowed in a small test |
| --- | --- | --- | --- | --- |
| **Expense** | Data | one clean series | many sensors, decades of uneven records | 1 or 2 |
| **Expense** | Engineering | one file, seconds on a laptop | a cluster, terabytes | 1 or 2 |
| **Complexity** | Physics | none, only statistics | coupled dynamics, as in an ocean model | any |
| **Complexity** | Inference | a straight-line fit | 4D-Var, or a large network | any, if it still runs in a minute |
| **Difficulty** | Evaluation | a real measurement to compare with | no truth exists, as in "what if it hadn't warmed?" | 1 to 3 |
:::

A neural field trained for one map scores 4 on inference and breaks the one-minute limit, so it waits. A pretrained one may fit.

### Rules the protocol does not have yet

- **Note whether there is room to win (agreed).** Mapping temperature over Spain leaves room: kriging's error score is 54 % lower than its simple rival's. Filling gaps in the Florida Current leaves little: 3.6 % lower than a straight line. A better method could hardly show it there.
- **Climb one reason at a time (agreed).** Raise one of the five ratings by one step, so that when a method breaks we know why.
- **One size up from small is 10 minutes and 1 GB (agreed).** Only for a method that beat its rival on a small test. The protocol says such a method may move to a larger problem, but not how large.

(method-loop-growth-methods)=
## Methods

A method enters GeoKnowledge as a claim: what it computes, what it assumes, and what its name hides. It costs little to add one, so the bar is about being sure it is new, not about being good. Being good is for the bench to decide.

- **Someone used it (rule today).** A paper or a course chapter, one that we read. No source, no entry.
- **Search first (rule today).** Kriging is already here as optimal interpolation. A second name becomes an alias, never a second entry.
- **The question comes before the method (rule today).** Write what someone would ask, such as "how much does it rain where there is no gauge?", then the methods that could answer it.
- **Bring its rivals (rule today).** The ones the paper compares with, or rules out.
- **Say where the code is (rule today),** or record that we looked and found none.
- **Bring a test card too (agreed).** 219 of the 253 methods have never been on the bench. A newcomer should arrive with its ten-line card, even if the test runs later.
- **Methods from the weekly search answer a gap (agreed).** The search itself is agreed too. It brings at most three papers and one dataset a week, and each paper names the question it helps. It keeps to the toy test limits, 50 MB and one minute, and nothing is filed without the maintainer's yes. Papers picked by hand need no gap.

(method-loop-growth-categories)=
## Categories

Categories are the words everything else is filed under. They should grow slowest, because changing one touches every entry below it. There are three levels:

:::{table} The three levels of words.
:label: tbl-method-loop-growth-words
| Level | What is in it | How it grows |
| --- | --- | --- |
| **The core** | 11 verbs, 11 kinds of question, 9 kinds of noun, 14 ways to compare methods, 5 connecting words | Almost never, and only after a review |
| **General words** | "Map", "detect", "scalar grid field": words any scientist would know | When two questions need the word |
| **Field words** | "Plume", "along-track sea level", in 6 applications such as methane and ocean | More freely, built from general words |
:::

- **Second use (rule today).** A word comes in when two questions need it. Until then it stays inside the one question that uses it.
- **It must change something (rule today).** A property counts only if it changes which methods are allowed.
- **Prefer a narrower word (rule today).** A heatwave is an event with extra properties, not a new kind of thing.
- **For the core, two questions from two different applications (agreed).** If only the ocean needs a word, it is an ocean word.
- **Show the nearest word we have, and a question it gets wrong (agreed).** That is the whole case for a new one.
- **A new application needs three questions (agreed)** that the six we have can't hold.

One word is waiting now: a review of deep learning in oceanography asks to compare methods by the **energy** they use. None of the 14 ways does that. It has one use so far, so by the second-use rule it waits.

(method-loop-growth-software)=
## Software

GeoStack is the last to grow. Its main rule was decided on 22 December 2026, and it gives a method two ways in:

- **It beats today's method somewhere,** in a situation we can name. Where the test has a few comparable parts, such as years, it has to win by more than [a margin over luck](#method-loop-better).
- **It gives the same answer and error bars in less time.** The score is the same, and the measured time to fit, train or predict is lower. This is how a fast copy of a slow method we trust gets in, such as an emulator of an ocean model.

What "the same" and "faster" mean was decided on 25 December 2026. Two scores rarely agree to the last digit, so we suggest calling them the same when they differ by less than their spread between the held-out parts.

- **Search first (rule today).** Four lists hold every public function in the stack. What we are about to write often exists.
- **Put it with the library that owns the idea (rule today),** as low in the stack as it can go. A gradient on a grid belongs in gridax, even if a plume model asked for it.
- **It comes with its tests (rule today),** in the same change.
- **Only the missing piece (agreed).** If two of three pieces exist, the change holds the third.
- **Run the bench again with the library's version (agreed).** The scores must match the plain version, or the difference must be explained.
- **A new library is the last resort (agreed):** only when no library owns the idea and two of them would use it.

(method-loop-growth-tests)=
### Which tests does it need?

One question decides about convergence: **is there a knob that should bring us closer to the truth as we turn it?** If so, test the knob. If not, there is nothing to converge.

:::{table} What to converge and what to prove, by kind of method (agreed).
:label: tbl-method-loop-growth-kinds
| Kind of method | Convergence in what? | Worth proving in Lean |
| --- | --- | --- |
| **A closed formula**: Planck's law, a unit conversion | **Nothing. Skip it.** | That it undoes its inverse: radiance to temperature and back. Done in radiomax. |
| **A grid operator**: transport of dye, a gradient | Cell size | That the total is kept, and that the code equals the formula. Conservation is done in gridax. |
| **A time stepper**: Runge–Kutta | Time step | Little. The convergence rate is the real test. |
| **An iterative solver**: pressure solve, variational assimilation | Iterations, down to a tolerance | That the operator it relies on is symmetric. Done in gridax. |
| **A random method**: ensemble Kalman filter, a sampler | Number of members or draws | The algebra of one update. The randomness needs a statistical test. |
| **A trained network**: a cloud mask | No rate to expect. Held-out data is the test. | Only what is built in, such as an output that can't go negative. |
| **A pipeline of tested pieces**: radiance to methane column to flux | Nothing new. Test the joins. | Nothing. GeoKnowledge already checks that the units match. |
:::

**The order to run them in** is cheapest first, so that a silly mistake never costs a bench run. A failure at any row stops the ones below it.

:::{table} The checks, cheapest first (agreed).
:label: tbl-method-loop-growth-order
| Check | The question | Where it lives | Skip it when |
| --- | --- | --- | --- |
| **1. A known answer** | Is it right on one case we can work out by hand? | Library, every pull request | Never |
| **2. A property or a proof** | Is it right for every input? | Library. Proofs run only when a change reaches them | Lean can't read the code: try many random inputs instead |
| **3. Rounding** | Does it survive real computer arithmetic? | Library, every pull request | Never, and above all not beside a proof |
| **4. Convergence** | Does turning the knob help, at the expected rate? | Library, after the merge (slow) | There is no knob, or the same formula was already checked |
| **5. The joins** | Do the pieces fit together? | Library, after the merge | It is a single piece |
| **6. The bench** | Does it work, and better than what we have, or as good in less time? | GeoBench | It is a building block with no question of its own |
:::

**Three rules keep it small** (agreed):

- **Test each claim once, at the lowest place it can fail.** The bench doesn't recheck that dye is conserved, and gridax doesn't check whether a map beats another map.
- **Old pieces bring their tests with them.** A new arrangement of tested pieces needs tests of the joins and a bench run, not the whole list again.
- **A proof adds a guarantee and removes only its own twin.** Lean treats numbers as exact, so we keep one ordinary numerical test beside each proof. Most of today's proofs also hold only at the few grid sizes tried.

One day a proof could replace a convergence test. For a linear scheme of a well-posed problem, showing at every grid size that it is consistent and stable is enough to guarantee convergence (the Lax equivalence theorem). Today's proofs don't reach that.

(method-loop-growth-example)=
## One example on the way in

The Spanish weather stations went in on 22 December 2026. This is what each part gained, and what is left.

:::{table} What the Spanish stations added to each part.
:label: tbl-method-loop-growth-spain
| Part | What happened |
| --- | --- |
| **Data** | 149 stations over ten years, 35 MB, free. The first real map on the bench. |
| **Benches** | Three tests, each under a minute: mapping the daytime high, checking which hold-out gives an honest error, and mapping yearly rain. |
| **Methods** | No new method. Four new questions, answered by methods that were already there. Two predictions about them were wrong, and stay on the record. |
| **Categories** | No new core or general word. Only field words for stations and their maps. |
| **Software** | Nothing yet. The bench ran its own plain versions. gaussx and pyrox already have the two mapping methods, so the next step there is a rerun with their code. |
:::

**One piece may have earned its place.** Holding out random stations claimed an error of 1.02 °C, when the real one was 1.56 °C. Holding out squares as large as the empty region claimed 1.54 °C. We searched GeoStack for a function that holds out squares and found none.

(method-loop-growth-open)=
## Open question

- **When are two scores the same?** We suggest when they differ by less than their spread between the held-out parts, which is the margin a win already has to clear.

A question that stood here is closed. A map that wins by being blurred is never refused, as [the evaluation track](#method-loop-better) explains.

:::{seealso}
The rules marked "rule today" come from GeoBench's [toy test protocol](https://github.com/jejjohnson/geobench/blob/main/docs/toy/protocol.md), GeoKnowledge's [rules for entries](#design-knowledge-base-entries) and its skills, and GeoStack's [working rules](https://github.com/jejjohnson/geostack/blob/main/AGENTS.md). The rules marked "agreed" are not in those places yet. What comes out of these parts is on [What the parts produce](#method-loop-products).
:::
