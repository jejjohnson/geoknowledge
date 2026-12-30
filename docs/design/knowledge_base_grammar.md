---
title: "The grammar"
subtitle: "Knowledge base · design · built · 14 December 2026"
short_title: "Grammar"
label: "design-knowledge-base-grammar"
description: "The vocabulary and its parts of speech, its four layers from core to implementation, how GeoStack fits, the knowledge areas, rungs and connectives, and grain."
date: "2026-12-06"
---

+++ {"part": "abstract"}

The grammar is the knowledge base's small, closed core: seven parts of speech, four layers from general to specific, five connectives and seven rungs.
It says which words exist and how they combine; the dictionary fills it with entries, and selection is the parser that runs on it.

+++

## The vocabulary

Every word belongs to exactly one part of speech.
A word that passes no membership test stays out.

| Part | Keyword | Membership test | Examples |
| --- | --- | --- | --- |
| Noun | shape | has a state you can store and index | sequence, set, grid field, point set, graph, quantity |
| Adjective | property | changes which strategies are allowed; its value is declared on the problem | Gaussian noise, a declared prior covariance, a known wind direction |
| Verb | action | an intent with no method and no cost | estimate, transform, invert; narrower: map, retrieve, detect |
| Adverb | strategy | a method: a committed way of doing a verb, with a contract, costs and what it needs | by optimal interpolation, by a matched filter, by a threshold mask |
| Mood | the question asked | its kind, what counts as a good reply, and by how much | a value with a calibrated interval; yes or no with at most one false alarm in a hundred |
| Connective | — | builds a phrase out of phrases | then, for each, given, until |
| Principle | unit of mastery | a statement true of the world that explains why a method works or fails; one idea a learner holds or doesn't | sampling adequacy, the detection limit, units bookkeeping |

Every word is also filed under a category (a knowledge area, below), for browsing only; categories play no part in selection.

**A strategy is a method, and nothing else.**
A strategy is one method with one verb.
Its settings are a field inside it, and its `rung` says how big it is ([Syntax](#kb-syntax)).

**A mood has three parts: a question kind, a requirement and parameters.**
The kind is one of eleven questions (yes or no, which ones, how much, how much and how sure, and so on).
The requirement says what counts as a good reply, and the parameters say by how much.

:::{note} Built 15 Dec 2026 ([#39](https://github.com/jejjohnson/geoknowledge/issues/39))
Requirements are entries, a closed list per question kind, as the question kinds are: `kb/core/requirements.yaml` holds 170, part `requirement`, each with the `question` it belongs to. The validator checks that every mood, clause and sentence names a requirement of its own question kind, and that every requirement is named somewhere.
A suffix that names the axis an answer is given over is not part of a requirement, because the binding's dims already say it: `best_estimate_per_cell` merged into `best_estimate`, `calibrated_interval_per_cell` and `_per_query` into `calibrated_interval`, and the other sixteen such suffixes the same way (`derivative_per_cell` into `derivative`, `variance_per_frequency` into `variance`, …). Two pairs of words for one answer merged (`boxes_overlap` into `overlaps_the_query`, `equal_keys` into `exact_key_match`), and three requirements were renamed because their names were taken: `saturation_vapour_pressure` (a strategy), `shared_information` (a noun) and Dijkstra's `least_total_cost`, which is also a requirement of plans.
No chosen plan changed; eleven verdicts on methods that are now rivals turned from wrong answer to undetermined or unbound.
:::

**A strategy can say where it sits in the three stacks.**
The [three stacks](#three-stacks) of the mathematical modelling lens give a coordinate the other fields do not: whether a method states the model, asks something of the data or judges the result, and whether it is assumed, run every time, or learned once to stand in for the run.
`kb/core/levels.yaml` holds the twenty-three levels of the four stacks, part `level`, each with its stack, its tier, the level test and near miss of the [membership tests](#membership-tests), and its ladder of choices.
The four levels of a model's assumptions hold several choices each, so they have [slots](#design-knowledge-base-models) in place of a ladder.
A strategy's `places` names the levels it sits at, each with the step of that level's ladder (or the word of a slot) it takes (`{level: inference_approximation, step: laplace}`), and the validator checks both.
A method can sit at more than one level (4D-Var is a point approximation driven by gradient descent); `places` plays no part in selection yet, and thirty strategies carry it so far.

```yaml
# clause detect_plume
question: {kind: boolean, requirement: false_alarm_rate_at_most, params: {rate: 0.01}}
```

The mood matters because the same noun and verb asked as a different question allow different strategies.
"Map sea level" as a best guess and as a map with calibrated errors are two moods, and plain 4D-Var serves only the first.

**A named method is a word to translate, not a basic word.**
"Matched filter", "integrated mass enhancement" and "4D-Var" are names people hand over, and each hides several steps and choices.
In the knowledge base such a name is an alias for a phrase: an entry that lists its `steps`, each of which is an entry, and a `hides` field that says what the name does not.
The validator refuses a step that has no entry.

```yaml
id: ime_flux
aliases: [integrated mass enhancement, IME]
steps: [masked_sum, extent_along_direction, steady_mass_balance]
hides: >-
  That the last step is an inversion, not an integral: it assumes the plume is steady ...
```

## Layers of the vocabulary

The vocabulary is layered from general to specific.
Each layer only narrows the one above it: a domain word is a compound of general words, and nothing below can add to the core.
GeoStack is not a layer of its own; it is one domain plus one implementation (next section).

| Layer | Holds | Membership test | Examples | Changed by |
| --- | --- | --- | --- | --- |
| Core | the closed lists: eleven verbs, nine noun kinds, eleven kinds of question, fourteen criteria, five connectives | needed in every field | estimation, inversion; set, graph, grid field, quantity; a value with its uncertainty | research, after review |
| General | narrower words and methods that scientific computing in any field uses | makes sense to a numerical analyst who has never seen Earth data: swap the ocean for a bar, and it is still true | map, retrieve, detect; scalar grid field, decision; optimal interpolation, matched filter, threshold mask | research for new words; documenting for strategies under them |
| Domain | the words one system adds, mostly compounds of general words | needs the system to be understood | the Earth: hyperspectral scene, column enhancement, plume, along-track sea level | research for new words; documenting for examples |
| Implementation | what one software stack provides: which function implements which strategy, at which commit | names a repo, file and line | GeoStack: `plumax.geo.IMEEstimate`, `vardax`, `radtrax`, `kernellib` | documenting |

The validator enforces the direction: an entry may build only on its own layer or a more general one.

(design-knowledge-base-levels)=
### The four levels

The domain layer has two levels of its own, the system and the application, so the words a problem is written in sit on four levels.
A system is a real thing with a state, a boundary, and flows in and out: the Earth, a population.
The implementation layer stands beside them: it says which code runs a method, and may point at any level.

```text
5  links         the satellite observes the ocean  ·  links/
                              ↓                    ↓   (the one entry that names two systems)
4  application   methane · ocean · extremes · …    │  another system's applications
                 domain/earth/<application>/       │  domain/<system>/<application>/
                              ↓                    │           ↓
3  system        Earth                             │  another system
                 domain/earth/                     │  domain/<system>/
                              ↓                    ↓
2  universal     computation · evidence      physics · chemistry · biology · behaviour · made
                 general/ general/evidence/  general/physics/ …
                              ↓
1  grammar       verbs, noun kinds, kinds of question, kinds of rule         core/
```

An arrow reads "may build on".
An entry builds on its own level or one below it, and never sideways:

| An entry of… | may build on | may not build on |
| --- | --- | --- |
| a link | the two cards it joins, and the levels below them | nothing is built on it: no card, law or method may name a link |
| an application | itself, its own system, the universal level, the grammar | another application, another system |
| a system | itself, the universal level, the grammar | its own applications, another system |
| the universal level | itself, the grammar | any system |
| the grammar | itself | anything else |

A link is the one place two systems meet, and it meets them from above: it names their two cards, and neither card knows it exists.
Delete a link and both systems still stand, which is what keeps a system a plugin.
There are three kinds, in `kb/core/links.yaml`: an instrument `observes` what another system is doing, two systems `exchanges_with` each other, and someone with a lever `acts_on` a system.
The first one written is the satellite observing the ocean (`kb/links/`).

The first two levels are the core that every problem shares; a system, with its applications, is a plugin: a folder that can be added or taken away without touching the core or another system.
There are six systems so far: the Earth, a population, which came with the epidemic, one person's body, which came with a drug in the blood and now holds a person in training as well, observing, which came with a satellite watching the sea and is the one system we build rather than find, a kitchen, which came with cooking a joint of meat and borrows the Arrhenius rate the drug brought, and an economy, which came with prices and jobs and is the first whose rates are nobody's law of nature: what its figures mean and when they arrive are rules people made.
The epidemic shows the levels at work.
Undoing the delay between an infection and a death is universal: a delay blurs a series of counts as an instrument blurs an image, so `richardson_lucy_deconvolution` is in `general/`.
Correcting an ensemble with a new reading came from weather and ocean forecasting, and is universal too.
The three boxes of people who can catch it, have it and had it are not: they need something that people catch from each other, so they stay in `domain/population/epidemic/`.
What two systems share has to be universal, and what two applications of a system share is universal or belongs to the system.

Links may still go across: a symbol's `see_also` can point at another system's symbol, because nothing is built on it.

To choose the level of a new method, swap the ocean for a bar and ask whether the method is still true.
Optimal interpolation is: it fills the gaps between any readings, so it is universal.
The geostrophic current is not: it needs a rotating planet, so it belongs to the Earth.
So do the distances on the ellipsoid, the height above the geoid, the position of the sun and the mixed layer depth.

The answer can be wrong the first time, so the filing is read again as the base grows.
Two methods first filed under the Earth have moved to `general/physics/`: the potential temperature, which brings a parcel of any dry gas to a reference pressure, and the buoyancy frequency, which says how strongly any stratified fluid resists being stirred.
Neither needs the Earth, and the oven of the kitchen now reaches both; the epidemic, which obeys no law of physics, still does not.
The two geostrophies stay under the Earth, because they carry its rate of rotation and its radius as constants and the width of the equatorial blend was fitted to drifters in the Pacific.

(design-knowledge-base-rules)=
### The rules a system obeys

What is universal comes in seven kinds of rule, a closed list in `kb/core/rules.yaml`.
What happens when a rule is broken puts each kind in one of four families:

| Family | If you break it | Kinds | Example |
| --- | --- | --- | --- |
| formal | you cannot: the sum is simply wrong | computation | a 10 km grid cannot show a 2 km eddy |
| reasoning | the sum is right, and the conclusion does not follow | evidence | "no plume seen" is not "no leak" |
| natural | you have left the range where it holds | physics, chemistry, biology, behaviour | currents stop following the slope of the sea at the equator |
| made | a fine, or people change the rule | made | civil time gains a second when a committee says so |

**Computation** is what holds for any numbers, whatever they count, and **evidence** is what a result lets us conclude; every system uses both, so none declares them.
Counting what enters and what leaves a store is computation: that is a law of physics for the heat of the ocean and bookkeeping for the people of a town, and the same sum.
The other five hold only where the thing itself is of that kind, so each application says which it obeys, in its system's `system.yaml`:

| | Physics | Chemistry | Biology | Behaviour | Made |
| --- | --- | --- | --- | --- | --- |
| extremes, floods, catalogue, geoapps | ✓ | | | | |
| ocean | ✓ | ✓ | ✓ | | ✓ |
| solid Earth | ✓ | ✓ | | | |
| ice | ✓ | | | | |
| climate | ✓ | | | | |
| groundwater | ✓ | ✓ | | | |
| methane | ✓ | ✓ | ✓ | ✓ | |
| epidemic | | | ✓ | ✓ | |
| drug | ✓ | ✓ | ✓ | | |
| exercise | ✓ | | ✓ | ✓ | |
| satellite | ✓ | | | | ✓ |
| cooking | ✓ | ✓ | | | |
| prices and jobs | | | | ✓ | ✓ |

A law is filed in the folder of its kind: Planck's law in `general/physics/`, the Arrhenius rate in `general/chemistry/`, contagion in `general/biology/`, and how people react to a forecast in `general/behaviour/`.
It may build on its own kind, on computation and on evidence, and neither of those builds on a law.
Behaviour is the weakest of the natural kinds: it holds habits, not laws, so a rate fitted to it can change as soon as people have a reason to change it.

A made rule is true because people agreed on it, so its entry says what a law need not: who made it (`made_by`), where it holds (`where`), since when (`from`) and, when an end is known, the first day it no longer holds (`until`).
The first is the leap second, `leap_seconds_are_announced`: the ocean needs it to put altimeter times on a steady clock, and it ends on 20 May 2027, when UTC becomes continuous.
A made rule sits at the lowest level where it holds: clocks in `general/made/`, a rule for one application with that application.
`validate` checks that the maker, the place and the dates are there; whether a rule is still in force is for a person to look up.

(design-knowledge-base-patterns)=
### The shapes that come back

Some behaviours turn up in system after system.
A warm patch of sea gives its heat to the air over a few months, the liver clears a fixed share of a drug from the blood each hour, a fixed share of those who are ill recover each day, and a trained gain is lost over weeks once the training stops.
Two of those lean on a named law, one of chemistry and one of biology; the other two lean on nothing but counting what enters and what leaves. All four are the same maths: a store that loses a fixed share of itself each moment forgets where it started and settles at whatever is feeding it.

A behaviour like that is maths, so it is filed in the universal level, in `kb/general/patterns.yaml`, as a `pattern`.
Each one says what it is in words (`summary`), its `shape` in one line, the one number that `decides` what the shape does and what happens either side of that number, something everyday it is `like`, when it `holds_if` and when it `fails_if`, and where it was `seen_in`: for each sighting, the application, the model, and the process word and flow of that model.

A pattern gets in when two systems have been seen using it, which is what keeps it a finding rather than a guess, and `validate` checks that every sighting names a process the model really has.
The first one, `fading_store`, was seen in three: the ocean, the epidemic, and both of the body's applications.

A pattern is a suggestion, never evidence.
Nothing may build on one: a model names the law it leans on, not the pattern, so deleting every pattern leaves every model whole.
That is the same rule as a link's, and for the same reason: both of them are readings of the base, laid over it from outside.
`python -m geokb patterns` prints each pattern, its number and the systems it was seen in.

`validate` reads the level and the kind of an entry from the folder it is filed in, and refuses what this section refuses.
`select` reads them too: a clause is offered only the methods it may build on.

### Applications inside a system

Each application has its own folder under its system: six so far in `domain/earth/` (`methane/`, `ocean/`, `extremes/`, `floods/`, `catalogue/` and `geoapps/`), one in `domain/population/` (`epidemic/`), two in `domain/body/` (`drug/` and `exercise/`), one in `domain/observing/` (`satellite/`), one in `domain/kitchen/` (`cooking/`) and one in `domain/economy/` (`prices_and_jobs/`).
`system.yaml` may also say which part of the system an application is about (`within: atmosphere`); this groups them for a reader and changes nothing in what they may build on.
An application holds its nouns, its own strategies, its clauses and its sentences.
What several applications use, such as the grid a map is asked on or the geostrophic current, is filed one level up, for the whole system.

For example, `map_xch4` (methane) building on `sla_field`, which belongs to the ocean, is refused by the validator.
So reuse between two applications goes through the levels below them, and can be counted.

`python -m geokb reuse` counts, for each sentence, what it reaches and where that is filed.
The methane column map was written to test this, by asking of methane what the sea level sentence asks of the ocean. For the first seven sentences:

| Sentence | Entries it reaches | General strategies it reaches | Of those, also serving another application |
| --- | --- | --- | --- |
| estimate a methane flux | 63 | 17 | 2 |
| detect a plume | 45 | 13 | 2 |
| map sea level | 49 | 13 | 8 |
| map a methane column | 31 | 5 | 5 |
| find heatwaves | 39 | 5 | 1 |
| estimate a return period | 65 | 13 | 2 |
| rank facilities | 43 | 7 | 1 |

The column map needed no new strategy and no edit to an existing one: it added seven nouns and two clauses, all its own.
The heatwave sentence, from a third application, reaches 39 entries and five general strategies. One of the five already served methane: the step that joins marked cells that touch, written for plume detection.
The return period sentence, also from extremes, takes two steps from the ocean's assimilation: the downhill update and the error from the curvature, which a likelihood fit uses unchanged once their dims are a symbol.
It also reuses two methods of the heatwave sentence, the quantile and the comparison, which this count does not show because both sentences belong to one application.
The facility ranking sentence has no field in it: its nouns are tables, written as compounds of columns that share a dim.
It reuses the unit conversion of the flux sentence, on facilities in place of cells, and `group by` a third time.
With the six applications of 11 Dec 2026:

| Application | Sentences | General strategies its plans reach | Of those, also serving another application |
| --- | --- | --- | --- |
| ocean | 43 | 83 | 33 |
| methane | 40 | 88 | 52 |
| extremes | 19 | 39 | 17 |
| geoapps | 12 | 17 | 5 |
| floods | 11 | 22 | 14 |
| catalogue | 5 | 12 | 4 |

Across the whole general layer, 61 of 208 strategies serve two or more applications; 50 serve only the ocean, 36 only methane, 22 only extremes, 12 only geoapps, eight only floods and eight only the catalogue, and 11 are reached by no plan.

(design-knowledge-base-cards)=
### The card of an application

The nouns, clauses and sentences of an application say what can be asked and how to answer it. Its **card**, `card.yaml` in the same folder, says what the application is about: the problem, before any choice of model.

| Field | What it says | The ocean |
| --- | --- | --- |
| `state` | what is followed, each with its units | temperature, salinity, height of the sea, currents |
| `balance` | what is conserved, and over what | in each patch of sea, the change of heat is the heat in minus the heat out |
| `rates` | each flow, what it changes, whether it feeds itself (`loop`) and how late it acts (`delay`) | sunlight, exchange with the air, transport by currents, stirring by eddies |
| `observation` | which part of the state is seen | the skin of the sea from satellites, height along altimeter tracks, profiles from floats, gliders and ships |
| `boundary` | what is given, and not followed | wind, sun, rain, the coast |
| `decision` | each lever: what it touches, its goal and its limit | which boxes of a section to visit next |
| `scale` | the smallest and largest size and time, and what is left out | 10 to 1,000 km, a day to a season |

The card names no law, no grid and no noise: those belong to a model, and one card may have many models.

A lever touches one of four things, the steps of the `decision_action` ladder: the `observation` (send a glider), the `rates` (stay home), the `state` (vaccinate) or `nothing` (issue a warning).
The ladder decides how much of the machinery of planning a question needs, so the card says it once for every question that uses the lever.

`validate` checks that every field is there, that every state has units, that rates, observations and levers name what the card holds, that every lever has a goal, and that every sentence of the application asking for a `plan` is named by a lever (`asked_in`).
It cannot check that the card is a fair picture, nor that an estimate is of something on the card; a person reads for that.

(design-knowledge-base-allowed)=
#### What we are allowed to do

A licence and a privacy law are made rules, and avoiding harm is a value, so this is not another kind of rule.
But it has to be asked every time, so the card has a place for each answer.

| Field | On | Says |
| --- | --- | --- |
| `may_use` | each observation | what the owner of the data allows: `open`, `with_credit`, `link_only` or `unknown` |
| `terms` | each observation | whose record was looked up, and the page with its terms; needed unless `may_use` is `unknown` |
| `about_people` | each observation | whether it is about `nobody`, people `counted` together, or people `named` one by one |
| `harm` | each lever | who could be hurt if the choice is wrong, and how |

A copy of the data may be kept in a public place only if its owner allows it (`open` or `with_credit`) and it names no one, however open it is.
This repository keeps no data, and a test refuses a data file; the rule is for the bench and the apps, which do.
`python -m geokb allowed` lists the answers of every card.
`validate` checks that every answer is there and uses these words. It cannot check that the terms were read well, nor say whether a harm is acceptable; that is for a person.

Eleven of the sixteen applications have a card; the catalogue, extremes, floods, geoapps and methane do not yet, and a new application arrives with its own.

(design-knowledge-base-models)=
### The models that answer a card

A model is one answer to a card, so a card can have many. It is stored as a strategy, with a `model` field that says what it assumes, in the slots of four levels of `kb/core/levels.yaml`. These are Gupta's hypotheses, used here as a vocabulary: the slots can be filled in any order, and one nobody has thought about says `undecided`.

| Level | In `model` | Slots |
| --- | --- | --- |
| conservation | `keeps`, one per thing kept | `kept`, `as`, `held` |
| architecture | `architecture` | `space`, `time`, `edge`, `differences`, `sharing` |
| process law | `processes`, one per process | `process`, `reads`, `form`, `enters` |
| uncertainty | `uncertainty`, one per place the doubt sits | `sits_in`, `shape` |

Each slot has a short bank of words. A new word needs two questions from two applications and the maintainer's yes.
A process also names the `flow` of the card it stands for, the stored `law` it uses if there is one, and a `grade`: A for a law, B for a measured curve, C for a habit. The grade belongs to this use of the law, not to the law.
A flow the model does not run is listed in `leaves_out`.

`validate` checks that every slot is filled with a word of its bank, that the processes and `leaves_out` cover every flow of the card, that a process with no law has grade C, that its law is of a rule the application obeys, and that no two words contradict each other, such as diffusion in one box.
It cannot check that the words are true of the code; a person reads for that.

`python -m geokb compare <one> <another>` lists the slots in which two models of one card differ. The epidemic has two: the equations alone, and the ensemble that forecasts with them. They share every slot of the physics and differ in where the doubt sits.
The ocean has one so far, a single layer pushed by the weather and pulled back by the air.

(design-knowledge-base-models-data)=
#### The same model, seen from the data

The slots above ask what the physics does. `model.data` asks what the numbers look like: what one sample is, and what it depends on. It is the maintainer's game of dependencies, and it describes the same model a second time, not another model.

| Level | Slot | Asks |
| --- | --- | --- |
| architecture | `sample` | what one sample is: a point, a series, a map |
| architecture | `grouped_by` | which samples belong together |
| architecture | `joined` | how the value follows what is given |
| architecture | `memory` | how much of the past it uses |
| process law | `given` | what the value follows, as a list |
| uncertainty | `family` | what the values look like |
| uncertainty | `hidden` | what sits behind the measurement |

`joined` is left out when nothing is given. How far a parameter is shared is the `sharing` slot of the architecture, and whether a step is exact is read from where the doubt sits, so neither is asked twice. Conservation has no slot here: data can never show that something had to be conserved.

A method that knows no physics names no card and fills only `data`. Optimal interpolation is the first: a point of sea level is estimated from its noisy neighbours, whatever moves the water.

`validate` refuses two views that contradict each other, such as a model with no memory that doubts where it started, or a steady one that remembers. What one view already says about an undecided slot of the other is written on the strategy's page as read by the script, and never into the entry.
`compare` lays a model with no card beside any other.

(design-knowledge-base-ageing)=
### How an entry ages

What was true when an entry was written may stop being true, so any entry may say how it ages:

| Field | Says |
| --- | --- |
| `looked_up` | the day someone last went back to its sources |
| `retire_if` | the result that would make us drop it, written before anyone has that result |
| `replaced_by` | the entry that took over |
| `disagrees_with` | another entry that says otherwise, each with where the two hold |

An entry that was replaced stays readable and keeps its links to code and figures, but `validate` lets nothing build on it: no clause binds it, no method takes it as a step, and so no plan can choose it. What took over is of the same part and has not been replaced itself.
A disagreement is written on one of the two entries and shown on both pages. Which of them is right is for a person to say, not a script.

`python -m geokb looked-up` lists the entries by the day they were looked up, the longest ago first, and counts those that name a source and no day.

(design-knowledge-base-practice)=
### Practice problems

A practice problem is something a student works on, such as splitting a tide gauge's record into the tides of the moon and of the sun.
It is not a sentence: it has no parse and no plan, and it does not count as one of the questions an application needs.
Each is one Markdown file in a `practice/` folder, at the most precise level it belongs to:

| Folder | Holds |
| --- | --- |
| `domain/earth/ocean/practice/`, and the same for `methane/`, `floods/`, `solid_earth/`, `ice/`, `climate/` and `groundwater/` | problems about one application |
| `domain/earth/practice/` | problems about a part of the Earth no application covers, the air and what the land does above the water table, and about the planet as a whole |
| `general/practice/` | problems about no system at all; there are none yet |

Its tags say which course and module set it (`courses`), how hard it is (`difficulty`), the kinds of rule it needs, the main one first (`rules`), the strategies it practises (`practises`) and the sentences it prepares for (`leads_to`).
A problem whose idea comes from a book or a paper names it, with the section, in `sources`, and the page prints it after the problem.
The link goes one way: a problem names a sentence, and a sentence never names its problems.
A problem obeys the wall as an entry does: it needs only rules its application obeys, and practises only strategies it may build on.
So the river problem that is solved by the chemistry of its water sits with the water in the ground, which obeys chemistry, and not with `floods`, which obeys physics alone.

`validate` checks the tags, and `python -m geokb practice` writes the grid and the list of [the Problem Bank](#course-problem-bank) from the files.

(design-knowledge-base-activities)=
### What people ask of a system

A sentence says what kind of answer it wants, a value or a yes or no.
It may also say why someone asks, in `activity`, one of four words in `kb/core/activities.yaml`:

| `activity` | Asks | On methane |
| --- | --- | --- |
| `discovery` | is something there that we were not watching? | `detect_methane_plume` |
| `monitoring` | what is happening at the places we already watch? | `find_emission_change` |
| `attribution` | what caused it? | `list_upstream_facilities` |
| `analysis` | how much, how often, and is it changing? | `estimate_annual_emissions_from_overpasses` |

Attribution holds three questions, so a sentence also says which it is, in `attribution`: `source` (which source?), `event` (would it have happened anyway?) or `intervention` (did our action work?).
Two sentences ask the third, and both compare with the places the action never reached: whether writing to the operators changed how often a plume is seen at their facilities (`did_the_notices_shorten_the_leaks`), and what a minimum wage rise cost in jobs (`how_many_jobs_did_the_wage_rise_cost`).
Both bind the same universal method, which is the point of asking the question in two systems at once.

Most sentences name no activity, and that is an answer: they are a step inside a larger question, a check of our own tools, or a choice of what to do, which is a lever of the application's card.
The words were given by reading each sentence, so a reader who disagrees changes one line.
`validate` checks that the word is one of the four and that an attribution says its kind; it never chooses the word.
Each activity also says, in `check_first`, what has to be true of the looks before its answer means anything: whether we would have seen it, whether we look often enough, whether the data can tell two causes apart, and whether the looks we have stand for the ones we missed.
`python -m geokb activities` prints the four with their checks, the questions that ask each one and in which systems, and how many questions name none.

### General verbs

Each general verb is one core verb with a narrower intent, stored as `is`.
Selection matches a clause to strategies on the narrower verb, so a method for retrieving a column is not offered for assimilating an ocean state, though both invert.
A clause may also be written with a core verb, which then covers every narrower verb under it.

| Core verb | General verbs in use (strategies under each) | Strategies on the core verb itself |
| --- | --- | --- |
| Estimation | estimate statistics (16), map (7), fit a distribution (5), propagate uncertainty (5), regress (5), smooth (2), verify (2) | 2 |
| Transformation | observe (8), differentiate (7), transform coordinates (7), combine (5), decompose (5), convert units (4), encode (3), summarise a distribution (3), visualise (3), regrid (2), tile (1) | 3 |
| Inversion | quantify a source (4), retrieve (4), solve (4), assimilate (3) | 2 |
| Accumulation | aggregate (13), integrate (6) | 2 |
| Classification | detect (8), mask (6), cluster (3), decide (2) | 0 |
| Simulation | forecast (12) | 1 |
| Filtering | select (12) | 2 |
| Matching | track (2) | 15 |
| Ordering | none | 6 |
| Traversal | none | 6 |
| Flow | none | 2 |

Thirty-one general verbs exist, each added when a sentence needed it, and each used by at least two sentences (`tests/test_gaps.py`).
Ordering, traversal and flow have none, and fifteen of matching's seventeen strategies sit on the core verb itself, so a clause on any of them judges every method of that verb.

Two placements are easy to get wrong.
The matched filter is a retrieval, not a classification: it returns an amount in every pixel, not a label.
Turning a plume into a source rate is an inversion, not an accumulation: it recovers a cause from its effect through an assumed steady plume.

### Domain words are compounds

A domain noun is a general noun plus declared properties, or a compound of general nouns, not a new kind:

- a **column enhancement field** is a scalar grid field in ppm m;
- a **plume** is a column mass field together with the mask of its pixels;
- **along-track sea level** is values, their positions and their quality flags;
- a **plume detection** is a decision, one yes or no about a scene.

```yaml
id: plume
parts: {field: column_mass_field, mask: plume_mask}
main: field
```

Compound nouns also solve a problem of syntax: "then" hands one thing to the next clause, and some steps need two.

Domain strategies are compounds too, but the compound is rarely the one the name suggests.
Integrated mass enhancement reads like "an integral over a plume, times wind speed, divided by plume length".
Translated step by step it is a masked sum, a length, and a mass balance that is an inversion.
If a domain word can't be written as a compound, that is a finding: either a property is missing or the word is genuinely new.
Eddies and heatwaves were the open tests, because both are events in time, not shapes in space; both are now compounds of per-event parts (first step, peak, extent or lifetime) that share an event dim.

## How GeoStack fits

GeoStack is the geoscience domain plus one implementation of it.
Its own package layers already follow the lexicon's layers, which gives a direct test of the stack's architecture.

| GeoStack layer | Libraries | Implements words from | Example |
| --- | --- | --- | --- |
| Core | gaussx, functax, integrix, kernellib, argminax, filterax, vardax, pipekit, and others | the general layer | Gaussian linear algebra in gaussx; variational assimilation in vardax; pipelines in pipekit |
| GeoNumerics | gridax, geophysix, spectraldiffx, diagnostix, radiomax, tracerax | general strategies on geophysical grids | finite differences and spectral derivatives on a model grid |
| GeoStack | geotoolz | domain nouns as containers | a grid field is `GeoArray`, a swath `GeoSwath`, a point set `GeoPoints` |
| GeoModels | plumax, radtrax, sesmax | domain strategies | a Gaussian plume model in plumax; a radiative-transfer forward model in radtrax |
| Apps | geoapps | domain sentences run for users | the methane monitoring and attribution pipeline |

GeoStack's three campaigns (methane, land extremes, ocean surface) are the domain's example sentences, and its courses are views over the general and domain layers.

**The rule this gives the stack.**
A library may only implement words from its own lexicon layer or above.
A Core library that imports a GeoNumerics library is implementing a general word with a domain dependency, which is a layering error.
The tech-stack review found three such imports (kernellib and filterax import geophysix; filterax and vardax import diagnostix), so the lexicon turns an existing loose end into a checkable rule.

## Knowledge areas (categories)

The vocabulary splits into regions by part of speech and by where the thing lives: in memory for one call, or at rest and at scale over time.

|  | Nouns | Verbs |
| --- | --- | --- |
| In memory, one call | Data structures | Algorithms |
| At rest or at scale, over time | Databases | Orchestration |

| Area | Holds | Rungs | Seed words |
| --- | --- | --- | --- |
| Data structures | nouns and adjectives in memory | ⓪ | array, grid field, swath, point set, graph, tree, sparse matrix, Kronecker operator; sorted, gridded, low-rank, symmetric positive definite |
| Algorithms | verbs and adverbs in memory | ①–④ | sort, search, solve, factorise, interpolate, filter, optimise; iteratively, recursively, preconditioned |
| Databases | nouns at rest, and the verbs that only apply to stored nouns | ⓪ at rest | table, catalog, chunked store, index, partition, version; query, join, append; partitioned, versioned, spatially indexed |
| Orchestration | mostly connectives at scale | above ⑥ | schedule, fan out, backfill, cache; for each partition, when new data arrives, retry until done |
| Engineering | the rules for writing words down | all | one role per name, naming, tests, versions, deprecation |

Many words exist in more than one area.
"Sort" in memory is "order by" at rest; "map" in an algorithm is "fan out" in orchestration; "index" is both a data structure and a database object.
These are one word with a scale adverb ("at rest", "distributed"), not separate entries.
That keeps translation between areas inside the grammar.

(design-knowledge-base-seeds)=
### Seeds from the courses

The four areas are also four courses, the stack has eight more, and each course names the fundamental methods of its subject before any sentence here needs them.
Such a method enters as a **seed**: a strategy with `status: seed`, the `courses` that teach it (course, chapter and the chapter's subject as its `family`), and the `scales` it lives at (`in_memory`, `at_rest`, `distributed`).

A seed is written like any strategy: a summary, what the name hides, a contract, a mood, costs, a line of code and an equation.
It differs in three ways.

- **Selection does not see it.** A seed is not a candidate for any clause, so adding seeds changes no verdict and no plan.
- **It has no measurement.** It was written from textbook knowledge. Each seed has since been looked for in the stack, and has a link to code that was read or a recorded search that found nothing; none was run through that code.
- **The mark comes off when a clause binds it.** The validator reports a seed that a clause uses, and from then on the second-use rule applies to it as to any other strategy.

The first batch was 48 seeds: 25 from Algorithms, 10 from Data structures, 7 from Databases and 6 from Orchestration, counting each once under the course that taught it first.
Five words that two courses teach at two scales are one entry each, as the paragraph above requires: a hash join is `hash_lookup` at rest, a recursive query is `breadth_first_search` at rest, a roll-up is `group_by_aggregate` over a hierarchy, a chunked read and partition pruning are `range_pruning`, and a streaming aggregation is `map_reduce` with one worker.
Checkpointing a long run and filling one region from a seed cell got no entry: the first is a way of running `model_trajectory`, and the second is `connected_components` for one component.

The second batch was 56 more, from the other courses: 24 from Numerical methods (most of them shared with Maths and Operators), 11 from Geospatial foundations, 7 from Scientific ML, 5 from Operators, 4 from Mathematical modelling, 4 from Visualisation and 1 from Engineering.
Maths and Geo apps seeded nothing of their own: what they teach is already an entry, and those entries name them among their courses.
Engineering seeded one, as the table above expects: it holds the rules for writing words down, and few methods.
With this batch, 44 of the 59 strategies that came from sentences also say which course teaches them; they stay ordinary strategies, with no seed mark.

The first eight seeds were bound by four short sentences (the change point, the tides, the sea level trend and the catalogue search, on [the sentences pages](#design-knowledge-base-sentences)), which leaves 96; a ninth, `range_pruning`, was bound later as a step of a named method.
Four of the eight had their contract changed as they were bound: a contract written from a textbook says what the method computes, and leaves out what it has to be told (the reference level of a change detector, the box a box search is asked about).
So a seed's contract is a draft until its first binding, and changing it then is expected.
Every other seed has been bound since, by the course batches of 10 and 11 Dec 2026 and last by the twenty-seven sentences of the last seeds (sections 103 to 129 of the same page), so none of these first seeds is one now. The mark stays for the methods a course adds later: fourteen came with the three courses outlined on 14 Dec 2026, and three that the maths course names (bisection, Simpson's rule, and Crank and Nicolson's scheme) on 29 Dec 2026.
Fifty-two more came on 30 Dec 2026 from the maths course's practice problems, whose own words name a method no entry had; a test runs each on the numbers of its problem.

Three things the courses teach did not fit and were left out: retrying a failed task, a transaction, and a schedule.
None of them is a method for a verb; they are closer to connectives, which is the open question on code-only detail below.

(kb-syntax)=
## Syntax: rungs and connectives

Parts of speech say what kind of word something is; the rung says how big a phrase it is.
The two are separate axes.
Rungs and connectives are the syntax jejknowledge was missing.

| Rung | What it is | Stored as | Takes |
| --- | --- | --- | --- |
| structure | a thing the others act on | a noun with properties | — |
| primitive | one equation, no state | a strategy with no steps | arrays |
| algorithm | several primitives joined by connectives | a strategy with `steps` | arrays |
| model | a method that carries fitted state | a strategy that needs a trained or fitted object | arrays |
| step | one method applied to real things | a clause: a verb, an input noun, an output noun and a mood | nouns |
| recipe | steps joined by connectives | a sentence, with its parses | nouns |
| orchestration | when and where recipes run | not designed yet | recipes |

Settings are not a rung.
A threshold has no meaning apart from the method it tunes, so settings are a field of the strategy.

(kb-strategy-two-meanings)=
:::{note} "Strategy" on the role ladder
The [role ladder](#bg-role-ladder) uses the word for something smaller, and both uses stay.
Here a strategy is a whole method, and its rung says how big that method is.
On the ladder a ② strategy is the object a caller passes in to pick a method and carry its settings.
So the method `conjugate_gradient` is a strategy on the algorithm rung, because it is several primitives joined by connectives, and gaussx's `CGSolver` is a ② strategy, because it holds a tolerance and a step limit and no data: `solve(A, b, solver=CGSolver())` picks the method.
The two rungs answer different questions: how big the method is, and what job the object does in its library.
:::

**Connectives** build a rung out of lower rungs.

| Connective | Symbol | What the validator checks at the join | Example |
| --- | --- | --- | --- |
| then | ∘ | the output noun of one clause is the input noun of the next | retrieve, then convert, then mask, then quantify |
| given | \| | the noun is supplied by the sentence | quantify the flux given the wind |
| for each | map | the phrase's input is one element of the collection | for each satellite, select the valid tracks |
| group by | map over groups | every binding in the phrase groups by the same key, and the key is a noun the clause reads | for each day of the year, find the threshold; for each heatwave, summarise it |
| until | fixed point | the phrase's output is its own input | iterate until the cost stops falling |

Orchestration connectives (when new data arrives, retry, backfill) are named in the knowledge areas and not yet entries.

**Rules.**

1. **Calls go down only.** An algorithm contains primitives and algorithms below it; a recipe contains steps.
2. **A recipe of recipes is a recipe.** Sentences nest; that is the recursion. No sentence has used it yet.
3. **Arrays below the step, nouns from the step up.** Strategies are written on arrays. A clause connects a strategy to real things through a **binding**: which noun feeds which slot of the contract, and what the free units are here.
4. **Settings stop at the clause.** A binding may fix a strategy's settings for its clause; a sentence never does.
5. **One role per name.** Every public name in code sits on exactly one rung.

:::{note} Decided 14 Dec 2026, not built yet
A **phrase** is the problem half of a sentence: a sentence with no run fields (budgets, platform, sizes) whose slots are typed by noun kind, which another sentence may use as one step.
That is how a recipe of recipes (rule 2) gets written, with no change to the sentences that exist: all 178 run on the same platform, and 103 state no sizes, so their run half is already nearly empty.
The first phrase is promoted on its second real use, when the Concordance finds a run of clauses that recurs ([#42](https://github.com/jejjohnson/geoknowledge/issues/42), [#45](https://github.com/jejjohnson/geoknowledge/issues/45)).
:::

```yaml
# clause retrieve_column: the matched filter knows nothing about methane, the binding does
bindings:
  matched_filter:
    inputs:  {samples: hyperspectral_scene, target: unit_absorption_spectrum}
    outputs: {amount: column_enhancement_field}
    units:   {signal: "uW cm-2 sr-1 nm-1", amount: "ppm m"}
```

**A contract's dims may be symbols, and a binding says what they stand for.**
Units already worked this way; dims did not, so every strategy was written for `[cell]` or `[obs]` and none could take a field over time.
A binding has three ways to fit a strategy to a noun's dims.

| Field of the binding | What it says | Example |
| --- | --- | --- |
| `dims` | what a symbol in the contract stands for here | an element is a cell on a day: `{element: [time, cell]}` |
| `lifted_over` | dims the strategy is applied along independently, which its contract does not mention | a run of days is found in each cell alone: `[cell]` |
| `grouped` | the elements along some dims are split into groups by a key; an argument that holds those dims is one group's members, and any other holds one value per group | the days are grouped by day of the year: `{dims: [time], by: calendar_day, as: calendar_day}` |

```yaml
# clause estimate_heat_threshold: a quantile knows nothing about calendars, the binding does
bindings:
  empirical_quantile:                 # contract: values [{sample}] → quantile []
    inputs:  {values: daily_temperature}        # noun dims [time, cell]
    outputs: {quantile: heat_threshold}         # noun dims [calendar_day, cell]
    dims: {sample: [time]}
    lifted_over: [cell]
    grouped: {dims: [time], by: calendar_day, as: calendar_day}
```

The validator works out the dims each noun must have and compares: `values` is one group's days in one cell, so the noun is `[time, cell]`; `quantile` is one number per group, so the noun is `[calendar_day, cell]`.
`group by` in a parse and `grouped` in a binding say the same thing at two levels, and the validator refuses one without the other.

Four rules follow from lifting.

1. **Dims are names.** Their order carries nothing, and the validator compares them as a set.
2. **An input may lack the lifted dims.** It is then the same for every element along them: the level whose return period is asked is one number, whatever the draw.
3. **Lifting multiplies the cost.** A strategy lifted over cells runs once per cell, so its time and memory are multiplied by the size of the dim, which the sentence has to give.
4. **A point method applied to every draw answers with a distribution.** A fitted model is kept as draws of its parameters. A method that reads one set of parameters and gives one answer, lifted over the dim `draw`, gives one answer per draw, and that is an interval with no error formula assumed.

```yaml
# clause read_block_return_period: the method gives one number; the clause asks for an interval
bindings:
  gev_return_period:                  # satisfies: point_value / best_estimate
    inputs:  {parameters: gev_fit, level: reference_level, covariate: epoch_years}
    outputs: {period: return_period_estimate}   # noun dims [epoch, draw]
    dims: {epoch: [epoch]}
    lifted_over: [draw]               # so it answers distribution / calibrated_interval
    sizes: {p: 4, draw: 4000}
```

**A binding may state a cost of its own.**
Multiplying by a conversion factor is exact; the 3 % error of the column conversion is the air density's, which the factor assumes.
So the error is written on the binding that sets the factor, under `costs`, and the same strategy converts hours to years with none.

**A table is a compound of columns.**
A table is not one noun with a `[record, field]` shape, because its fields have different units.
It is a compound noun whose parts are columns that share a dim: `facility_register` is `facility_locations` in m and `reported_emissions` in t/yr, both over `[facility]`.
A group key can then be one column, `attributed_plumes.facility`.

There are two kinds of leaf, on different axes.
A primitive is where *computation* bottoms out.
A principle is where *understanding* bottoms out.
Every strategy lists the principles it requires.

**What "then" cannot say.**
It passes one noun along a straight chain.
A problem whose steps branch and rejoin needs a connective that does not exist yet; compound nouns have covered every case so far.

## Grain

Parts of speech say what kind of word something is, and rungs how big a phrase is.
Grain is how finely a word is split, and it changes with the level a sentence speaks at.

**Noun or property depends on the sentence.**
The same thing is a noun when a clause takes it in or hands it on, and a property when the sentence only declares a fact about it that rules methods in or out.
In the flux sentence the wind is a noun: it is given, with its uncertainty, and a step multiplies by its speed.
"The wind direction is known" is a property, a fact that admits a method.
The direction itself is a part of the wind noun, because a step reads it: the cross-sectional flux to place its transects, the mass enhancement to measure the plume's length.
In a sentence that estimates the wind, the wind would be a field with properties of its own, such as its height and averaging time.

**The rule for how fine to go:** split a noun into parts only as far as some clause needs those parts.
Grain is separate from scale (in memory or at rest), which the knowledge areas cover.

**Grain is a hierarchy, and the grammar unfolds it from both sides.**
A method unfolds through its `steps`, and a noun through its `parts`.
At each level a reader sees only what that level's clauses read; the rest is implied, carried inside a name.

| Level | What is said | What happens to the wind |
| --- | --- | --- |
| sentence | estimate the flux of a plume | implied: one of the things given |
| clause | quantify the flux, given the wind | a noun, handed over whole: `wind_estimate` |
| method | cross-sectional flux | its two parts are read: `wind_estimate.direction` places the transects, `wind_estimate.speed` scales the flux |
| a sentence of its own | estimate the wind over the plume | a field, with height, averaging time and a source |

```yaml
- id: wind_estimate
  part: noun
  parts: {speed: wind_speed, direction: wind_direction}
  main: speed
```

Moving down a level is the same act on both sides: unfold a name into what it stands for.
A level exists only when some sentence speaks at it, which is the second-use rule applied to grain.
The last row of the table has no entries yet, because no sentence estimates the wind.
