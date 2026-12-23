---
title: "What the parts produce"
subtitle: "GeoKnowledge · the method loop"
short_title: "What the parts produce"
label: "method-loop-products"
description: "Courses, contents sketches, advice, papers, open benchmarks, software, agent skills and apps: what each one takes from GeoKnowledge, GeoBench and GeoStack, where it stands, and what it sends back."
date: "2026-12-22"
keywords: [products, courses, tutorials, consulting, benchmarks]
---

GeoKnowledge, GeoBench and GeoStack each hold something: questions and methods, data and scores, code. This page is about what we can make from them for other people. How a method gets in is on [The method loop](#method-loop), and how each part grows is on [How each part grows](#method-loop-growth).

:::{note} A draft, with its state marked
Courses, tutorials, consulting and apps were on the list from the start. **Papers, open benchmarks, released software and skills for AI agents are suggested additions**, not agreed yet. The rules at the end say which hold today. Counts were read on 22 December 2026.
:::

::::{figure}
:label: fig-method-loop-products
:no-subfigures:

```{image} ../images/method_loop/products-light.svg
:class: gs-only-light
:alt: The five parts, categories, methods, data, benches and software, feed a product. Someone uses it: a student gets stuck, a client asks something new, a reviewer names a rival we missed. A dashed path leads from there back to step 1 of the loop.
```

```{image} ../images/method_loop/products-dark.svg
:class: gs-only-dark
:alt: The five parts, categories, methods, data, benches and software, feed a product. Someone uses it: a student gets stuck, a client asks something new, a reviewer names a rival we missed. A dashed path leads from there back to step 1 of the loop.
```

What we make also brings new things in, and each of those starts at step 1 of [the method loop](#method-loop).
::::

(method-loop-products-each)=
## What each product takes, and what it sends back

::::{tab-set}
:::{tab-item} Courses
| Part | What it gives |
| --- | --- |
| **Categories** | The order to teach things in, simple words first |
| **Methods** | What each method assumes, and what its name hides |
| **Data** | One running example, followed through every chapter |
| **Benches** | Which method wins where, so the lesson isn't opinion |
| **Software** | Short code that runs inside the text |

**Ready when** the build runs, the numbers on the page come from it, and one person has read it.

**What it sends back:** a chapter with no method to point at, or an exercise nobody can solve with what we have.
:::
:::{tab-item} Tutorials
| Part | What it gives |
| --- | --- |
| **Categories** | The question each part asks, and the order they come in |
| **Methods** | The one method per line, and its simple rival |
| **Data** | A small dataset per line, real where we have one |
| **Benches** | What happened, wins and losses |
| **Software** | The library calls a full tutorial would use later |

For now this is a list of contents. **Ready when** every line names its data and its result, and the holes are marked.

**What it sends back:** the holes. Each one is a dataset or an exam to look for.
:::
:::{tab-item} Consulting
| Part | What it gives |
| --- | --- |
| **Categories** | The client's words, turned into a clear question |
| **Methods** | Ranked options, and why the others were ruled out |
| **Data** | The closest dataset we have to the client's own |
| **Benches** | The error to expect, and on which kind of data |
| **Software** | Code that can be handed over |

**Ready when** every assumption was stated or accepted by the client, and the limits are written down.

**What it sends back:** new questions, in the words people really use.
:::
:::{tab-item} Papers
| Part | What it gives |
| --- | --- |
| **Categories** | The claim, in words other papers use |
| **Methods** | Related work, and the rivals a reviewer will ask for |
| **Data** | Data others can download, with licence and citation |
| **Benches** | The figures, the scores and the predictions made beforehand |
| **Software** | Code at a fixed version, so others can repeat it |

**Ready when** the result holds on a second dataset and someone else can rerun it.

**What it sends back:** reviewers' questions, and rivals we didn't know about.
:::
:::{tab-item} Open benchmarks
| Part | What it gives |
| --- | --- |
| **Categories** | The kinds of question it covers |
| **Methods** | Simple rivals, already run, as the scores to beat |
| **Data** | A public part to practise on, and a hidden part to score |
| **Benches** | The card, the score and the pass mark |
| **Software** | A scorer that doesn't need GeoStack |

**Ready when** someone outside can hand in an answer and get the score we would give, and we have settled [what counts as better](#method-loop-better).

**What it sends back:** other people's methods. The best source of new rivals.
:::
:::{tab-item} Software
| Part | What it gives |
| --- | --- |
| **Categories** | A place for each function, filed by what it does |
| **Methods** | What it computes, and when not to use it |
| **Data** | Small examples for its tests |
| **Benches** | Proof that it earned its place |
| **Software** | The library itself |

**Ready when** it passes its tests, matches the bench, and has a worked example.

**What it sends back:** bugs, and requests for what is missing.
:::
:::{tab-item} Agent skills
| Part | What it gives |
| --- | --- |
| **Categories** | The words that say when to use the skill |
| **Methods** | How to choose between methods |
| **Data** | A tiny example to try it on |
| **Benches** | The mistakes to avoid, taken from tests that failed |
| **Software** | The functions to call, so an agent doesn't rewrite them |

**Ready when** an agent using it picks the right method on questions we know the answer to.

**What it sends back:** requests it can't parse. Each one is a gap in GeoKnowledge.
:::
:::{tab-item} Apps (not ready)
| Part | What it gives |
| --- | --- |
| **Categories** | The names it files things under: a plume, a source, an operator |
| **Methods** | Which method each step runs, and when to trust it |
| **Data** | Scenes to run on |
| **Benches** | What it misses, so an empty map isn't read as "no leak" |
| **Software** | The detection itself, and how often a source is on |

geoapps, still being built. **Ready when** a team can go from a scene to an alert it would act on.

**What it sends back:** people's verdicts. Each confirmed or rejected plume is a labelled example.
:::
::::

(method-loop-products-state)=
## Where each one stands

:::{table} Eight products, who they are for, and what is missing.
:label: tbl-method-loop-products-state
| Product | For | Today | What is missing |
| --- | --- | --- | --- |
| **Courses** | someone learning **why** a method works | 18 courses, 33 chapters written in full | Most chapters are still a card with the main points |
| **Tutorials** | someone learning **how** to run it | 20 series planned, 1,285 notebooks in all. About 280 exist in the libraries | For now, short sketches like [the two below](#method-loop-products-sketches). Writing full ones waits |
| **Consulting** | someone with a decision to make | A skill that turns a loose request into a clear question and ranked methods | A report a client could read |
| **Papers** (suggested) | other researchers | One planned: [MethaneBench](#app-methanebench), for early May 2027 | Co-authors, and most of its data |
| **Open benchmarks** (suggested) | people with a method of their own | 28 problems anyone can rerun | A way to hand in an answer and get a score |
| **Software** (suggested) | people who build | 25 libraries | A record of which ones the bench has checked |
| **Agent skills** (suggested) | Claude, and anyone working with it | 11 plugins: one for the whole stack, 10 for single libraries | Plugins for the other libraries |
| **Apps** (geoapps, **not ready**) | a team that has to act on what a satellite sees | Four of six planned apps have a first version, for methane plumes only | The other two apps, other kinds of event, sign-in, and sending alerts out |
:::

**geoapps is on the list, but it isn't ready.** It holds no science of its own. It takes what GeoStack detects, a person decides what is real, and the rest of the team works from that. Its confirmed plumes could one day become real data for GeoBench.

(method-loop-products-sketches)=
## What a contents sketch looks like

Full tutorials wait (decided, 22 December 2026), so for now the product is **the list of contents**. Here are two samples, built only from what the bench has already run or is missing. Each line gives one idea, the data, and what the bench found.

:::{table} Sketch 1, what's under the gap?
:label: tbl-method-loop-products-gap
| Line | Tried on | What the bench found | State |
| --- | --- | --- | --- |
| **Part I · One place** | *what did we miss while the instrument was off?* | | |
| 1. Draw a straight line first | Florida Current, 40 years of daily transport | Off by 2.07 Sv. This is the score to beat | real data |
| 2. Add an error bar with a Kalman smoother | The same record | Hardly closer, 2.03 Sv. But its 90 % interval holds 89 % of the hidden days | real data |
| 3. Break it: assume the current remembers ten times longer | The same record | The curve looks the same, and the interval holds only 39 % | real data |
| **Part II · A country** | *what happens between the stations?* | | |
| 4. A map from 149 thermometers, with kriging | Spain, mean daytime high | 1.1 °C off, against 1.7 °C for a distance-weighted average | real data |
| 5. Why height comes out first | The same stations | Leave it in and the error grows to 3.6 °C | real data |
| 6. How wrong is the map where nobody measures? | The same stations | Hiding random stations claims 1.02 °C. The real error is 1.56 °C | real data |
| **Part III · A moving sea** | *what is under the cloud?* | | |
| 7. Fill clouds with a few spatial patterns | Gulf Stream surface temperature, 2018–2019 | It loses: 1.59 °C against 1.07 °C for a straight line in time | real data |
| 8. When clouds sit on the cold water | Simulated temperature maps | The method reports about half its real error | simulated only |
| 9. A filler that knows which day comes next | Gulf Stream | The next one to try | not run yet |
:::

Eight of the nine lines have been run, seven of them on real data. Each part makes the hole harder: first in time, then in space, then in both while the water moves.

:::{table} Sketch 2, how much methane is leaking?
:label: tbl-method-loop-products-methane
| Line | Tried on | What the bench found | State |
| --- | --- | --- | --- |
| **Part I · One scene** | *is there a plume at all?* | | |
| 1. Look at empty scenes first | 200 scenes with no leak | No false alarms. A 60 kg/h leak is always seen, a 25 kg/h leak almost never | simulated only |
| 2. See fainter leaks by grouping neighbouring pixels | Scenes with a 40 kg/h leak | Found in 79 % of scenes, against 46 % for the brightest pixel. The price: 2 false alarms in 200 | simulated only |
| 3. Is the new detector really better? | The same scenes, given to both | Comparing scene by scene shows it in 98 % of studies. Ignoring the pairs, 69 % | simulated only |
| **Part II · One plume** | *how many kilograms an hour?* | | |
| 4. From a picture of a plume to a rate | A 500 kg/h leak | 18 % too low, because the plume's faint edges get cut off | simulated only |
| 5. Break it: get the wind wrong | The same leak | With the wind 30 % too low, the rate is 42 % too low | simulated only |
| **Part III · One year** | *what did we miss between passes?* | | |
| 6. How small a leak can we see? | A year of passes over known leaks | It needs small leaks in the sample. With only big ones there is no curve to fit | simulated only |
| 7. From 50 passes to a yearly average | 30 simulated years | The interval holds the truth every year. Overrate the detector and the estimate drops by a quarter | simulated only |
| **Part IV · A real leak** | *does any of this survive outside?* | | |
| 8. A leak that someone opened on purpose | None on the bench yet | This is the big hole in the sketch | not run yet |
| 9. Which plumes are worth a phone call? | The question is in GeoKnowledge, with no exam | Where this sketch would hand over to geoapps | not run yet |
:::

Seven of the nine lines have been run, and none on a real leak. **The sketch shows that before anyone writes a page.** Each part uses the one before: we need to know what we can see before we can say what we missed in a year.

**What makes a sketch hold together** (suggested):

- Every part is a question, and the next part needs its answer.
- Every line names its data and what the bench found, wins and losses alike.
- The simple rival comes first, so the reader knows what to beat.
- At least one line breaks the method on purpose.
- Holes stay in the list. They are the next things to look for.

(method-loop-products-spain)=
## One finished problem, many products

None of these should start from a blank page. A problem that has been round the loop already holds the question, the data, the scores and the code. Take the map of daytime highs over Spain:

:::{table} What one bench problem could become.
:label: tbl-method-loop-products-spain
| Product | What the Spain map could become |
| --- | --- |
| **Course** | A section on why a map should be checked on whole empty regions, not on random stations |
| **Tutorial** | Three lines of a sketch: the map, why height comes out first, and how wrong it is where nobody measures |
| **Consulting** | Advice for anyone with few gauges: how far off the map is where there are none |
| **Paper** | Not by itself. The finding is known, so it would need a second country and something new |
| **Open benchmark** | The 149 stations, with the hidden squares fixed, for others to try |
| **Software** | The function that holds out whole squares, which GeoStack lacks |
| **Agent skill** | One line in a skill: never check a map with a random split when the gaps are large |
| **App** | Nothing. geoapps follows events that come and go, and this map stands still |
:::

(method-loop-products-rules)=
## Rules for what goes out

- **Every number comes from code that ran (rule today).** The course chapters already work this way: a chapter's numbers come from its own build.
- **The client decides (rule today).** Consulting gives ranked options with their trade-offs, and says what the data can't answer.
- **Say how well each claim was tested (suggested).** Never tested, tested on simulated data, or tested on real data. That holds for a lesson as much as for a paper.
- **Say where it loses (suggested).** Filling clouds in the Gulf Stream with a few spatial patterns lost to a straight line in time, 1.59 °C against 1.07 °C. A course that teaches the pattern method should say so.
- **Finish the loop first, then choose (suggested).** Pick one or two products per problem, by who needs it. A contents sketch is the cheapest, and a paper costs the most.
- **A paper needs a surprise that holds twice (suggested).** Something we didn't predict, seen again on a second dataset.
- **A client's data stays private (suggested).** What comes back to GeoKnowledge is the kind of question, without the client's name or numbers.

:::{seealso}
The scores come from GeoBench's [results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md). How it all learns from its own results is on [How the loop improves itself](#method-loop-improves).
:::
